"""'Do we have class today?' / 'are we on vacation now?': answered from today's date, academic_calendar.csv and class_schedule.csv (both read live)."""
import csv
import datetime as dt
import os
import re

import kb_calendar
from i18n import fold

SCHED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "class_schedule.csv")
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
_sc = {"m": None, "rows": {}}

WD = {"en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
      "fr": ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"],
      "rw": ["kuwa mbere", "kuwa kabiri", "kuwa gatatu", "kuwa kane", "kuwa gatanu", "kuwa gatandatu", "ku cyumweru"],
      "sw": ["Jumatatu", "Jumanne", "Jumatano", "Alhamisi", "Ijumaa", "Jumamosi", "Jumapili"],
      "ar": ["الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد"]}
LV = {"en": {"master": "Master's", "mba": "MBA", "phd": "PhD"}, "fr": {"master": "Master", "mba": "MBA", "phd": "doctorat (PhD)"},
      "rw": {"master": "Master", "mba": "MBA", "phd": "PhD"}, "sw": {"master": "Uzamili (Master)", "mba": "MBA", "phd": "PhD"},
      "ar": {"master": "الماجستير", "mba": "MBA", "phd": "الدكتوراه"}}
WHEN = {"en": ("today", "tomorrow"), "fr": ("aujourd'hui", "demain"), "rw": ("uyu munsi", "ejo"), "sw": ("leo", "kesho"), "ar": ("اليوم", "غدًا")}

T = {
 "en": dict(hol_c="No classes {when}: it is a public holiday – {ev}. 🎉", hol_v="Yes, {when} is a public holiday – {ev}. 🎉 No classes.",
            brk_c="No regular classes {when}: you are on vacation – {ev} ({span}). 🏖️", brk_v="Yes, you are on vacation {when}: {ev} ({span}). 🏖️ No regular classes.",
            off_c="No class {when} ({wd}): {lv} classes are held on {days} only. 📚", off_v="You are not on vacation (it is a teaching period), but there is no class {when} ({wd}): {lv} classes are held on {days} only.",
            ok_c="Yes, {when} ({wd}) is a {lv} class day and the calendar shows a teaching period: {ev}. 📚", tch_c="Yes, it is a teaching period {when} ({wd}): {ev}. 📚",
            tch_v="No, you are not on vacation {when} – it is a teaching period: {ev}. 📚",
            none_c="The calendar shows no teaching period {when} ({wd}). Please confirm with your faculty: info@ulk.ac.rw", none_v="The calendar lists no break or holiday {when}, but no teaching period either. Please confirm: info@ulk.ac.rw",
            resume="Classes resume on {date}.", still="ℹ️ Still running: {ev}.", tt="Check your timetable for your exact class hours.",
            lvnote="ℹ️ Master's / MBA / PhD students: classes are held on {days} only.", nxt="Next class day: {wd} {date}."),
 "fr": dict(hol_c="Pas de cours {when} : c'est un jour férié – {ev}. 🎉", hol_v="Oui, {when} est un jour férié – {ev}. 🎉 Pas de cours.",
            brk_c="Pas de cours réguliers {when} : vous êtes en vacances – {ev} ({span}). 🏖️", brk_v="Oui, vous êtes en vacances {when} : {ev} ({span}). 🏖️ Pas de cours réguliers.",
            off_c="Pas de cours {when} ({wd}) : les cours de {lv} ont lieu uniquement le {days}. 📚", off_v="Vous n'êtes pas en vacances (c'est une période d'enseignement), mais il n'y a pas cours {when} ({wd}) : les cours de {lv} ont lieu uniquement le {days}.",
            ok_c="Oui, {when} ({wd}) est un jour de cours de {lv} et le calendrier indique une période d'enseignement : {ev}. 📚", tch_c="Oui, c'est une période d'enseignement {when} ({wd}) : {ev}. 📚",
            tch_v="Non, vous n'êtes pas en vacances {when} – c'est une période d'enseignement : {ev}. 📚",
            none_c="Le calendrier n'indique pas de période d'enseignement {when} ({wd}). Confirmez auprès de votre faculté : info@ulk.ac.rw", none_v="Le calendrier n'indique ni vacances ni jour férié {when}, mais pas non plus de période d'enseignement. Confirmez : info@ulk.ac.rw",
            resume="Les cours reprennent le {date}.", still="ℹ️ Toujours en cours : {ev}.", tt="Consultez votre emploi du temps pour les horaires exacts.",
            lvnote="ℹ️ Étudiants de Master / MBA / doctorat : les cours ont lieu uniquement le {days}.", nxt="Prochain jour de cours : {wd} {date}."),
 "rw": dict(hol_c="Nta masomo {when}: ni ikiruhuko rusange – {ev}. 🎉", hol_v="Yego, {when} ni ikiruhuko rusange – {ev}. 🎉 Nta masomo.",
            brk_c="Nta masomo asanzwe {when}: muri mu kiruhuko – {ev} ({span}). 🏖️", brk_v="Yego, muri mu kiruhuko {when}: {ev} ({span}). 🏖️ Nta masomo asanzwe.",
            off_c="Nta masomo {when} ({wd}): amasomo ya {lv} aba {days} gusa. 📚", off_v="Ntimuri mu kiruhuko (ni igihe cy'amasomo), ariko nta masomo {when} ({wd}): amasomo ya {lv} aba {days} gusa.",
            ok_c="Yego, {when} ({wd}) ni umunsi w'amasomo ya {lv} kandi ingengabihe yerekana igihe cy'amasomo: {ev}. 📚", tch_c="Yego, ni igihe cy'amasomo {when} ({wd}): {ev}. 📚",
            tch_v="Oya, ntimuri mu kiruhuko {when} – ni igihe cy'amasomo: {ev}. 📚",
            none_c="Ingengabihe ntigaragaza igihe cy'amasomo {when} ({wd}). Mubaze ishami ryanyu: info@ulk.ac.rw", none_v="Ingengabihe ntigaragaza ikiruhuko {when}, ariko ntigaragaza n'igihe cy'amasomo. Mubaze: info@ulk.ac.rw",
            resume="Amasomo azongera gutangira ku wa {date}.", still="ℹ️ Aracyakomeza: {ev}.", tt="Murebe ingengabihe y'amasomo yanyu ku masaha nyayo.",
            lvnote="ℹ️ Abiga Master / MBA / PhD: amasomo aba {days} gusa.", nxt="Umunsi w'amasomo ukurikira: {wd} {date}."),
 "sw": dict(hol_c="Hakuna masomo {when}: ni sikukuu ya umma – {ev}. 🎉", hol_v="Ndiyo, {when} ni sikukuu ya umma – {ev}. 🎉 Hakuna masomo.",
            brk_c="Hakuna masomo ya kawaida {when}: mko likizo – {ev} ({span}). 🏖️", brk_v="Ndiyo, mko likizo {when}: {ev} ({span}). 🏖️ Hakuna masomo ya kawaida.",
            off_c="Hakuna masomo {when} ({wd}): masomo ya {lv} hufanyika {days} tu. 📚", off_v="Hamko likizo (ni kipindi cha masomo), lakini hakuna masomo {when} ({wd}): masomo ya {lv} hufanyika {days} tu.",
            ok_c="Ndiyo, {when} ({wd}) ni siku ya masomo ya {lv} na kalenda inaonyesha kipindi cha masomo: {ev}. 📚", tch_c="Ndiyo, ni kipindi cha masomo {when} ({wd}): {ev}. 📚",
            tch_v="Hapana, hamko likizo {when} – ni kipindi cha masomo: {ev}. 📚",
            none_c="Kalenda haionyeshi kipindi cha masomo {when} ({wd}). Thibitisha na kitivo chako: info@ulk.ac.rw", none_v="Kalenda haionyeshi likizo wala sikukuu {when}, lakini pia haionyeshi kipindi cha masomo. Thibitisha: info@ulk.ac.rw",
            resume="Masomo yanaanza tena tarehe {date}.", still="ℹ️ Bado yanaendelea: {ev}.", tt="Angalia ratiba yako kwa saa kamili za masomo.",
            lvnote="ℹ️ Wanafunzi wa Uzamili / MBA / PhD: masomo hufanyika {days} tu.", nxt="Siku inayofuata ya masomo: {wd} {date}."),
 "ar": dict(hol_c="لا دروس {when}: إنها عطلة رسمية – {ev}. 🎉", hol_v="نعم، {when} عطلة رسمية – {ev}. 🎉 لا دروس.",
            brk_c="لا دروس اعتيادية {when}: أنتم في إجازة – {ev} ({span}). 🏖️", brk_v="نعم، أنتم في إجازة {when}: {ev} ({span}). 🏖️ لا دروس اعتيادية.",
            off_c="لا دروس {when} ({wd}): دروس {lv} تُقام يوم {days} فقط. 📚", off_v="لستم في إجازة (إنها فترة تدريس)، لكن لا دروس {when} ({wd}): دروس {lv} تُقام يوم {days} فقط.",
            ok_c="نعم، {when} ({wd}) يوم دراسة لـ{lv} ويُظهر التقويم فترة تدريس: {ev}. 📚", tch_c="نعم، إنها فترة تدريس {when} ({wd}): {ev}. 📚",
            tch_v="لا، لستم في إجازة {when} – إنها فترة تدريس: {ev}. 📚",
            none_c="لا يُظهر التقويم فترة تدريس {when} ({wd}). يرجى التأكد من كليتكم: info@ulk.ac.rw", none_v="لا يُظهر التقويم إجازة أو عطلة {when}، ولا فترة تدريس أيضًا. يرجى التأكد: info@ulk.ac.rw",
            resume="تُستأنف الدروس في {date}.", still="ℹ️ لا تزال مستمرة: {ev}.", tt="راجعوا جدولكم الدراسي لمعرفة الساعات بدقة.",
            lvnote="ℹ️ طلاب الماجستير / MBA / الدكتوراه: الدروس تُقام يوم {days} فقط.", nxt="يوم الدراسة القادم: {wd} {date}."),
}

TIME_RX = re.compile(r"\b(now|today|tonight|tomorrow|currently|right now|this (?:morning|afternoon|evening)|maintenant|aujourd.?hui|demain|en ce moment|ubu|ubungubu|uyu munsi|none|ejo|sasa|leo|kesho)\b", re.I)
TIME_AR = re.compile(r"(?<![\u0621-\u064A])(?:الآن|الان|اليوم|غدا|غدًا|غداً)(?![\u0621-\u064A])")
TOMORROW_RX = re.compile(r"\btomorrow\b|\bdemain\b|\bejo\b|\bkesho\b|(?<![\u0621-\u064A])(?:غدا|غدًا|غداً)(?![\u0621-\u064A])", re.I)
CLASS_RX = re.compile(r"\b(course|courses|class|classes|lecture|lectures|lesson|lessons|school|cours|classe|classes|amasomo|isomo|somo|masomo|darasa|madarasa)\b|دروس|درس|محاضر|دراسة", re.I)
VAC_RX = re.compile(r"vacation|holiday|holidays|on break|\bbreak\b|day off|vacances|conge|ferie|ikiruhuko|ibiruhuko|likizo|عطلة|إجازة|اجازة|إجازه", re.I)
NOT_RX = re.compile(r"\b(when|quand|igihe|lini|wakati|which date|what date|dates?|how (?:much|long|many)|fees?|price|cost|tuition|frais|combien|apply|register|admission)\b|متى|كم", re.I)
MASTER_RX = re.compile(r"\b(master'?s?|msc|mba|postgrad\w*|masters?)\b|\bmaster\b|mast[eè]re?\b", re.I)
PHD_RX = re.compile(r"\bph\.?d\b|doctorat|doctorate", re.I)
UG_RX = re.compile(r"\b(bachelor'?s?|undergrad\w*|licence|degree|year [1-4]|annee [1-4])\b", re.I)


def is_status_question(text):
    t = fold(text) + " " + text
    if not (TIME_RX.search(t) or TIME_AR.search(text)) or NOT_RX.search(t):
        return None
    vac, cls = VAC_RX.search(t), CLASS_RX.search(t)
    if vac:
        return "vac"
    if cls:
        return "cls"
    return None


def today():
    v = os.environ.get("ULK_TODAY")
    if v:
        return dt.date.fromisoformat(v)
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo("Africa/Kigali")).date()
    except Exception:
        return (dt.datetime.utcnow() + dt.timedelta(hours=2)).date()


def schedule():
    try:
        m = os.path.getmtime(SCHED)
    except OSError:
        return {}
    if _sc["m"] == m:
        return _sc["rows"]
    rows = {}
    try:
        with open(SCHED, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(ln for ln in f if ln.strip() and not ln.startswith("#")):
                lv = (r.get("level") or "").strip().lower()
                ds = [DAYS.index(d.strip().lower()[:3]) for d in (r.get("days") or "").split(";") if d.strip().lower()[:3] in DAYS]
                if lv and ds:
                    rows[lv] = ds
    except OSError:
        pass
    _sc.update(m=m, rows=rows)
    return rows


def _level(text, s):
    """'master' / 'phd' when the student says so (remembered in the session), else None."""
    lv = "phd" if PHD_RX.search(text) else ("master" if MASTER_RX.search(text) else None)
    if lv:
        s["wk_level"] = lv
    elif UG_RX.search(text):
        s.pop("wk_level", None)
    return lv or s.get("wk_level")


def _days_txt(days, lang):
    return " & ".join(WD[lang][d] for d in sorted(set(days)))


def _cover(rows, d, cats):
    return [r for r in rows if r["cat"] in cats and r["start"] <= d <= r["end"]]


def _txt(r, lang):
    return r["text"].get(lang) or r["text"]["en"]


def answer(text, lang, s, today_=None):
    kind = is_status_question(text)
    if not kind:
        return None
    lang = lang if lang in T else "en"
    tt = T[lang]
    try:
        rows = kb_calendar._load()["rows"]
    except OSError:
        return None
    if not rows:
        return None
    tom = bool(TOMORROW_RX.search(fold(text) + " " + text))
    d = (today_ or today()) + dt.timedelta(days=1 if tom else 0)
    when = WHEN[lang][1 if tom else 0]
    wdi = d.weekday()
    wd = WD[lang][wdi]
    fmt = lambda x: x.strftime("%d/%m/%Y")
    lvl = _level(text, s)
    sched = schedule()
    wk = sched.get(lvl) if lvl else None
    lvname = LV[lang].get(lvl, "") if lvl else ""
    hol = _cover(rows, d, {"holiday"})
    brk = _cover(rows, d, {"break"})
    tch = _cover(rows, d, {"teaching"})
    k = "c" if kind == "cls" else "v"
    nxt_start = next((r["start"] for r in rows if r["cat"] == "teaching" and r["start"] > d), None)
    out = []
    ev = lambda rs: "; ".join(_txt(r, lang) for r in rs)
    if hol:
        out.append(tt["hol_" + k].format(when=when, ev=ev(hol)))
        if nxt_start and not tch:
            out.append(tt["resume"].format(date=fmt(nxt_start)))
    elif brk:
        b = brk[0]
        out.append(tt["brk_" + k].format(when=when, ev=_txt(b, lang), span=kb_calendar._fmt(b)))
        if tch:
            out.append(tt["still"].format(ev=ev(tch)))
        resume = nxt_start if nxt_start and nxt_start > b["end"] else (b["end"] + dt.timedelta(days=1))
        out.append(tt["resume"].format(date=fmt(resume)))
    elif tch:
        if wk and wdi not in wk:
            out.append(tt["off_" + k].format(when=when, wd=wd, lv=lvname, days=_days_txt(wk, lang)))
            n = d
            for _ in range(120):
                n += dt.timedelta(days=1)
                if n.weekday() in wk and not _cover(rows, n, {"break", "holiday"}) and _cover(rows, n, {"teaching"}):
                    out.append(tt["nxt"].format(wd=WD[lang][n.weekday()], date=fmt(n)))
                    break
        elif wk and kind == "cls":
            out.append(tt["ok_c"].format(when=when, wd=wd, lv=lvname, ev=ev(tch)))
            out.append(tt["tt"])
        else:
            out.append(tt["tch_" + k].format(when=when, wd=wd, ev=ev(tch)))
            if kind == "cls":
                out.append(tt["tt"])
            if not lvl and sched:
                ds = sorted({x for v in sched.values() for x in v})
                out.append(tt["lvnote"].format(days=_days_txt(ds, lang)))
    else:
        out.append(tt["none_" + k].format(when=when, wd=wd))
        if nxt_start:
            out.append(tt["resume"].format(date=fmt(nxt_start)))
    return "\n".join(out)
