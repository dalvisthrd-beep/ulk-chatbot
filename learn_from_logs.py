"""Turn the real conversations (logs/conversations.txt) into better training data - with a human check in between.

    python learn_from_logs.py            1) writes logs/review.txt : the questions the bot was unsure about / could not answer
                                            (one per line:  ?guess <TAB> lang <TAB> question <TAB> # confidence)
    ... open logs/review.txt, and for each line you want the bot to learn:
          - fix the intent in the first column and DELETE the leading "?"   (e.g. "?not_in_brochure" -> "hostels")
          - or put "=" and write the ANSWER you want in the 4th column (the bot will answer it immediately, no retraining)
          - or put "-" to throw the question away
          - lines that still start with "?" are left for later
    python learn_from_logs.py --apply    2) moves the confirmed lines into qa_data/learned_questions.txt (used by train.py)
    python train.py                      3) retrain (about 25 minutes)  ->  python learn_from_logs.py --stats shows the log numbers
Only confirmed lines are ever learned, so a wrong guess of the bot can never train itself."""
import os
import sys

import usage_log

HERE = os.path.dirname(os.path.abspath(__file__))
REVIEW = os.path.join(usage_log.DIR, "review.txt")
LEARNED = os.path.join(HERE, "qa_data", "learned_questions.txt")
DISCARDED = os.path.join(usage_log.DIR, "discarded.txt")
SKIP_INTENTS = {"greeting", "thanks", "goodbye", "empty", "language_switch", "enquiry", "enquiry_done", "checklist", "checklist_done"}
LOW = 0.6


def norm(q):
    return " ".join(q.lower().split())


def tags():
    from kb_intents import INTENTS
    import kb_qa
    return {it["tag"] for it in INTENTS} | set(kb_qa.NEW_TAGS) | {"phd_programme"}


def read_lines(path):
    return open(path, encoding="utf-8").read().split("\n") if os.path.exists(path) else []


def known_questions():
    seen = set()
    for p in (LEARNED, DISCARDED):
        for ln in read_lines(p):
            parts = ln.split("\t")
            seen.add(norm(parts[2] if p == LEARNED and len(parts) > 2 else parts[-1]))
    for ln in read_lines(REVIEW):
        parts = ln.split("\t")
        if len(parts) >= 3:
            seen.add(norm(parts[2]))
    return seen


def build_review():
    turns = usage_log.read_turns()
    seen = known_questions()
    new = []
    for t in turns:
        q = (t.get("question") or "").strip()
        if not q or t.get("intent") in SKIP_INTENTS or norm(q) in seen:
            continue
        try:
            conf = float(t.get("confidence") or 0)
        except ValueError:
            conf = 0
        if conf < LOW or t.get("intent") in ("out_of_scope", "not_in_brochure"):
            seen.add(norm(q))
            new.append(f"?{t.get('intent', '')}\t{t.get('lang', '')}\t{q}\t# conf {conf:.2f}")
    os.makedirs(usage_log.DIR, exist_ok=True)
    old = [ln for ln in read_lines(REVIEW) if ln.strip()]
    with open(REVIEW, "w", encoding="utf-8") as f:
        f.write("\n".join(old + new) + ("\n" if old + new else ""))
    print(f"{len(turns)} turns in the log; {len(new)} new questions added to {REVIEW} ({len(old) + len(new)} waiting for review).")
    print("Edit the first column (remove the '?' to confirm, '-' to discard), then run:  python learn_from_logs.py --apply")


def apply_review():
    valid = tags()
    keep, learned, dropped, bad, taught_rows = [], [], [], [], []
    for ln in read_lines(REVIEW):
        if not ln.strip():
            continue
        parts = ln.split("\t")
        if len(parts) < 3:
            keep.append(ln)
            continue
        tag, lang, q = parts[0].strip(), parts[1].strip(), parts[2].strip()
        if tag.startswith("?"):
            keep.append(ln)
        elif tag == "=":
            ans = parts[3].strip() if len(parts) > 3 else ""
            if ans and not ans.startswith("#") and lang in ("en", "fr", "rw", "sw", "ar"):
                taught_rows.append([q, lang, ans.replace("\\n", "\n")])
            else:
                bad.append(ln)
                keep.append(ln)
        elif tag == "-":
            dropped.append(q)
        elif tag in valid and lang in ("en", "fr", "rw", "sw", "ar"):
            learned.append(f"{tag}\t{lang}\t{q}")
        else:
            bad.append(ln)
            keep.append(ln)
    os.makedirs(os.path.dirname(LEARNED), exist_ok=True)
    if learned:
        with open(LEARNED, "a", encoding="utf-8") as f:
            f.write("\n".join(learned) + "\n")
    if taught_rows:
        import csv
        with open(os.path.join(HERE, "taught_answers.csv"), "a", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(taught_rows)
    if dropped:
        with open(DISCARDED, "a", encoding="utf-8") as f:
            f.write("\n".join(dropped) + "\n")
    with open(REVIEW, "w", encoding="utf-8") as f:
        f.write("\n".join(keep) + ("\n" if keep else ""))
    print(f"taught {len(taught_rows)} new answers (taught_answers.csv, active immediately)")
    print(f"learned {len(learned)} | discarded {len(dropped)} | still waiting {len(keep) - len(bad)} | unrecognised intent or language {len(bad)}")
    for ln in bad:
        print("  check this line (intent must be an existing intent name, lang one of en/fr/rw/sw/ar):", ln[:100])
    if learned:
        print("Now retrain:  python train.py")


def stats():
    turns = usage_log.read_turns()
    langs, low = {}, 0
    for t in turns:
        langs[t.get("lang", "?")] = langs.get(t.get("lang", "?"), 0) + 1
        try:
            low += float(t.get("confidence") or 1) < LOW
        except ValueError:
            pass
    print(f"turns: {len(turns)} | low confidence: {low} | languages: {langs} | learned questions: {len([x for x in read_lines(LEARNED) if x.strip()])}")


if __name__ == "__main__":
    if "--apply" in sys.argv:
        apply_review()
    elif "--stats" in sys.argv:
        stats()
    else:
        build_review()
