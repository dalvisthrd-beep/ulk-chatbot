"""Taught answers (taught_answers.csv): works at once, tolerates paraphrases, never hijacks real questions.  python taught_test.py"""
import csv
import os
import tempfile

import taught
from bot import ChatBot

ROWS = [("Is there a gym at ULK campus?", "en", "TAUGHT-GYM"), ("Y a-t-il une salle de sport à l'ULK ?", "fr", "TAUGHT-GYM-FR"),
        ("Hari ikibuga cyo gukiniraho muri ULK?", "rw", "TAUGHT-PITCH-RW")]
CASES = [("Is there a gym at ULK campus?", "TAUGHT-GYM"), ("does the campus have a gym", "TAUGHT-GYM"), ("Y a-t-il une salle de sport ?", "TAUGHT-GYM-FR"),
         ("Hari ikibuga cyo gukiniraho?", "TAUGHT-PITCH-RW"), ("is there a swimming pool", None), ("How much is Law at Gisenyi?", None),
         ("what is the capital of France", None), ("is there a library", None), ("hello", None)]

if __name__ == "__main__":
    tmp = os.path.join(tempfile.mkdtemp(), "taught.csv")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["question", "lang", "answer"])
        w.writerows(ROWS)
    taught.PATH, taught._cache["mtime"] = tmp, None
    b = ChatBot(seed=1)
    ok = 0
    for q, want in CASES:
        r, m = b.respond(q, b.new_session())
        good = (want in r) if want else (m["intent"] != "taught")
        ok += good
        if not good:
            print("x", q, "->", m["intent"], m["confidence"], r[:60])
    print(f"TAUGHT ANSWERS: {ok}/{len(CASES)}")
