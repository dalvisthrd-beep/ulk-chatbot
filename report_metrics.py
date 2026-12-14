"""Evaluation report for the project write-up: accuracy, per-language accuracy, per-intent precision/recall/F1,
confusion matrix and error analysis - measured on separately-written test questions (see the caveat in the report).

    python report_metrics.py              # report for the current setup  -> report/metrics.md, confusion_matrix.png, errors.csv, per_intent.csv
    python report_metrics.py --compare    # also compares the model variants that are installed
                                          # (MLP+word2vec, +LaBSE, +transformer, everything) in a table in the report
Needs matplotlib only for the picture (pip install matplotlib); everything else works without it.
"""
import ast
import csv
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "report")
SOURCES = [("evaluate.py", "INTENT_TESTS"), ("paraphrase_test.py", "T"), ("paraphrase_test2.py", "T"),
           ("fresh_test.py", "T"), ("fresh_multilingual.py", "T"), ("evaluate_multilingual.py", "T")]


def load_tests():
    """Read the question lists from the test files without running them (ast, so no side effects)."""
    tests = []
    for fn, var in SOURCES:
        path = os.path.join(HERE, fn)
        if not os.path.exists(path):
            continue
        tree = ast.parse(open(path, encoding="utf-8").read())
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == var for t in node.targets):
                try:
                    for row in ast.literal_eval(node.value):
                        tests.append((fn.replace(".py", ""), row[0], row[1], row[2] if len(row) > 2 else None))
                except ValueError:
                    pass
    return tests


def evaluate(tests):
    from bot import ChatBot
    b = ChatBot(seed=1)
    res = []
    for src, q, exp, lang in tests:
        _, m = b.respond(q, b.new_session())
        got = m["intent"].split(":")[-1]
        res.append(dict(src=src, q=q, exp=exp, got=got, conf=m["confidence"], lang=lang or m.get("lang", "en")))
    return res, {"mlp": True, "labse": b.lab is not None, "transformer": b.tr is not None}


def prf(res):
    tp, fp, fn = Counter(), Counter(), Counter()
    for r in res:
        if r["exp"] == r["got"]:
            tp[r["exp"]] += 1
        else:
            fn[r["exp"]] += 1
            fp[r["got"]] += 1
    rows = []
    for t in sorted(set(tp) | set(fp) | set(fn)):
        p = tp[t] / (tp[t] + fp[t]) if tp[t] + fp[t] else 0.0
        r_ = tp[t] / (tp[t] + fn[t]) if tp[t] + fn[t] else 0.0
        rows.append((t, tp[t] + fn[t], p, r_, 2 * p * r_ / (p + r_) if p + r_ else 0.0))
    return rows


def confusion_png(res, path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np
    except ImportError:
        return False
    labels = sorted({r["exp"] for r in res} | {r["got"] for r in res})
    idx = {l: i for i, l in enumerate(labels)}
    M = np.zeros((len(labels), len(labels)), dtype=int)
    for r in res:
        M[idx[r["exp"]], idx[r["got"]]] += 1
    n = len(labels)
    fig, ax = plt.subplots(figsize=(max(8, n * 0.28), max(7, n * 0.26)))
    ax.imshow(np.where(M > 0, M, np.nan), cmap="Blues", vmin=0)
    ax.set_xticks(range(n)); ax.set_yticks(range(n))
    ax.set_xticklabels(labels, rotation=90, fontsize=6); ax.set_yticklabels(labels, fontsize=6)
    ax.set_xlabel("predicted intent"); ax.set_ylabel("expected intent")
    for i in range(n):
        for j in range(n):
            if M[i, j]:
                ax.text(j, i, M[i, j], ha="center", va="center", fontsize=5, color="white" if i != j and False else ("#7f1d1d" if i != j else "#0b2a6b"))
    ax.plot([-.5, n - .5], [-.5, n - .5], lw=.4, color="#999")
    ax.set_title("Confusion matrix on unseen test questions (diagonal = correct)")
    fig.tight_layout(); fig.savefig(path, dpi=160); plt.close(fig)
    return True


def summary(res):
    ok = sum(r["exp"] == r["got"] for r in res)
    return {"n": len(res), "ok": ok, "acc": ok / max(len(res), 1)}


def write_report(res, active, compare=None):
    os.makedirs(OUT, exist_ok=True)
    s = summary(res)
    by_lang, by_src = defaultdict(list), defaultdict(list)
    for r in res:
        by_lang[r["lang"]].append(r)
        by_src[r["src"]].append(r)
    errs = [r for r in res if r["exp"] != r["got"]]
    conf_pairs = Counter((r["exp"], r["got"]) for r in errs)
    with open(os.path.join(OUT, "errors.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(["test set", "question", "expected", "predicted", "confidence", "language"])
        for r in errs:
            w.writerow([r["src"], r["q"], r["exp"], r["got"], r["conf"], r["lang"]])
    rows = prf(res)
    with open(os.path.join(OUT, "per_intent.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(["intent", "support", "precision", "recall", "f1"])
        for t, sup, p, r_, f1 in rows:
            w.writerow([t, sup, f"{p:.3f}", f"{r_:.3f}", f"{f1:.3f}"])
    macro = sum(r[4] for r in rows if r[1]) / max(1, sum(1 for r in rows if r[1]))
    png = confusion_png(res, os.path.join(OUT, "confusion_matrix.png"))
    L = ["# Evaluation report - ULK & UPI chatbot", "",
         f"Active components: MLP (TF-IDF) + word2vec{' + LaBSE' if active['labse'] else ''}{' + fine-tuned transformer' if active['transformer'] else ''}.",
         "The questions were written separately from the training phrases. **Caveat:** during development some failed questions were used to add training phrases, so these numbers are somewhat optimistic - for the final report, write ~100 brand-new questions (ideally collected from real students) and run this script on them.", "",
         f"**Overall intent accuracy: {s['ok']}/{s['n']} = {s['acc']:.1%}**  ·  macro-F1 over intents: {macro:.3f}", ""]
    if compare:
        L += ["## Model variants compared (same unseen questions)", "", "| Variant | Correct | Accuracy |", "|---|---|---|"]
        L += [f"| {name} | {c['ok']}/{c['n']} | {c['acc']:.1%} |" for name, c in compare]
        L += [""]
    L += ["## Accuracy per language (language detected by the bot, or given in the test)", "", "| Language | Questions | Correct | Accuracy |", "|---|---|---|---|"]
    for lg in sorted(by_lang):
        x = summary(by_lang[lg]); L.append(f"| {lg} | {x['n']} | {x['ok']} | {x['acc']:.1%} |")
    L += ["", "## Accuracy per test set", "", "| Test set | Questions | Correct | Accuracy |", "|---|---|---|---|"]
    for sname in by_src:
        x = summary(by_src[sname]); L.append(f"| {sname} | {x['n']} | {x['ok']} | {x['acc']:.1%} |")
    L += ["", "## Most frequent confusions (expected → predicted)", ""]
    L += [f"- {a} → {b}: {c}×" for (a, b), c in conf_pairs.most_common(10)] or ["- none"]
    weak = sorted([r for r in rows if r[1] >= 2], key=lambda r: r[4])[:8]
    L += ["", "## Weakest intents (support ≥ 2, lowest F1)", "", "| Intent | Support | Precision | Recall | F1 |", "|---|---|---|---|---|"]
    L += [f"| {t} | {sup} | {p:.2f} | {r_:.2f} | {f1:.2f} |" for t, sup, p, r_, f1 in weak]
    L += ["", "## Error analysis", "", f"{len(errs)} wrong answers (all in errors.csv). Typical causes:", "",
          "- **Overlapping intents** (e.g. mission vs objectives, upi_programmes vs upi_departments): the questions are legitimately close.",
          "- **Out-of-vocabulary wording / slang** in greetings and small talk (few training phrases).",
          "- **Programme named without a clear question word** is routed by the programme rules, not the classifier.",
          "", "Low-confidence wrong answers (conf < 0.5) fall back to retrieval or 'I'm not sure', which is the intended safe behaviour:", ""]
    low = [r for r in errs if r["conf"] < 0.5]
    L += [f"- {len(low)} of {len(errs)} errors had confidence < 0.5 (handled by the fallback)."]
    L += ["", "### The errors", "", "| Question | Expected | Predicted | Conf. |", "|---|---|---|---|"]
    L += [f"| {r['q']} | {r['exp']} | {r['got']} | {r['conf']:.2f} |" for r in errs[:40]]
    if png:
        L += ["", "## Confusion matrix", "", "![confusion matrix](confusion_matrix.png)"]
    else:
        L += ["", "(Install matplotlib to also get confusion_matrix.png.)"]
    open(os.path.join(OUT, "metrics.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"accuracy {s['ok']}/{s['n']} = {s['acc']:.1%}   macro-F1 {macro:.3f}   -> {os.path.join(OUT, 'metrics.md')}")
    return s


def variants():
    v = [("MLP + word2vec (baseline)", {"ULK_NO_LABSE": "1", "ULK_NO_TRANSFORMER": "1"})]
    if os.path.exists(os.path.join(HERE, "labse_model.pkl")):
        v.append(("+ LaBSE", {"ULK_NO_TRANSFORMER": "1"}))
    if os.path.exists(os.path.join(HERE, "transformer_model", "labels.json")):
        v.append(("+ fine-tuned transformer", {"ULK_NO_LABSE": "1"}))
        if len(v) == 3:
            v.append(("+ LaBSE + transformer (everything)", {}))
    return v


if __name__ == "__main__":
    if "--json" in sys.argv:                       # child process used by --compare
        res, active = evaluate(load_tests())
        print("@@" + json.dumps(summary(res)))
        sys.exit()
    tests = load_tests()
    compare = None
    if "--compare" in sys.argv:
        compare = []
        for name, env in variants():
            p = subprocess.run([sys.executable, os.path.abspath(__file__), "--json"], cwd=HERE, capture_output=True, text=True,
                               env=dict(os.environ, PYTHONWARNINGS="ignore", **env))
            line = [x for x in p.stdout.splitlines() if x.startswith("@@")]
            if line:
                compare.append((name, json.loads(line[0][2:])))
                print(f"  {name}: {compare[-1][1]['ok']}/{compare[-1][1]['n']}")
            else:
                print(f"  {name}: failed\n{p.stderr[-300:]}")
    res, active = evaluate(tests)
    write_report(res, active, compare)
