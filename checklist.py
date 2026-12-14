"""Personalised document checklist: the bot asks the level (undergraduate / Master's-MBA / PhD / UPI) and where the certificate is from
(Rwanda / abroad), then lists exactly what that person must bring. Every item comes from the verified registration / admission / PhD /
visa answers (no new facts). Triggered only by explicit 'checklist' / 'list of documents' wording; direct questions keep their normal answers."""
import re

from enquiry import DIRECT_Q
from i18n import fold

TRIGGER = re.compile(
    r"check-?\s?list|list of (?:all )?(?:the )?(?:required )?documents|personali[sz]ed (?:list|checklist)|"
    r"liste (?:de contr[oô]le|des documents)|ma liste de documents|"
    r"urutonde rw.?ibyangombwa|urutonde rw.?inyandiko|orodha ya nyaraka|orodha ya hati|قائمة (?:ال)?(?:وثائق|مستندات|المستندات)|قائمة الأوراق")
L_PHD = re.compile(r"\bphd\b|doctorat|doctorate|dogiteri|دكتوراه")
L_MA = re.compile(r"\bmasters?\b|\bmba\b|\bmsc\b|uzamili|ماجستير")
L_UPI = re.compile(r"\bupi\b|advanced diploma|b-?tech|polytechni|diplome avance|بوليتكنيك")
L_UG = re.compile(r"undergrad|bachelor|licence|first degree|icyiciro cya mbere|shahada ya kwanza|بكالوريوس|إجازة")
O_FOREIGN = re.compile(r"foreign|international|abroad|another country|other country|outside rwanda|etrang|mahanga|nje ya|kigeni|nchi nyingine|أجنب|دولي|خارج|overseas|not from rwanda")
O_LOCAL = re.compile(r"rwanda|rwandan|national|local|nyarwanda|rwandais|mnyarwanda|رواند|\bhere\b|\bici\b|aha")
LEVEL_OF = {"bachelor": "ug", "master": "ma", "mba": "ma", "advdip": "upi", "btech": "upi"}

UI = {
 "en": dict(ask_level="Happy to prepare it! For which level: **Undergraduate**, **Master's / MBA**, **PhD** or **UPI** (Advanced Diploma / B-Tech)?",
            ask_origin="And is your certificate from **Rwanda** or from **another country**?",
            head="✅ **Your document checklist** - {lvl}, {org}:", lv=dict(ug="undergraduate", ma="Master's / MBA", phd="PhD", upi="UPI"),
            org=dict(local="Rwandan certificate", foreign="foreign certificate"),
            upi_note="UPI does not publish a document checklist - please ask UPI directly: polytechnic.institute@ulk.ac.rw.",
            foot="Please confirm your own case with admissions: info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi). Then visit the campus **tomorrow** with these documents."),
 "fr": dict(ask_level="Avec plaisir ! Pour quel niveau : **Licence**, **Master / MBA**, **PhD** ou **UPI** (Advanced Diploma / B-Tech) ?",
            ask_origin="Et votre diplôme vient-il du **Rwanda** ou d'**un autre pays** ?",
            head="✅ **Votre liste de documents** - {lvl}, {org} :", lv=dict(ug="licence", ma="Master / MBA", phd="PhD", upi="UPI"),
            org=dict(local="diplôme rwandais", foreign="diplôme étranger"),
            upi_note="L'UPI ne publie pas de liste de documents - renseignez-vous auprès de l'UPI : polytechnic.institute@ulk.ac.rw.",
            foot="Confirmez votre cas auprès des admissions : info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi). Puis venez au campus **demain** avec ces documents."),
 "rw": dict(ask_level="Nishimiye kuyiguteguriza! Ni kuri ikihe cyiciro: **Bachelor**, **Master / MBA**, **PhD** cyangwa **UPI** (Advanced Diploma / B-Tech)?",
            ask_origin="Kandi impamyabumenyi yawe ni iyo muri **Rwanda** cyangwa iyo mu **kindi gihugu**?",
            head="✅ **Urutonde rw'ibyangombwa byawe** - {lvl}, {org}:", lv=dict(ug="Bachelor", ma="Master / MBA", phd="PhD", upi="UPI"),
            org=dict(local="impamyabumenyi yo mu Rwanda", foreign="impamyabumenyi yo mu mahanga"),
            upi_note="UPI ntishyira ahagaragara urutonde rw'ibyangombwa - baza UPI ubwayo: polytechnic.institute@ulk.ac.rw.",
            foot="Emeza ikibazo cyawe n'ubuyobozi bw'abakirwa: info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi). Hanyuma uze ku kampusi **ejo** ufite ibi byangombwa."),
 "sw": dict(ask_level="Nitafurahi kuiandaa! Kwa kiwango gani: **Shahada ya kwanza**, **Masters / MBA**, **PhD** au **UPI** (Advanced Diploma / B-Tech)?",
            ask_origin="Na cheti chako ni cha **Rwanda** au cha **nchi nyingine**?",
            head="✅ **Orodha yako ya nyaraka** - {lvl}, {org}:", lv=dict(ug="shahada ya kwanza", ma="Masters / MBA", phd="PhD", upi="UPI"),
            org=dict(local="cheti cha Rwanda", foreign="cheti cha kigeni"),
            upi_note="UPI haichapishi orodha ya nyaraka - uliza UPI moja kwa moja: polytechnic.institute@ulk.ac.rw.",
            foot="Thibitisha hali yako na udahili: info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi). Kisha njoo kwenye kampasi **kesho** na nyaraka hizi."),
 "ar": dict(ask_level="يسعدني إعدادها! لأي مستوى: **بكالوريوس** أم **ماجستير / MBA** أم **دكتوراه (PhD)** أم **UPI** (Advanced Diploma / B-Tech)؟",
            ask_origin="وهل شهادتك من **رواندا** أم من **بلد آخر**؟",
            head="✅ **قائمة وثائقك** - {lvl}، {org}:", lv=dict(ug="بكالوريوس", ma="ماجستير / MBA", phd="دكتوراه", upi="UPI"),
            org=dict(local="شهادة رواندية", foreign="شهادة أجنبية"),
            upi_note="لا تنشر UPI قائمة وثائق - اسأل UPI مباشرة: polytechnic.institute@ulk.ac.rw.",
            foot="يرجى تأكيد حالتك مع القبول: info@ulk.ac.rw (كيغالي) · info.gisenyi@ulk.ac.rw (غيسيني). ثم تعال إلى الحرم **غداً** مع هذه الوثائق."),
}

ITEMS = {  # key -> (en, fr, rw, sw, ar)
 "hs": ("Notarised copy of your high school certificate", "Copie notariée de votre diplôme de fin d'études secondaires", "Kopi yemejwe na noteri y'impamyabumenyi y'amashuri yisumbuye", "Nakala iliyothibitishwa na mthibitishaji ya cheti cha sekondari", "نسخة موثقة من شهادة الثانوية العامة"),
 "deg": ("Certified copies of your high school national certificate, degree and undergraduate transcripts", "Copies certifiées de votre diplôme national du secondaire, de votre diplôme et de vos relevés de notes de licence", "Kopi zemejwe z'impamyabumenyi y'ayisumbuye, impamyabumenyi ya kaminuza n'amanota y'icyiciro cya mbere", "Nakala zilizothibitishwa za cheti cha taifa cha sekondari, shahada na matokeo ya shahada ya kwanza", "نسخ مصدّقة من شهادة الثانوية الوطنية والشهادة الجامعية وكشوف درجات البكالوريوس"),
 "id": ("Copy of your national ID or passport", "Copie de votre carte d'identité nationale ou de votre passeport", "Kopi y'indangamuntu cyangwa pasiporo", "Nakala ya kitambulisho cha taifa au pasipoti", "نسخة من بطاقة الهوية الوطنية أو جواز السفر"),
 "passport": ("Valid (up-to-date) passport", "Passeport valide (à jour)", "Pasiporo igifite agaciro", "Pasipoti halali (iliyosasishwa)", "جواز سفر ساري المفعول"),
 "visa": ("Visa - and the visa recommendation letter (ask me \"visa letter\" for its requirements)", "Visa - et la lettre de recommandation de visa (demandez-moi « lettre de visa » pour les conditions)", "Viza - n'ibaruwa yo gusaba viza (mbaza « ibaruwa ya viza » ngusobanurire ibisabwa)", "Visa - na barua ya pendekezo la visa (niulize « barua ya visa » kwa mahitaji)", "التأشيرة - وخطاب التوصية للتأشيرة (اسألني عن «خطاب التأشيرة» لمعرفة شروطه)"),
 "equiv": ("Equivalence of your foreign certificate / degree (apply through www.irembo.gov.rw)", "Équivalence de votre diplôme étranger (demande sur www.irembo.gov.rw)", "Equivalence y'impamyabumenyi yo mu mahanga (saba kuri www.irembo.gov.rw)", "Usawa (equivalence) wa cheti / shahada yako ya kigeni (omba kupitia www.irembo.gov.rw)", "معادلة شهادتك الأجنبية (التقديم عبر www.irembo.gov.rw)"),
 "form": ("Completed registration form and four passport photos", "Formulaire d'inscription rempli et quatre photos d'identité", "Urupapuro rwo kwiyandikisha rwujujwe n'amafoto ane y'ipasiporo", "Fomu ya usajili iliyojazwa na picha nne za pasipoti", "استمارة التسجيل مكتملة وأربع صور شخصية"),
 "regfee": ("Proof of payment of the registration fee: 45,000 Rwf (student card included)", "Preuve de paiement des frais d'inscription : 45 000 Rwf (carte d'étudiant incluse)", "Gihamya cy'ubwishyu bwo kwiyandikisha: 45,000 Rwf (harimo ikarita y'umunyeshuri)", "Uthibitisho wa malipo ya ada ya usajili: 45,000 Rwf (kadi ya mwanafunzi imejumuishwa)", "إثبات دفع رسوم التسجيل: 45,000 Rwf (شاملة بطاقة الطالب)"),
 "medical": ("Medical insurance: 80,000 Rwf (required for international students)", "Assurance maladie : 80 000 Rwf (obligatoire pour les étudiants internationaux)", "Ubwishingizi bw'ubuvuzi: 80,000 Rwf (busabwa abanyeshuri b'abanyamahanga)", "Bima ya afya: 80,000 Rwf (inahitajika kwa wanafunzi wa kimataifa)", "التأمين الطبي: 80,000 Rwf (مطلوب للطلاب الدوليين)"),
 "modfee": ("Master's tuition is paid per module: 160,000 Rwf", "Les frais du Master se paient par module : 160 000 Rwf", "Amafaranga ya Masters yishyurwa kuri buri modile: 160,000 Rwf", "Ada ya Masters hulipwa kwa kila moduli: 160,000 Rwf", "رسوم الماجستير تُدفع لكل مقرر: 160,000 Rwf"),
 "hec": ("Check the Master's entry requirements at www.hec.gov.rw", "Consultez les conditions d'entrée en Master sur www.hec.gov.rw", "Reba ibisabwa kwinjira muri Masters kuri www.hec.gov.rw", "Angalia masharti ya kujiunga na Masters kwenye www.hec.gov.rw", "راجع شروط القبول في الماجستير على www.hec.gov.rw"),
 "phd_ma": ("Master's degree in a relevant field (the website marks this as to be confirmed)", "Master dans un domaine pertinent (le site indique que c'est à confirmer)", "Impamyabumenyi ya Master mu rwego rujyanye (urubuga rwanditse ko bizemezwa)", "Shahada ya Master katika fani husika (tovuti inasema itathibitishwa)", "ماجستير في مجال ذي صلة (يشير الموقع إلى أنه سيؤكد لاحقاً)"),
 "phd_note": ("Research concept note in your specialisation", "Note conceptuelle de recherche dans votre spécialisation", "Inyandiko y'igitekerezo cy'ubushakashatsi mu cyiciro cyawe", "Dokezo la dhana ya utafiti katika taaluma yako", "مذكرة مفاهيمية للبحث في تخصصك"),
 "phd_tr": ("Academic transcripts and certificates", "Relevés de notes et diplômes académiques", "Amanota n'impamyabumenyi", "Matokeo ya kitaaluma na vyeti", "كشوف الدرجات والشهادات الأكاديمية"),
 "phd_cv": ("CV and research motivation letter", "CV et lettre de motivation de recherche", "CV n'ibaruwa y'ubushake mu bushakashatsi", "CV na barua ya motisha ya utafiti", "سيرة ذاتية ورسالة دافع للبحث"),
 "phd_ref": ("Recommendation letters from at least two academic referees", "Lettres de recommandation d'au moins deux référents académiques", "Amabaruwa y'abarimu nibura babiri bagusabira", "Barua za mapendekezo kutoka kwa walimu wawili au zaidi", "رسائل توصية من مرجعين أكاديميين على الأقل"),
 "phd_fee": ("Proof of payment of the application fee: 100,000 RWF (non-refundable)", "Preuve de paiement des frais de candidature : 100 000 RWF (non remboursables)", "Gihamya cy'ubwishyu bwo gusaba: 100,000 RWF (ntisubizwa)", "Uthibitisho wa malipo ya ada ya maombi: 100,000 RWF (hairudishwi)", "إثبات دفع رسوم التقديم: 100,000 RWF (غير قابلة للاسترداد)"),
}
IDX = {"en": 0, "fr": 1, "rw": 2, "sw": 3, "ar": 4}


def items_for(level, foreign):
    """List of item keys. Only verified facts: ULK bachelor / Master's lists, the website registration list, the PhD page, equivalence, visa."""
    if level == "ug":
        k = ["hs"] + (["passport", "visa", "equiv"] if foreign else ["id"]) + ["form", "regfee"] + (["medical"] if foreign else [])
    elif level == "ma":
        k = ["deg"] + (["equiv", "passport", "visa"] if foreign else ["id"]) + ["hec", "modfee"] + (["medical"] if foreign else [])
    elif level == "phd":
        k = ["phd_ma", "phd_note", "phd_tr", "phd_cv", "phd_ref"] + (["passport", "visa", "equiv"] if foreign else ["id"]) + ["phd_fee"]
    else:                                                    # UPI: no published list, only the fees
        k = ["regfee"] + (["medical"] if foreign else [])
    return k


def _level(t, ent):
    if L_PHD.search(t):
        return "phd"
    if L_MA.search(t):
        return "ma"
    if L_UPI.search(t):
        return "upi"
    if L_UG.search(t):
        return "ug"
    if ent.progs:
        return LEVEL_OF.get(ent.progs[0]["level"])
    return None


def _origin(t):
    if O_FOREIGN.search(t):
        return "foreign"
    if O_LOCAL.search(t):
        return "local"
    return None


def handle(text, lang, s, ent):
    """Return (reply, intent) when the checklist flow answers this message, else None."""
    E = UI.get(lang, UI["en"])
    t = fold(text) + " " + text.lower()
    st = s.get("chk")
    if st:
        if DIRECT_Q.search(t) or len(text.split()) > 8 or text.strip().endswith("?") and len(text.split()) > 4:
            s["chk"] = None                                  # a different, full question: leave the flow and answer it normally
            return None
        got = False
        if st["step"] == "level":
            lv = _level(t, ent)
            if lv:
                st["level"], got = lv, True
        if st["step"] == "origin" or (got and not st.get("origin")):
            o = _origin(t)
            if o:
                st["origin"], got = o, True
        if not got:
            s["chk"] = None                                  # something else: leave the flow
            return None
    else:
        if not TRIGGER.search(t):
            return None
        st = s["chk"] = dict(step="level", level=_level(t, ent), origin=_origin(t))
    if not st.get("level"):
        st["step"] = "level"
        return E["ask_level"], "checklist"
    if not st.get("origin"):
        st["step"] = "origin"
        return E["ask_origin"], "checklist"
    s["chk"] = None
    foreign = st["origin"] == "foreign"
    i = IDX.get(lang, 0)
    lines = [f"{n}. {ITEMS[k][i]}" for n, k in enumerate(items_for(st["level"], foreign), 1)]
    out = E["head"].format(lvl=E["lv"][st["level"]], org=E["org"][st["origin"]]) + "\n" + "\n".join(lines)
    if st["level"] == "upi":
        out += "\n\n" + E["upi_note"]
    return out + "\n\n" + E["foot"], "checklist_done"
