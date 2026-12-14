"""Answers taught by the administrator (taught_answers.csv). Read by modification time, so a new row works immediately - no retraining.
A question matches when its character-n-gram TF-IDF similarity to a taught question is high enough (spelling mistakes are tolerated)."""
import csv
import os
import re

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from i18n import fold

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "taught_answers.csv")
SURE = float(os.environ.get("ULK_TAUGHT_SURE", "0.85"))       # at or above: always use the taught answer
MAYBE = float(os.environ.get("ULK_TAUGHT_MAYBE", "0.65"))     # at or above: use it when the bot is unsure / has no answer
_cache = {"mtime": None, "groups": {}}


FILLER = {"is", "are", "there", "a", "an", "the", "do", "does", "you", "your", "have", "has", "at", "in", "of", "to", "for", "it", "i", "can", "ulk", "upi",
          "campus", "university", "kaminuza", "le", "la", "les", "l", "y", "il", "est", "ce", "que", "qu", "de", "du", "des", "un", "une", "a", "au", "en", "vous",
          "avez", "t", "ya", "wa", "ni", "kuna", "je", "tu", "on"}


def norm(t):
    words = re.findall(r"\w+", fold(t).lower())
    kept = [w for w in words if w not in FILLER]
    return " ".join(kept or words)


def _load():
    try:
        m = os.path.getmtime(PATH)
    except OSError:
        return {}
    if _cache["mtime"] == m:
        return _cache["groups"]
    with open(PATH, encoding="utf-8-sig", newline="") as f:
        body = [ln for ln in f.read().splitlines() if not ln.startswith("#")]
    rows = [r for r in csv.DictReader(body) if (r.get("question") or "").strip() and (r.get("answer") or "").strip()]
    groups = {}
    for lang in {(r.get("lang") or "en").strip() or "en" for r in rows}:
        rs = [r for r in rows if ((r.get("lang") or "en").strip() or "en") == lang]
        qs = [norm(r["question"]) for r in rs]
        vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)).fit(qs)
        groups[lang] = (vec, vec.transform(qs), rs)
    _cache.update(mtime=m, groups=groups)
    return groups


def match(text, lang):
    """(similarity, answer, taught question) of the best taught question in this language (English rows if none), else (0, None, None)."""
    g = _load()
    grp = g.get(lang) or g.get("en")
    if not grp:
        return 0.0, None, None
    vec, X, rs = grp
    sims = (X @ vec.transform([norm(text)]).T).toarray().ravel()
    i = int(np.argmax(sims))
    return float(sims[i]), rs[i]["answer"].strip(), rs[i]["question"].strip()
