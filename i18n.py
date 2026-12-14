"""Multilingual support: English (en), French (fr), Kinyarwanda (rw), Kiswahili (sw), Arabic (ar).

* detect()    - language identification (Arabic by script, others by function-word lexicons)
* UI          - strings used by the dynamic answer builders (programme cards, contacts, bank accounts ...)
* PATTERNS    - training sentences per language (merged into the one multilingual neural classifier)
* ANSWERS     - translated answers per language (English answers live in kb_intents.py)
* ALIASES     - programme names in each language, used by the entity extractor
"""
import re
import unicodedata

LANGS = ["en", "fr", "rw", "sw", "ar"]
LANG_NAMES = {"en": "English", "fr": "Français", "rw": "Kinyarwanda", "sw": "Kiswahili", "ar": "العربية"}

EN_UI = dict(
    tuition="Tuition:", per_year="per year", whole="(for the whole programme)",
    modules_line="– {mod} Rwf per module × {n} modules = {tot} Rwf over {dur} (computed total; registration and thesis fees extra)",
    thesis="– Supervision (thesis/project), degree & gown fees: {amt} Rwf",
    not_listed="– Not offered at {campus} Campus (offered at: {known} only).",
    no_mode="– No '{mode}' option is listed for this programme (listed: {avail}).",
    duration="Duration: {d}", level="Level: {x}", school="School/Dept: {x}", campus_line="Campus: {x}", and_=" and ",
    only="{c} only", offered_both="Offered at: {a} and {b} Campus", offered_only="Offered at: {a} Campus only",
    yes_avail="Yes, available at {c} Campus.", no_avail="No - it is offered at {x} Campus only.",
    no_campus="I don't have the campus for this programme - please ask the administration.", note="Note: {x}",
    reg="Registration: {r} Rwf (student card included).", renew=" Renewal of registration after 1 year: {r} Rwf.",
    intl=" International students also pay {m} Rwf medical insurance. Fees are the same for national and international students.",
    hint="ℹ️ ULK also has Master's programmes with a similar name ({x}). Say e.g. \"Master of …\" to get those.",
    ask_prog="Which programme do you mean? 🤔 For example: *Law*, *Data Science*, *Accounting*, *MBA Finance*, *Education in English & French*, "
             "*Electrical Technology (UPI)*. You can add the campus (Kigali / Gisenyi) and Day / Evening.",
    unknown="I'm not sure I understood that 🤔. I can answer questions about ULK and UPI: programmes, fees, admission, campuses, contacts, "
            "bank accounts, library, hostels, UPI's mission/vision… Could you rephrase?",
    found="Here is what I found:", empty="Say something and I'll do my best to help 😊",
    phones="Phones", email="E-mail", website="Website", kigali_h="ULK Kigali Campus", gisenyi_h="ULK Gisenyi Campus",
    upi_h="ULK Polytechnic Institute (UPI)", pobox="P.O. Box",
    bank_all="Tuition is paid into these bank accounts:", bank_k="Kigali Campus (also listed for UPI)", bank_g="Gisenyi Campus",
    bank_upi="UPI tuition bank accounts:",
    bank_note="Please confirm the account details with the university before paying. Registration and academic "
              "fees are not refundable, except in case of double payment.",
    cp_head="{c} Campus - Bachelor's programmes:",
    cp_note="Master's/MBA programmes and UPI's Advanced Diploma/B-Tech have no campus assigned yet - "
            "ask admissions to confirm where they are taught.",
    ex_based="Based on the yearly tuition{scope}:", ex_scope=" at {c} Campus", lowest="Lowest", highest="Highest yearly fee",
    rwf_year="Rwf per year", bt="UPI's B-Tech costs {a} Rwf for the whole 1-year programme (highest single amount).",
    ex_masters="Master's/MBA programmes are priced per module (160,000 Rwf, 10-16 modules).", no_fees="I couldn't find matching fees.",
    labels={}, dur={}, notes={},
)

# ------------------------------------------------------------------ text normalisation shared by all languages
_AR_DIAC = re.compile(r"[ً-ْـٰ]")


def fold(text):
    """lower-case, strip Latin accents, normalise Arabic letters, apostrophes -> space."""
    t = text.lower().replace("’", "'").replace("&", " and ")
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c) or "ً" <= c <= "ْ")
    t = _AR_DIAC.sub("", t)
    t = re.sub("[أإآٱ]", "ا", t).replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    t = re.sub(r"\bb[\s\-]?tech\b", "btech", t)
    return t.replace("'", " ")


_AR_PREFIX = ("وبال", "وال", "بال", "كال", "فال", "لل", "ال")


def tokenize(text):
    toks = re.findall(r"[a-z0-9]+|[ء-ؿف-ي]+", fold(text))
    out = []
    for t in toks:
        if "؀" <= t[0] <= "ۿ":
            for p in _AR_PREFIX:
                if t.startswith(p) and len(t) - len(p) >= 3:
                    t = t[len(p):]
                    break
        out.append(t)
    return out


def arabic_variants(tok):
    """extra forms for Arabic clitics (و، ب، ل، ف، ك + word)."""
    v = {tok}
    if "؀" <= tok[0] <= "ۿ" and len(tok) > 3 and tok[0] in "وبلفك":
        v.add(tok[1:])
    return v


# ------------------------------------------------------------------ language detection
LEX = {
    "en": set("the is are how what do does you can i my me to of in for where which tell about please hello hi thanks thank much many "
              "want study fees fee cost price there have has offer offered any this that and with from your it be am should would "
              "when who why available programmes programme courses course".split()),
    "fr": set("le la les des du un une est sont quel quelle quels quelles combien cout couts frais je veux pour comment ou dans avec sur "
              "merci bonjour salut svp vous tu etudier licence quoi que qui quand avez avoir peut puis mon ma mes et au aux ce cette "
              "ces il elle nous ont sont etre faire cherche voudrais aimerais inscription inscrire universite programme filiere "
              "formation annee annees jour soir bonsoir".split()),
    "rw": set("se angahe ingahe amafaranga ishuri kaminuza nshaka kwiga ese mu ku ngo none murakoze muraho mwaramutse mwiriwe amashuri "
              "gahunda mbese kuri cyangwa kwiyandikisha nabona nkeneye mfite mwebwe wowe uri ufite ndashaka byose icyo iki ibihe uko "
              "nigute hehe iyihe yo bya bwa rya cya mwamfasha mumfashe ubufasha amakuru nyabuneka rwose yego oya ahubwo kandi "
              "yanjye wanjye ryanjye mwiriwe murabeho umwaka imyaka ibyangombwa kwishyura amategeko ubukungu ikinyarwanda".split()),
    "sw": set("je gharama ada chuo kikuu nataka kusoma naweza unaweza habari jambo hujambo asante kwa katika ngapi shahada mwaka miaka "
              "ya wa za la cha vya yako yangu nini wapi lini gani nani vipi kuhusu tafadhali samahani ndiyo hapana sawa karibu naomba "
              "mnaweza mna kuna una ninaweza kujiunga kujisajili usajili chuoni mafunzo masomo kozi shule kiasi bei mimi wewe "
              "nina ninataka anwani mawasiliano benki kwaheri".split()),
}
# words that are shared between languages are deliberately excluded (e.g. "ni", "na")


def detect(text, session_lang=None):
    """Return a language code. Ambiguous/very short input falls back to the session language."""
    if len(re.findall(r"[ء-ؿف-ي]", text)) >= 2:
        return "ar"
    toks = set(re.findall(r"[a-z]+", fold(text)))
    scores = {l: len(toks & w) for l, w in LEX.items()}
    best = max(scores.values())
    if best == 0:
        return session_lang or "en"
    cands = [l for l, s in scores.items() if s == best]
    if session_lang in cands:
        return session_lang
    if len(cands) > 1 and "en" in cands:
        cands.remove("en") if scores["en"] <= 1 else None
    return cands[0]


# ------------------------------------------------------------------ loading language packs
def load_packs():
    import lang_fr, lang_rw, lang_sw, lang_ar
    return {"fr": lang_fr, "rw": lang_rw, "sw": lang_sw, "ar": lang_ar}


PACKS = load_packs()
UI = {"en": EN_UI}
for _l, _m in PACKS.items():
    UI[_l] = {**EN_UI, **_m.UI}

# vocabulary contributed by language packs
EXTRA_CAMPUS, EXTRA_MODE, EXTRA_ALIASES = {}, {}, []
for _m in PACKS.values():
    EXTRA_CAMPUS.update(_m.CAMPUS)
    EXTRA_MODE.update(_m.MODE)
    EXTRA_ALIASES += _m.ALIASES
