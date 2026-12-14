"""Compare the bot WITHOUT and WITH LaBSE on the unseen test sets, try a few blend weights, and sanity-check course search.

    python labse_check.py

Needs: python train.py already run with sentence-transformers installed (it creates labse_model.pkl).
It runs each test file in a fresh process (ULK_NO_LABSE / ULK_LABSE_WEIGHT are read at start-up) and prints the score line.
Pick the weight with the best totals and keep it:   set ULK_LABSE_WEIGHT=0.5   (Windows)  /  export ULK_LABSE_WEIGHT=0.5
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = ["paraphrase_test.py", "paraphrase_test2.py", "fresh_test.py", "fresh_multilingual.py", "evaluate_multilingual.py", "qa_unseen_test.py", "language_test.py", "unknown_test.py", "qa_test.py"]
SCORE_RX = re.compile(r"^[A-Z][A-Z0-9 /&().\-]{3,}[^:\n]*:\s*(\d+)/(\d+)", re.M)
ALLFAILS = {}
QUICK = "--quick" in sys.argv   # python labse_check.py --quick : word2vec vs LaBSE 0.5 only, skips qa_test and the off-topic run
SETTINGS = [("word2vec only", {"ULK_NO_LABSE": "1"})] + [(f"LaBSE weight {w}", {"ULK_LABSE_WEIGHT": str(w), "ULK_LABSE_WEIGHT_X": str(w)}) for w in (0.3, 0.5, 0.7)]


def score(test, extra):
    env = dict(os.environ, PYTHONWARNINGS="ignore", PYTHONIOENCODING="utf-8", PYTHONUTF8="1", **extra)
    out = subprocess.run([sys.executable, os.path.join(HERE, test)], cwd=HERE, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout or ""
    m = SCORE_RX.findall(out)
    fails = [l.strip()[:150] for l in out.splitlines() if "FAIL" in l or "WRONG:" in l]
    return (int(m[0][0]), int(m[0][1]), fails) if m else (0, 0, fails)


def offtopic(extra):
    env = dict(os.environ, PYTHONWARNINGS="ignore", PYTHONIOENCODING="utf-8", PYTHONUTF8="1", **extra)
    out = subprocess.run([sys.executable, os.path.join(HERE, "offtopic_test.py")], cwd=HERE, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout or ""
    m = re.search(r"WRONGLY ANSWERED:\s*(\d+)/(\d+)", out)
    return f"{m.group(1)}/{m.group(2)}" if m else "n/a"


if QUICK:
    TESTS = [t for t in TESTS if t != "qa_test.py"]
    SETTINGS = [SETTINGS[0], SETTINGS[2]]
    offtopic = lambda extra: "skipped"

if __name__ == "__main__":
    if not os.path.exists(os.path.join(HERE, "labse_model.pkl")):
        sys.exit("labse_model.pkl not found - install sentence-transformers and run:  python train.py")
    print(f"{'setting':20s}" + "".join(f"{t[:-3]:>26s}" for t in TESTS) + "   TOTAL")
    for name, extra in SETTINGS:
        row, ok, n = [], 0, 0
        for t in TESTS:
            a, b, f = score(t, extra)
            ALLFAILS.setdefault(name, []).extend(f"[{t[:-3]}] {x}" for x in f)
            row.append(f"{a}/{b}")
            ok, n = ok + a, n + b
        print(f"{name:20s}" + "".join(f"{r:>26s}" for r in row) + f"   {ok}/{n} = {100 * ok / max(n, 1):.1f}%   off-topic wrongly answered: {offtopic(extra)} (lower is better)")
    with open(os.path.join(HERE, "labse_check_failures.txt"), "w", encoding="utf-8") as fh:
        for name, fl in ALLFAILS.items():
            fh.write(f"=== {name}: {len(fl)} failing lines ===\n" + "\n".join(fl) + "\n\n")
    print("\nFailing cases per setting saved to labse_check_failures.txt (send it to me).")
    from bot import ChatBot
    b = ChatBot(seed=1)
    print("\nLaBSE active in the bot:", b.lab is not None)
    s = b.new_session()
    for q, want in [("which module teaches python", "a Python module"), ("cooking class", "no module"), ("ما هي المواد التي تدرس بايثون", "a Python module"),
                    ("I'm bored", "user_bored"), ("can we chat", "chat_request"), ("I love football", "user_hobby"), ("where can I sleep near campus", "hostels")]:
        r, m = b.respond(q, s)
        print(f"  {q!r:45s} -> {m['intent']:18s} (want: {want})  {r.splitlines()[0][:60]}")
