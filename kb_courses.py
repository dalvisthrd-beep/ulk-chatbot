"""Course catalogue: modules per programme and year, read from course_catalogue.csv at answer time (no retraining needed)."""
import csv
import os
import re

import numpy as np

from i18n import fold
from kb_programmes import BY_ID

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "course_catalogue.csv")
_cache = {"mtime": None, "rows": []}

UI = {
    "en": dict(year="Year", head="modules", none="I don't have the detailed list of modules per year for {p} yet 📚. I only have it for: {have}. For the rest, contact info@ulk.ac.rw.",
               which="Which programme? 🤔 I have the modules per year for: {have}. Example: *\"Software Engineering year 2 modules\"*.",
               noyear="I don't have Year {y} for this programme. Available years: {ys}.", hint="Ask for a specific year, e.g. *year 3*.", cr="credits", sem="Semester", nc="non-credit",
               s_head="🔎 Modules related to **{q}**:", s_none="I couldn't find a module about **{q}** in the course lists I have so far (programmes covered: {have}). Please ask ULK: info@ulk.ac.rw", s_ask="What topic are you looking for? Example: *\"which course teaches Python?\"*"),
    "fr": dict(year="Année", head="modules", none="Je n'ai pas encore la liste détaillée des modules par année pour {p} 📚. Je l'ai seulement pour : {have}. Pour le reste, contactez info@ulk.ac.rw.",
               which="Quel programme ? 🤔 J'ai les modules par année pour : {have}. Exemple : *« modules de génie logiciel année 2 »*.",
               noyear="Je n'ai pas l'année {y} pour ce programme. Années disponibles : {ys}.", hint="Demandez une année précise, par ex. *année 3*.", cr="crédits", sem="Semestre", nc="sans crédit",
               s_head="🔎 Modules liés à **{q}** :", s_none="Je n'ai pas trouvé de module sur **{q}** dans les listes de cours que j'ai pour l'instant (programmes couverts : {have}). Contactez l'ULK : info@ulk.ac.rw", s_ask="Quel sujet cherchez-vous ? Exemple : *« quel cours enseigne Python ? »*"),
    "rw": dict(year="Umwaka wa", head="amasomo", none="Ntabwo ndabona urutonde rw'amasomo ya buri mwaka kuri {p} 📚. Mfite gusa ayo kuri: {have}. Ku yandi, muvugane na info@ulk.ac.rw.",
               which="Ni uwuhe mwanya w'amasomo? 🤔 Mfite amasomo ya buri mwaka kuri: {have}. Urugero: *\"amasomo y'umwaka wa 2 Software Engineering\"*.",
               noyear="Nta mwaka wa {y} mfite kuri iri somo. Imyaka mfite: {ys}.", hint="Mubaze umwaka runaka, urugero *umwaka wa 3*.", cr="amanota", sem="Igihembwe", nc="nta manota",
               s_head="🔎 Amasomo ajyanye na **{q}**:", s_none="Sinabonye isomo rijyanye na **{q}** mu zerekana-masomo mfite ubu (amashami: {have}). Mubaze ULK: info@ulk.ac.rw", s_ask="Ushaka isomo ryerekeye iki? Urugero: *\"ni irihe somo ryigisha Python?\"*"),
    "sw": dict(year="Mwaka wa", head="moduli", none="Bado sina orodha kamili ya moduli kwa kila mwaka kwa {p} 📚. Ninayo kwa: {have} tu. Kwa nyingine, wasiliana na info@ulk.ac.rw.",
               which="Programu gani? 🤔 Nina moduli za kila mwaka kwa: {have}. Mfano: *\"moduli za mwaka wa 2 Software Engineering\"*.",
               noyear="Sina mwaka wa {y} kwa programu hii. Miaka iliyopo: {ys}.", hint="Uliza mwaka maalum, mfano *mwaka wa 3*.", cr="mikopo", sem="Muhula", nc="bila mikopo",
               s_head="🔎 Moduli zinazohusiana na **{q}**:", s_none="Sijapata moduli kuhusu **{q}** kwenye orodha za kozi nilizo nazo kwa sasa (programu: {have}). Uliza ULK: info@ulk.ac.rw", s_ask="Unatafuta mada gani? Mfano: *\"kozi gani inafundisha Python?\"*"),
    "ar": dict(year="السنة", head="المقررات", none="ليست لدي بعد قائمة المقررات التفصيلية لكل سنة لبرنامج {p} 📚. لدي فقط: {have}. للبقية تواصل مع info@ulk.ac.rw.",
               which="أي برنامج؟ 🤔 لدي مقررات كل سنة لـ: {have}. مثال: *«مقررات السنة 2 هندسة البرمجيات»*.",
               noyear="لا أملك السنة {y} لهذا البرنامج. السنوات المتاحة: {ys}.", hint="اسأل عن سنة محددة، مثل *السنة 3*.", cr="ساعات", sem="الفصل", nc="بدون ساعات",
               s_head="🔎 مقررات متعلقة بـ **{q}**:", s_none="لم أجد مقررًا عن **{q}** في قوائم المقررات المتوفرة لدي حاليًا (البرامج: {have}). اسأل ULK: info@ulk.ac.rw", s_ask="ما الموضوع الذي تبحث عنه؟ مثال: *«أي مقرر يدرّس Python؟»*"),
}

_ORD = [(1, r"first|1st|premiere|premier|ya mbere|wa kwanza|الاولى|الأولى"), (2, r"second|2nd|deuxieme|ya kabiri|wa pili|الثانية|الثانيه"),
        (3, r"third|3rd|troisieme|ya gatatu|wa tatu|الثالثة|الثالثه"), (4, r"fourth|4th|quatrieme|ya kane|wa nne|الرابعة|الرابعه|final year")]
YEAR_W = r"year|annee|umwaka|mwaka|سنة|السنة|عام"


def year_of(text):
    t = fold(text).lower() + " " + text.lower()
    m = re.search(rf"(?:{YEAR_W})\s*(?:no\.?\s*|wa\s*|n°\s*)?([1-4])\b", t) or re.search(r"\b([1-4])\s*(?:st|nd|rd|th|e|ere|eme)?\s*(?:year|annee)", t)
    if m:
        return int(m.group(1))
    if re.search(YEAR_W, t):
        for y, rx in _ORD:
            if re.search(rx, t):
                return y
    return None


def resolve_pid(x):
    """Accept a programme id, or the programme's title / short name (e.g. "Medicine"), so admins need not know the id."""
    x = (x or "").strip()
    if x in BY_ID:
        return x
    k = fold(x).lower().strip()
    if not k:
        return x
    for p in BY_ID.values():
        if k in (fold(p["title"]).lower().strip(), fold(p.get("short", "")).lower().strip()):
            return p["id"]
    return x


def _load():
    m = (os.path.getmtime(PATH), len(BY_ID))
    if _cache["mtime"] == m:
        return _cache["rows"]
    with open(PATH, encoding="utf-8-sig", newline="") as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    rows = []
    for r in csv.DictReader(lines):
        try:
            rows.append(dict(pid=resolve_pid(r["programme_id"]), year=int(r["year"]), sem=(r.get("semester") or "").strip(),
                             code=(r.get("code") or "").strip(), module=r["module"].strip(), credits=(r.get("credits") or "").strip(), hours=(r.get("hours") or "").strip(), units=[u.strip() for u in (r.get("units") or "").split(";") if u.strip()]))
        except (ValueError, KeyError, AttributeError):
            continue
    _cache.update(mtime=m, rows=rows)
    return rows


def available():
    try:
        rows = _load()
    except OSError:
        return []
    return list(dict.fromkeys(r["pid"] for r in rows if r["pid"] in BY_ID))


def modules_answer(text, progs, lang="en"):
    """Return (reply, programme_ids_used_or_None)."""
    ui = UI.get(lang, UI["en"])
    have_ids = available()
    have = ", ".join(BY_ID[i]["title"] for i in have_ids) or "-"
    chosen = [p for p in progs if p["id"] in have_ids]
    if not progs:
        return ui["which"].format(have=have), None
    if not chosen:
        return ui["none"].format(p=progs[0]["short"], have=have), None
    y = year_of(text)
    rows = _load()
    out = []
    for p in chosen:
        pr = [r for r in rows if r["pid"] == p["id"]]
        years = sorted({r["year"] for r in pr})
        if y and y not in years:
            out.append(ui["noyear"].format(y=y, ys=", ".join(map(str, years))))
            continue
        out.append(f"📚 **{p['title']}**")
        for yy in ([y] if y else years):
            out.append(f"\n**{ui['year']} {yy}**")
            yr = [r for r in pr if r["year"] == yy]
            n = 0
            for sem in dict.fromkeys(r["sem"] for r in yr):
                if sem:
                    out.append(f"_{ui['sem']} {sem}_")
                for r in [r for r in yr if r["sem"] == sem]:
                    n += 1
                    if r["credits"].upper() == "NC":
                        cr = f"({ui['nc']})"
                    else:
                        parts = ([f"{r['credits']} {ui['cr']}"] if r["credits"] else []) + ([f"{r['hours']} h"] if r["hours"] else [])
                        cr = f"({', '.join(parts)})" if parts else ""
                    extra = " ".join(x for x in (f"[{r['code']}]" if r["code"] else "", cr) if x)
                    out.append(f"{n}. {r['module']} {extra}".rstrip())
                    out += [f"    – {u}" for u in r["units"]]
    if not y:
        out.append("\n" + ui["hint"])
    return "\n".join(out), [p["id"] for p in chosen]



STOP = set("""which what where who whom whose when how can could would should do does did i me my we you your the a an is are was were be there any
some of in on at for to from with about into by and or that this these those it its course courses module modules subject subjects unit units
deals deal talk talks include includes involve involves teach teaches taught teaching cover covers covered covering learn learning study studying offer offers offered offering have has having get want need
like look looking find search tell show give list programme programmes program degree degrees class classes lesson lessons topic topics ulk upi
quel quelle quels quelles cours matiere matieres module modules enseigne enseigner le la les un une des de du et ou est sont dans pour sur avec
je veux cherche trouver ou y a t il
isomo amasomo ryigisha ryigisha irihe iri ni he mu na ya cya za w y
kozi somo masomo moduli gani inafundisha wapi ni ya wa kwa na katika
اي أي مقرر مقررات مادة مواد يدرس تدرس اين أين هل في عن من""".split())


def _stem(w):
    for suf in ("ing", "ies", "es", "s", "ed"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)] + ("y" if suf == "ies" else "")
    return w


LAB_MIN_SEM = float(os.environ.get("ULK_LABSE_MIN_SEM", "0.55"))   # LaBSE cosine a topic-only module hit must reach
LAB_MIN_Z = float(os.environ.get("ULK_LABSE_MIN_Z", "2.5"))        # ... and how far above the average module it must stand


import re as _re
# Module titles are in English: map common topic words in the other 4 languages to the English term before the keyword search.
TOPIC_GLOSS = [(r"بايثون|بيثون|بايسون|\bpython", "python"), (r"الإحصاء|إحصاء|statistiques?\b|ibarurishamibare|takwimu", "statistics"),
               (r"تعلم الآلة|تعلّم الآلة|apprentissage automatique|machine learning|kwiga kw.imashini|kujifunza kwa mashine", "machine learning"),
               (r"الحوسبة السحابية|informatique en nuage|cloud computing|ikoranabuhanga rya cloud|kompyuta ya wingu", "cloud computing"),
               (r"منهجية البحث|méthodologie de recherche|uburyo bwo gukora ubushakashatsi|mbinu za utafiti", "research methodology"),
               (r"ريادة الأعمال|entrepreneuriat|ubushabitsi|ujasiriamali", "entrepreneurship"),
               (r"قواعد البيانات|bases? de donn[ée]es|ububiko bw.amakuru|hifadhidata", "database"),
               (r"المحاسبة|محاسبة|comptabilit[ée]|ibaruramari|uhasibu", "accounting")]


def search_modules(text, w2v=None, progs=None, lang="en", top=6, lab=None):
    """Find modules by topic: keyword overlap + word2vec meaning similarity. Returns (query, [(row, score)], have_ids)."""
    from w2v import toks
    gl = [en for rx, en in TOPIC_GLOSS if _re.search(rx, text.lower())]
    if gl:
        text = " ".join(gl)
    raw = toks(text)
    q_tokens = [t for k, t in enumerate(raw)
                if len(t) > 1 and (t not in STOP or (t in ("learning", "learn") and k and raw[k - 1] in ("machine", "deep")))]
    query = " ".join(q_tokens)
    try:
        rows = _load()
    except OSError:
        rows = []
    have = available()
    if progs:
        ids = {p["id"] for p in progs}
        rows = [r for r in rows if r["pid"] in ids] or rows
    if not q_tokens or not rows:
        return query, [], have
    qset = {_stem(t) for t in q_tokens}
    emb = lab if lab is not None else w2v                    # LaBSE (multilingual) when available, else word2vec
    qv = emb.embed(text if lab is not None else query) if emb is not None else None
    names = {}
    for r in rows:
        names.setdefault(r["module"], None)
    sem_of = {}
    if qv is not None and qv.any():
        for m in names:
            sem_of[m] = float(emb.embed(m) @ qv)
    vals = np.array(list(sem_of.values())) if sem_of else np.zeros(1)
    mu, sd = float(vals.mean()), float(vals.std()) + 1e-6
    scored = []
    for r in rows:
        name = r["module"] + " " + " ".join(r["units"])
        nt = {_stem(t) for t in toks(name)}
        lex = len(qset & nt) / len(qset)
        sem = sem_of.get(r["module"], 0.0)
        z = (sem - mu) / sd                     # how much closer than the average module: ignores "everything looks similar"
        zmin, smin = (LAB_MIN_Z, LAB_MIN_SEM) if lab is not None else (2.0, 0.80)
        score = lex + (0.6 * max(0.0, sem - 0.35) if lex == 0 and z >= zmin and sem >= smin else 0.0) + (0.3 * sem if lex > 0 else 0.0)
        scored.append((r, score, lex, sem))
    scored.sort(key=lambda x: -x[1])
    best = scored[0][1] if scored else 0
    hits = [(r, s) for r, s, lex, sem in scored if s >= max(0.12, best * 0.6)][:top]
    return query, hits, have


def search_answer(text, w2v=None, progs=None, lang="en", lab=None):
    ui = UI.get(lang, UI["en"])
    query, hits, have = search_modules(text, w2v, progs, lang, lab=lab)
    if not query:
        return ui["s_ask"]
    if not hits:
        return ui["s_none"].format(q=query, have=", ".join(BY_ID[i]["short"] for i in have))
    out = [ui["s_head"].format(q=query)]
    seen = set()
    for r, s in hits:
        key = (r["pid"], r["year"], r["module"])
        if key in seen:
            continue
        seen.add(key)
        out.append(f"• {r['module']} - {BY_ID[r['pid']]['title']}, {ui['year']} {r['year']}")
    return "\n".join(out)


if __name__ == "__main__":
    import sys
    from nlp import extract
    q = " ".join(sys.argv[1:]) or "software engineering year 2 modules"
    print(modules_answer(q, extract(q).progs)[0])
