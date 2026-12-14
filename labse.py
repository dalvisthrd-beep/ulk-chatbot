"""LaBSE sentence encoder (Language-agnostic BERT Sentence Embedding) - optional semantic layer.

LaBSE maps a sentence in any of ~109 languages (English, French, Arabic, Kiswahili, Kinyarwanda ...) to one 768-d
vector, so that "muraho" and "hello" or "how much is law" and "combien coûte le droit" land close together.

    pip install sentence-transformers          (PyTorch is installed with it; the model, ~1.8 GB, downloads on first use)

Everything here is optional: if the library or the model is not available, `get()` returns None and the bot keeps
using the word2vec layer. Vectors are L2-normalised, so a dot product is the cosine similarity.
Embeddings of the training sentences and of the knowledge base are cached in labse_cache.pkl (built once).
Environment:  ULK_NO_LABSE=1  switches LaBSE off,   ULK_LABSE_MODEL  changes the model name.
"""
import os
import pickle

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_NAME = os.environ.get("ULK_LABSE_MODEL", "sentence-transformers/LaBSE")
CACHE_PATH = os.path.join(HERE, "labse_cache.pkl")
DIM = 768

_instance = None
_tried = False


class LaBSE:
    def __init__(self, encoder=None):
        """`encoder` (optional) is any object with .encode(list_of_str) -> array; used by the tests as a stand-in."""
        self._enc = encoder
        self._stub = encoder is not None
        self.cache = {}
        self._dirty = False
        if os.path.exists(CACHE_PATH) and encoder is None:
            try:
                with open(CACHE_PATH, "rb") as f:
                    self.cache = pickle.load(f)
            except Exception:
                self.cache = {}

    def _encoder(self):
        if self._enc is None:
            from sentence_transformers import SentenceTransformer
            self._enc = SentenceTransformer(MODEL_NAME)
        return self._enc

    @staticmethod
    def _key(t):
        return " ".join(str(t).lower().split())

    def embed_many(self, texts, batch=64, log=None):
        keys = [self._key(t) for t in texts]
        todo = [k for k in dict.fromkeys(keys) if k not in self.cache]
        if todo:
            enc = self._encoder()
            for i in range(0, len(todo), 512):
                part = todo[i:i + 512]
                v = np.asarray(enc.encode(part, batch_size=batch, normalize_embeddings=True, show_progress_bar=False), dtype=np.float32)
                v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-9
                for k, e in zip(part, v):
                    self.cache[k] = e.astype(np.float16)
                if log:
                    log(f"  LaBSE encoded {min(i + 512, len(todo))}/{len(todo)}")
            self._dirty = True
        if not keys:
            return np.zeros((0, DIM), dtype=np.float32)
        return np.stack([self.cache[k] for k in keys]).astype(np.float32)

    def embed(self, text):
        return self.embed_many([text])[0]

    def save(self):
        if self._dirty and not self._stub:
            try:
                with open(CACHE_PATH, "wb") as f:
                    pickle.dump(self.cache, f, protocol=4)
                self._dirty = False
            except OSError:
                pass


def get(log=print, force=False):
    """Return the shared LaBSE encoder, or None when unavailable / disabled."""
    global _instance, _tried
    if os.environ.get("ULK_NO_LABSE") and not force:
        return None
    if _instance is not None:
        return _instance
    if _tried and not force:
        return None
    _tried = True
    try:
        import sentence_transformers  # noqa: F401
    except Exception:
        if log:
            log("[labse] sentence-transformers is not installed -> using the word2vec layer only")
        return None
    _instance = LaBSE()
    try:
        _instance._encoder()                    # load now so that a missing / offline model is detected early
    except Exception as e:                      # no internet on first run, model not downloaded, ...
        if log:
            log(f"[labse] could not load {MODEL_NAME} ({type(e).__name__}: {str(e)[:120]}) -> using the word2vec layer only")
        _instance = None
        return None
    return _instance


def install(encoder_obj):
    """Tests: use a stand-in encoder instead of the real model."""
    global _instance, _tried
    _instance = LaBSE(encoder=encoder_obj)
    _tried = True
    return _instance
