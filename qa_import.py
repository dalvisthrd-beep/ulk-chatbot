"""Import the generated Q&A dataset (qa_data/original_qa_pairs.txt) into reviewable data files.

    python qa_import.py

Writes
  qa_data/qa_bank.csv          every question, its topic, the answer type and a verification status
  office_directory.csv         the 10 offices (e-mail, phone, services) - editable; column `status` = verified / unverified
  qa_data/topics.csv           the policy topics (who handles what)
  qa_data/qa_review.md         what is new / conflicting compared with the bot's brochure-based knowledge  (READ THIS)

Verification = the e-mail / phone number / date also appears in the bot's existing knowledge (brochures, website, calendar).
Everything else is imported but marked `unverified`, and the bot shows a "please confirm" note next to it.
"""
import csv
import json
import os
import re
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "qa_data", "original_qa_pairs.txt")
sys.path.insert(0, HERE)


def parse(path=SRC):
    t = open(path, encoding="utf-8").read()
    out = []
    for b in re.split(r"\n-{20,}\n", t):
        m = re.search(r"Q(\d+): (.*?)\nA\d+: (.*)", b, re.S)
        if m:
            out.append((int(m[1]), m[2].strip(), m[3].strip()))
    return out


def norm_num(s):
    return re.sub(r"[\s,.+()-]", "", s.lower())


def knowledge():
    import watch_website as w
    return w.bot_knowledge()


def classify(q, a):
    ql = q.lower()
    if re.match(r"(how can i contact|what is the (email|phone)|what issues does|comment contacter|who should i reach out)", ql) or "reach out to at ulk for admissions" in ql:
        return "office_info"
    if "intake" in ql:
        return "intake"
    if "i am an applicant from" in ql:
        return "applicant_country"
    if "student hostels" in ql:
        return "hostel"
    if re.search(r"(policy regarding|procédure pour| at ulk\?$|à l'ulk \?$)", ql) and "**" in a and ("Responsible Office" in a or "Service compétent" in a):
        return "policy_topic"
    if re.search(r"^(does ulk offer|est-ce que l'ulk propose|which school|what study|on which|what are the admission|can i study|how do i apply|is .* taught|what if i studied|does .* include|can international|how long|when are|can i pay|who do i contact|is .* accredited|can i transfer|what is the attendance|quelles sont les conditions)", ql):
        return "programme"
    return "other"


def main():
    pairs = parse()
    blob, nblob = knowledge()
    rows = []
    offices = OrderedDict()
    topics = OrderedDict()
    for n, q, a in pairs:
        kind = classify(q, a)
        lang = "fr" if re.search(r"[àâçéèêëîïôùûü]|\b(est-ce|quels?|quelles|comment|pour|les|des|une|qui|où)\b", q.lower()) else "en"
        facts = re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", a) + re.findall(r"\+250[\d ]{9,}", a)
        unknown = [f for f in facts if (f.lower() not in blob if "@" in f else norm_num(f) not in nblob)]
        status = "verified" if not unknown else "unverified"
        rows.append([n, lang, kind, q, status, "; ".join(unknown)])
        if kind == "office_info" and q.lower().startswith(("how can i contact", "comment contacter")):
            m = re.search(r"\*\*(.+?)\*\*", a)
            em = re.search(r"\*\*Email:\*\* (\S+)", a)
            ph = re.search(r"\*\*Phone:\*\* (.+)", a)
            sv = re.search(r"\*\*Handled Services:\*\* (.+)", a)
            if m and em:
                name = m[1]
                offices[name] = dict(name=name, email=em[1], phone=ph[1].strip() if ph else "", services=sv[1].strip() if sv else "")
        if kind == "policy_topic" and "Responsible Office" in a:
            tp = re.search(r"\*\*(.+?)\*\*", a)
            of = re.search(r"\*\*Responsible Office:\*\* (.*)", a)
            sr = re.search(r"\*Source: (.*?)\*", a)
            if tp and of and tp[1] not in topics:
                topics[tp[1]] = dict(topic=tp[1], office=of[1].strip(), source=sr[1] if sr else "")
    with open(os.path.join(HERE, "qa_data", "qa_bank.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "lang", "type", "question", "status", "unverified_facts"])
        w.writerows(rows)
    # offices: verified only when BOTH e-mail and phone are already known to the bot
    with open(os.path.join(HERE, "office_directory.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["office", "email", "phone", "services", "status"])
        for o in offices.values():
            ok = o["email"].lower() in blob and norm_num(o["phone"]) in nblob
            w.writerow([o["name"], o["email"], o["phone"], o["services"], "verified" if ok else "unverified"])
    with open(os.path.join(HERE, "qa_data", "topics.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["topic", "responsible_office", "source_named_in_dataset"])
        for t in topics.values():
            w.writerow([t["topic"], t["office"], t["source"]])
    # programmes named in the dataset that the brochure programme list does not contain
    from nlp import extract
    pu = []
    for i in range(0, 560, 20):
        n0 = i + 1
        a = next((x[2] for x in pairs if x[0] == n0), "")
        nm = re.search(r"\*\*(.+?)\*\*", a)
        if not nm or extract(nm[1]).progs:
            continue
        sc = re.search(r"under the \*\*(.+?)\*\*", a)
        cm = re.search(r"Campus(?:es)?:\*\* (.*)", a)
        sm = re.search(r"Study Sessions:\*\* (.*)", a)
        key = re.sub(r"^(bachelor|advanced diploma)( \(a1\))? (of|in) ", "", nm[1].lower())
        rx = r"\b" + re.escape(key) + r"\b" if len(key) > 4 else r"(?:advanced diploma|a1).{0,25}\b" + re.escape(key) + r"\b|\b" + re.escape(key) + r"\b.{0,25}(?:advanced diploma|a1)"
        if key == "management":
            rx = r"\b(?:bachelor|licence|degree|undergraduate)\b.{0,15}\bmanagement\b"
        pu.append([nm[1], sc[1] if sc else "", cm[1] if cm else "", sm[1] if sm else "", rx])
    with open(os.path.join(HERE, "qa_data", "programmes_unverified.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["name", "school", "campuses", "sessions", "match_regex"])
        w.writerows(pu)
    # ---- review report
    kinds = Counter(r[2] for r in rows)
    unv = [r for r in rows if r[4] == "unverified"]
    od = list(csv.DictReader(open(os.path.join(HERE, "office_directory.csv"), encoding="utf-8-sig")))
    L = ["# Q&A dataset - import review", "",
         f"{len(rows)} questions imported (qa_data/qa_bank.csv). By type: " + ", ".join(f"{k} {v}" for k, v in kinds.most_common()), "",
         "## What the dataset really contains",
         f"* Only {len({a for _,_,a in pairs})} different answers for {len(pairs)} questions - most questions share one template answer.",
         "* The 20 policy topics (tuition fee structure, transcripts, ...) all use the same generic sentence 'administered according to official policies'. "
         "That sentence carries no fact, so the bot does **not** repeat it; it only uses the *office* named in it, flagged as unconfirmed.", "",
         "## Offices (office_directory.csv) - set `status` to `verified` once you have confirmed a row", "",
         "| office | e-mail | phone | status |", "|---|---|---|---|"]
    L += [f"| {o['office']} | {o['email']} | {o['phone']} | {o['status']} |" for o in od]
    L += ["", "## Facts in the dataset that conflict with the brochures / calendar",
          "* **Intakes:** the dataset says *September/October, March and June*. The academic calendar (2026-2027) lists **January, June and September**. "
          "No March intake is in the calendar, so the bot answers from the calendar.",
          "* Dataset says admission needs **four passport photos**, a completed form and a *non-refundable* registration fee. The brochure checklist is: equivalence, "
          "passport, visa, high-school certificate and the registration fee (45,000 Rwf). The photos are not in the bot (unverified).",
          "* Dataset mentions an **Intensive English Bridging Program** at the Centre of Languages - not in the brochures; not used in answers.",
          "* Dataset says an applicant uses **NESA on Irembo** (secondary certificates) or **HEC** (degrees) for equivalence - not in the bot's sources; not used in answers.",
          f"* **Programmes not in the brochures** ({len(pu)}): " + ", ".join(p[0] for p in pu) + ". Listed in qa_data/programmes_unverified.csv; they are left out: the bot answers as for any programme not in the brochures.",
          "* Hostel answers in the dataset (single / double / four-bed rooms, Wi-Fi, security) are not in the brochures; the bot keeps its website-based hostel answer.", "",
          f"## Questions with an unverified contact detail: {len(unv)}", "(first 15)", ""]
    L += [f"* Q{r[0]} {r[3][:80]} - {r[5]}" for r in unv[:15]]
    open(os.path.join(HERE, "qa_data", "qa_review.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"questions {len(rows)}; offices {len(offices)}; topics {len(topics)}; unverified questions {len(unv)}")
    print(dict(kinds))


if __name__ == "__main__":
    main()
