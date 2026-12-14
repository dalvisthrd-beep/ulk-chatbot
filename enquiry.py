"""Guided enquiry: when someone says they (or their child / a friend) are interested in studying at ULK / UPI, the bot walks through
programme -> campus -> study mode, then gives an overview of that exact option with the NEXT INTAKE from the academic calendar and
offers the next step (documents, admission requirements, contacts). Anything that looks like a direct question leaves the flow.
"""
import re

import kb_calendar
import kb_qa
from i18n import fold

INTEREST = re.compile(
    r"interested (?:in|to)|enquir|inquir|thinking (?:of|about) (?:studying|joining|enrol|applying)|"                         # en
    r"int[ée]ress[ée]e? par|je (?:me )?renseigne|"                                                                         # fr
    r"nshishikajwe|ndashishikajwe|"                                                                                        # rw
    r"ninavutiwa|nimevutiwa|nina nia ya|"                                                                                  # sw
    r"مهتم|مهتمة|مهتمًا|مهتما")
THIRD = re.compile(
    r"my (?:daughter|son|child|children|kid|brother|sister|friend|cousin|niece|nephew)|"
    r"ma fille|mon fils|mon enfant|mes enfants|mon fr[eè]re|ma s[oœ]eur|mon ami|mon amie|"
    r"umukobwa wanjye|umuhungu wanjye|umwana wanjye|musaza wanjye|mushiki wanjye|inshuti yanjye|"
    r"binti yangu|mwanangu|mtoto wangu|kaka yangu|dada yangu|rafiki yangu|"
    r"ابنتي|ابني|طفلي|أخي|اخي|أختي|اختي|صديقي|صديقتي")
WANT = re.compile(
    r"want|wish|like|interest|study|join|enrol|enroll|apply|enquir|inquir|thinking|"
    r"veu[xt]|voudrai|souhait|intéress|interess|étudier|etudier|inscri|rejoindre|renseign|"
    r"ashaka|nshaka|ifuza|kwiga|kwiyandikisha|ashishikaje|"
    r"anataka|anapenda|anavutiwa|kusoma|kujiunga|nataka|"
    r"يريد|تريد|يرغب|ترغب|مهتم|يدرس|تدرس|الالتحاق|دراسة")
DIRECT_Q = re.compile(                                                                  # a concrete question: answer it directly instead
    r"how much|\bfees?\b|\bcost|\bprice|tuition|how long|duration|document|requirement|deadline|contact|phone|e-?mail|\bwhen\b|\bwhere\b|"
    r"combien|frais|duree|quand|\bou\b|amafaranga|\bada\b|\bbei\b|igihe|ryari|lini|wapi|muda|"
    r"رسوم|كم|متى|أين|مدة|وثائق")

UI = {
    "en": dict(intro_self="Great, I'd be happy to help you get started! 🎓", intro_other="Wonderful - I'm happy to help with this enquiry! 🎓",
               ask_campus="Which campus would you prefer: **{a}** or **{b}**?", ask_mode="And which study mode: **{a}** or **{b}**?",
               pick="Which one are you interested in: {opts}?", head="Here is a quick overview for **{p}**{where}:",
               intake="📅 **Next intake: {d}** - {t}", then="Then: {d} - {t}",
               confirm="(For this programme please confirm the exact start date with admissions.)",
               none="📅 I don't have an upcoming intake date yet - please ask admissions: info@ulk.ac.rw.",
               visit="📍 **Next step:** come to the campus **tomorrow** with these documents to complete your registration. You can call or e-mail before coming:",
               nxt="What would you like next? I can give you the **documents needed to register**, the **admission requirements** or the **contacts of the admissions office**."),
    "fr": dict(intro_self="Très bien, je vous aide volontiers à démarrer ! 🎓", intro_other="Merveilleux - je vous aide volontiers pour cette demande ! 🎓",
               ask_campus="Quel campus préférez-vous : **{a}** ou **{b}** ?", ask_mode="Et quel mode d'études : **{a}** ou **{b}** ?",
               pick="Lequel vous intéresse : {opts} ?", head="Voici un aperçu rapide pour **{p}**{where} :",
               intake="📅 **Prochaine rentrée : {d}** - {t}", then="Ensuite : {d} - {t}",
               confirm="(Pour ce programme, confirmez la date exacte auprès des admissions.)",
               none="📅 Je n'ai pas encore de date de rentrée à venir - renseignez-vous auprès des admissions : info@ulk.ac.rw.",
               visit="📍 **Prochaine étape :** venez au campus **demain** avec ces documents pour finaliser votre inscription. Vous pouvez appeler ou écrire avant de venir :",
               nxt="Que souhaitez-vous ensuite ? Je peux vous donner les **documents nécessaires à l'inscription**, les **conditions d'admission** ou les **contacts du bureau des admissions**."),
    "rw": dict(intro_self="Ni byiza, nishimiye kugufasha gutangira! 🎓", intro_other="Ni byiza - nishimiye kugufasha kuri iki kibazo! 🎓",
               ask_campus="Ni iyihe kampusi wahitamo: **{a}** cyangwa **{b}**?", ask_mode="Kandi ni ubuhe buryo bwo kwiga: **{a}** cyangwa **{b}**?",
               pick="Ni irihe rigushishikaje: {opts}?", head="Dore incamake y'amasomo ya **{p}**{where}:",
               intake="📅 **Itangira rikurikira: {d}** - {t}", then="Hanyuma: {d} - {t}",
               confirm="(Kuri aya masomo, baza ubuyobozi igihe nyacyo cyo gutangira.)",
               none="📅 Nta tariki y'itangira rikurikira mfite - baza ubuyobozi bw'abakirwa: info@ulk.ac.rw.",
               visit="📍 **Intambwe ikurikira:** uze ku kampusi **ejo** ufite ibi byangombwa kugira ngo urangize kwiyandikisha. Ushobora guhamagara cyangwa kwandika mbere yo kuza:",
               nxt="Wakwifuza iki ubu? Nshobora kuguha **ibyangombwa bisabwa mu kwiyandikisha**, **ibisabwa ngo wakirwe** cyangwa **uko wavugana n'ibiro by'abakirwa**."),
    "sw": dict(intro_self="Vizuri, nitafurahi kukusaidia kuanza! 🎓", intro_other="Safi - nafurahi kusaidia swali hili! 🎓",
               ask_campus="Unapendelea kampasi ipi: **{a}** au **{b}**?", ask_mode="Na mfumo gani wa masomo: **{a}** au **{b}**?",
               pick="Ni lipi linalokuvutia: {opts}?", head="Hapa kuna muhtasari mfupi wa **{p}**{where}:",
               intake="📅 **Udahili ujao: {d}** - {t}", then="Kisha: {d} - {t}",
               confirm="(Kwa programu hii, thibitisha tarehe kamili na udahili.)",
               none="📅 Sina tarehe ya udahili ujao bado - uliza udahili: info@ulk.ac.rw.",
               visit="📍 **Hatua inayofuata:** njoo kwenye kampasi **kesho** ukiwa na nyaraka hizi ili kukamilisha usajili. Unaweza kupiga simu au kutuma barua pepe kabla ya kuja:",
               nxt="Ungependa nini baadaye? Naweza kukupa **nyaraka za usajili**, **masharti ya kujiunga** au **mawasiliano ya ofisi ya udahili**."),
    "ar": dict(intro_self="رائع، يسعدني مساعدتك في البداية! 🎓", intro_other="رائع - يسعدني المساعدة في هذا الاستفسار! 🎓",
               ask_campus="أي حرم تفضّل: **{a}** أم **{b}**؟", ask_mode="وأي نظام دراسة: **{a}** أم **{b}**؟",
               pick="أيّها يهمك: {opts}؟", head="إليك نظرة سريعة عن **{p}**{where}:",
               intake="📅 **الدفعة القادمة: {d}** - {t}", then="ثم: {d} - {t}",
               confirm="(لهذا البرنامج يرجى تأكيد التاريخ الدقيق مع القبول.)",
               none="📅 ليس لدي موعد قادم للقبول بعد - اسأل قسم القبول: info@ulk.ac.rw.",
               visit="📍 **الخطوة التالية:** تعال إلى الحرم **غداً** مع هذه الوثائق لإكمال تسجيلك. يمكنك الاتصال أو المراسلة قبل المجيء:",
               nxt="ماذا تودّ بعد ذلك؟ يمكنني إعطاءك **وثائق التسجيل** أو **شروط القبول** أو **جهات اتصال مكتب القبول**."),
}


def _date(d, lang):
    """11 January 2027 / 11 janvier 2027 ..."""
    name = kb_qa.MONTHS[d.month][kb_qa.LANG_IDX.get(lang, 0)]
    return f"{d.day} {name.capitalize() if lang == 'en' else name} {d.year}"


def _modes(p):
    return sorted({f["mode"] for f in p["fees"]} & {"day", "evening"}, key=lambda m: m != "day")


def _campuses(p):
    return sorted({f["campus"] for f in p["fees"] if f["campus"] != "-"}, key=lambda c: (c != "Kigali", c))


def handle(text, lang, s, ent, U, programme_answer, today=None, unknown_field=False, extras=None):
    """Return (reply, intent) when the enquiry flow answers this message, else None."""
    E = UI.get(lang, UI["en"])
    t = fold(text) + " " + text.lower()
    st = s.get("enq")
    intro = ""
    if st:                                                       # a question is pending: is this its answer?
        if DIRECT_Q.search(t) or len(text.split()) > 8 or text.strip().endswith("?") and len(text.split()) > 4:
            s["enq"] = None                                      # a different, full question: leave the flow and answer it normally
            return None
        hit = _match_option(t, st["opts"]) if st["step"] == "prog" and st.get("opts") else None
        if hit:
            st["prog"] = hit
        elif st["step"] == "prog" and st.get("opts") and not ent.progs:
            s["enq"] = None
            return None
        elif st["step"] == "prog" and len(ent.progs) >= 1:
            if len(ent.progs) == 1:
                st["prog"] = ent.progs[0]["id"]
            else:
                st["opts"] = [p["id"] for p in ent.progs]
                return _pick(E, ent.progs, lang), "enquiry"
        elif st["step"] == "campus" and ent.campus:
            st["campus"] = ent.campus
        elif st["step"] == "mode" and ent.mode:
            st["mode"] = ent.mode
        else:
            s["enq"] = None                                      # something else: leave the flow, answer normally
            return None
        if ent.campus and not st.get("campus"):
            st["campus"] = ent.campus
        if ent.mode and not st.get("mode"):
            st["mode"] = ent.mode
    else:
        if not (INTEREST.search(t) or (THIRD.search(t) and WANT.search(t))) or DIRECT_Q.search(t) or (unknown_field and not ent.progs):
            return None
        st = s["enq"] = dict(step="prog", prog=None, campus=ent.campus, mode=ent.mode)
        intro = (E["intro_other"] if THIRD.search(t) else E["intro_self"]) + "\n\n"
        if len(ent.progs) == 1:
            st["prog"] = ent.progs[0]["id"]
        elif len(ent.progs) > 1:
            st["opts"] = [p["id"] for p in ent.progs]
            return intro + _pick(E, ent.progs, lang), "enquiry"
    if not st.get("prog"):
        st["step"] = "prog"
        return intro + U["ask_prog"], "enquiry"
    from kb_programmes import BY_ID
    p = BY_ID[st["prog"]]
    note = ""
    cs = _campuses(p)
    if st.get("campus") and cs and st["campus"] not in cs:
        note = U["no_avail"].format(x=U["and_"].join(cs)) + "\n"
        st["campus"] = None
    if len(cs) == 1:
        st["campus"] = cs[0]
    if len(cs) == 2 and not st.get("campus"):
        st["step"] = "campus"
        return intro + note + E["ask_campus"].format(a=cs[0], b=cs[1]), "enquiry"
    ms = _modes(p)
    if st.get("mode") and ms and st["mode"] not in ms:
        st["mode"] = None
    if len(ms) == 2 and not st.get("mode"):
        st["step"] = "mode"
        lab = U.get("labels", {})
        return intro + note + E["ask_mode"].format(a=lab.get("Day", "Day"), b=lab.get("Evening", "Evening")), "enquiry"
    # --- everything known: overview + next intake + next step
    where = [x for x in (st.get("campus"), (U.get("labels", {}).get({"day": "Day", "evening": "Evening"}.get(st.get("mode"), ""), None))) if x]
    head = E["head"].format(p=p["title"], where=f" ({', '.join(where)})" if where else "")
    body = programme_answer([p], "info", st.get("campus"), st.get("mode") if ms else None, U=U)
    body = body.split("\n", 1)[1] if body.startswith("**") and "\n" in body else body
    ints = kb_calendar.next_intakes(lang, today, 2)
    if ints:
        lines = [E["intake"].format(d=_date(ints[0][0], lang), t=ints[0][1])] + ([E["then"].format(d=_date(ints[1][0], lang), t=ints[1][1])] if len(ints) > 1 else [])
        if p["level"] in ("master", "mba"):
            lines.append(E["confirm"])
        intake = "\n".join(lines)
    else:
        intake = E["none"]
    s.update(prog=[p["id"]], campus=st.get("campus"), mode=st.get("mode"), pending=None, tag="prog_info", last="prog_info")
    s["enq"] = None
    docs, contact = extras(lang, p, st.get("campus")) if extras else ("", "")
    tail = (docs + "\n\n" if docs else "") + E["visit"] + ("\n\n" + contact if contact else "")
    return intro + note + head + "\n" + body + "\n\n" + intake + "\n\n" + tail, "enquiry_done"


_STOP = {"the", "and", "for", "bachelor", "master", "programme", "program", "diploma_"}


def _match_option(t, opts):
    """Which of the listed programmes did the user name ('advanced diploma', 'btech', 'the first one' is not handled)?"""
    from kb_programmes import BY_ID
    words = set(re.findall(r"[a-z0-9]+", t.lower()))
    flat = re.sub(r"[^a-z0-9]", "", t.lower())
    scored = []
    for i in opts:
        title = BY_ID[i]["title"].lower()
        toks = {w for w in re.findall(r"[a-z0-9]+", title) if len(w) >= 3 and w not in _STOP}
        sc = len(words & toks) + (2 if "btech" in flat and "b-tech" in title else 0) + (2 if re.search(r"\ba1\b", t.lower()) and "(a1)" in title else 0) \
            + (2 if re.search(r"\ba0\b", t.lower()) and "(a0)" in title else 0)
        scored.append((sc, i))
    scored.sort(reverse=True)
    if scored and scored[0][0] > 0 and (len(scored) == 1 or scored[0][0] > scored[1][0]):
        return scored[0][1]
    return None


def _pick(E, progs, lang):
    shorts = [p["short"] for p in progs]
    names = [p["title"] if shorts.count(p["short"]) > 1 else p["short"] for p in progs]
    return E["pick"].format(opts=", ".join(f"**{x}**" for x in names[:6]))
