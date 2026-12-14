"""Train the neural models.

* intent model (English)                      : TF-IDF word + char n-grams -> MLP (256 -> 128 -> intents)
* intent model (French/Kinyarwanda/Swahili/Arabic): same architecture, trained on the language packs
* language-identification model               : char n-gram TF-IDF -> logistic regression
Output: model.pkl
"""
import os
import pickle
import random
import sys

import numpy as np
from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

HERE = os.path.dirname(os.path.abspath(__file__))
import i18n
from i18n import fold
from kb_intents import INTENTS
from kb_programmes import PROGRAMMES
from nlp import extract

SEED = 7
random.seed(SEED)
np.random.seed(SEED)

FOLLOWUP = [
    "and in gisenyi", "what about evening", "and the day programme", "how about kigali", "and at gisenyi?",
    "what about holidays", "and for the evening classes", "and in kigali campus", "what about the weekend",
    "same but in gisenyi", "and for evening", "in kigali", "at gisenyi", "evening", "day", "gisenyi", "kigali",
    "and for day", "how about gisenyi campus", "what about the evening and weekend", "and the evening one",
    "what if i choose gisenyi", "and what about kigali campus", "gisenyi campus please", "evening please"]

T = {
    "prog_fees": ["how much is {p}", "fees for {p}", "tuition of {p}", "cost of {p}", "what is the price of {p} {c}",
                  "how much does {p} cost {m}", "{p} fees", "{p} tuition fee {c}", "how much should i pay for {p} {m} {c}",
                  "what are the fees for {p} in {c} {m}", "{p} cost", "{p} price", "how much is {p} {m} {c}",
                  "tuition for {p} {m}", "what do i pay for {p}", "{p} how much", "fee for {p} at {c}", "{c} fees for {p}"],
    "prog_duration": ["how long is {p}", "how many years is {p}", "duration of {p}", "{p} duration", "how long does {p} take",
                      "length of {p}", "years to finish {p}", "{p} how many years", "how long to study {p}"],
    "prog_campus": ["is {p} offered at {c}", "can i study {p} in {c}", "{p} available in {c}", "which campus offers {p}",
                    "where can i study {p}", "is {p} offered in {c} campus", "does {c} have {p}", "{p} at {c}?",
                    "where is {p} taught"],
    "prog_info": ["tell me about {p}", "do you offer {p}", "do you have {p}", "i want to study {p}", "details of {p}",
                  "information on {p}", "{p} programme", "what is {p}", "is there {p}", "can i study {p}",
                  "i am interested in {p}", "i am keen on studying {p}", "i love studying {p}", "i enjoy studying {p}", "i am passionate about {p}", "{p}", "more about {p}", "describe {p}", "i would like to do {p}"],
}
PNAMES = ["law", "data science", "accounting", "economics", "networking", "software engineering", "finance",
          "international relations", "development studies", "mathematics and physics", "english and french",
          "mba marketing", "master of governance", "construction technology", "land survey engineering",
          "electrical technology", "electronics and telecommunication", "msc software engineering",
          "biology and chemistry", "geography and history", "computer science", "mba finance", "civil engineering"]
CNAMES = ["", "", "kigali", "gisenyi", "at gisenyi", "in kigali"]
MNAMES = ["", "", "day", "evening", "weekend", "evening and weekend", "holidays"]


def typo(s, rng):
    if len(s) < 5:
        return s
    i = rng.randrange(1, len(s) - 1)
    op = rng.choice(["swap", "del", "dup"])
    if op == "swap" and s[i].isalpha() and s[i + 1].isalpha():
        return s[:i] + s[i + 1] + s[i] + s[i + 2:]
    if op == "del" and s[i].isalpha():
        return s[:i] + s[i + 1:]
    return s[:i] + s[i] + s[i:]


def build_dataset():
    """Return list of (raw_text, intent_tag, language)."""
    rng = random.Random(SEED)
    D = []

    def add(txt, tag, lang):
        D.append((txt, tag, lang))

    for it in INTENTS:
        for p in it["patterns"]:
            add(p, it["tag"], "en")
            add(p + "?", it["tag"], "en")
            add(typo(p, rng), it["tag"], "en")
            add(p.upper() if len(p) < 12 else p.capitalize(), it["tag"], "en")
    for p in FOLLOWUP:
        add(p, "followup", "en")
        add(typo(p, rng), "followup", "en")
    for tag, tmpls in T.items():
        for t in tmpls:
            for _ in range(5):
                s = " ".join(t.format(p=rng.choice(PNAMES), c=rng.choice(CNAMES), m=rng.choice(MNAMES)).split())
                add(s, tag, "en")
                if rng.random() < .4:
                    add(typo(s, rng), tag, "en")
    for p in PROGRAMMES:
        add(p["title"], "prog_info", "en")
        add("fees " + p["short"], "prog_fees", "en")
        add("how much is " + p["title"], "prog_fees", "en")

    for lang, pk in i18n.PACKS.items():
        for tag, pats in pk.PATTERNS.items():
            for p in pats:
                if "{" in p:
                    for _ in range(3):
                        add(" ".join(p.format(p=rng.choice(pk.PHRASES["p"]), c=rng.choice(pk.PHRASES["c"])).split()), tag, lang)
                    continue
                add(p, tag, lang)
                add(p + "?", tag, lang)
                add(typo(p, rng), tag, lang)
        for tag, tmpls in pk.TEMPLATES.items():
            for t in tmpls:
                for _ in range(4):
                    s = " ".join(t.format(p=rng.choice(pk.PHRASES["p"]), c=rng.choice(pk.PHRASES["c"]),
                                          m=rng.choice(pk.PHRASES["m"])).split())
                    add(s, tag, lang)
                    if rng.random() < .3:
                        add(typo(s, rng), tag, lang)
        # non-English users often type the official English programme name
        for p in PROGRAMMES:
            add(p["title"], "prog_info", lang)
    for lang in ("en", "fr", "ar"):                    # everyday sentences (Tatoeba, filtered): "out_of_scope" so they are not answered with ULK facts
        p = os.path.join(HERE, "qa_data", f"offtopic_train_{lang}.txt")
        if os.path.exists(p):
            for s in open(p, encoding="utf-8").read().split("\n"):
                if s.strip():
                    add(s.strip(), "out_of_scope", lang)
    lp = os.path.join(HERE, "qa_data", "learned_questions.txt")      # real questions reviewed from the conversation log (learn_from_logs.py)
    if os.path.exists(lp):
        for ln in open(lp, encoding="utf-8").read().split("\n"):
            parts = ln.split("\t")
            if len(parts) >= 3 and parts[2].strip():
                for _ in range(3):                                   # weight: real user wording counts more than templates
                    add(parts[2].strip(), parts[0].strip(), parts[1].strip())
                add(parts[2].strip() + "?", parts[0].strip(), parts[1].strip())
    import kb_qa                                     # the generated Q&A dataset, in FR / RW / SW / AR (English comes through INTENTS)
    for lang, tag, s in kb_qa.training_examples():
        if lang != "en":
            add(s, tag, lang)
            add(s + "?", tag, lang)
            if rng.random() < .3:
                add(typo(s, rng), tag, lang)
    return D


def fit_intent(texts, y, seed=SEED):
    vw = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, min_df=1)
    vc = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True, min_df=2)
    F = hstack([vw.fit_transform(texts), vc.fit_transform(texts)]).tocsr()
    clf = MLPClassifier(hidden_layer_sizes=(256, 128), activation="relu", solver="adam", alpha=1e-4, batch_size=128,
                        learning_rate_init=2e-3, max_iter=60, early_stopping=False, random_state=seed)
    clf.fit(F, y)
    return vw, vc, clf


def slim(clf, *vecs):
    clf.coefs_ = [w.astype(np.float16) for w in clf.coefs_]      # stored as float16 (half size); bot.py casts back to float32 on load
    clf.intercepts_ = [b.astype(np.float32) for b in clf.intercepts_]
    for a in ("_optimizer", "loss_curve_", "_best_coefs", "_best_intercepts"):
        setattr(clf, a, None)
    for v in vecs:
        v.stop_words_ = None


def fit_lid(D):
    texts = [fold(t) for t, _, _ in D]
    labels = [l for _, _, l in D]
    v = TfidfVectorizer(analyzer="char_wb", ngram_range=(1, 4), sublinear_tf=True, min_df=2)
    lr = LogisticRegression(C=20, max_iter=400)
    lr.fit(v.fit_transform(texts), labels)
    return v, lr


if __name__ == "__main__":
    D = build_dataset()
    print(f"samples: {len(D)}  ->", {l: sum(1 for d in D if d[2] == l) for l in ["en", "fr", "rw", "sw", "ar"]})
    out = {}
    for name, sel in (("en", lambda d: d[2] == "en"), ("x", lambda d: d[2] != "en")):
        sub = [d for d in D if sel(d)]
        X = [extract(t).delex for t, _, _ in sub]
        y = [g for _, g, _ in sub]
        vw, vc, clf = fit_intent(X, y)
        acc = clf.score(hstack([vw.transform(X), vc.transform(X)]).tocsr(), y)
        print(f"[{name}] samples {len(X)}  intents {len(set(y))}  train acc {acc:.4f}  layers "
              f"{[clf.n_features_in_] + list(clf.hidden_layer_sizes) + [len(clf.classes_)]}  epochs {clf.n_iter_}")
        slim(clf, vw, vc)
        out[name] = {"vw": vw, "vc": vc, "clf": clf}
    v, lr = fit_lid(D)
    print("language-id training accuracy:", round(lr.score(v.transform([fold(t) for t, _, _ in D]), [l for _, _, l in D]), 4))
    out["lid"] = {"v": v, "lr": lr}
    with open(os.path.join(HERE, "model.pkl"), "wb") as f:
        pickle.dump(out, f)
    print("saved model.pkl")
    import train_semantic
    train_semantic.main()
