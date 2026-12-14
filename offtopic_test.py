"""How often does the bot answer an unrelated everyday sentence with ULK content?  (Tatoeba sentences, held out from training)

    python offtopic_test.py            lower is better; a good bot says "I'm not sure / I only answer about ULK & UPI"
"""
import collections
import os
import sys

from bot import ChatBot, SMALLTALK

HERE = os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 600


def main():
    b = ChatBot(seed=1)
    tot_bad = tot = 0
    for lang in ("en", "fr", "ar"):
        p = os.path.join(HERE, "qa_data", f"offtopic_test_{lang}.txt")
        sents = open(p, encoding="utf-8").read().split("\n")
        sents = [s for s in sents if s][:N]
        bad = []
        for s in sents:
            r, m = b.respond(s, b.new_session())
            t = m["intent"].replace("followup:", "")
            ok = t in ("out_of_scope", "unknown", "gibberish") or t in SMALLTALK or m.get("reason") or m.get("human") or m.get("fallback") == "retrieval" and "?" not in r[:0]
            if not ok:
                bad.append((t, round(float(m["confidence"]), 2), s))
        tot_bad += len(bad)
        tot += len(sents)
        print(f"{lang}: {len(bad)}/{len(sents)} = {100 * len(bad) / len(sents):.1f}% answered with ULK content   top: {collections.Counter(t for t, _, _ in bad).most_common(4)}")
        for x in bad[:3]:
            print("     ", x)
    print(f"OFF-TOPIC WRONGLY ANSWERED: {tot_bad}/{tot} = {100 * tot_bad / tot:.1f}%")


if __name__ == "__main__":
    main()
