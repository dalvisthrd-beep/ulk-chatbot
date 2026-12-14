"""Word2Vec (skip-gram with negative sampling) implemented in NumPy/SciPy - no gensim needed.

Words that appear in similar contexts get similar vectors, so "price", "cost" and "fee" end up close together and the
bot can understand a question even when it uses words it never saw in its training phrases.
"""
import difflib
import re

import numpy as np
from scipy.sparse import csr_matrix

from i18n import tokenize


def toks(text):
    return tokenize(text)


class Word2Vec:
    def __init__(self, dim=64, window=4, neg=5, epochs=10, lr=0.5, min_count=1, seed=7):
        self.dim, self.window, self.neg, self.epochs, self.lr, self.min_count, self.seed = dim, window, neg, epochs, lr, min_count, seed
        self.vocab, self.words, self.vectors, self.idf = {}, [], None, None

    # ------------------------------------------------------------ training
    def fit(self, sentences, log=print):
        rng = np.random.default_rng(self.seed)
        cnt = {}
        for s in sentences:
            for w in s:
                cnt[w] = cnt.get(w, 0) + 1
        self.words = [w for w, c in sorted(cnt.items(), key=lambda x: (-x[1], x[0])) if c >= self.min_count]
        self.vocab = {w: i for i, w in enumerate(self.words)}
        V, d = len(self.words), self.dim
        freq = np.array([cnt[w] for w in self.words], dtype=np.float64)
        # document-frequency based IDF (used to weight words in sentence vectors)
        df = np.zeros(V)
        for s in sentences:
            for w in set(s):
                if w in self.vocab:
                    df[self.vocab[w]] += 1
        self.idf = (np.log((1 + len(sentences)) / (1 + df)) + 1).astype(np.float32)
        # (centre, context) pairs
        C, O = [], []
        for s in sentences:
            ids = [self.vocab[w] for w in s if w in self.vocab]
            n = len(ids)
            for i, c in enumerate(ids):
                for j in range(max(0, i - self.window), min(n, i + self.window + 1)):
                    if j != i:
                        C.append(c)
                        O.append(ids[j])
        C, O = np.array(C, dtype=np.int32), np.array(O, dtype=np.int32)
        log(f"[word2vec] vocabulary {V}  training pairs {len(C):,}  dim {d}")
        table_p = freq ** 0.75
        table_p /= table_p.sum()
        Win = ((rng.random((V, d)) - .5) / d).astype(np.float32)
        Wout = np.zeros((V, d), dtype=np.float32)
        B = 8192
        steps_total = self.epochs * ((len(C) + B - 1) // B)
        step = 0
        for ep in range(self.epochs):
            perm = rng.permutation(len(C))
            loss_sum = 0.0
            for b in range(0, len(C), B):
                idx = perm[b:b + B]
                c, o = C[idx], O[idx]
                n = len(c)
                negs = rng.choice(V, size=(n, self.neg), p=table_p)
                lr = self.lr * max(0.05, 1 - step / steps_total)
                vc, uo, un = Win[c], Wout[o], Wout[negs]
                ps = 1 / (1 + np.exp(-np.clip((vc * uo).sum(1), -10, 10)))
                ns = 1 / (1 + np.exp(-np.clip(np.einsum("bd,bnd->bn", vc, un), -10, 10)))
                loss_sum += float(-np.log(ps + 1e-9).sum() - np.log(1 - ns + 1e-9).sum())
                gp, gn = ps - 1, ns
                g_vc = gp[:, None] * uo + np.einsum("bn,bnd->bd", gn, un)
                g_uo = gp[:, None] * vc
                g_un = (gn[:, :, None] * vc[:, None, :]).reshape(-1, d)
                # average the gradient per word within the batch (frequent words occur thousands of times per batch)
                def scatter(W, rows, grad):
                    k = len(rows)
                    cnt = np.bincount(rows, minlength=V).astype(np.float32)
                    G = csr_matrix((np.ones(k, np.float32), (rows, np.arange(k))), shape=(V, k)) @ grad
                    W -= (lr * G / np.maximum(cnt, 1)[:, None]).astype(np.float32)

                scatter(Win, c, g_vc)
                scatter(Wout, o, g_uo)
                scatter(Wout, negs.ravel(), g_un)
                step += 1
            log(f"[word2vec] epoch {ep + 1}/{self.epochs}  loss/pair {loss_sum / len(C):.3f}")
        W = Win + Wout
        W /= np.linalg.norm(W, axis=1, keepdims=True) + 1e-9
        self.vectors = W.astype(np.float32)
        return self

    # ------------------------------------------------------------ usage
    def _lookup(self, w):
        i = self.vocab.get(w)
        if i is None and len(w) >= 5 and re.fullmatch(r"[a-z]+", w):      # typo -> nearest known word
            m = [c for c in difflib.get_close_matches(w, self.words, n=3, cutoff=0.86) if c[0] == w[0]]
            i = self.vocab.get(m[0]) if m else None
        return i

    def embed(self, text):
        """IDF-weighted average of the word vectors of a sentence, unit length (zero vector if nothing is known)."""
        ids = [i for i in (self._lookup(w) for w in toks(text)) if i is not None]
        if not ids:
            return np.zeros(self.dim, dtype=np.float32)
        v = (self.vectors[ids] * self.idf[ids][:, None]).sum(0)
        n = np.linalg.norm(v)
        return (v / n).astype(np.float32) if n > 0 else v.astype(np.float32)

    def embed_many(self, texts):
        return np.vstack([self.embed(t) for t in texts]) if texts else np.zeros((0, self.dim), np.float32)

    def similar(self, word, k=8):
        i = self._lookup(word)
        if i is None:
            return []
        s = self.vectors @ self.vectors[i]
        return [(self.words[j], round(float(s[j]), 3)) for j in np.argsort(-s)[1:k + 1]]

    def load_pretrained(self, path, limit=200000):
        """Optional: merge pretrained vectors (word2vec/GloVe/fastText .vec/.txt, same dimension) for words not trained here."""
        added = 0
        with open(path, encoding="utf8", errors="ignore") as f:
            for n, line in enumerate(f):
                if n > limit:
                    break
                p = line.rstrip().split(" ")
                if len(p) != self.dim + 1 or p[0] in self.vocab:
                    continue
                self.vocab[p[0]] = len(self.words)
                self.words.append(p[0])
                v = np.array(p[1:], dtype=np.float32)
                self.vectors = np.vstack([self.vectors, v / (np.linalg.norm(v) + 1e-9)])
                self.idf = np.append(self.idf, np.float32(self.idf.max()))
                added += 1
        return added
