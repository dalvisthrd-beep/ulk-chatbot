"""Orientation advice and related options.

A person who says "I have a bac in economics, which department can I join?" gets the closest programme AND the other programmes around the
same field (not a single fixed answer); a plain programme answer is followed by the related options. Only programmes of the verified
list are ever proposed (the ids below exist in kb_programmes); the wording is generic, so no fact is invented.
"""
import re

from i18n import fold
from kb_programmes import BY_ID

# field -> (keywords on folded text, programme ids best match first, Master's/MBA to continue with)
GROUPS = {
    "econ": (r"economi|economics|ubukungu|uchumi|اقتصاد|\bmeg\b", ["b_econ", "b_fin", "b_acc", "cs_ds", "b_dev"], ["master_econ", "master_fin", "master_mba_gen"]),
    "fin": (r"financ|\bimari\b|fedha|مالي|مالية", ["b_fin", "b_acc", "b_econ"], ["master_fin", "mba_fin", "master_econ"]),
    "acc": (r"comptab|accounting|accountan|ibaruramari|uhasibu|محاسب", ["b_acc", "b_fin", "b_econ"], ["master_acc", "mba_acc", "master_fin"]),
    "biz": (r"business|\bgestion\b|management|commerce|affaires|marketing|ubucuruzi|biashara|ادارة|اعمال|procurement|supply chain|ressources humaines|human resource",
            ["b_econ", "b_fin", "b_acc"], ["master_mba_gen", "mba_mkt", "mba_hr", "mba_pm", "mba_psc"]),
    "law": (r"\blaw\b|droit|amategeko|sheria|قانون|juridique|\blegal\b|avocat|lawyer|umunyamategeko", ["b_law", "b_ir"], ["master_pil", "master_iebl"]),
    "ir": (r"international relations|relations internationales|diplomat|politique|politics|political|politiki|siasa|سياس|علاقات دولية", ["b_ir", "b_dev", "b_law"], ["master_gov", "master_dev", "master_pil"]),
    "dev": (r"development|developpement|amajyambere|maendeleo|تنمية|sociolog|\bngo\b|governance|gouvernance|social science|sciences sociales", ["b_dev", "b_ir", "b_econ"], ["master_dev", "master_gov"]),
    "it": (r"computer|informatique|software|logiciel|networking|reseau|programming|programmation|coding|\bict\b|\bit\b|ikoranabuhanga|kompyuta|حاسوب|معلوماتية|cyber",
           ["cs_se", "cs_net", "cs_ds", "edu_cs_phys"], ["master_se", "master_is"]),
    "data": (r"\bdata\b|donnees|statist|ubumenyi bw.imibare|اح?صاء", ["cs_ds", "b_econ", "b_fin", "cs_se"], ["master_is", "master_econ"]),
    "math": (r"\bmaths?\b|mathem|imibare|hisabati|رياضيات|\bpcm\b|\bmpc\b", ["edu_math_phys", "cs_ds", "b_econ", "b_fin"], []),
    "sci": (r"biolog|chimi|chemistry|\bsciences?\b|\bpcb\b|\bmcb\b|ubumenyi|sayansi|علوم", ["edu_bio_chem", "edu_math_phys", "edu_cs_phys", "cs_ds"], []),
    "phys": (r"physi|fizika|فيزياء", ["edu_math_phys", "edu_cs_phys", "adv_elec"], []),
    "edu": (r"educat|enseign|teach|pedagog|kwigisha|ualimu|تعليم|تدريس|instituteur|teacher", ["edu_eng_fr", "edu_math_phys", "edu_bio_chem", "edu_cs_phys", "edu_geo_hist", "edu_eng_kin", "edu_eng_kis"], []),
    "lang": (r"english|anglais|francais|french|kinyarwanda|kiswahili|swahili|\blangues?\b|language|litterature|literature|ikinyarwanda|lugha|لغة|انجليزية|فرنسية|\blkk\b|\bekk\b|\blfk\b",
             ["edu_eng_fr", "edu_eng_kin", "edu_eng_kis", "b_ir"], []),
    "hum": (r"histoire|history|geograph|\bheg\b|amateka|historia|جغرافيا|تاريخ", ["edu_geo_hist", "b_ir", "b_dev"], []),
    "eng": (r"engineer|ingenier|genie|construction|civil|electri|electron|telecom|surveying|arpentage|topograph|technique|ubwubatsi|uhandisi|هندسة",
            ["adv_cons", "adv_survey", "adv_elec", "adv_elect", "cs_net"], []),
}
GROUPS = {k: (re.compile(v[0]), v[1], v[2]) for k, v in GROUPS.items()}

ADVICE_RX = re.compile("|".join([
    # en
    r"what (can|could|should) i (study|take|enrol|choose|join|do after)|which (programmes?|programs?|departments?|courses?|fields?|faculty) (should|can|could|would|do you recommend|is best|is right|suits?|fits?|for (me|someone|a person|a student))",
    r"where can i (go|study)|i have (a |an )?(bac|diploma|certificate|a.?level|high school|degree|bachelor|licen[cs]e)\b|i (studied|completed|finished|graduated)|i (like|love|enjoy|am good at|am into)\b|recommend|advise|career guidance|need guidance|which one should",
    # fr
    r"quel(le)?s? (departements?|filieres?|programmes?|formations?|facultes?|options?) (puis|pour|choisir|me |conviennent|correspond|conseill|recommand)|que puis.je (etudier|faire|choisir)|ou puis.je (aller|etudier)|qu.est.ce que je peux (etudier|faire)",
    r"j.?ai (un|une) (bac|baccalaureat|diplome|licence|certificat|master)\b|j.?ai (etudie|termine|obtenu)|j.?aime\b|je suis (bon|bonne|fort|forte) en|conseill|recommand|orientation|orienter",
    # rw
    r"\bnize\b|narangije|nkunda|nakwiga iki|nshobora kwiga|ni iki nakwiga|ni irihe shami|nagira inama|mungire inama|ndifuza inama|nasoma iki",
    # sw
    r"nimemaliza|nimesoma|napenda|naweza kusoma|nisome nini|ni kozi gani|idara gani|nishauri|ushauri|nipendekeze",
    # ar
    r"لدي (شهادة|بكالوريا|دبلوم|اجازة)|ماذا (يمكن|استطيع|أدرس|ادرس)|ما هو القسم|أي (قسم|تخصص|برنامج) (يناسب|انسب|أنسب)|انصح|اقترح|أحب|احب",
]))
POST_RX = re.compile(r"\bmaster\b|\bmasters\b|\bmba\b|licence|bachelor.s degree|bachelor degree|\bgraduate|degree holder|diplome universitaire|nimaze kaminuza|nina impamyabumenyi|shahada ya kwanza|اجازة|بكالوريوس|ماجستير")
SKIP_RX = re.compile(r"bachelor of|bachelor in|master of|\bmba:|enrol|apply|postul|s.inscri|inscription|kwiyandikisha|kuomba|التسجيل|التقديم|polytechni|\bupi\b|frais|cout|combien|\bfees?\b|\bcost|price|amafaranga|ibiciro|\bada\b|\bbei\b|رسوم|سعر|duree|duration|how long|contact|phone|e-?mail|calendar|calendrier|deadline|campus|hostel|logement")

T = {
    "en": dict(head="Based on what you told me, here are the closest options at ULK & UPI:", best="🎯 Closest match", also="➕ Also worth considering",
               masters="🎓 To go further afterwards (Master's / MBA)",
               ask="Would you like the fees, the duration or how to apply for one of them? Just name it. You can also tell me more about your interests and I will refine the suggestions.",
               rel="💡 Related options:"),
    "fr": dict(head="D'après ce que vous m'avez dit, voici les options les plus proches à l'ULK et à l'UPI :", best="🎯 Le plus proche", also="➕ À envisager aussi",
               masters="🎓 Pour aller plus loin ensuite (Master / MBA)",
               ask="Souhaitez-vous les frais, la durée ou comment postuler pour l'un d'eux ? Citez-le simplement. Vous pouvez aussi m'en dire plus sur vos centres d'intérêt et j'affinerai mes suggestions.",
               rel="💡 Options proches :"),
    "rw": dict(head="Hakurikijwe ibyo mumbwiye, dore amahitamo ya hafi muri ULK na UPI:", best="🎯 Irikwegereye cyane", also="➕ Ushobora no kureba",
               masters="🎓 Kugira ngo ukomeze nyuma (Master / MBA)",
               ask="Wifuza kumenya amafaranga, igihe cyangwa uko wiyandikisha ku rimwe muri yo? Rivuge gusa. Ushobora kandi kumbwira byinshi ku byo ukunda ngo mbagezeho inama zinoze.",
               rel="💡 Andi mahitamo ajyanye na ryo:"),
    "sw": dict(head="Kulingana na ulichoniambia, hizi ndizo chaguo za karibu zaidi ULK na UPI:", best="🎯 Inayokaribia zaidi", also="➕ Pia unaweza kuzingatia",
               masters="🎓 Kuendelea baadaye (Master / MBA)",
               ask="Je, ungependa kujua ada, muda au jinsi ya kuomba moja kati ya hizi? Taja tu. Unaweza pia kuniambia zaidi kuhusu unachopenda nikuboreshee mapendekezo.",
               rel="💡 Chaguo zinazohusiana:"),
    "ar": dict(head="بناءً على ما أخبرتني به، إليك أقرب الخيارات في ULK و UPI:", best="🎯 الأقرب", also="➕ يمكنك أيضاً النظر في",
               masters="🎓 لمتابعة الدراسة لاحقاً (ماجستير / MBA)",
               ask="هل تريد معرفة الرسوم أو المدة أو طريقة التقديم لأحدها؟ اذكره فقط. ويمكنك أيضاً إخباري بالمزيد عن اهتماماتك لأحسّن الاقتراحات.",
               rel="💡 خيارات ذات صلة:"),
}


def _fields(t):
    hits = [(m.start(), k) for k, (rx, _, _) in GROUPS.items() for m in [rx.search(t)] if m]
    return [k for _, k in sorted(hits)]


def _name(pid):
    p = BY_ID[pid]
    return p["title"] if p["inst"] != "upi" else p["title"].replace(" (A1)", "") + " (+ B-Tech)"


def advice(text, lang):
    """Reply with the closest programme and the related ones for an orientation question, or None when it is not one."""
    t = fold(text) + " " + text.lower()
    if not ADVICE_RX.search(t) or SKIP_RX.search(t):
        return None
    fields = _fields(t)
    if not fields:
        return None
    ids, masters = [], []
    for f in fields[:3]:
        _, ps, ms = GROUPS[f]
        ids += [i for i in ps if i not in ids and i in BY_ID]
        masters += [i for i in ms if i not in masters and i in BY_ID]
    if not ids:
        return None
    L = T.get(lang, T["en"])
    post = bool(POST_RX.search(t)) and masters
    out = [L["head"], ""]
    if post:                                            # someone who already holds a degree: Master's first
        out += [L["masters"] + ":"] + ["• **%s**" % _name(i) for i in masters[:4]] + [""]
    out += [L["best"] + ":", "• **%s**" % _name(ids[0])]
    if ids[1:6]:
        out += ["", L["also"] + ":"] + ["• %s" % _name(i) for i in ids[1:6]]
    if masters and not post:
        out += ["", L["masters"] + ":"] + ["• %s" % _name(i) for i in masters[:3]]
    out += ["", L["ask"]]
    return "\n".join(out)


def related_line(pid, lang):
    """'Related options' line after a plain programme answer (same level, same field), or ''."""
    p = BY_ID.get(pid)
    if not p or p["inst"] == "upi" or p.get("custom"):
        return ""
    for _, (rx, ps, ms) in GROUPS.items():
        pool = ps if pid in ps else ms if pid in ms else None
        if pool is not None:
            rel = [i for i in pool if i != pid and i in BY_ID and BY_ID[i]["level"] == p["level"] and BY_ID[i]["inst"] == "ulk"][:3]
            if rel:
                return T.get(lang, T["en"])["rel"] + " " + "; ".join(BY_ID[i]["title"] for i in rel)
    return ""
