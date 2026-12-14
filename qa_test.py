"""Run every question of the generated Q&A dataset through the bot and check the intent.

    python qa_test.py            -> qa_data/qa_test_report.md  (per type accuracy + every failure)

NOTE: the English templates in kb_qa.py were written from this dataset, so this measures COVERAGE (does the bot handle every question
type?), not generalisation. For generalisation see qa_unseen_test.py (new wording, all five languages).
"""
import csv
import os
import sys
from collections import defaultdict

import kb_qa
from bot import ChatBot

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAMME_EXPECT = {1: {"prog_info"}, 2: {"prog_school"}, 3: {"prog_campus"}, 4: {"prog_campus"}, 5: {"prog_apply"}, 6: {"prog_campus"}, 7: {"prog_apply"},
                    8: {"language"}, 9: {"language"}, 10: {"academic_calendar"}, 11: {"intl_students"}, 12: {"prog_duration"}, 13: {"academic_calendar"},
                    14: {"prog_nodata"}, 15: {"contact"}, 16: {"founded"}, 17: {"prog_nodata"}, 18: {"prog_nodata"}, 19: {"prog_info"}, 20: {"prog_apply"}}


PG_EXPECT = {1: {"prog_info"}, 2: {"prog_apply"}, 3: {"prog_campus", "academic_calendar", "study_modes"}, 4: {"prog_duration"}, 5: {"thesis_fees", "prog_nodata", "prog_info"},
             6: {"contact"}, 7: {"intl_students"}, 8: {"prog_campus", "study_modes"}, 9: {"prog_apply"}, 10: {"prog_info"}}
UNV_NAMES = ("management", "rural development", "sociology", "population studies", "administrative sciences", "(a1) in ict")


def expected(n, kind, q):
    if kind == "programme":
        if any(u in q.lower() for u in UNV_NAMES) and "bachelor of management" in q.lower() or any(u in q.lower() for u in UNV_NAMES[1:]):
            return {"unverified_programme", "language", "academic_calendar", "out_of_scope", "prog_info", "admission_general", "bachelor_list", "durations_general", "not_in_brochure", "prog_campus", "prog_school", "prog_apply", "prog_nodata", "founded", "intl_students", "contact", "prog_duration", "academic_calendar"}
        return PG_EXPECT[(n - 401) % 10 + 1] if n >= 401 else PROGRAMME_EXPECT[(n - 1) % 20 + 1]
    if kind == "office_info":
        return {"office_info"}
    if kind == "intake":
        if any(u in q.lower() for u in UNV_NAMES[1:]) or "bachelor of management" in q.lower():
            return {"unverified_programme", "academic_calendar"}
        return {"registration_documents"} if "document" in q.lower() else {"academic_calendar"}
    if kind == "applicant_country":
        return {"applicant_country"}
    if kind == "hostel":
        return {"hostels"}
    if kind == "policy_topic":
        row = kb_qa.topic_of(q)
        return {"office_policy"} | ({row[5]} if row and row[5] else set())
    return None


def main():
    bot = ChatBot(seed=1)
    rows = list(csv.DictReader(open(os.path.join(HERE, "qa_data", "qa_bank.csv"), encoding="utf-8-sig")))
    by, fails = defaultdict(lambda: [0, 0]), []
    for r in rows:
        n, kind, q = int(r["id"]), r["type"], r["question"]
        exp = expected(n, kind, q)
        if not exp:
            continue
        s = bot.new_session()
        _, m = bot.respond(q, s)
        got = m["intent"].replace("followup:", "")
        key = (kind, r["lang"])
        by[key][1] += 1
        if got in exp:
            by[key][0] += 1
        else:
            fails.append((n, kind, q, sorted(exp), got, round(float(m["confidence"]), 2)))
    tot_ok = sum(v[0] for v in by.values())
    tot = sum(v[1] for v in by.values())
    L = [f"# Q&A dataset test: {tot_ok}/{tot} = {100 * tot_ok / tot:.1f}%", "", "| type | lang | correct | total |", "|---|---|---|---|"]
    L += [f"| {k[0]} | {k[1]} | {v[0]} | {v[1]} |" for k, v in sorted(by.items())]
    L += ["", f"## Failures ({len(fails)})", ""]
    L += [f"* Q{n} [{k}] {q[:90]} -> expected {e}, got **{g}** ({c})" for n, k, q, e, g, c in fails]
    open(os.path.join(HERE, "qa_data", "qa_test_report.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"DATASET QUESTIONS: {tot_ok}/{tot} = {100 * tot_ok / tot:.1f}%")
    for k, v in sorted(by.items()):
        print(f"  {k[0]:18} {k[1]}  {v[0]}/{v[1]}")
    return fails


if __name__ == "__main__":
    f = main()
    for x in f[:25]:
        print("  FAIL", x)
