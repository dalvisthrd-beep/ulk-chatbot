"""Academic calendar: reads academic_calendar.csv at answer time (edit the CSV each year - no retraining needed)."""
import csv
import datetime as dt
import os
import re

from i18n import fold

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "academic_calendar.csv")
_cache = {"mtime": None, "title": "ULK Academic Calendar", "rows": []}

CAL_UI = {
    "en": dict(none="I couldn't find that in the academic calendar 📅. Please ask ULK directly: info@ulk.ac.rw", exam_note="ℹ️ The calendar gives the teaching & assessment periods. The exact exam timetable per course is not in it - check with your faculty or SchoolGear (https://ulk.schoolgear.co.rw).",
               hint="Ask me about graduation, holidays and breaks, intakes, exams/teaching periods, internships or the end of the academic year.", upcoming="Upcoming"),
    "fr": dict(none="Je ne trouve pas cela dans le calendrier académique 📅. Contactez l'ULK : info@ulk.ac.rw", exam_note="ℹ️ Le calendrier donne les périodes d'enseignement et d'évaluation. L'horaire exact des examens par cours n'y figure pas - voyez votre faculté ou SchoolGear (https://ulk.schoolgear.co.rw).",
               hint="Demandez-moi : remise des diplômes, vacances, rentrées, examens/enseignement, stages ou fin de l'année académique.", upcoming="À venir"),
    "rw": dict(none="Ibyo sinabibonye mu ngengabihe y'umwaka w'amashuri 📅. Mubaze ULK: info@ulk.ac.rw", exam_note="ℹ️ Ingengabihe igaragaza igihe cy'amasomo n'ibizamini. Amatariki nyayo y'ibizamini by'isomo ntayirimo - mubaze ishami ryanyu cyangwa SchoolGear (https://ulk.schoolgear.co.rw).",
               hint="Mumbaze ku mpamyabumenyi, ibiruhuko, itangira ry'abanyeshuri bashya, ibizamini, kwimenyereza umwuga cyangwa iherezo ry'umwaka.", upcoming="Ibizaza"),
    "sw": dict(none="Sijapata hilo kwenye kalenda ya masomo 📅. Wasiliana na ULK: info@ulk.ac.rw", exam_note="ℹ️ Kalenda inaonyesha vipindi vya kufundisha na tathmini. Ratiba kamili ya mitihani kwa kila kozi haimo - uliza kitivo chako au SchoolGear (https://ulk.schoolgear.co.rw).",
               hint="Niulize kuhusu mahafali, likizo, udahili, mitihani, mafunzo kwa vitendo au mwisho wa mwaka wa masomo.", upcoming="Yajayo"),
    "ar": dict(none="لم أجد ذلك في التقويم الأكاديمي 📅. تواصل مع ULK: info@ulk.ac.rw", exam_note="ℹ️ يعرض التقويم فترات التدريس والتقييم. جدول الامتحانات الدقيق لكل مقرر غير مذكور - اسأل كليتك أو SchoolGear (https://ulk.schoolgear.co.rw).",
               hint="اسألني عن التخرج أو العطل أو مواعيد القبول أو الامتحانات/فترات التدريس أو التدريب أو نهاية العام الأكاديمي.", upcoming="القادمة"),
}

# keyword groups (matched on accent-folded, lower-cased text; Arabic matched as-is)
KEYS = [
    ("graduation", r"graduat|diplom|impamyabumenyi|mahafali|remise des|تخرج"),
    ("internship", r"internship|\bstage|kwimenyereza|mafunzo kwa vitendo|تدريب"),
    ("defense", r"defen[cs]e|soutenance|kuburanira|kutetea|مناقش"),
    ("break", r"holiday|break|vacation|vacances|conge|christmas|noel|heroes|independence|liberation|ikiruhuko|ibiruhuko|noheli|likizo|krismasi|mapumziko|عطل|اجاز|إجاز"),
    ("exam", r"exam|assessment|teaching|examen|evaluation|enseignement|ibizamini|mitihani|tathmini|امتحان|تدريس"),
    ("end", r"end of (the )?(academic )?year|year end|fin de l.annee|iherezo|mwisho wa mwaka|نهاية العام"),
    ("intake", r"intake|commenc|start|begin|opening|new academic year|new year|rentree|debut|commence|gutangira|itangira|itangira|kuanza|inaanza|unaanza|udahili|بداية|يبدأ|تبدأ|بدء|القبول"),
]
CATS = {"graduation": {"graduation"}, "internship": {"internship"}, "defense": {"defense"},
        "break": {"break", "holiday"}, "exam": {"teaching"}, "end": {"end"}, "intake": {"intake"}}
NEXT_RE = re.compile(r"\bnext\b|upcoming|prochain|a venir|ijayo|ejo|ibizaza|ujao|ijayo|القادم|القادمة")


def _load():
    m = os.path.getmtime(PATH)
    if _cache["mtime"] == m:
        return _cache
    rows, title = [], "ULK Academic Calendar"
    with open(PATH, encoding="utf-8-sig", newline="") as f:
        lines = []
        for ln in f:
            if ln.startswith("#"):
                if ln.lower().startswith("# title:"):
                    title = ln.split(":", 1)[1].strip()
                continue
            lines.append(ln)
    for r in csv.DictReader(lines):
        try:
            s = dt.date.fromisoformat((r.get("start") or "").strip())
            e = dt.date.fromisoformat((r.get("end") or "").strip() or r["start"].strip())
        except (ValueError, KeyError, AttributeError):
            continue
        rows.append(dict(start=s, end=e, cat=(r.get("category") or "").strip().lower(), text={k: (r.get(k) or "").strip() for k in ("en", "fr", "rw", "sw", "ar")}))
    rows.sort(key=lambda r: (r["start"], r["end"]))
    _cache.update(mtime=m, title=title, rows=rows)
    return _cache


def today_():
    """Today's date in Rwanda (Africa/Kigali). ULK_TODAY=YYYY-MM-DD overrides it (tests)."""
    v = os.environ.get("ULK_TODAY")
    if v:
        return dt.date.fromisoformat(v)
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo("Africa/Kigali")).date()
    except Exception:
        return (dt.datetime.utcnow() + dt.timedelta(hours=2)).date()


def year_label(today=None):
    """Academic year in force on `today` (Sept-Aug), e.g. '2026-2027'. Used instead of a year typed in the file title, so a new calendar never shows last year's label."""
    t = today or today_()
    y = t.year if t.month >= 9 else t.year - 1
    return f"{y}-{y + 1}"


def title(today=None):
    base = _load()["title"]
    lab = year_label(today)
    return re.sub(r"\d{4}\s*[-–/]\s*\d{4}", lab, base) if re.search(r"\d{4}\s*[-–/]\s*\d{4}", base) else f"{base} {lab}"


def coverage():
    """(first start, last end) of the calendar rows, or (None, None)."""
    try:
        rows = _load()["rows"]
    except OSError:
        return None, None
    return (min(r["start"] for r in rows), max(r["end"] for r in rows)) if rows else (None, None)


STALE = {"en": "ℹ️ The academic calendar I have ends on {d}. The calendar for the new academic year has not been added yet, so I can't confirm dates after that. Please check with ULK: info@ulk.ac.rw",
         "fr": "ℹ️ Le calendrier académique que j'ai se termine le {d}. Celui de la nouvelle année académique n'a pas encore été ajouté, je ne peux donc pas confirmer les dates après cela. Contactez l'ULK : info@ulk.ac.rw",
         "rw": "ℹ️ Ingengabihe mfite irarangira ku wa {d}. Iy'umwaka mushya w'amashuri ntirashyirwamo, ntabwo rero nshobora kwemeza amatariki akurikiraho. Mubaze ULK: info@ulk.ac.rw",
         "sw": "ℹ️ Kalenda niliyo nayo inaisha tarehe {d}. Kalenda ya mwaka mpya wa masomo bado haijaongezwa, kwa hivyo siwezi kuthibitisha tarehe baada ya hapo. Wasiliana na ULK: info@ulk.ac.rw",
         "ar": "ℹ️ ينتهي التقويم الذي لدي في {d}. لم تتم إضافة تقويم العام الأكاديمي الجديد بعد، لذلك لا أستطيع تأكيد التواريخ بعد ذلك. تواصل مع ULK: info@ulk.ac.rw"}


def stale_note(lang="en", today=None):
    """Text to show when the calendar has nothing from today on (admin has not added the new year yet), else ''."""
    first, last = coverage()
    t = today or today_()
    if last is None or last < t:
        return STALE.get(lang, STALE["en"]).format(d=last.strftime("%d/%m/%Y") if last else "-")
    return ""


def _fmt(r):
    d = lambda x: x.strftime("%d/%m/%Y")
    return d(r["start"]) if r["start"] == r["end"] else f"{d(r['start'])} – {d(r['end'])}"


def calendar_answer(text, lang="en", today=None):
    ui = CAL_UI.get(lang, CAL_UI["en"])
    try:
        cal = _load()
    except OSError:
        return ui["none"]
    rows = cal["rows"]
    if not rows:
        return ui["none"]
    t = fold(text).lower() + " " + text.lower()
    chosen = None
    for name, rx in KEYS:
        if re.search(rx, t):
            chosen = name
            break
    sel = rows if chosen is None else [r for r in rows if r["cat"] in CATS[chosen]]
    if chosen is None:  # general question: key dates only
        sel = [r for r in rows if r["cat"] in {"intake", "graduation", "break", "end", "defense"}]
    for here, other in (("gisenyi", "Kigali"), ("kigali", "Gisenyi")):  # campus-specific question
        if here in t and other.lower() not in t:
            narrowed = [r for r in sel if other not in r["text"]["en"]]
            sel = narrowed or sel
    label = ""
    if NEXT_RE.search(t):
        today = today or today_()
        up = [r for r in sel if r["end"] >= today]
        if up:
            sel, label = up[:6], f" - {ui['upcoming']}"
    if not sel:
        return ui["none"]
    stale = stale_note(lang, today)
    out = ([stale, ""] if stale else []) + [f"📅 **{title(today)}**{label}"]
    for r in sel:
        out.append(f"• {_fmt(r)}: {r['text'].get(lang) or r['text']['en']}")
    if chosen == "exam":
        out.append("\n" + ui["exam_note"])
    elif chosen is None:
        out.append("\n" + ui["hint"])
    return "\n".join(out)


def next_intakes(lang="en", today=None, n=2):
    """Next Year-1 intakes still to come, read from the calendar CSV: [(date text, description), ...]."""
    try:
        rows = _load()["rows"]
    except OSError:
        return []
    today = today or today_()
    up = [r for r in rows if r["cat"] == "intake" and "Year 1" in r["text"]["en"] and r["end"] >= today]
    return [(r["start"], r["text"].get(lang) or r["text"]["en"]) for r in up[:n]]


if __name__ == "__main__":
    import sys
    print(calendar_answer(" ".join(sys.argv[1:]) or "academic calendar"))
