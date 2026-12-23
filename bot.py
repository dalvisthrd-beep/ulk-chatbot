"""The chatbot: language detection + neural intent prediction + entity slots + dialogue context + retrieval fallback.

Languages: English, French, Kinyarwanda, Kiswahili, Arabic.
"""
import os
import pickle
import random
import difflib
import kb_qa
import enquiry
import checklist
import taught
import re
import sys

import numpy as np
from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer

import i18n
import overrides
import unknown_help
from i18n import UI, PACKS, detect, fold
from kb_intents import INTENTS, ULK_PHONE_K, ULK_PHONE_G, UPI_PHONE
import kb_advice
import llm
import kb_programmes
from kb_programmes import PROGRAMMES, BY_ID, REG_FEE, MEDICAL, RENEWAL, MASTER_MODULE
from nlp import extract, CAMPUS_WORDS as CAMPUS_WORDS_ALL, MODE_WORDS as MODE_WORDS_ALL
from kb_calendar import calendar_answer
import kb_status
from kb_courses import modules_answer, search_answer, year_of

HERE = os.path.dirname(os.path.abspath(__file__))
PROG_TAGS = {"prog_fees", "prog_duration", "prog_campus", "prog_info"}
FALLBACK_TAGS = {"out_of_scope", "fees_overview", "followup", "not_in_brochure"}
SEM_WEIGHT = float(os.environ.get("ULK_SEM_WEIGHT", "0.6"))   # share of the word2vec classifier in the blend (English)
SEM_WEIGHT_X = float(os.environ.get("ULK_SEM_WEIGHT_X", "0.2"))  # ... for FR / RW / SW / AR
SEM_MODE = os.environ.get("ULK_SEM_MODE", "arith")
LANG_REQ = [
    ("en", re.compile(r"\b(?:please |can you |could you )?(?:speak|talk|answer|reply|respond|write)(?: to me)?(?: in)? english\b|\benglish please\b|\bin english please\b|parlez(?:-moi)? (?:en )?anglais|reponds? en anglais|vuga icyongereza|ongea kiingereza|تحدث بالإنجليزية|تكلم انجليزي")),
    ("fr", re.compile(r"\b(?:please |can you |could you )?(?:speak|talk|answer|reply|respond|write)(?: to me)?(?: in)? french\b|\bfrench please\b|parlez(?:-moi)? (?:en )?fran[cç]ais|parle(?:-moi)? (?:en )?fran[cç]ais|reponds? en fran[cç]ais|en fran[cç]ais(?: s'il| svp|$)|parlez[- ]vous fran[cç]ais|parles[- ]tu fran[cç]ais|vuga igifaransa|ongea kifaransa|تحدث بالفرنسية")),
    ("rw", re.compile(r"\b(?:please |can you |could you )?(?:speak|talk|answer|reply|respond|write)(?: to me)?(?: in)? kinyarwanda\b|\bkinyarwanda please\b|parlez(?:-moi)? (?:en )?kinyarwanda|vuga ikinyarwanda|vugana nanjye mu kinyarwanda|ongea kinyarwanda|تحدث بالكينيارواندا")),
    ("sw", re.compile(r"\b(?:please |can you |could you )?(?:speak|talk|answer|reply|respond|write)(?: to me)?(?: in)? (?:kiswahili|swahili)\b|\b(?:kiswahili|swahili) please\b|parlez(?:-moi)? (?:en )?swahili|vuga igiswahili|ongea kiswahili|tafadhali kiswahili|تحدث بالسواحيلية")),
    ("ar", re.compile(r"\b(?:please |can you |could you )?(?:speak|talk|answer|reply|respond|write)(?: to me)?(?: in)? arabic\b|\barabic please\b|parlez(?:-moi)? (?:en )?arabe|vuga icyarabu|ongea kiarabu|تحدث بالعربية|تكلم عربي|بالعربية من فضلك")),
]
LANG_OK = {"en": "Sure! I'll answer in **English** from now on. 😊 What would you like to know?",
           "fr": "D'accord ! Je réponds en **français** désormais. 😊 Que voulez-vous savoir ?",
           "rw": "Sawa! Ndasubiza mu **Kinyarwanda** guhera ubu. 😊 Urifuza kumenya iki?",
           "sw": "Sawa! Nitajibu kwa **Kiswahili** kuanzia sasa. 😊 Ungependa kujua nini?",
           "ar": "حسناً! سأجيب بـ**العربية** من الآن. 😊 ماذا تريد أن تعرف؟"}
KW_FALLBACK = [
    (re.compile(r"\b(?:fees?|cost|price|tuition|frais|co[uû]t\w*|ada|gharama|amafaranga|ikiguzi)\b|رسوم|تكلفة"), "fees_overview"),
    (re.compile(r"\b(?:admission|apply|application|inscription|inscrire|admis\w*|kujiunga|kwiyandikisha|udahili|kuomba)\b|القبول|التسجيل"), "admission_general"),
    (re.compile(r"\b(?:programmes?|courses?|cours|formations?|filieres?|kozi|amasomo|programu)\b|البرامج|التخصصات"), "bachelor_list"),
    (re.compile(r"\b(?:contacts?|phone|email|e-mail|telephone|t[eé]l[eé]phone|simu|telefone|numero)\b|اتصال"), "contact"),
]
STUDY_VERB = re.compile(r"\b(?:nataka|ninataka|nipende|ningependa) (?:kusoma|kujifunza)\b|\b(?:ndashaka|nshaka|nifuza) (?:kwiga|gukora)\b|\bje (?:veux|voudrais|souhaite) (?:etudier|\u00e9tudier|faire|apprendre)\b|\bi (?:want|would like|wanna) to (?:study|do|learn)\b|أريد أن أدرس|أريد دراسة|ابغى ادرس")
SHORT_FU_TAGS = {"study_modes", "campuses", "campus_programmes", "fees_overview", "prog_info", "followup", "durations_general"}
XLMR_WEIGHT = float(os.environ.get("ULK_XLMR_WEIGHT", "0.5"))        # share of the fine-tuned transformer in the final blend
LABSE_WEIGHT = float(os.environ.get("ULK_LABSE_WEIGHT", "0.5"))      # share of the LaBSE classifier in the final blend (English)
LABSE_WEIGHT_X = float(os.environ.get("ULK_LABSE_WEIGHT_X", "0.5"))  # ... for FR / RW / SW / AR
CONF_MIN = float(os.environ.get("ULK_CONF_MIN", "0.50"))          # below this the neural net is "unsure" -> retrieval fallback
DOC_RE = re.compile(r"document|papers?\b|checklist|bring|piece|passeport|passport|ibyangombwa|impapuro|nyaraka|وثائق|مستندات|اوراق|أوراق")
REGW_RE = re.compile(r"regist|enrol|enroll|inscri|iyandikish|kujisajili|usajili|تسجيل")
STRONG_OTHER = {"course_search", "course_modules", "visa_letter", "registration_documents", "academic_calendar", "link_schoolgear", "link_attendance", "link_elearning", "links_all", "contact", "bank", "admission_ug", "admission_masters", "admission_general", "thesis_fees", "medical_insurance",
                "registration_fee", "refund", "equivalence", "schools", "school_education", "school_economics", "school_law",
                "school_social", "school_science_tech", "library", "hostels", "greeting", "thanks", "goodbye"} | kb_qa.KEEP_WITH_PROGRAMME
SMALLTALK = {"greeting", "greeting_kin", "greeting_fr", "how_are_you", "user_fine", "user_sad", "bot_name", "creator", "thanks", "goodbye",
             "compliment", "insult", "joke", "affirm", "negate", "small_talk_personal", "out_of_scope", "not_in_brochure",
             "kin_how_are_you", "capabilities", "user_bored", "chat_request", "user_hobby", "life_meaning", "study_motivation"}

_ART = r"(?:the |a |an |la |le |les |l'|du |de la |des |d'|un |une )?"
UNK_CUES = {
    "en": re.compile(r"\b(?:interested in|study|studying|studies|enrol(?:l)? in|major in|(?:master|masters|bachelor|bachelors|degree|diploma|certificate|phd|doctorate|programme|program|course|courses|department|school) (?:of|in|on|for)|fees? (?:for|of)|cost of|price of|how much (?:is|are|for) |do you (?:offer|have|teach)|is there (?:a |an )?)\s*" + _ART + r"([a-z][a-z' -]{3,})"),
    "fr": re.compile(r"(?:interesse(?:e)? par|etudier|master (?:en|de|d')|licence (?:en|de|d')|programme (?:de|en|d')|formation (?:en|de|d')|diplome (?:en|de|d')|doctorat (?:en|de|d')|inscrire (?:en|a)|frais (?:de|d'|du|pour)|prix (?:de|du)|cout (?:de|du)|combien coute)\s*" + _ART + r"([a-z][a-z' -]{3,})"),
    "rw": re.compile(r"(?:kwiga|gusoma|ishami (?:rya|ry')|porogaramu (?:ya|y')|amasomo (?:ya|y')|amafaranga (?:ya|y')|master (?:muri|mu|ya))\s*([a-z][a-z' -]{3,})"),
    "sw": re.compile(r"(?:anavutiwa na|ninavutiwa na|kusoma|shahada (?:ya|katika)|programu (?:ya|ni)|kozi (?:ya|ni)|masomo (?:ya|ni)|ada (?:ya|ni)|uzamili (?:wa|katika))\s*([a-z][a-z' -]{3,})"),
}
GENERIC_WORDS = {"students", "student", "foreigners", "foreign", "international", "nationals", "rwandans", "refugees", "applicants", "undergraduates",
                 "postgraduates", "this", "that", "year", "years", "semester", "term", "registration", "tuition", "fees", "ulk", "upi", "campus", "university",
                 "polytechnic", "institute", "please", "kind", "which", "what", "when", "where", "there", "these", "those", "about", "with", "from", "here"}
FILLER_WORDS = {"master", "masters", "bachelor", "bachelors", "degree", "diploma", "certificate", "programme", "program", "course", "courses", "department",
                "school", "phd", "doctorate", "mba", "advanced", "technology", "licence", "formation", "doctorat", "diplome", "master"}
UNK_EXCLUDED = {"course_search", "course_modules", "academic_calendar", "link_schoolgear", "link_attendance", "link_elearning", "links_all", "greeting",
                "thanks", "goodbye", "bank", "contact", "visa_letter", "registration_documents", "equivalence", "phd_programme", "social_media",
                "online_resources", "intl_students", "hostels", "library", "creator", "bot_name", "joke", "user_hobby", "life_meaning"} | set(kb_qa.NEW_TAGS) | {"language", "founded"}
UNK_ELIGIBLE = {"admission_general", "admission_ug", "admission_masters", "bachelor_list", "masters_list", "fees_overview", "durations_general",
                "campus_programmes", "fee_extremes", "not_in_brochure", "out_of_scope", "study_modes", "school_education", "school_economics",
                "school_law", "school_social", "school_science_tech", "schools", "upi_programmes", "upi_departments", "fees_same_international"}

# references to "the programme we were just talking about" (en / fr / rw / sw / ar)
PRON_RE = re.compile(r"\b(that one|this one|that programme|that program|that course|that degree|the same one|the same|it|its|them|"
                     r"celui ci|celui la|cette formation|ce programme|ce cours|il|elle|y|"
                     r"iryo somo|iyo gahunda|ryo|iryo|ico|"
                     r"huyo|hiyo|hilo|ile|ule|huo|"
                     r"هذا البرنامج|ذلك البرنامج|هذه|ذلك|هو|له)\b")
MOD_RE = re.compile(r"\b(modules?|courses?|subjects?|units?|syllabus|curriculum|cours|matieres?|programme de cours|amasomo|isomo|masomo|somo|مواد|مقررات)\b")

# keyword cues (applied to accent-folded text) used to pick the programme sub-intent when a programme is named
FEE_RE = re.compile(
    r"\b(fee|fees|tuition|cost|costs|price|pay|how much|expensive|cheap|charge|charges|amount|afford|"            # en
    r"frais|cout|coute|prix|tarif|scolarite|payer|paie|paye|combien (coute|cout|je|dois)|"                         # fr
    r"amafaranga|angahe|igura|bigura|ikiguzi|nishyura|kwishyura|ibiciro|"                                            # rw
    r"ada|gharama|bei|kiasi|nalipa|kulipa|inagharimu|"                                                              # sw
    r"رسوم|تكلفه|سعر|ادفع|تكاليف|اسعار|تكلف)\b")
DUR_RE = re.compile(
    r"\b(how long|duration|how many years|years|length|take|takes|"
    r"duree|combien d annees|annees|combien de temps|"
    r"igihe|imyaka|imara|umwaka|muda|miaka|inachukua|mwaka|"
    r"مده|سنوات|تستغرق|كم سنه|سنه)\b")
CAMP_RE = re.compile(
    r"\b(where|which campus|available|offered|located|location|campus|"
    r"ou|disponible|enseigne|"
    r"iboneka|kampusi|yigishirizwa|iherereye|ihari|"
    r"inapatikana|kampasi|wapi|inatolewa|"
    r"متاح|حرم|اين|يقدم|تدرس)\b")


def n(x):
    return f"{x:,}"


# ------------------------------------------------------------------ programme answer builders (localised)
def fee_lines(p, campus, mode, U):
    lab = lambda x: U["labels"].get(x, x)
    dur = U["dur"].get(p["duration"], p["duration"])
    if p["modules"]:
        return [U["modules_line"].format(mod=n(MASTER_MODULE), n=p["modules"], tot=n(p["modules"] * MASTER_MODULE), dur=dur)]
    ents = p["fees"]
    if campus:
        ents = [e for e in ents if e["campus"] in (campus, "-")]
        if not ents:
            return [U["not_listed"].format(campus=campus, known=", ".join(campuses_of(p)))]
    if mode:
        f = [e for e in ents if e["mode"] in (mode, "all")]
        if mode == "holiday":
            f = [e for e in ents if e["mode"] == "all" and "Holidays" in e["label"]]
        if not f:
            return [U["no_mode"].format(mode=mode, avail=", ".join(sorted({lab(e["label"]) for e in ents})))]
        ents = f
    lines = []
    for e in ents:
        c = "" if e["campus"] == "-" else f"{e['campus']}, "
        if e["unit"] == "programme":
            lines.append(f"– {c}{lab(e['label'])}: {n(e['amount'])} Rwf {U['whole']}")
        else:
            lines.append(f"– {c}{lab(e['label'])}: {n(e['amount'])} Rwf {U['per_year']}")
    return lines


def campuses_of(p):
    return sorted({e["campus"] for e in p["fees"] if e["campus"] != "-"}, key=lambda c: (c != "Kigali", c))


def block_text(p, kind, campus, mode, U):
    L = []
    dur = U["dur"].get(p["duration"], p["duration"])
    thesis = lambda: U["thesis"].format(amt=n(p["thesis"]))
    if kind == "fees":
        L.append(U["tuition"])
        L += fee_lines(p, campus, mode, U)
        if p["thesis"]:
            L.append(thesis())
    elif kind == "duration":
        L.append(U["duration"].format(d=dur))
    elif kind == "campus":
        cs = campuses_of(p)
        if cs:
            if campus:
                L.append(U["yes_avail"].format(c=campus) if campus in cs else U["no_avail"].format(x=U["and_"].join(cs)))
            else:
                L.append(U["offered_both"].format(a=cs[0], b=cs[1]) if len(cs) == 2 else U["offered_only"].format(a=cs[0]))
        else:
            L.append(U["no_campus"])
    else:  # info
        L.append(U["level"].format(x=p["family"]))
        L.append(U["school"].format(x=p["school"]))
        L.append(U["duration"].format(d=dur))
        cs = campuses_of(p)
        if cs:
            L.append(U["campus_line"].format(x=U["and_"].join(cs) if len(cs) == 2 else U["only"].format(c=cs[0])))
        L.append(U["tuition"])
        L += fee_lines(p, campus, mode, U)
        if p["thesis"]:
            L.append(thesis())
    if p["note"] and kind in ("info", "fees"):
        L.append(U["note"].format(x=U["notes"].get(p["note"], p["note"])))
    return "\n".join(L)


def programme_answer(progs, kind, campus=None, mode=None, hint=None, U=None):
    U = U or UI["en"]
    blocks = {}
    for p in progs:
        blocks.setdefault(block_text(p, kind, campus, mode, U), []).append(p)
    parts = []
    for text, ps in blocks.items():
        if len(ps) == 1:
            head = f"**{ps[0]['title']}**"
        else:
            fams = list(dict.fromkeys(p["family"] for p in ps))
            head = f"**{', '.join(p['short'] for p in ps)}** ({' / '.join(fams)})"
        parts.append(head + "\n" + text)
    out = "\n\n".join(parts)
    if kind in ("fees", "info"):
        out += "\n\n" + U["reg"].format(r=n(REG_FEE))
        if any(p["modules"] for p in progs):
            out += U["renew"].format(r=n(RENEWAL))
        out += U["intl"].format(m=n(MEDICAL))
    if hint:
        out += "\n\n" + U["hint"].format(x=hint)
    return out


# ------------------------------------------------------------------ other dynamic handlers (localised)
def contact_answer(ent, U):
    k = (f"**{U['kigali_h']}** - {U['pobox']} 2280 Kigali\n• {U['phones']}: {ULK_PHONE_K}\n• {U['email']}: info@ulk.ac.rw / dakigali@ulk.ac.rw\n• {U['website']}: www.ulk.ac.rw")
    g = (f"**{U['gisenyi_h']}** - {U['pobox']} 243 Gisenyi\n• {U['phones']}: {ULK_PHONE_G}\n• {U['email']}: info.gisenyi@ulk.ac.rw / dvca-gisenyi@ulk.ac.rw\n• {U['website']}: www.ulk.ac.rw")
    u = (f"**{U['upi_h']}**\n• {U['phones']}: {UPI_PHONE}\n• {U['email']}: polytechnic.institute@ulk.ac.rw\n• {U['website']}: www.ulkpolytechnic.ac.rw")
    if ent.inst == "upi":
        return u
    if ent.campus == "Gisenyi":
        return g
    if ent.campus == "Kigali":
        return k
    return "📞 " + "\n\n".join([k, g, u])


def bank_answer(ent, U):
    k = (f"**{U['bank_k']}**\n• BK/Kigali: 00040-00201556-23\n• I&M Bank: 20014031001\n• Unguka Bank Ltd: 10100460240010\n• Equity Bank: 4012211287137")
    g = (f"**{U['bank_g']}**\n• BK: 000530066946623\n• I&M Bank: 20014031002\n• Unguka Bank Ltd: 30400466900014\n• Equity Bank: 4006211289277")
    note = "\n\n" + U["bank_note"]
    if ent.inst == "upi":
        return (f"🏦 **{U['bank_upi']}**\n• BK/Kigali: 00040-00201556-23\n• I&M Bank: 20014031001\n• Unguka Bank Ltd: 10100460240010\n"
                "• Equity Bank: 4012211287137" + note)
    if ent.campus == "Kigali":
        return "🏦 " + k + note
    if ent.campus == "Gisenyi":
        return "🏦 " + g + note
    return f"🏦 {U['bank_all']}\n\n" + k + "\n\n" + g + note


def campus_programmes_answer(ent, U):
    cams = [ent.campus] if ent.campus else ["Kigali", "Gisenyi"]
    out = []
    for c in cams:
        by_school = {}
        for p in PROGRAMMES:
            if p["inst"] == "ulk" and p["level"] == "bachelor" and c in campuses_of(p):
                by_school.setdefault(p["school"].split(" - ")[0], []).append(p["short"])
        lines = [f"**{U['cp_head'].format(c=c)}**"]
        for s, names in by_school.items():
            lines.append(f"• {s}: " + "; ".join(names))
        out.append("\n".join(lines))
    out.append(U["cp_note"])
    return "\n\n".join(out)


def fee_extremes_answer(text, ent, U):
    rows = []
    for p in PROGRAMMES:
        if p["modules"]:
            continue
        for e in p["fees"]:
            if ent.campus and e["campus"] not in (ent.campus, "-"):
                continue
            if ent.mode and e["mode"] not in (ent.mode, "all"):
                continue
            rows.append((e["amount"], p, e))
    if not rows:
        return U["no_fees"]
    annual = [r for r in rows if r[2]["unit"] == "year"]
    lo, hi = min(r[0] for r in annual), max(r[0] for r in annual)
    lab = lambda x: U["labels"].get(x, x)

    def describe(val, pool):
        g = {}
        for a, p, e in pool:
            if a == val:
                g.setdefault((e["campus"], e["label"]), []).append(p["short"])
        return "; ".join(f"{', '.join(dict.fromkeys(v))} ({'' if k[0] == '-' else k[0] + ', '}{lab(k[1])})" for k, v in g.items())

    t = fold(text)
    want_lo = bool(re.search(r"cheap|lowest|affordable|least|low|moins cher|abordable|plus bas|make cyane|ahendutse|nafuu|chini|ارخص|اقل|معقول", t))
    want_hi = bool(re.search(r"expensive|highest|most|costly|plus cher|plus eleve|ahenze|menshi|ghali|juu|اغلي|اعلي|اكثر", t))
    if not want_lo and not want_hi:
        want_lo = want_hi = True
    scope = (U["ex_scope"].format(c=ent.campus) if ent.campus else "") + (f" ({ent.mode})" if ent.mode else "")
    out = [U["ex_based"].format(scope=scope)]
    if want_lo:
        out.append(f"• **{U['lowest']}:** {n(lo)} {U['rwf_year']} - {describe(lo, annual)}")
    if want_hi:
        out.append(f"• **{U['highest']}:** {n(hi)} {U['rwf_year']} - {describe(hi, annual)}")
        bt = [r for r in rows if r[2]["unit"] == "programme"]
        if bt:
            out.append("• " + U["bt"].format(a=n(bt[0][0])))
    out.append(U["ex_masters"])
    return "\n".join(out)


HANDLERS = {"contact": lambda t, e, U: contact_answer(e, U), "bank": lambda t, e, U: bank_answer(e, U),
            "campus_programmes": lambda t, e, U: campus_programmes_answer(e, U), "fee_extremes": fee_extremes_answer}

KIND = {"prog_fees": "fees", "prog_duration": "duration", "prog_campus": "campus", "prog_info": "info"}


# ------------------------------------------------------------------ the bot
ALSO = {"en": "Also offered:", "fr": "Aussi proposé :", "rw": "Hari kandi:", "sw": "Pia zinatolewa:", "ar": "متاح أيضاً:"}

UPI_ADM = {
    "fr": "UPI : frais d'inscription 45 000 Rwf ; les frais de scolarité sont les mêmes pour les étudiants nationaux et internationaux ; assurance maladie 80 000 Rwf (obligatoire pour les étudiants internationaux). Aucune liste de documents n'est publiée - veuillez contacter polytechnic.institute@ulk.ac.rw ou {phone}.",
    "rw": "UPI: amafaranga yo kwiyandikisha 45,000 Rwf; amafaranga y'ishuri ni amwe ku banyarwanda no ku banyamahanga; ubwishingizi bw'ubuzima 80,000 Rwf (busabwa abanyamahanga). Nta rutonde rw'ibyangombwa rwatangajwe - nyamuneka vugana na polytechnic.institute@ulk.ac.rw cyangwa {phone}.",
    "sw": "UPI: ada ya usajili 45,000 Rwf; ada ya masomo ni sawa kwa wanafunzi wa ndani na wa kimataifa; bima ya afya 80,000 Rwf (inahitajika kwa wanafunzi wa kimataifa). Orodha ya nyaraka haijatolewa - tafadhali wasiliana na polytechnic.institute@ulk.ac.rw au {phone}.",
    "ar": "UPI: رسوم التسجيل 45,000 Rwf؛ الرسوم الدراسية نفسها للطلاب المحليين والدوليين؛ التأمين الصحي 80,000 Rwf (إلزامي للطلاب الدوليين). لا توجد قائمة وثائق منشورة - يرجى التواصل عبر polytechnic.institute@ulk.ac.rw أو {phone}.",
}


class ChatBot:
    def __init__(self, model_path=None, seed=None):
        path = model_path or os.path.join(HERE, "model.pkl")
        if not os.path.exists(path):
            raise FileNotFoundError("model.pkl not found - run:  python train.py")
        with open(path, "rb") as f:
            m = pickle.load(f)
        self.models = {"en": m["en"], "x": m["x"]}
        for mm in self.models.values():                    # weights may be stored as float16 to keep the file small
            mm["clf"].coefs_ = [w.astype(np.float32) for w in mm["clf"].coefs_]
        self.sem = None                                   # semantic layer (word2vec); optional
        sp = os.path.join(HERE, "w2v_model.pkl")
        if os.path.exists(sp) and not os.environ.get("ULK_NO_SEMANTIC"):
            with open(sp, "rb") as f:
                self.sem = pickle.load(f)
        self.lab = None                                   # LaBSE multilingual layer; optional
        self.labm = None
        lp = os.path.join(HERE, "labse_model.pkl")
        if os.path.exists(lp) and not os.environ.get("ULK_NO_LABSE"):
            import labse
            enc = labse.get(log=print)
            if enc is not None:
                with open(lp, "rb") as f:
                    self.labm, self.lab = pickle.load(f), enc
        import transformer_intent
        self.tr = transformer_intent.load(log=print)       # fine-tuned multilingual transformer; optional
        self._build_known()
        self.lid = m["lid"]
        self.rng = random.Random(seed)
        self.intents = {i["tag"]: i for i in INTENTS}
        self._build_retrieval()

    # ---- "do I understand these words at all?"  (gibberish and unknown-programme detection)
    def _build_known(self):
        known = set()
        for k in ("en", "x"):
            known |= {w for w in self.models[k]["vw"].vocabulary_ if " " not in w}
        if self.sem is not None:
            known |= set(self.sem["w2v"].vocab)
        known |= set(CAMPUS_WORDS_ALL) | set(MODE_WORDS_ALL)
        known |= {t for p in PROGRAMMES for al in p["aliases"] for t in al}
        self._known = known
        self._known_list = sorted(known)

    def _is_known(self, tok):
        if tok in self._known or fold(tok) in self._known:
            return True
        if len(tok) >= 5 and tok.isascii():
            m = difflib.get_close_matches(tok, self._known_list, n=1, cutoff=0.84)   # typo of a known word
            return bool(m and m[0][0] == tok[0])
        return False

    def gibberish(self, text):
        """True when nothing in the text looks like a word the bot knows (keyboard mashing, random letters)."""
        toks = re.findall(r"[^\W\d_]{2,}", text.lower())
        if not toks:
            return len(text.strip()) > 0 and not re.search(r"\d", text)
        good = [t for t in toks if not unknown_help.is_junk_token(t) and self._is_known(t)]
        return not good

    def unknown_terms(self, text, lang):
        """Unknown field of study named in the question (e.g. 'astrology' in 'how much is the master of astrology').
        Only words that directly follow a study cue are considered, so ordinary words missing from the vocabulary never trigger it."""
        cues = UNK_CUES.get(lang)
        if not cues:
            return []
        low = text.lower()
        t = fold(text).lower() if lang != "en" else low
        shown = {fold(w): w for w in re.findall(r"[^\W\d_]{4,}", low)}       # show the user's own spelling (médecine, not medecine)
        for m in cues.finditer(t):
            words = [w for w in re.findall(r"[^\W\d_]{4,}", m.group(1)) if w not in FILLER_WORDS][:2]
            if not words or not words[0].isascii():
                continue
            terms = [w for w in words if w.isascii() and w not in GENERIC_WORDS and not unknown_help.is_junk_token(w) and not self._is_known(w)]
            if terms and not self._is_known(words[0]):
                return [shown.get(w, w) for w in terms]
        return []

    # ---- retrieval fallback over every factual answer in the knowledge base (one index per language)
    def _chunks(self, lang):
        out = []
        if lang == "en":
            for it in INTENTS:
                if it["tag"] in SMALLTALK:
                    continue
                a = it["answer"]
                out += list(a.values()) if isinstance(a, dict) else (a if isinstance(a, list) else ([a] if a else []))
        else:
            for tag, a in PACKS[lang].ANSWERS.items():
                if tag not in SMALLTALK:
                    out += a if isinstance(a, list) else [a]
        return out

    def _build_retrieval(self):
        self.rindex = {}
        self.rembed = {}
        self.lembed = {}
        for lang in i18n.LANGS:
            chunks = self._chunks(lang)
            if lang == "en":
                v = TfidfVectorizer(stop_words="english", sublinear_tf=True, ngram_range=(1, 2))
            else:
                v = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True)
            self.rindex[lang] = (chunks, v, v.fit_transform([fold(c) if lang != "en" else c for c in chunks]))
            if self.sem is not None:
                self.rembed[lang] = self.sem["w2v"].embed_many(chunks)
            if self.lab is not None:
                self.lembed[lang] = self.lab.embed_many(chunks)
        if self.lab is not None:
            self.lab.save()

    def retrieve(self, text, lang):
        """Best-matching brochure chunk: TF-IDF keyword match re-ranked with word2vec meaning similarity."""
        chunks, v, m = self.rindex[lang]
        q = v.transform([fold(text) if lang != "en" else text])
        sims = (m @ q.T).toarray().ravel()
        lem = self.lembed.get(lang)
        if lem is not None:                      # LaBSE: meaning similarity works across languages
            se = lem @ self.lab.embed(text)
            score = sims + 1.0 * np.clip(se - 0.30, 0, None)
            i = int(score.argmax())
            return chunks[i], float(max(sims[i], 1.3 * (se[i] - 0.30)))   # the answer gate accepts a clear meaning match too
        emb = self.rembed.get(lang)
        if emb is not None:
            qe = self.sem["w2v"].embed(text)
            if qe.any():
                se = emb @ qe
                score = sims + 0.5 * np.clip(se - 0.2, 0, None)
                i = int(score.argmax())          # meaning only re-ranks; the keyword score still decides whether to answer
                return chunks[i], float(sims[i])
        i = int(sims.argmax())
        return chunks[i], float(sims[i])

    def predict(self, delex, lang="en", raw=None):
        """Neural intent probabilities (TF-IDF MLP), blended with the word2vec sentence-embedding classifier."""
        key = "en" if lang == "en" else "x"
        m = self.models[key]
        F = hstack([m["vw"].transform([delex]), m["vc"].transform([delex])]).tocsr()
        p = m["clf"].predict_proba(F)[0]
        classes = m["clf"].classes_
        if self.sem is not None:
            e = self.sem["w2v"].embed(delex)
            if e.any():
                sc = self.sem[key]
                ps = sc.predict_proba(e[None, :])[0]
                SW = SEM_WEIGHT if key == "en" else SEM_WEIGHT_X
                if list(sc.classes_) == list(classes):
                    if SEM_MODE == "geo":     # product of experts: both models must agree
                        q = np.power(p + 1e-6, 1 - SW) * np.power(ps + 1e-6, SW)
                        p = q / q.sum()
                    else:
                        p = (1 - SW) * p + SW * ps
        if self.lab is not None and raw:
            lc = self.labm[key]
            if list(lc.classes_) == list(classes):
                pl = lc.predict_proba(self.lab.embed(raw)[None, :])[0]
                LW = LABSE_WEIGHT if key == "en" else LABSE_WEIGHT_X
                p = (1 - LW) * p + LW * pl
        if self.tr is not None and raw:
            pt = self.tr.proba(raw)
            v = np.array([pt.get(c, 0.0) for c in classes], dtype=float)
            if v.sum() > 0:
                p = (1 - XLMR_WEIGHT) * p + XLMR_WEIGHT * (v / v.sum())
        order = np.argsort(-p)
        return [(classes[i], float(p[i])) for i in order[:3]]

    def identify(self, text, session_lang=None):
        """Language identification: Arabic by script, otherwise a char n-gram classifier; short/unclear text keeps the session language."""
        if len(re.findall(r"[\u0621-\u063F\u0641-\u064A]", text)) >= 2:
            return "ar"
        p = self.lid["lr"].predict_proba(self.lid["v"].transform([fold(text)]))[0]
        i = int(p.argmax())
        lang, conf = self.lid["lr"].classes_[i], float(p[i])
        lex = detect(text, None)                     # function-word lexicon as a second opinion
        if lang == "en" and lex != "en":
            return lex                               # e.g. "Merci infiniment": no English words, clear French word
        if conf >= 0.55:
            return lang
        return detect(text, session_lang)

    @staticmethod
    def new_session():
        return {"prog": [], "tag": None, "campus": None, "mode": None, "pending": None, "lang": None}

    def _static(self, tag, lang, inst):
        """Answer text for an intent in the requested language (falls back to English when not translated)."""
        ov = overrides.get(tag, lang)                    # answers edited on the admin page win
        if ov:
            return ov
        if tag == "admission_ug" and inst == "upi" and lang in UPI_ADM:        # UPI has no ULK-style checklist: say so in the user's language
            return UPI_ADM[lang].format(phone=UPI_PHONE.split(" / ")[0])
        if lang != "en":
            a = PACKS[lang].ANSWERS.get(tag)
            if a is not None:
                return self.rng.choice(a) if isinstance(a, list) else a
        a = self.intents[tag]["answer"]
        if isinstance(a, dict):
            return a.get(inst) or a.get("default") or a.get("both") or next(iter(a.values()))
        if isinstance(a, list):
            return self.rng.choice(a)
        return a

    def _enq_extras(self, lang, p, campus):
        """What a new student needs to register + the contacts of the campus (used at the end of the guided enquiry)."""
        tag = "admission_masters" if p["level"] in ("master", "mba") else "admission_ug" if p["inst"] == "upi" else "registration_documents"
        docs = self._static(tag, lang, p["inst"])
        from nlp import Ent
        if p["inst"] == "ulk" and not campus:                       # Master's / MBA: no campus assigned -> both ULK campuses (not UPI)
            return docs, contact_answer(Ent(campus="Kigali"), UI[lang]) + "\n\n" + contact_answer(Ent(campus="Gisenyi"), UI[lang])
        return docs, contact_answer(Ent(campus=campus, inst=p["inst"]), UI[lang])

    def _low_confidence(self, text, lang, meta, U):
        """The network is unsure: look for a brochure fact that matches, otherwise admit it (and offer a person)."""
        chunk, sim = self.retrieve(text, lang)
        meta.update(fallback="retrieval", similarity=round(sim, 3))
        if sim >= (0.30 if lang == "en" else 0.45):
            return U["found"] + "\n\n" + chunk, meta
        meta["human"] = True
        if self.gibberish(text):
            meta["reason"] = "not understood"
            return unknown_help.gibberish_answer(lang), meta
        return U["unknown"], meta

    def _qa_answer(self, tag, text, ent, lang, s, U):
        """Builders for the intents learned from the Q&A dataset. Returns text, (routed_tag,) or None."""
        Q = kb_qa.UI.get(lang, kb_qa.UI["en"])
        progs = ent.progs or ([BY_ID[i] for i in s["prog"]] if s.get("prog") else [])
        if tag == "prog_school":
            if not progs:
                return Q["ask_prog"]
            inst = {"ulk": "ULK", "upi": "UPI"}
            return "\n".join(Q["school"].format(p=p["title"], s=p["school"], inst=inst.get(p["inst"], p["inst"])) for p in progs[:3])
        if tag == "prog_apply":
            if not progs:
                return Q["ask_prog"]
            if len(ent.progs) > 1 and len({p["id"] for p in ent.progs}) > 1:      # a field name that fits several programmes: ask which one
                s["pending"] = "prog_apply"
                return Q["which"].format(opts="; ".join("**%s**" % p["title"] for p in ent.progs))
            s["pending"] = None
            p = progs[0]
            lv = p["level"]
            key = "admission_masters" if lv in ("master", "mba") else "admission_ug" if lv == "bachelor" else "admission_general"
            return Q["apply_head"].format(p=p["title"]) + "\n\n" + self._static(key, lang, p["inst"])
        if tag == "prog_nodata":
            return self._static("not_in_brochure", lang, ent.inst)
        if tag == "office_info":
            return kb_qa.office_answer(text, lang, ent, s)
        if tag == "office_policy":
            reply, route = kb_qa.policy_answer(text, lang, self, s, ent)
            if route:
                return (route,)
            if reply:
                return reply
            return kb_qa.office_answer(text, lang, ent, s)
        if tag == "applicant_country":
            lv = kb_qa.level_of(text)
            key = {"phd": "phd_programme", "master": "admission_masters"}.get(lv, "admission_ug")
            return self._static(key, lang, None) + "\n\n" + Q["foreign"] + "\n\n" + self._static("equivalence", lang, None)
        return None

    def respond(self, text, session=None, hint=None):
        """Return (reply_text, meta). `session` keeps context across turns. Programmes added on the admin page are picked up here."""
        if kb_programmes.refresh() or not hasattr(self, "_cp_synced"):
            self._cp_synced = True
            self._known = getattr(self, "_known", None) or set()
            if self._known:
                self._known |= {t for p in PROGRAMMES for al in p["aliases"] for t in al}
                self._known_list = sorted(self._known)
        reply, meta = self._respond(text, session, hint)
        reply = self._with_custom(reply, meta)
        if isinstance(reply, str) and str(meta.get("intent")) == "prog_info" and session and len(session.get("prog") or []) == 1:
            rel = kb_advice.related_line(session["prog"][0], meta.get("lang", "en"))      # a plain programme answer also names the nearby programmes
            if rel:
                reply += "\n\n" + rel
        reply = llm.polish(text, reply, meta)                   # optional: Groq rephrases the verified answer (falls back to it on any doubt)
        return reply, meta

    def _with_custom(self, reply, meta):
        """Lists of programmes (ULK bachelors, masters, UPI) also name the programmes the admin added."""
        tag = str(meta.get("intent", "")).split(":")[-1]
        if not isinstance(reply, str) or not any(p.get("custom") for p in PROGRAMMES):
            return reply
        if tag in ("bachelor_list", "schools") or tag.startswith("school_"):
            sel = lambda p: p["inst"] == "ulk" and p["level"] == "bachelor"
        elif tag == "masters_list":
            sel = lambda p: p["inst"] == "ulk" and p["level"] in ("master", "mba", "phd")
        elif tag == "upi_programmes":
            sel = lambda p: p["inst"] == "upi"
        else:
            return reply
        names = [p["title"] for p in PROGRAMMES if p.get("custom") and sel(p)]
        if not names:
            return reply
        lang = meta.get("lang", "en")
        return reply + "\n\n➕ " + ALSO.get(lang, ALSO["en"]) + " " + "; ".join(names)

    def _respond(self, text, session=None, hint=None):
        s = session if session is not None else self.new_session()
        text = (text or "").strip()
        lang = self.identify(text, s.get("lang")) if text else (s.get("lang") or "en")
        if (s.get("enq") or s.get("chk") or s.get("pending")) and len(text.split()) <= 3 and s.get("lang"):   # one-word answers inside the guided enquiry keep the conversation's language
            lang = s["lang"]
        s["lang"] = lang
        U = UI[lang]
        if not text:
            return U["empty"], {"intent": "empty", "confidence": 1.0, "lang": lang}
        for lg, rx in LANG_REQ:                      # "speak French", "parlez anglais" ... explicit language switch
            if rx.search(text.lower()) and len(text.split()) <= 8:
                s["lang"] = lg
                return LANG_OK[lg], {"intent": "language_switch", "confidence": 1.0, "lang": lg}
        ent = extract(text)
        top = self.predict(ent.delex, lang, raw=text)
        tag, conf = top[0]
        if (tag in ("greeting", "thanks", "goodbye", "affirm") or (tag == "out_of_scope" and kb_qa.GREET_START.match(text))) and len(text.split()) >= 4:
            rest = re.sub(r"^\s*(?:hello|hi|hey|bonjour|bonsoir|salut|muraho|mwiriwe|habari|jambo|salam|marhaba|مرحبا|السلام عليكم)\b[\s,!.:-]*", "", text, flags=re.I)
            if rest and rest != text and len(rest.split()) >= 2:          # "hello, je veux savoir les frais": answer the question, not only the greeting
                t2 = self.predict(extract(rest).delex, lang, raw=rest)
                low = rest.lower()
                kw = next((kt for rx, kt in KW_FALLBACK if rx.search(low)), None)
                good = t2 and t2[0][0] not in SMALLTALK
                if good and (t2[0][1] >= 0.6 or (t2[0][1] >= 0.3 and not kw)):
                    tag, conf = t2[0]
                elif kw:                                                # weak guess on the rest: a clear keyword decides
                    tag, conf = (("prog_fees" if kw == "fees_overview" else kw) if extract(rest).progs else kw), 0.7
        if tag in ("school_science_tech", "school_law", "school_education", "study_motivation", "followup") and extract(text).progs \
                and STUDY_VERB.search(text.lower()):
            tag, conf = "prog_info", max(conf, 0.7)                    # "nataka kusoma sheria" -> information on that programme
        meta = {"intent": tag, "confidence": round(conf, 3), "lang": lang, "delex": ent.delex,
                "top3": [(a, round(b, 3)) for a, b in top]}

        # --- answers taught by the administrator (taught_answers.csv): immediate, no retraining
        if not (s.get("enq") or s.get("chk")) and not s.get("pending"):
            sim, ans, _q = taught.match(text, lang)
            if ans and (sim >= taught.SURE or (sim >= taught.MAYBE and (conf < CONF_MIN or tag in ("out_of_scope", "not_in_brochure", "followup")))):
                meta.update(intent="taught", confidence=round(sim, 3))
                return ans, meta

        # --- personalised document checklist (level + where the certificate is from)
        chk = checklist.handle(text, lang, s, ent)
        if chk:
            meta["intent"] = chk[1]
            return chk[0], meta

        # --- guided enquiry ("I'm interested in X", "my daughter wants to study Y"): programme -> campus -> mode -> overview + next intake
        enq = enquiry.handle(text, lang, s, ent, U, programme_answer, extras=self._enq_extras, unknown_field=(not ent.progs and not s.get("enq") and bool(self.unknown_terms(text, lang))))
        if enq:
            meta["intent"] = enq[1]
            return enq[0], meta

        adv = kb_advice.advice(text, lang)                         # "I have a bac in economics, which department?" -> closest programme + related ones
        if adv:
            meta["intent"] = "advice"
            return adv, meta

        # greetings in Kinyarwanda / French have their own legacy tags
        if tag in ("greeting_kin", "greeting_fr", "kin_how_are_you") and lang == "en":
            return self.intents[tag]["answer"], meta
        if tag in ("greeting_kin", "greeting_fr", "kin_how_are_you"):
            tag = "greeting" if tag != "kin_how_are_you" else "how_are_you"
            meta["intent"] = tag


        # --- a suggestion button carries the intent it stands for (language independent)
        if hint and hint in self.intents or hint in ("prog_fees", "prog_duration", "prog_campus", "course_modules"):
            if hint in ("prog_fees", "prog_duration", "prog_campus", "course_modules"):
                if not ent.progs and s.get("prog"):
                    ent.progs = [BY_ID[i] for i in s["prog"]]
                    tag, conf = hint, 1.0
                    meta["hint"] = True
            elif not ent.progs:
                tag, conf = hint, 1.0
                meta["hint"] = True

        # --- conversation memory: "and the fees for that one?", "how long is it?", "what modules does it have?"
        prev_last = s.get("last")
        if not ent.progs and s.get("prog") and not s.get("pending"):
            t0 = fold(text)
            ref = PRON_RE.search(t0 + " " + text.lower())
            kind = ("prog_fees" if FEE_RE.search(t0) else "prog_duration" if DUR_RE.search(t0) else
                    "prog_campus" if CAMP_RE.search(t0) else "course_modules" if MOD_RE.search(t0 + " " + text.lower()) else
                    "prog_campus" if (ref and (ent.campus or ent.mode)) else None)
            if kind and (ref or tag in PROG_TAGS or tag in ("followup", "course_modules", "fee_extremes", "fees_overview", "thesis_fees")) and (tag not in STRONG_OTHER - {"course_modules"} or (ref and (ent.campus or ent.mode) and kind == "prog_campus")) \
                    and len(text.split()) <= 9:
                ent.progs = [BY_ID[i] for i in s["prog"]]
                tag, conf = kind, 1.0
                meta["memory"] = True

        # --- the modules question was waiting for a programme name
        if s.get("mod_wait") and ent.progs:
            tag, conf = "course_modules", 1.0
        # --- "and year 3?" after a modules answer
        elif (s.get("mod_prog") and year_of(text) and not ent.progs and tag in ("followup", "course_modules")):
            tag, conf = "course_modules", 1.0
            ent.progs = [BY_ID[i] for i in s["mod_prog"]]
        # --- a pending "which programme?" question gets answered by a programme name
        pending = s.get("pending")
        if (not pending and not ent.progs and kb_qa.APPLY_WORD.search(fold(text)) and tag in kb_qa.APPLY_TAGS
                and not kb_qa.APPLY_NOT.search(fold(text))):
            ent.progs = kb_qa.field_group(fold(text))        # "I want to apply for business": show the available programmes of that field
        if pending and ent.progs:
            tag, conf = pending, 1.0
        elif pending and conf >= 0.6 and tag not in PROG_TAGS and tag != "followup":
            s["pending"] = None
        elif (not pending and len(ent.progs) == 1 and tag == "admission_general" and kb_qa.APPLY_WORD.search(fold(text))
              and not kb_qa.APPLY_NOT.search(fold(text))):
            tag, conf = "prog_apply", 1.0                       # "I want to apply for nursing": one programme named -> how to apply for that programme
        elif (not pending and len({p["id"] for p in ent.progs}) > 1 and kb_qa.APPLY_WORD.search(fold(text))
              and tag in kb_qa.APPLY_TAGS and not kb_qa.APPLY_NOT.search(fold(text))):
            tag, conf = "prog_apply", 1.0                       # "I want to apply for computer science": a field with several programmes -> ask which one
        if not ent.progs and tag not in set(kb_qa.NEW_TAGS) - {"prog_school", "prog_apply", "prog_nodata"} and tag not in SMALLTALK:
            unv = kb_qa.unverified_programme(text)                # named in the Q&A dataset but not in the brochures
            if unv:
                s["pending"] = None
                if kb_qa.USE_UNVERIFIED_PROGRAMMES:
                    meta.update(intent="unverified_programme", reason="programme not in brochures", human=True)
                    return kb_qa.unverified_answer(unv, lang), meta
                shown = re.sub(r"^(Bachelor of|Advanced Diploma \(A1\) in) ", "", unv["name"])      # left out on purpose: treated like any unknown programme
                meta.update(reason="unknown programme", human=True)
                return unknown_help.unknown_programme_answer([shown], lang), meta
        if not ent.progs and tag not in UNK_EXCLUDED:
            terms = self.unknown_terms(text, lang)               # a field of study that ULK / UPI do not offer
            if terms:
                s["pending"] = None
                meta.update(reason="unknown programme", human=True)
                return unknown_help.unknown_programme_answer(terms, lang), meta

        # --- unsure and nothing in the sentence points to ULK (no programme, campus, mode; nothing pending) -> do not guess a ULK answer
        if conf < CONF_MIN and tag not in SMALLTALK and tag != "out_of_scope" and not ent.progs and not ent.campus and not ent.mode \
                and not s.get("pending") and not s.get("mod_wait") and hint is None \
                and not kb_qa.route_override(text, tag, ent, conf):
            return self._low_confidence(text, lang, meta, U)

        # --- general intents that become programme-specific once a programme is named
        if ent.progs and tag in ("durations_general", "campus_programmes") and tag not in STRONG_OTHER:
            tag = "prog_duration" if (tag == "durations_general" or DUR_RE.search(fold(text))) and tag == "durations_general" else "prog_campus"
            conf = max(conf, 0.9)

        # --- keyword-guided programme intent when a programme is named
        if ent.progs and (tag in PROG_TAGS or tag in FALLBACK_TAGS or conf < 0.55) and tag not in STRONG_OTHER:
            t = fold(text)
            if tag == "fee_extremes" and not pending:
                pass
            elif FEE_RE.search(t):
                tag = "prog_fees"
            elif tag in PROG_TAGS and not (tag == "prog_info" and (DUR_RE.search(t) or CAMP_RE.search(t))):
                pass
            elif DUR_RE.search(t):
                tag = "prog_duration"
            elif CAMP_RE.search(t):
                tag = "prog_campus"
            else:
                tag = "prog_info"
            conf = max(conf, 0.9)
        # "documents needed to register" (generic) -> checklist; with a level named -> the detailed admission answer
        tt = fold(text).lower() + " " + text.lower()
        if (tag in ("registration_documents", "admission_ug", "admission_masters", "admission_general", "registration_fee")
                and DOC_RE.search(tt) and REGW_RE.search(tt) and not ent.progs):
            if re.search(r"master|msc|mba|postgrad|mastere|maitrise", tt):
                tag = "admission_masters"
            elif re.search(r"undergrad|bachelor|licence|degree programme", tt):
                tag = "admission_ug"
            else:
                tag = "registration_documents"
            conf = max(conf, 0.9)
        elif tag == "registration_documents":
            if re.search(r"master|msc|mba|postgrad|mastere|maitrise", tt):
                tag = "admission_masters"
            elif re.search(r"undergrad|bachelor|licence|degree programme", tt):
                tag = "admission_ug"
        meta["intent"] = tag

        # --- "and in Gisenyi?" right after a calendar answer re-asks the calendar question for that campus
        if prev_last == "academic_calendar" and s.get("cal_q") and not ent.progs and (tag == "followup" or ent.campus):
            s["cal_q"] = s["cal_q"] + " " + text
            return calendar_answer(s["cal_q"], lang), meta
        s["last"] = tag
        if tag == "academic_calendar":
            s["cal_q"] = text

        kb_status._level(text, s)                                # remember "I am in master" for later "class today?" questions
        if not ent.progs:                                        # "do we have class today?" / "are we on vacation now?" -> today's date + calendar
            st = kb_status.answer(text, lang, s)
            if st:
                meta["intent"] = "calendar_status"
                return st, meta
        da = kb_qa.dept_answer(text, lang, self._static("upi_departments", lang, "upi"))
        if da:                                                   # "is civil engineering available?" -> yes + the programmes of that department
            meta["intent"] = "upi_departments"
            return da, meta

        # --- follow-ups such as "and in Gisenyi?" reuse the previous programme question
        short_fu = len(text.split()) <= 4 and (ent.campus or ent.mode) and tag in SHORT_FU_TAGS
        if not ent.progs and (tag == "followup" or short_fu or (tag in PROG_TAGS and (ent.campus or ent.mode))) and s["prog"] and s["tag"]:
            use_tag = s["tag"] if tag in ("followup", "study_modes", "campuses", "campus_programmes", "fees_overview", "prog_info", "durations_general") else tag
            campus, mode = ent.campus or s["campus"], ent.mode or s["mode"]
            kind = "fees" if use_tag == "prog_info" else KIND[use_tag]
            s.update(campus=campus, mode=mode)
            meta["intent"] = "followup:" + use_tag
            return programme_answer([BY_ID[i] for i in s["prog"]], kind, campus, mode, U=U), meta

        # --- course search by topic (keyword + word2vec meaning)
        if tag == "course_search":
            return search_answer(text, self.sem["w2v"] if self.sem else None, ent.progs, lang, lab=self.lab), meta

        # --- course catalogue (modules per programme / year)
        if tag == "course_modules":
            progs = ent.progs or ([BY_ID[i] for i in s["prog"]] if s.get("prog") and False else [])
            reply, used = modules_answer(text, progs, lang)
            s["mod_wait"] = used is None and not progs
            if used:
                s["mod_prog"], s["mod_wait"] = used, False
                s["prog"] = list(used)
            return reply, meta

        qo = kb_qa.route_override(text, tag, ent, conf)
        if qo and not (s.get("pending") and ent.progs):
            tag, conf = qo, max(conf, 0.8)
            meta["intent"] = tag
            if tag == "course_search":
                return search_answer(text, self.sem["w2v"] if self.sem else None, ent.progs, lang, lab=self.lab), meta
        # --- questions from the Q&A dataset: school of a programme, how to apply, offices, policy topics, applicants from abroad
        if tag in kb_qa.NEW_TAGS:
            qa = self._qa_answer(tag, text, ent, lang, s, U)
            if qa is not None:
                if isinstance(qa, tuple):                    # (routed tag, programme-less) -> answer with that verified intent
                    tag = meta["intent"] = qa[0]
                    s["last"] = tag
                    if tag == "academic_calendar":
                        return calendar_answer(text, lang) + kb_qa.office_line(text, lang), meta
                    return self._static(tag, lang, ent.inst) + kb_qa.office_line(text, lang), meta
                s["last"] = tag
                if tag in ("prog_school", "prog_apply") and ent.progs:
                    s.update(prog=[p["id"] for p in ent.progs], tag="prog_info", campus=ent.campus, mode=ent.mode)
                return qa, meta
            tag = "out_of_scope"

        # --- programme intents
        if tag in PROG_TAGS or tag == "followup":
            if not ent.progs:
                s["pending"] = tag if tag in PROG_TAGS else "prog_fees"
                return U["ask_prog"], meta
            s.update(prog=[p["id"] for p in ent.progs], tag=tag, campus=ent.campus, mode=ent.mode, pending=None)
            return programme_answer(ent.progs, KIND.get(tag, "info"), ent.campus, ent.mode, ent.hint, U), meta

        # --- low confidence -> retrieval over the brochure facts
        if conf < CONF_MIN and tag != "out_of_scope":
            return self._low_confidence(text, lang, meta, U)

        if tag == "out_of_scope" and self.gibberish(text):
            meta.update(reason="not understood", human=True)
            return unknown_help.gibberish_answer(lang), meta

        it = self.intents.get(tag)
        s["pending"] = None
        if tag == "academic_calendar":
            return kb_qa.intake_note(text, lang) + calendar_answer(text, lang), meta
        if it is None:
            meta["human"] = True
            return U["unknown"], meta
        if it["handler"] == "contact" and not ent.campus and not ent.inst and s.get("campus"):
            ent.campus = s["campus"]                     # "who can I talk to about my fees?" after a Gisenyi question -> Gisenyi contacts
        if it["handler"] in HANDLERS:
            return HANDLERS[it["handler"]](text, ent, U), meta
        return self._static(tag, lang, ent.inst), meta

    def reply(self, text, session=None):
        return self.respond(text, session)[0]


def main():
    bot = ChatBot()
    sess = bot.new_session()
    debug = "--debug" in sys.argv
    print("ULK & UPI Assistant (English · Français · Kinyarwanda · Kiswahili · العربية) - type 'quit' to leave.\n")
    print("Bot:", bot.reply("hello", sess), "\n")
    while True:
        try:
            q = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if q.lower() in {"quit", "exit"}:
            print("Bot:", bot.reply("bye", sess))
            break
        a, meta = bot.respond(q, sess)
        print("\nBot:", a.replace("**", ""), "\n")
        if debug:
            print("   [", meta, "]\n")


if __name__ == "__main__":
    main()
