"""Follow-up suggestion buttons shown under each answer, and the 'talk to a person' button text (5 languages).
suggest(tag, lang, session) -> up to 3 short questions the user can click. They are real questions the bot answers
(with the conversation memory, 'it / that one' refers to the programme just discussed)."""

HUMAN = {  # (button label, question that makes the bot give the contact details)
    "en": ("📞 Talk to a person", "How can I contact ULK?"),
    "fr": ("📞 Parler à quelqu'un", "Comment contacter l'ULK ?"),
    "rw": ("📞 Vugana n'umuntu", "Nahamagara ULK nte?"),
    "sw": ("📞 Ongea na mtu", "Nawezaje kuwasiliana na ULK?"),
    "ar": ("📞 تحدث مع شخص", "كيف أتواصل مع ULK؟"),
}

S = {
    "prog": {  # after a programme answer
        "fees": {"en": "And the fees?", "fr": "Et les frais ?", "rw": "Amafaranga se?", "sw": "Na ada?", "ar": "وما الرسوم؟"},
        "dur": {"en": "How long is it?", "fr": "Quelle est sa durée ?", "rw": "Imara igihe kingana iki?", "sw": "Inachukua muda gani?", "ar": "كم مدة الدراسة؟"},
        "mods": {"en": "What modules does it have?", "fr": "Quels sont ses modules ?", "rw": "Ifite amasomo ahe?", "sw": "Ina masomo gani?", "ar": "ما هي المواد؟"},
        "camp": {"en": "Where is it taught?", "fr": "Où est-elle enseignée ?", "rw": "Yigishirizwa he?", "sw": "Inafundishwa wapi?", "ar": "أين تُدرَّس؟"},
    },
    "admission": ["reg_docs", "visa", "regfee"],
    "calendar": ["intake", "exams", "holidays"],
    "contact": ["bank", "adm", "marks"],
    "links": ["marks", "elearning", "attendance"],
    "default": ["progs", "adm", "cal"],
    "fixed": {
        "reg_docs": {"en": "Documents needed for registration", "fr": "Documents nécessaires pour l'inscription", "rw": "Ibyangombwa bisabwa mu kwiyandikisha", "sw": "Nyaraka zinazohitajika kwa usajili", "ar": "الوثائق المطلوبة للتسجيل"},
        "visa": {"en": "Visa letter requirements", "fr": "Conditions de la lettre de recommandation de visa", "rw": "Ibisabwa ku ibaruwa yo gusaba viza", "sw": "Mahitaji ya barua ya pendekezo la visa", "ar": "متطلبات خطاب توصية التأشيرة"},
        "regfee": {"en": "Registration fee", "fr": "Frais d'inscription", "rw": "Amafaranga yo kwiyandikisha", "sw": "Ada ya usajili", "ar": "رسوم التسجيل"},
        "intake": {"en": "When does the next intake begin?", "fr": "Quand commence la prochaine rentrée ?", "rw": "Igihembwe gikurikira gitangira ryari?", "sw": "Muhula ujao unaanza lini?", "ar": "متى يبدأ القبول القادم؟"},
        "exams": {"en": "When are the exams?", "fr": "Quand sont les examens ?", "rw": "Ibizamini bizaba ryari?", "sw": "Mitihani ni lini?", "ar": "متى الامتحانات؟"},
        "holidays": {"en": "What are the holidays?", "fr": "Quelles sont les vacances ?", "rw": "Ni ryari ikiruhuko?", "sw": "Likizo ni lini?", "ar": "ما هي العطل؟"},
        "bank": {"en": "Bank accounts for payment", "fr": "Comptes bancaires pour le paiement", "rw": "Konti za banki zo kwishyuriraho", "sw": "Akaunti za benki za malipo", "ar": "الحسابات البنكية للدفع"},
        "adm": {"en": "Admission requirements", "fr": "Conditions d'admission", "rw": "Ibisabwa ngo wakirwe", "sw": "Masharti ya kujiunga", "ar": "شروط القبول"},
        "marks": {"en": "Link to check my marks", "fr": "Lien pour voir mes notes", "rw": "Link yo kureba amanota yanjye", "sw": "Kiungo cha kuona alama zangu", "ar": "رابط معرفة درجاتي"},
        "elearning": {"en": "Elearning link", "fr": "Lien e-learning", "rw": "Link ya e-learning", "sw": "Kiungo cha e-learning", "ar": "رابط التعلم الإلكتروني"},
        "attendance": {"en": "Attendance link", "fr": "Lien des présences", "rw": "Link y'ubwitabire", "sw": "Kiungo cha mahudhurio", "ar": "رابط الحضور"},
        "progs": {"en": "Programmes at ULK", "fr": "Programmes de l'ULK", "rw": "Amashami ya ULK", "sw": "Programu za ULK", "ar": "برامج ULK"},
        "cal": {"en": "Academic calendar", "fr": "Calendrier académique", "rw": "Kalendari y'amashuri", "sw": "Kalenda ya masomo", "ar": "التقويم الأكاديمي"},
    },
}
ALLOWED_HINTS = {"prog_fees", "prog_duration", "prog_campus", "course_modules", "registration_documents", "visa_letter", "registration_fee",
                 "academic_calendar", "bank", "admission_general", "link_schoolgear", "link_elearning", "link_attendance", "bachelor_list"}
PROG_TAGS = {"prog_fees": "fees", "prog_duration": "dur", "prog_campus": "camp", "prog_info": None, "course_modules": "mods", "followup": None}
ADM = {"admission_ug", "admission_masters", "admission_general", "registration_documents", "visa_letter", "registration_fee", "equivalence"}
CAL = {"academic_calendar"}
CON = {"contact", "bank"}
LNK = {"link_schoolgear", "link_attendance", "link_elearning", "links_all"}


HINT_OF = {"fees": "prog_fees", "dur": "prog_duration", "mods": "course_modules", "camp": "prog_campus"}
FIXED_HINT = {"reg_docs": "registration_documents", "visa": "visa_letter", "regfee": "registration_fee", "intake": "academic_calendar",
              "exams": "academic_calendar", "holidays": "academic_calendar", "bank": "bank", "adm": "admission_general",
              "marks": "link_schoolgear", "elearning": "link_elearning", "attendance": "link_attendance", "progs": "bachelor_list",
              "cal": "academic_calendar"}


def _fixed(keys, lang):
    return [{"text": S["fixed"][k].get(lang) or S["fixed"][k]["en"], "hint": FIXED_HINT[k]} for k in keys]


def suggest(tag, lang, session=None, n=3):
    lang = lang if lang in HUMAN else "en"
    base = (tag or "").split(":")[-1]
    if base in ("enquiry", "checklist"):
        return []
    if base == "checklist_done":
        return _fixed(["visa", "bank", "regfee"], lang)
    if base == "enquiry_done":
        return _fixed(["visa", "bank", "adm"], lang)
    if base in PROG_TAGS and (session or {}).get("prog"):
        order = ["fees", "dur", "mods", "camp"]
        done = PROG_TAGS[base]
        return [{"text": S["prog"][k][lang], "hint": HINT_OF[k]} for k in order if k != done][:n]
    if base in ADM:
        keys = [k for k in ("reg_docs", "visa", "regfee", "adm") if not (k == "reg_docs" and base == "registration_documents")
                and not (k == "visa" and base == "visa_letter") and not (k == "regfee" and base == "registration_fee")
                and not (k == "adm" and base.startswith("admission"))]
        return _fixed(keys[:n], lang)
    if base in CAL:
        return _fixed(S["calendar"], lang)[:n]
    if base in CON:
        return _fixed([k for k in S["contact"] if not (k == "bank" and base == "bank")] + ["progs"], lang)[:n]
    if base in LNK:
        want = {"link_schoolgear": "marks", "link_attendance": "attendance", "link_elearning": "elearning"}.get(base)
        return _fixed([k for k in S["links"] if k != want], lang)[:n] + ([] if len(S["links"]) > n else [])
    return _fixed(S["default"], lang)[:n]
