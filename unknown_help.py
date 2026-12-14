"""Replies when the bot does not understand (gibberish) or when a programme that ULK / UPI does not offer is asked for.
Alternatives are built from kb_programmes.py (so they always match the data); scientific programmes get the equivalence note."""
import re

from kb_programmes import PROGRAMMES

T = {
 "en": dict(
    gib="I didn't understand that 🤔. Could you please rephrase your question?\nFor example: *How much is Law at Gisenyi?* or *What documents do I need to register?*",
    head="I don't have a programme called **{x}** at ULK or UPI 🤔. Here is what is available:",
    sci="🔬 Science & Technology (ULK)", upi="🔧 ULK Polytechnic Institute (UPI) - advanced diplomas & B-Tech", scied="🔬 Education in Sciences",
    langed="📖 Education in Languages & Humanities", econ="💼 Economics & Business Studies", soc="🌍 Social Sciences", law="⚖️ Law",
    mast="🎓 Master's", mba="🎓 MBA", phd="🎓 PhD",
    note="🔬 For scientific programmes (Science & Technology, Polytechnic, Education in Sciences), admission depends on your marks in the equivalence of your certificate.",
    tail="Tell me which one interests you (e.g. *fees for Data Science*), or ask ULK directly: info@ulk.ac.rw."),
 "fr": dict(
    gib="Je n'ai pas compris 🤔. Pouvez-vous reformuler votre question ?\nPar exemple : *Combien coûte le droit à Gisenyi ?* ou *Quels documents faut-il pour s'inscrire ?*",
    head="Je n'ai pas de programme appelé **{x}** à l'ULK ni à l'UPI 🤔. Voici ce qui est disponible :",
    sci="🔬 Sciences et technologie (ULK)", upi="🔧 ULK Polytechnic Institute (UPI) - diplômes avancés et B-Tech", scied="🔬 Éducation en sciences",
    langed="📖 Éducation en langues et sciences humaines", econ="💼 Économie et gestion", soc="🌍 Sciences sociales", law="⚖️ Droit",
    mast="🎓 Master", mba="🎓 MBA", phd="🎓 Doctorat (PhD)",
    note="🔬 Pour les programmes scientifiques (Sciences et technologie, Polytechnique, Éducation en sciences), l'admission dépend de vos notes dans l'équivalence de votre diplôme.",
    tail="Dites-moi lequel vous intéresse (ex. *frais de Data Science*), ou contactez l'ULK : info@ulk.ac.rw."),
 "rw": dict(
    gib="Simbyumvise 🤔. Wasubiramo ikibazo cyawe mu bundi buryo?\nUrugero: *Amafaranga y'amategeko i Gisenyi ni angahe?* cyangwa *Nkeneye ibihe byangombwa kugira ngo niyandikishe?*",
    head="Nta shami ryitwa **{x}** rihari muri ULK cyangwa UPI 🤔. Dore ibihari:",
    sci="🔬 Siyansi n'ikoranabuhanga (ULK)", upi="🔧 ULK Polytechnic Institute (UPI) - dipolome n'amashami ya B-Tech", scied="🔬 Uburezi mu bumenyi bwa siyansi",
    langed="📖 Uburezi mu ndimi n'ubumenyi mbonezamubano", econ="💼 Ubukungu n'ubucuruzi", soc="🌍 Ubumenyi mbonezamubano", law="⚖️ Amategeko",
    mast="🎓 Master", mba="🎓 MBA", phd="🎓 PhD",
    note="🔬 Ku mashami ya siyansi (Siyansi n'ikoranabuhanga, Polytechnic, Uburezi mu bumenyi bwa siyansi), kwakirwa biterwa n'amanota ufite mu equivalence y'impamyabumenyi yawe.",
    tail="Mbwira iryo ukunda (urugero *amafaranga ya Data Science*), cyangwa ubaze ULK: info@ulk.ac.rw."),
 "sw": dict(
    gib="Sikuelewa 🤔. Tafadhali unaweza kuuliza kwa namna nyingine?\nMfano: *Ada ya sheria Gisenyi ni kiasi gani?* au *Nahitaji nyaraka gani kujisajili?*",
    head="Sina programu inayoitwa **{x}** ULK wala UPI 🤔 Hizi ndizo zilizopo:",
    sci="🔬 Sayansi na Teknolojia (ULK)", upi="🔧 ULK Polytechnic Institute (UPI) - stashahada za juu na B-Tech", scied="🔬 Elimu katika Sayansi",
    langed="📖 Elimu katika Lugha na Binadamu", econ="💼 Uchumi na Biashara", soc="🌍 Sayansi ya Jamii", law="⚖️ Sheria",
    mast="🎓 Uzamili (Master)", mba="🎓 MBA", phd="🎓 PhD",
    note="🔬 Kwa programu za kisayansi (Sayansi na Teknolojia, Polytechnic, Elimu katika Sayansi), udahili unategemea alama zako kwenye equivalence ya cheti chako.",
    tail="Niambie ipi inakuvutia (mfano *ada ya Data Science*), au uliza ULK: info@ulk.ac.rw."),
 "ar": dict(
    gib="لم أفهم 🤔. هل يمكنك إعادة صياغة سؤالك؟\nمثال: *كم رسوم القانون في غيسيني؟* أو *ما الوثائق المطلوبة للتسجيل؟*",
    head="لا يوجد لدينا برنامج باسم **{x}** في ULK أو UPI 🤔. إليك المتاح:",
    sci="🔬 العلوم والتكنولوجيا (ULK)", upi="🔧 معهد ULK للبوليتكنيك (UPI) - دبلومات متقدمة وB-Tech", scied="🔬 التربية في العلوم",
    langed="📖 التربية في اللغات والإنسانيات", econ="💼 الاقتصاد ودراسات الأعمال", soc="🌍 العلوم الاجتماعية", law="⚖️ القانون",
    mast="🎓 الماجستير", mba="🎓 MBA", phd="🎓 الدكتوراه (PhD)",
    note="🔬 بالنسبة للبرامج العلمية (العلوم والتكنولوجيا، البوليتكنيك، التربية في العلوم) يعتمد القبول على درجاتك في معادلة شهادتك.",
    tail="أخبرني أيها يهمك (مثل *رسوم Data Science*)، أو اسأل ULK مباشرة: info@ulk.ac.rw."),
}


def _names(pred):
    seen, out = set(), []
    for p in PROGRAMMES:
        if pred(p) and p["short"] not in seen:
            seen.add(p["short"])
            out.append(p["short"])
    return out


def groups():
    return [
        ("sci", _names(lambda p: p["inst"] == "ulk" and "Science and Technology" in p["school"])),
        ("upi", _names(lambda p: p["inst"] == "upi")),
        ("scied", _names(lambda p: "Sciences in Education" in p["school"])),
        ("langed", _names(lambda p: "Languages and Humanities" in p["school"])),
        ("econ", _names(lambda p: "Economics and Business" in p["school"])),
        ("soc", _names(lambda p: "Social Sciences" in p["school"])),
        ("law", _names(lambda p: p["school"] == "School of Law")),
        ("mast", _names(lambda p: p["level"] == "master")),
        ("mba", _names(lambda p: p["level"] == "mba")),
        ("phd", ["Business Administration (Accounting, Finance, Management)"]),
    ]


def gibberish_answer(lang):
    return T.get(lang, T["en"])["gib"]


def unknown_programme_answer(terms, lang):
    t = T.get(lang, T["en"])
    out = [t["head"].format(x=" ".join(terms))]
    for key, names in groups():
        if names:
            out.append(f"• {t[key]}: " + "; ".join(names))
    out += ["", t["note"], "", t["tail"]]
    return "\n".join(out)


JUNK_RE = re.compile(r"(.)\1{3,}|^[^aeiouy\W\d_]{4,}$|qwert|asdf|zxcv|hjkl|sdfg|dfgh", re.I)


def is_junk_token(tok):
    return bool(JUNK_RE.search(tok))
