"""Inference wrapper for the fine-tuned transformer (see train_transformer.py). Optional: load() returns None if unavailable."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "transformer_model")


class TransformerIntent:
    def __init__(self, path=PATH):
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer
        self.torch = torch
        meta = json.load(open(os.path.join(path, "labels.json"), encoding="utf-8"))
        self.labels, self.max_len = meta["labels"], int(meta.get("max_len", 40))
        self.tok = AutoTokenizer.from_pretrained(path)
        self.model = AutoModelForSequenceClassification.from_pretrained(path).eval()
        self._cache = {}

    def proba(self, text):
        """{intent: probability} for one sentence (cached)."""
        k = " ".join(text.lower().split())
        if k in self._cache:
            return self._cache[k]
        with self.torch.no_grad():
            enc = self.tok([text], truncation=True, max_length=self.max_len, return_tensors="pt")
            p = self.torch.softmax(self.model(**enc).logits[0], -1).tolist()
        res = dict(zip(self.labels, p))
        if len(self._cache) > 2000:
            self._cache.clear()
        self._cache[k] = res
        return res


def load(log=print):
    if os.environ.get("ULK_NO_TRANSFORMER") or not os.path.exists(os.path.join(PATH, "labels.json")):
        return None
    try:
        return TransformerIntent()
    except Exception as e:
        if log:
            log(f"[transformer] could not load transformer_model ({type(e).__name__}: {str(e)[:100]}) -> continuing without it")
        return None
