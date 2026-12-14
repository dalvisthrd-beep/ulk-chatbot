"""Train the semantic layer: Word2Vec (skip-gram, negative sampling) + a classifier on sentence embeddings.

Corpus = every training utterance (5 languages) + the knowledge-base answers + programme / module names.
Utterances of the same intent are also grouped into pseudo-documents, so that words used for the same purpose
("price", "cost", "fee", "tuition") appear in each other's context and end up with similar vectors.
Output: w2v_model.pkl   (run automatically at the end of `python train.py`)
"""
import csv
import os
import pickle
import random
import re
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression

import i18n
from kb_intents import INTENTS
from kb_programmes import PROGRAMMES
from nlp import extract
from w2v import Word2Vec, toks

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 7


def knowledge_sentences():
    out = []
    answers = []
    for it in INTENTS:
        a = it["answer"]
        answers += list(a.values()) if isinstance(a, dict) else (a if isinstance(a, list) else ([a] if a else []))
    for lg in i18n.LANGS:
        if lg != "en":
            for a in i18n.PACKS[lg].ANSWERS.values():
                answers += a if isinstance(a, list) else [a]
    for a in answers:
        for line in re.split(r"[\n.!?]+", str(a)):
            t = toks(line)
            if len(t) >= 2:
                out.append(t)
    for p in PROGRAMMES:
        out.append(toks(p["title"]))
        for al in p["aliases"]:
            al = " ".join(al) if isinstance(al, (list, tuple, set)) else str(al)
            out.append(toks(al) + toks(p["title"]))
        mods = p.get("modules")
        if isinstance(mods, (list, tuple)):
            for m in mods:
                out.append(toks(str(m)))
    path = os.path.join(HERE, "course_catalogue.csv")
    if os.path.exists(path):
        rows = [ln for ln in open(path, encoding="utf-8-sig") if not ln.startswith("#")]
        for r in csv.DictReader(rows):
            out.append(toks(r["module"]) + toks(r.get("units") or ""))
    return out


def build_corpus(D, delex):
    rng = random.Random(SEED)
    sents = []
    by = {}
    for (raw, tag, lang), dl in zip(D, delex):
        sents.append(toks(raw))
        sents.append(toks(dl))
        by.setdefault((tag, lang), []).append(toks(dl))
    # same-intent pseudo documents
    for _, utt in by.items():
        for _ in range(max(3, len(utt) // 4)):
            grp = rng.sample(utt, min(len(utt), 6))
            sents.append([w for u in grp for w in u])
    sents += knowledge_sentences()
    import synonyms
    for _ in range(4):                       # general-purpose synonym groups (see synonyms.py)
        sents += list(synonyms.sentences())
    return [s for s in sents if s]


def main(log=print):
    from train import build_dataset
    D = build_dataset()
    delex = [extract(t).delex for t, _, _ in D]
    sents = build_corpus(D, delex)
    w = Word2Vec(dim=64, window=4, neg=5, epochs=15, lr=0.5, seed=SEED).fit(sents, log=log)
    for probe in ("price", "course", "exam", "hostel", "fees"):
        log(f"  nearest to '{probe}':", ", ".join(f"{a}" for a, _ in w.similar(probe, 6)))
    out = {"w2v": w}
    for name, sel in (("en", lambda d: d[2] == "en"), ("x", lambda d: d[2] != "en")):
        idx = [i for i, d in enumerate(D) if sel(d)]
        X = w.embed_many([delex[i] for i in idx])
        y = [D[i][1] for i in idx]
        clf = LogisticRegression(C=30, max_iter=800)
        clf.fit(X, y)
        log(f"[semantic {name}] train acc {clf.score(X, y):.4f}  classes {len(clf.classes_)}")
        clf.coef_ = clf.coef_.astype(np.float32)
        out[name] = clf
    # the dense word vectors are stored as float32; drop nothing else
    with open(os.path.join(HERE, "w2v_model.pkl"), "wb") as f:
        pickle.dump(out, f)
    log("saved w2v_model.pkl")
    train_labse(D, log)


def train_labse(D, log=print):
    """Optional: intent classifiers on LaBSE sentence embeddings (needs sentence-transformers). Output: labse_model.pkl"""
    import labse
    path = os.path.join(HERE, "labse_model.pkl")
    enc = labse.get(log=log)
    if enc is None:
        if os.path.exists(path):
            os.remove(path)                      # a stale model must not be used without its encoder
        return
    log(f"[labse] encoding {len(set(d[0].lower() for d in D))} distinct training sentences (first run only; cached afterwards) ...")
    E = enc.embed_many([d[0] for d in D], log=log)
    out = {}
    for name, sel in (("en", lambda d: d[2] == "en"), ("x", lambda d: d[2] != "en")):
        idx = [i for i, d in enumerate(D) if sel(d)]
        if not idx:
            continue
        X, y = E[idx], [D[i][1] for i in idx]
        clf = LogisticRegression(C=30, max_iter=1000).fit(X, y)
        log(f"[labse {name}] train acc {clf.score(X, y):.4f}  classes {len(clf.classes_)}")
        clf.coef_ = clf.coef_.astype(np.float32)
        out[name] = clf
    with open(path, "wb") as f:
        pickle.dump(out, f)
    enc.save()
    log("saved labse_model.pkl and labse_cache.pkl")


if __name__ == "__main__":
    main()
