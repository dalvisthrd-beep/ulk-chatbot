"""Structured data extracted from the ULK and UPI 2026-2027 brochures.

Every number below comes from the two PDFs. Nothing is invented.
Each programme has: id, title, short name, family, level, institution, school,
duration, aliases (token strings used for entity matching), fee entries, etc.
"""

REG_FEE = 45_000          # registration fee, student card included (both brochures)
MEDICAL = 80_000          # medical insurance, required for international students
RENEWAL = 45_000          # masters: renewal of registration after 1 year
MASTER_MODULE = 160_000   # masters: cost per module

PROGRAMMES = []


def _fee(campus, mode, label, amount, unit="year"):
    return dict(campus=campus, mode=mode, label=label, amount=amount, unit=unit)


def add(id, title, short, family, level, inst, school, duration, aliases, fees=(),
        modules=None, thesis=None, note=None):
    PROGRAMMES.append(dict(
        id=id, title=title, short=short, family=family, level=level, inst=inst,
        school=school, duration=duration, aliases=[a.split() for a in aliases],
        fees=list(fees), modules=modules, thesis=thesis, note=note))


# ---------------------------------------------------------------- ULK bachelors
EDU = "School of Education"
THESIS_A = 250_000   # printed at the foot of the Education / Economics & Business column
THESIS_B = 230_000   # printed at the foot of the Social Sciences / Law / Science & Technology column

SCI_K = [_fee("Kigali", "all", "Day (4 yrs) / Holidays (5 yrs)", 540_000)]
SCI_KG = SCI_K + [_fee("Gisenyi", "all", "Day (4 yrs) / Holidays (5 yrs)", 450_000)]
LANG = [_fee("Kigali", "all", "Day (4 yrs) / Holidays (5 yrs)", 450_000),
        _fee("Gisenyi", "all", "Day (4 yrs) / Holidays (5 yrs)", 420_000)]
D_EDU = "4 years (day) or 5 years (holidays)"

add("edu_bio_chem", "Bachelor of Education in Biology and Chemistry", "Biology & Chemistry",
    "Bachelor of Education", "bachelor", "ulk", EDU + " - Dept. of Sciences in Education", D_EDU,
    ["biology chemistry", "bio chem", "biology", "chemistry"], SCI_K, thesis=THESIS_A,
    note="Offered at Kigali Campus only.")
add("edu_math_phys", "Bachelor of Education in Mathematics and Physics", "Mathematics & Physics",
    "Bachelor of Education", "bachelor", "ulk", EDU + " - Dept. of Sciences in Education", D_EDU,
    ["mathematics physics", "math physics", "maths physics", "mathematics", "maths", "math",
     "education physics", "physics"], SCI_KG, thesis=THESIS_A)
add("edu_cs_phys", "Bachelor of Education in Computer Science and Physics", "Computer Science & Physics",
    "Bachelor of Education", "bachelor", "ulk", EDU + " - Dept. of Sciences in Education", D_EDU,
    ["computer science physics", "education computer science", "cs physics", "education physics",
     "physics"], SCI_KG, thesis=THESIS_A)
for pid, nm, al in [
    ("edu_geo_hist", "Geography and History", ["geography history", "geography", "history"]),
    ("edu_eng_fr", "English and French", ["english french", "french"]),
    ("edu_eng_kin", "English and Kinyarwanda", ["english kinyarwanda", "kinyarwanda"]),
    ("edu_eng_kis", "English and Kiswahili", ["english kiswahili", "kiswahili", "swahili"]),
]:
    add(pid, f"Bachelor of Education in {nm}", nm.replace(" and ", " & "), "Bachelor of Education",
        "bachelor", "ulk", EDU + " - Dept. of Languages and Humanities in Education", D_EDU,
        al + ["english"] if "english" in al[0] else al, LANG, thesis=THESIS_A)

ECON_FEES = [_fee("Kigali", "day", "Day", 660_000), _fee("Kigali", "evening", "Evening & Weekend", 720_000),
             _fee("Gisenyi", "day", "Day", 510_000), _fee("Gisenyi", "evening", "Evening & Weekend", 570_000)]
LAW_FEES = [_fee("Kigali", "day", "Day", 660_000), _fee("Kigali", "evening", "Evening & Weekend", 720_000),
            _fee("Gisenyi", "day", "Day", 660_000), _fee("Gisenyi", "evening", "Evening & Weekend", 720_000)]
CS_FEES = [_fee("Kigali", "day", "Day", 750_000), _fee("Kigali", "evening", "Evening", 810_000),
           _fee("Gisenyi", "day", "Day", 540_000), _fee("Gisenyi", "evening", "Evening", 600_000)]

ESCH = "School of Economics and Business Studies"
add("b_econ", "Bachelor of Economics", "Economics", "Bachelor of Economics, Finance & Accounting", "bachelor",
    "ulk", ESCH, "3 years", ["economics"], ECON_FEES, thesis=THESIS_A)
add("b_fin", "Bachelor of Finance", "Finance", "Bachelor of Economics, Finance & Accounting", "bachelor",
    "ulk", ESCH, "3 years", ["finance"], ECON_FEES, thesis=THESIS_A)
add("b_acc", "Bachelor of Accounting", "Accounting", "Bachelor of Economics, Finance & Accounting", "bachelor",
    "ulk", ESCH, "3 years", ["accounting"], ECON_FEES, thesis=THESIS_A)

SOC = "School of Social Sciences"
add("b_ir", "Bachelor in International Relations", "International Relations", "Bachelor (Social Sciences)",
    "bachelor", "ulk", SOC, "3 years", ["international relations", "relations"], ECON_FEES, thesis=THESIS_B,
    note="Officially listed as 'Bachelor of Education in International Relations'.")
add("b_dev", "Bachelor in Development Studies", "Development Studies", "Bachelor (Social Sciences)",
    "bachelor", "ulk", SOC, "3 years", ["development studies"], ECON_FEES, thesis=THESIS_B,
    note="Officially listed as 'Bachelor of Education in Development Studies'.")
add("b_law", "Bachelor of Law", "Law", "Bachelor of Law", "bachelor", "ulk", "School of Law", "3 years",
    ["law"], LAW_FEES, thesis=THESIS_B)

SST = "School of Science and Technology - Dept. of Computer Science"
for pid, nm, al in [
    ("cs_net", "Networking", ["networking", "network", "computer science networking"]),
    ("cs_se", "Software Engineering", ["software engineering", "software", "computer science software", "csse", "cs se"]),
    ("cs_ds", "Data Science", ["data science", "computer science data"]),
]:
    add(pid, f"Bachelor of Computer Science in {nm}", nm, "Bachelor of Computer Science", "bachelor", "ulk",
        SST, "4 years", al + ["computer science"], CS_FEES, thesis=THESIS_B)

# ---------------------------------------------------------------- ULK masters
MSCH = "Postgraduate (Master's)"
MAS_THESIS = 360_000
M10 = [("master_mba_gen", "Master of Business Administration", "Business Administration",
        ["business administration", "master business administration", "mba"], "master"),
       ("master_fin", "Master of Finance", "Finance", ["finance"], "master"),
       ("master_acc", "Master of Accounting", "Accounting", ["accounting"], "master"),
       ("master_econ", "Master of Science in Economics (MSc)", "Science in Economics",
        ["science economics", "msc economics", "economics"], "master"),
       ("master_gov", "Master of Governance", "Governance", ["governance"], "master"),
       ("master_dev", "Master of Development Studies", "Development Studies", ["development studies"], "master"),
       ("master_pil", "Master of Law in Public International Law", "Public International Law",
        ["public international law", "international law", "law"], "master"),
       ("master_iebl", "Master of International Economics & Business Law", "International Economics & Business Law",
        ["international economics", "economics business law", "business law"], "master"),
       ("master_is", "Master of Science in Internet Systems (MSc)", "Internet Systems (MSc)",
        ["internet systems", "msc internet", "internet"], "master")]
for pid, t, s, al, lv in M10:
    add(pid, t, s, "Master's programme (10 modules)", lv, "ulk", MSCH, "2 years", al, modules=10, thesis=MAS_THESIS)

M16 = [("mba_fin", "MBA: Finance", "Finance", ["mba finance"]),
       ("mba_mkt", "MBA: Marketing", "Marketing", ["mba marketing", "marketing"]),
       ("mba_acc", "MBA: Accounting", "Accounting", ["mba accounting"]),
       ("mba_pm", "MBA: Project Management", "Project Management", ["mba project management", "project management"]),
       ("mba_hr", "MBA: Human Resource Management", "Human Resource Management",
        ["mba human resource", "human resource management", "human resource", "hrm"]),
       ("mba_psc", "MBA: Procurement & Supply Chain Management", "Procurement & Supply Chain",
        ["procurement supply chain", "procurement", "supply chain"])]
for pid, t, s, al in M16:
    add(pid, t, s, "MBA specialisations (16 modules)", "mba", "ulk", MSCH, "2 years", al + ["mba"],
        modules=16, thesis=MAS_THESIS)
add("master_se", "Master of Science in Software Engineering (MSc)", "Software Engineering (MSc)",
    "Master's programme (14 modules)", "master", "ulk", MSCH, "2 years",
    ["msc software engineering", "software engineering"], modules=14, thesis=MAS_THESIS)

# ---------------------------------------------------------------- UPI
AD_FEES = [_fee("-", "day", "Day programme", 690_000), _fee("-", "evening", "Evening programme", 750_000)]
BT_FEES = [_fee("-", "all", "1-year programme", 1_200_000, "programme")]
UPI_DEPT = {"civil": "Civil Engineering Department", "eee": "Electrical and Electronics Technology Department"}
for pid, nm, dept, al in [
    ("elec", "Electrical Technology", "eee", ["electrical technology", "electrical", "electric", "electrical electronics", "eee", "elt", "technologies electriques", "technologie electrique"]),
    ("elect", "Electronics and Telecommunication Technology", "eee",
     ["electronics telecommunication", "electronics", "telecommunication", "telecommunications", "telecom",
      "electrical electronics", "eee"]),
    ("cons", "Construction Technology", "civil", ["construction technology", "construction", "civil engineering", "civil"]),
    ("survey", "Land Survey Engineering", "civil", ["land survey", "survey", "surveying", "topology", "civil engineering", "civil"]),
]:
    add("adv_" + pid, f"Advanced Diploma in {nm} (A1)", nm, "Advanced Diploma (A1)", "advdip", "upi",
        "ULK Polytechnic Institute - " + UPI_DEPT[dept], "3 years", al, AD_FEES, thesis=250_000)
    add("bt_" + pid, f"Bachelor of Technology (B-Tech) in {nm} (A0)", nm, "Bachelor of Technology (A0)", "btech", "upi",
        "ULK Polytechnic Institute - " + UPI_DEPT[dept], "1 year", al, BT_FEES, thesis=360_000)

BY_ID = {p["id"]: p for p in PROGRAMMES}


# ---------------------------------------------------------------- programmes added on the admin page (custom_programmes.csv)
import csv
import os
import re

_BASE = list(PROGRAMMES)
CUSTOM_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "custom_programmes.csv")
ON_CHANGE = []                      # callbacks run after the list changed (name matching, word lists)
_state = {"mtime": "unset"}
LEVELS = ("bachelor", "master", "mba", "phd", "advdip", "btech")
CUSTOM_HEADER = ["title", "short", "level", "institution", "school", "duration", "aliases", "campuses",
                 "fee_day", "fee_evening", "fee_year", "note"]


FAMILY = {"bachelor": "Bachelor", "master": "Master's", "mba": "MBA", "phd": "PhD", "advdip": "Advanced Diploma (A1)", "btech": "Bachelor of Technology (A0)"}


def custom_id(title):
    return "custom_" + re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")[:40]


def _money(v):
    v = re.sub(r"[^0-9]", "", str(v or ""))
    return int(v) if v else 0


def read_custom_rows():
    """Rows of custom_programmes.csv as dicts ([] when the file does not exist)."""
    try:
        with open(CUSTOM_PATH, encoding="utf-8-sig", newline="") as f:
            body = [ln for ln in f.read().splitlines() if ln.strip() and not ln.startswith("#")]
    except OSError:
        return []
    return [r for r in csv.DictReader(body) if (r.get("title") or "").strip()]


def _build_custom(r):
    title = r["title"].strip()
    level = (r.get("level") or "bachelor").strip().lower()
    inst = (r.get("institution") or "ulk").strip().lower()
    if level not in LEVELS or inst not in ("ulk", "upi"):
        return None
    campuses = [c.strip().capitalize() for c in re.split(r"[;,/]", r.get("campuses") or "") if c.strip()] or (["-"] if inst == "upi" else ["Kigali"])
    fees = []
    for c in campuses:
        for col, mode, label in (("fee_day", "day", "Day"), ("fee_evening", "evening", "Evening & Weekend"), ("fee_year", "all", "Per year")):
            amt = _money(r.get(col))
            if amt:
                fees.append(_fee(c, mode, label, amt))
    short = (r.get("short") or "").strip() or re.sub(r"^(bachelor|master|advanced diploma|doctor)[a-z ]*? (of|in) ", "", title, flags=re.I)
    raw = [a.strip().lower() for a in re.split(r"[;,]", r.get("aliases") or "") if a.strip()]
    raw += [short.lower(), title.lower()]
    prog = dict(id=custom_id(title), title=title, short=short, family=FAMILY[level], level=level, inst=inst,
                school=(r.get("school") or "").strip() or "Other programmes", duration=(r.get("duration") or "").strip(),
                aliases=[a.split() for a in dict.fromkeys(raw)], fees=fees, modules=None, thesis=None,
                note=(r.get("note") or "").strip() or None, custom=True, alias_raw=list(dict.fromkeys(raw)))
    return prog


def refresh():
    """Re-read custom_programmes.csv when it changed (the lists are updated in place, no restart or retraining). True if changed."""
    try:
        st = os.stat(CUSTOM_PATH)
        m = (st.st_mtime_ns, st.st_size)
    except OSError:
        m = None
    if m == _state["mtime"]:
        return False
    _state["mtime"] = m
    custom, seen = [], {p["id"] for p in _BASE}
    for r in read_custom_rows():
        c = _build_custom(r)
        if c and c["id"] not in seen:
            seen.add(c["id"])
            custom.append(c)
    PROGRAMMES[:] = _BASE + custom
    BY_ID.clear()
    BY_ID.update({q["id"]: q for q in PROGRAMMES})
    for cb in ON_CHANGE:
        cb()
    return True


def custom_programmes():
    return [q for q in PROGRAMMES if q.get("custom")]


refresh()
