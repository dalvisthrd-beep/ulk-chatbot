"""Kiswahili language pack."""
UI = dict(
    tuition="Ada ya masomo:", per_year="kwa mwaka", whole="(kwa programu nzima)",
    modules_line="– {mod} Rwf kwa kila moduli × moduli {n} = {tot} Rwf kwa {dur} (jumla iliyokokotolewa; ada ya usajili na tasnifu haijajumuishwa)",
    thesis="– Usimamizi (tasnifu/mradi), shahada na joho: {amt} Rwf",
    not_listed="– Haipatikani Kampasi ya {campus} (inatolewa tu: {known}).",
    no_mode="– Hakuna chaguo la '{mode}' kwa programu hii (zilizopo: {avail}).",
    duration="Muda: {d}", level="Ngazi: {x}", school="Shule/Idara: {x}", campus_line="Kampasi: {x}", and_=" na ",
    only="{c} pekee", offered_both="Inatolewa Kampasi ya {a} na {b}", offered_only="Inatolewa Kampasi ya {a} pekee",
    yes_avail="Ndiyo, inapatikana Kampasi ya {c}.", no_avail="Hapana - inapatikana Kampasi ya {x} pekee.",
    no_campus="Sina kampasi ya programu hii - uliza uongozi.", note="Kumbuka: {x}",
    reg="Usajili: {r} Rwf (kadi ya mwanafunzi imejumuishwa).", renew=" Kuhuisha usajili baada ya mwaka 1: {r} Rwf.",
    intl=" Wanafunzi wa kimataifa pia hulipa bima ya afya ya {m} Rwf. Ada ni zilezile kwa wanafunzi wa ndani na wa kimataifa.",
    hint="ℹ️ ULK pia ina programu za Masters zenye jina linalofanana ({x}). Sema mfano « Master of … » ili uzipate.",
    ask_prog="Unamaanisha programu gani? 🤔 Mfano: *Law*, *Data Science*, *Accounting*, *MBA Finance*, *Education in English & French*, "
             "*Electrical Technology (UPI)*. Unaweza kuongeza kampasi (Kigali / Gisenyi) na Day / Evening.",
    unknown="Sijaelewa vizuri 🤔. Naweza kujibu maswali kuhusu ULK na UPI: programu, ada, udahili, kampasi, mawasiliano, akaunti za benki, maktaba, "
            "hosteli, dhamira/maono ya UPI… Tafadhali uliza kwa njia nyingine?",
    found="Hiki ndicho nilichopata:", empty="Andika kitu nami nitajaribu kukusaidia 😊",
    phones="Simu", email="Barua pepe", website="Tovuti", kigali_h="ULK Kampasi ya Kigali", gisenyi_h="ULK Kampasi ya Gisenyi",
    upi_h="ULK Polytechnic Institute (UPI)", pobox="S.L.P.",
    bank_all="Ada hulipwa kwenye akaunti hizi za benki:", bank_k="Kampasi ya Kigali (pia imeorodheshwa kwa UPI)", bank_g="Kampasi ya Gisenyi",
    bank_upi="Akaunti za benki za UPI:",
    bank_note="Tafadhali thibitisha akaunti na chuo kabla ya kulipa. Ada za usajili na masomo hazirudishwi, "
              "isipokuwa pale umelipa mara mbili.",
    cp_head="Kampasi ya {c} - programu za Shahada ya kwanza:",
    cp_note="Programu za Masters/MBA na Advanced Diploma/B-Tech za UPI bado hazina kampasi maalum - uliza uongozi mahali zinapofundishwa.",
    ex_based="Kwa kuzingatia ada za mwaka{scope}:", ex_scope=" Kampasi ya {c}", lowest="Ya chini kabisa", highest="Ya juu kabisa (kwa mwaka)",
    rwf_year="Rwf kwa mwaka", bt="B-Tech ya UPI inagharimu {a} Rwf kwa programu nzima ya mwaka 1 (kiasi kimoja cha juu zaidi).",
    ex_masters="Masters/MBA hulipiwa kwa moduli (160,000 Rwf, moduli 10-16).", no_fees="Sikupata ada zinazolingana.",
    labels={"Day": "Mchana", "Evening & Weekend": "Jioni na Wikendi", "Evening": "Jioni", "Day programme": "Programu ya mchana",
            "Evening programme": "Programu ya jioni", "1-year programme": "Programu ya mwaka 1",
            "Day (4 yrs) / Holidays (5 yrs)": "Mchana (miaka 4) / Likizo (miaka 5)"},
    dur={"3 years": "miaka 3", "4 years": "miaka 4", "2 years": "miaka 2", "1 year": "mwaka 1",
         "4 years (day) or 5 years (holidays)": "miaka 4 (mchana) au miaka 5 (likizo)"},
    notes={"Offered at Kigali Campus only.": "Inatolewa Kampasi ya Kigali pekee."},
)

CAMPUS = {"kigali": "Kigali", "gisenyi": "Gisenyi"}
MODE = {"mchana": "day", "siku": "day", "jioni": "evening", "wikendi": "evening", "wikiendi": "evening", "likizo": "holiday"}
LEVEL = dict(master=r"masters?|shahada ya uzamili|uzamili", bachelor=r"shahada ya kwanza|bachelor", advdip=r"stashahada ya juu", btech=r"btech")

ALIASES = [
    (["b_law", "master_pil"], ["sheria"]), (["master_pil"], ["sheria ya kimataifa"]),
    (["b_acc", "master_acc", "mba_acc"], ["uhasibu"]), (["mba_acc"], ["mba uhasibu"]),
    (["b_econ", "master_econ"], ["uchumi"]), (["b_fin", "master_fin"], ["fedha"]),
    (["b_ir"], ["uhusiano kimataifa", "mahusiano ya kimataifa"]), (["b_dev", "master_dev"], ["masomo maendeleo", "maendeleo"]),
    (["cs_ds"], ["sayansi data", "sayansi ya data"]), (["cs_net"], ["mitandao", "mtandao"]),
    (["cs_se", "master_se"], ["uhandisi programu"]), (["cs_net", "cs_se", "cs_ds"], ["sayansi kompyuta", "kompyuta"]),
    (["edu_cs_phys"], ["kompyuta fizikia"]),
    (["edu_bio_chem"], ["biolojia kemia", "biolojia", "kemia"]), (["edu_math_phys"], ["hisabati fizikia", "hisabati"]),
    (["edu_cs_phys", "edu_math_phys"], ["fizikia"]), (["edu_geo_hist"], ["jiografia historia", "jiografia", "historia"]),
    (["edu_eng_fr"], ["kiingereza kifaransa", "kifaransa"]), (["edu_eng_kin"], ["kiingereza kinyarwanda"]),
    (["edu_eng_kis"], ["kiingereza kiswahili", "kiswahili"]),
    (["mba_mkt"], ["mba masoko", "masoko"]), (["mba_hr"], ["rasilimali watu", "usimamizi rasilimali watu"]),
    (["mba_psc"], ["manunuzi", "ugavi"]), (["mba_pm"], ["usimamizi miradi"]),
    (["master_gov"], ["utawala"]), (["master_mba_gen"], ["utawala biashara", "usimamizi biashara"]),
    (["adv_cons", "bt_cons", "adv_survey", "bt_survey"], ["uhandisi ujenzi"]), (["adv_cons", "bt_cons"], ["ujenzi", "teknolojia ujenzi"]),
    (["adv_survey", "bt_survey"], ["upimaji ardhi", "upimaji"]),
    (["adv_elec", "bt_elec"], ["umeme", "teknolojia umeme"]),
    (["adv_elect", "bt_elect"], ["elektroniki", "mawasiliano"]),
    (["adv_elec", "bt_elec", "adv_elect", "bt_elect"], ["umeme elektroniki", "uhandisi umeme"]),
]

PATTERNS = {
    "greeting": ["habari", "jambo", "hujambo", "mambo", "habari za asubuhi", "habari za mchana", "habari za jioni", "salamu", "shikamoo", "vipi"],
    "how_are_you": ["habari yako", "hali yako", "u hali gani", "unaendeleaje", "habari za leo", "mambo vipi", "uko poa", "habari gani"],
    "user_fine": ["nzuri", "sijambo", "niko vizuri", "niko poa", "nzuri sana asante", "salama", "ni nzuri"],
    "bot_name": ["jina lako nani", "wewe ni nani", "unaitwaje", "wewe ni roboti", "wewe ni binadamu", "jitambulishe", "nani anaongea", "wewe ni nini"],
    "capabilities": ["unaweza kufanya nini", "nisaidie", "msaada", "unawezaje kunisaidia", "naweza kuuliza nini", "unajua nini", "nahitaji msaada", "mada gani unashughulikia"],
    "thanks": ["asante", "asante sana", "ahsante", "shukrani", "nashukuru", "asante kwa msaada", "asanteni sana"],
    "goodbye": ["kwaheri", "tutaonana", "usiku mwema", "tuonane baadaye", "nakwenda", "ni hayo tu", "kwaheri ya kuonana", "nimemaliza"],
    "compliment": ["wewe ni mzuri", "hongera", "kazi nzuri", "vizuri sana", "umenisaidia sana", "bora kabisa", "safi sana", "mzuri"],
    "affirm": ["ndiyo", "sawa", "ndio", "ok", "kweli", "ndiyo tafadhali", "endelea", "haswa"],
    "negate": ["hapana", "hapana asante", "hakuna kingine", "sitaki", "si sasa", "hapana shukrani"],
    "out_of_scope": ["hali ya hewa leo ikoje", "rais wa rwanda ni nani", "mji mkuu wa ufaransa", "nani alishinda kombe la dunia", "nipe hadithi", "saa ngapi sasa",
                     "habari za hivi karibuni", "jinsi ya kupika wali", "bei ya bitcoin"],
    "not_in_brochure": ["mwisho wa kuomba ni lini", "kuna ufadhili wa masomo", "ratiba ya masomo", "bei ya hosteli",
                        "nifikeje chuoni kwa basi", "naweza kulipa kwa mobile money", "kuna uwanja wa michezo"],
    "about": ["ULK ni nini", "niambie kuhusu ULK", "niambie kuhusu chuo kikuu", "UPI ni nini", "niambie kuhusu polytechnic", "taarifa za jumla", "ULK ni ya serikali au binafsi", "eleza kuhusu chuo"],
    "founded": ["ULK ilianzishwa lini", "mwaka wa kuanzishwa", "UPI ilianzishwa lini", "ULK imeidhinishwa", "historia ya ULK", "chuo kimekuwepo tangu lini", "sheria inayoongoza UPI"],
    "graduates": ["wahitimu wangapi", "idadi ya wahitimu wa ULK", "wanafunzi wangapi wamehitimu", "mataifa mangapi", "kuna wanafunzi wa kigeni", "wahitimu wa UPI"],
    "motto": ["kauli mbiu ya ULK ni ipi", "kauli mbiu ya UPI", "kaulimbiu ya chuo", "science and conscience", "msemo wa chuo"],
    "values": ["maadili ya chuo", "maadili ya ULK", "maadili ya UPI", "uadilifu unyenyekevu", "kanuni na maadili", "ni maadili gani mnayo"],
    "vision": ["maono ya UPI ni yapi", "dira ya chuo", "maono", "UPI inataka kuwa nini", "vision ya UPI"],
    "mission": ["dhamira ya UPI ni ipi", "lengo kuu la UPI", "dhamira ya taasisi", "mission ya UPI", "kwa nini UPI ipo"],
    "objectives": ["malengo ya UPI ni yapi", "UPI inalenga nini", "objectives za UPI", "orodha ya malengo"],
    "philosophy": ["falsafa ya UPI", "UPI inaamini nini", "imani kwa Mungu", "chuo ni cha kidini", "falsafa ya taasisi"],
    "campuses": ["ULK iko wapi", "ULK ina kampasi ngapi", "kampasi ziko wapi", "anwani ya chuo", "kuna kampasi Gisenyi", "UPI iko wapi", "ULK inapatikana wapi"],
    "contact": ["nawezaje kuwasiliana na ULK", "nambari ya simu ya ULK", "barua pepe ya chuo", "mawasiliano", "tovuti ya ULK", "mawasiliano ya UPI", "simu ya Gisenyi", "nipigie wapi"],
    "schools": ["ULK ina shule ngapi", "orodha ya shule", "ni shule zipi zipo", "vitivo vya ULK", "idara za ULK"],
    "school_education": ["niambie kuhusu shule ya elimu", "programu za elimu", "nataka kuwa mwalimu", "kozi za ualimu"],
    "school_economics": ["shule ya uchumi na biashara", "kozi za biashara", "programu za uchumi"],
    "school_law": ["shule ya sheria", "mna kozi ya sheria", "nataka kuwa wakili", "kitivo cha sheria"],
    "school_social": ["shule ya sayansi ya jamii", "programu za sayansi ya jamii", "kozi za mahusiano ya kimataifa"],
    "school_science_tech": ["shule ya sayansi na teknolojia", "programu za kompyuta", "nataka kusoma kompyuta", "naweza kusoma nini kwenye sayansi ya kompyuta"],
    "bachelor_list": ["mna programu gani za shahada ya kwanza", "orodha ya kozi zote", "naweza kusoma nini ULK", "shahada zipi zinapatikana", "kozi mnazotoa"],
    "masters_list": ["mna masters gani", "orodha ya masters", "programu za mba", "nataka kusoma masters", "kozi za uzamili"],
    "study_modes": ["mna masomo ya jioni", "masomo ya wikendi", "programu ya likizo", "naweza kusoma nikifanya kazi", "njia za kusoma ni zipi", "mchana au jioni"],
    "durations_general": ["shahada ya kwanza inachukua miaka mingapi", "muda wa programu", "masters inachukua muda gani", "nitahitimu baada ya miaka mingapi"],
    "campus_programmes": ["programu zipi zinapatikana Gisenyi", "kozi zinazotolewa Kampasi ya Kigali", "naweza kusoma nini Gisenyi", "programu kwa kila kampasi"],
    "admission_ug": ["mahitaji ya kujiunga na shahada ya kwanza", "nyaraka za kujiunga na bachelor", "ninahitaji nini kujisajili", "mahitaji ya mwaka wa kwanza", "nimemaliza sekondari ninahitaji nini"],
    "admission_masters": ["mahitaji ya kujiunga na masters", "nyaraka za masters", "mahitaji ya mba", "udahili wa uzamili"],
    "admission_general": ["mahitaji ya udahili", "nawezaje kujiunga na ULK", "nawezaje kujisajili", "nataka kusoma ULK", "mchakato wa kuomba", "nitaombaje"],
    "equivalence": ["equivalence ni nini", "nina cheti cha nje", "nawezaje kupata equivalence", "utambuzi wa shahada ya nje", "irembo equivalence"],
    "medical_insurance": ["bima ya afya", "bima ya afya ni kiasi gani", "bima ni lazima", "bima kwa wanafunzi wa kigeni"],
    "registration_fee": ["ada ya usajili", "usajili ni kiasi gani", "kadi ya mwanafunzi ni bei gani", "kuhuisha usajili", "nalipa kiasi gani kujisajili"],
    "fees_overview": ["ada za masomo ni kiasi gani", "kusoma kunagharimu kiasi gani", "ada ya shule", "nalipa kiasi gani", "ULK ni ghali", "muundo wa ada", "gharama za masomo"],
    "fees_same_international": ["wageni wanalipa zaidi", "ada kwa wanafunzi wa kimataifa", "ada ni sawa kwa wageni", "ada za ndani na za kimataifa"],
    "refund": ["ada zinarudishwa", "sera ya kurudisha pesa", "naweza kurudishiwa pesa", "nililipa mara mbili", "kurejeshewa ada"],
    "thesis_fees": ["ada ya usimamizi wa tasnifu", "ada ya shahada na joho", "gharama ya kuhitimu", "joho ni bei gani", "ada za mwisho wa masomo"],
    "bank": ["akaunti za benki", "nilipie wapi ada", "namba ya akaunti ya kulipia", "benki gani naweza kutumia", "nalipaje ada ya masomo", "akaunti ya equity"],
    "library": ["ULK ina maktaba", "vitabu vingapi maktabani", "maktaba ya kidijitali", "kompyuta ngapi maktabani", "maktaba ni kubwa"],
    "hostels": ["ULK ina hosteli", "malazi ya wanafunzi", "nitakaa wapi", "mabweni ya wanafunzi", "nyumba za wanafunzi"],
    "upi_departments": ["mna kozi gani katika UPI", "UPI ina kozi gani", "kozi za UPI", "UPI inafundisha nini", "UPI ina idara gani", "idara za polytechnic", "uhandisi wa ujenzi na umeme", "kozi za uhandisi zipi", "naweza kusoma nini UPI"],
    "upi_programmes": ["UPI inatoa programu gani", "advanced diploma ni nini", "b-tech ni nini", "tofauti ya advanced diploma na b-tech", "ngazi a0 na a1"],
    "upi_short_course": ["kozi fupi UPI", "mafunzo ya linesman", "mna mafunzo mafupi", "linesman training"],
    "upi_vs_ulk": ["tofauti ya ULK na UPI", "UPI ni sehemu ya ULK", "chuo kikuu au polytechnic", "ULK au UPI"],
    "fee_extremes": ["ni programu ipi ya bei nafuu zaidi", "programu ya bei nafuu zaidi ni ipi", "kozi ghali zaidi", "ada ya chini kabisa", "shahada ipi inagharimu zaidi", "programu nafuu"],
    "link_schoolgear": ["kiungo cha kuangalia alama zangu", "naweza kuona wapi matokeo yangu", "kustahili kufanya mitihani", "kiungo cha schoolgear", "naangalia wapi alama za mtihani", "je nimeruhusiwa kufanya mtihani"],
    "link_attendance": ["nasajili wapi kozi", "kiungo cha usajili wa kozi mtandaoni", "naangalia wapi asilimia ya mahudhurio", "kiungo cha mahudhurio", "usajili wa moduli mtandaoni"],
    "link_elearning": ["kiungo cha elearning", "jukwaa la elearning liko wapi", "kiungo cha masomo mtandaoni", "napata wapi nyenzo za kozi", "kufikia elearning"],
    "links_all": ["nipe viungo vyote", "viungo muhimu vya wanafunzi"],
    "academic_calendar": ["kalenda ya masomo", "kalenda ya ULK", "mwaka wa masomo unaanza lini", "masomo yanaanza lini", "muhula unaanza lini", "udahili unaanza lini", "mitihani ni lini", "tarehe za mitihani", "mahafali ni lini", "tarehe ya mahafali", "likizo ni lini", "likizo ya Krismasi", "mwaka wa masomo unaisha lini", "mafunzo kwa vitendo ni lini", "mwisho wa kutetea", "tarehe muhimu"],
    "registration_documents": ["nyaraka zinazohitajika kwa usajili", "nahitaji nyaraka gani kujisajili", "nyaraka za kujisajili ULK", "niende na nini kujisajili", "orodha ya nyaraka za usajili", "je nahitaji pasipoti kujisajili"],
    "visa_letter": ["mahitaji ya barua ya pendekezo la visa", "nawezaje kupata barua ya visa", "barua ya visa", "nyaraka za barua ya visa", "nahitaji visa ya mwanafunzi", "mahitaji ya visa ya wanafunzi", "mimi ni mwanafunzi wa kimataifa nahitaji visa"],
    "course_modules": ["moduli za mwaka wa 2 software engineering", "orodha ya kozi za mwaka wa 1", "moduli za software engineering", "tutasoma nini mwaka wa 3", "masomo ya mwaka wa pili", "moduli kwa kila mwaka", "masomo ya mwaka wa mwisho"],
    "course_search": ["kozi gani inafundisha python", "naweza kujifunza wapi machine learning", "kuna moduli kuhusu cloud computing", "kozi gani inahusu mbinu za utafiti", "moduli kuhusu ujasiriamali", "moduli gani inahusu takwimu"],
    "followup": ["na Gisenyi", "je jioni", "na Kigali", "na programu ya mchana", "vipi likizo", "na kampasi ya Gisenyi"],
}

TEMPLATES = {
    "prog_fees": ["ada ya {p} ni kiasi gani", "{p} inagharimu kiasi gani {c}", "gharama ya {p} {m}", "nalipa kiasi gani kwa {p} {c}", "ada za {p} {c} {m}", "bei ya {p}", "{p} ada"],
    "prog_duration": ["{p} inachukua muda gani", "{p} ni miaka mingapi", "muda wa {p}", "nitasoma {p} kwa miaka mingapi", "{p} muda"],
    "prog_campus": ["{p} inapatikana {c}", "naweza kusoma {p} {c}", "kampasi gani inatoa {p}", "{p} inafundishwa wapi", "je {p} ipo {c}"],
    "prog_info": ["niambie kuhusu {p}", "mna {p}", "mnatoa {p}", "nataka kusoma {p}", "taarifa kuhusu {p}", "ninapenda {p}", "{p} ni nini"],
}
PHRASES = dict(p=["sheria", "uhasibu", "uchumi", "fedha", "data science", "uhandisi programu", "mitandao", "teknolojia umeme", "uhandisi ujenzi", "mba masoko",
                  "utawala", "sayansi kompyuta"],
               c=["", "", "kigali", "gisenyi", "Gisenyi", "Kigali"], m=["", "", "mchana", "jioni", "wikendi", "likizo"])

ANSWERS = {
    "greeting": ["Habari! 👋 Mimi ni msaidizi wa ULK & UPI. Niulize kuhusu programu, ada, udahili, kampasi au mawasiliano.",
                 "Hujambo! 😊 Nikusaidie nini kuhusu Kigali Independent University (ULK) au ULK Polytechnic Institute (UPI)?"],
    "how_are_you": "Niko vizuri, asante kwa kuuliza! 😊 Nikusaidie nini?",
    "user_fine": "Nafurahi kusikia hivyo! 😊 Ungependa kujua nini kuhusu ULK au UPI?",
    "bot_name": "Mimi ni Msaidizi wa ULK & UPI 🤖 - chatbot inayotumia NLP na mtandao wa neva wa kina (deep learning) uliofunzwa kwa taarifa rasmi za ULK na UPI za 2026-2027. "
                "Najibu kuhusu programu, ada, udahili, kampasi na mawasiliano.",
    "capabilities": "Naweza kusaidia kuhusu:\n• Programu (shahada ya kwanza, master, MBA, Advanced Diploma & B-Tech ya UPI) na muda wake\n"
                    "• Ada za masomo na usajili, kwa kila kampasi na aina ya masomo (mchana / jioni)\n• Mahitaji ya udahili\n"
                    "• Akaunti za benki • Kampasi, mawasiliano, maktaba, hosteli\n• Maono, dhamira, falsafa na maadili ya UPI\n\n"
                    "Jaribu: « Sheria Gisenyi jioni ni kiasi gani? » au « Dhamira ya UPI ni ipi? »",
    "thanks": ["Karibu sana! 😊 Kuna kingine?", "Nimefurahi kusaidia! Uliza tena wakati wowote."],
    "goodbye": ["Kwaheri! 👋 Karibu ULK.", "Tutaonana! 😊"],
    "compliment": "Asante, unanifurahisha! 😊 Kuna kingine nikusaidie?",
    "affirm": "Sawa! Ungependa kujua nini?",
    "negate": "Hakuna shida! Ukiwa na swali jingine uliza tu. 😊",
    "out_of_scope": "Hilo liko nje ya ninachojua 🤔. Ninahusu Kigali Independent University (ULK) na ULK Polytechnic Institute (UPI) tu - programu, ada, udahili, kampasi na mawasiliano.",
    "not_in_brochure": "Sina taarifa hiyo 📄, na sipendi kukisia. Tafadhali wasiliana na ULK moja kwa moja:\n• Kigali: info@ulk.ac.rw - 0788304086\n"
                       "• Gisenyi: info.gisenyi@ulk.ac.rw - 0788308792\n• UPI: polytechnic.institute@ulk.ac.rw - +250 788304086\nTovuti: www.ulk.ac.rw",
    "about": "🎓 **Kigali Independent University ULK** ni chuo kikuu binafsi kilichoidhinishwa na kinachoongoza, kilichoanzishwa **1996**. Hadi sasa wanafunzi **42,958** kutoka mataifa zaidi ya 25 wamehitimu ULK. "
             "Kauli mbiu: *Science & Conscience*. Ina kampasi mbili (Kigali na Gisenyi), shule tano zinazotoa Shahada ya kwanza (Elimu; Uchumi na Biashara; Sheria; Sayansi ya Jamii; Sayansi na Teknolojia) "
             "na Masters/MBA 16.\n🛠️ **ULK Polytechnic Institute (UPI)** ni taasisi binafsi ya elimu ya juu ya ufundi iliyoanzishwa **2 Oktoba 2014**: Advanced Diploma (A1) na B-Tech (A0) katika "
             "uhandisi wa ujenzi na uhandisi wa umeme na elektroniki, pamoja na kozi fupi ya linesman. Wahitimu 2,346 kutoka nchi zaidi ya 25. Kauli mbiu: *Science, Conscience and Skills*.",
    "founded": "• **ULK** - ilianzishwa **1996**; chuo kikuu binafsi kilichoidhinishwa na kinachoongoza.\n• **UPI** - ilianzishwa **2 Oktoba 2014**; inaongozwa na sheria nambari 010/2021 ya 16/2/2021 "
               "na amri za Waziri nambari 001/MINEDUC/2021 na 003/MINEDUC/2021 za 20/10/2021 (mpangilio wa elimu, viwango vya elimu na Rwanda Qualification Framework).",
    "graduates": "• ULK: wahitimu **42,958** kutoka mataifa zaidi ya 25\n• UPI: wahitimu **2,346** (tangu 2014) kutoka nchi zaidi ya 25\nZote hupokea wanafunzi wa ndani na wa kimataifa.",
    "motto": "• ULK: **« Science & Conscience »**\n• UPI: **« Science, Conscience and Skills »**",
    "values": "ULK na UPI zimejengwa juu ya maadili manne: **Uadilifu (Integrity), Unyenyekevu (Humility), Azma (Determination) na Ubora (Excellence)**.",
    "vision": "**Maono ya UPI:** kwa kuzingatia maono ya Serikali ya Rwanda ya kukuza ujuzi wa vitendo, ULK Polytechnic Institute inalenga kuwa taasisi ya kipekee ya ubora yenye ujuzi wa vitendo na "
              "wanafunzi wenye hamasa kubwa na maadili ya hali ya juu. (Sina maono rasmi ya ULK.)",
    "mission": "**Dhamira ya UPI:** kuelimisha, kufundisha, kufanya miradi ya kiufundi na kuhudumia jamii; kuwapa wanafunzi ujuzi wa ushindani, ubunifu na uvumbuzi utakaosaidia kupata suluhisho katika soko la ajira. "
               "(Sina dhamira rasmi ya ULK.)",
    "objectives": "**Malengo ya UPI:**\n• Kuchangia kujenga uwezo kwa ujuzi wa vitendo\n• Kukuza ubunifu wa miradi inayohudumia jamii\n• Kutoa mafunzo ya kiufundi kwa mafundi wa kati kukidhi mahitaji ya jamii\n"
                  "• Kuhudumia jamii\n• Kufundisha mafundi wenye uwezo na maadili ya kijamii na kiraia\n• Kufundisha mafundi wabunifu na wanaojiajiri",
    "philosophy": "**Falsafa ya UPI:**\n1. Kuwa na imani kwa Mungu\n2. Kujua dhamira yako duniani\n3. Kuishi maadili mema\n4. Kuwa na mawazo chanya",
    "campuses": "ULK ina **kampasi mbili**:\n• **Kampasi ya Kigali** - S.L.P. 2280 Kigali\n• **Kampasi ya Gisenyi** - S.L.P. 243 Gisenyi\n"
                "Hakuna kampasi iliyotajwa kwa UPI: polytechnic.institute@ulk.ac.rw, +250 788304086, www.ulkpolytechnic.ac.rw.",
    "schools": "ULK ina **shule tano** zinazotoa Shahada ya kwanza:\nA. **Shule ya Elimu**\nB. **Shule ya Uchumi na Masomo ya Biashara** (Economics, Accounting, Finance)\nC. **Shule ya Sheria**\n"
               "D. **Shule ya Sayansi ya Jamii** (International Relations, Development Studies)\nE. **Shule ya Sayansi na Teknolojia** (Computer Science: Networking, Software Engineering, Data Science)\n"
               "Pia Masters/MBA 16. UPI ni tofauti: Civil Engineering na Electrical & Electronics Engineering.",
    "school_education": "**Shule ya Elimu** (miaka 4 mchana / 5 likizo):\n*Sciences in Education:* Biology & Chemistry (Kampasi ya Kigali pekee) - 540,000 Rwf kwa mwaka; Mathematics & Physics na "
                        "Computer Science & Physics - 540,000 Kigali / 450,000 Gisenyi\n*Languages & Humanities:* 450,000 Kigali / 420,000 Gisenyi kwa mwaka: Geography & History; English & French; "
                        "English & Kinyarwanda; English & Kiswahili",
    "school_economics": "**Shule ya Uchumi na Masomo ya Biashara** (miaka 3): Shahada ya **Economics**, **Accounting** na **Finance**.\nKwa mwaka: Kigali - 660,000 (mchana) / 720,000 (jioni na wikendi); "
                        "Gisenyi - 510,000 (mchana) / 570,000 (jioni na wikendi) Rwf.",
    "school_law": "**Shule ya Sheria**: **Bachelor of Law** (miaka 3). Kwa mwaka: 660,000 Rwf (mchana) / 720,000 Rwf (jioni na wikendi) Kigali na Gisenyi. Masters zinazohusiana: Public International Law; "
                  "International Economics & Business Law.",
    "school_social": "**Shule ya Sayansi ya Jamii** (miaka 3): **International Relations** na **Development Studies**. Kwa mwaka: Kigali - 660,000 (mchana) / 720,000 (jioni na wikendi); "
                     "Gisenyi - 510,000 (mchana) / 570,000 (jioni na wikendi) Rwf.",
    "school_science_tech": "**Shule ya Sayansi na Teknolojia - Computer Science**: Bachelor of Computer Science (miaka 4) katika **Networking**, **Software Engineering** au **Data Science**.\n"
                           "Kwa mwaka: Kigali - 750,000 (mchana) / 810,000 (jioni); Gisenyi - 540,000 (mchana) / 600,000 (jioni) Rwf.",
    "bachelor_list": "**Programu za Shahada ya kwanza ULK (Kigali & Gisenyi):**\n• *Elimu:* Biology & Chemistry (Kigali pekee); Mathematics & Physics; Computer Science & Physics; Geography & History; "
                     "English & French; English & Kinyarwanda; English & Kiswahili\n• *Uchumi na Biashara:* Economics; Accounting; Finance\n• *Sheria:* Law\n"
                     "• *Sayansi ya Jamii:* International Relations; Development Studies\n• *Computer Science:* Networking; Software Engineering; Data Science\n"
                     "Pia Masters/MBA (sema « orodha ya masters ») na Advanced Diploma/B-Tech ya UPI (sema « programu za UPI »).",
    "masters_list": "**Masters za ULK (miaka 2, 160,000 Rwf kwa moduli):**\n*Moduli 10:* Business Administration; Finance; Accounting; Science in Economics (MSc); Governance; Development Studies; "
                    "Public International Law; International Economics & Business Law; Science in Internet Systems (MSc)\n*Moduli 16 (MBA):* Finance; Marketing; Accounting; Project Management; "
                    "Human Resource Management; Procurement & Supply Chain Management\n*Moduli 14:* MSc Software Engineering\nUsimamizi (tasnifu), shahada na joho: 360,000 Rwf.",
    "study_modes": "Aina za masomo ULK:\n• **Mchana** na **Jioni na Wikendi** (Economics, Finance, Accounting, International Relations, Development Studies, Law; Computer Science: mchana na jioni)\n"
                   "• **Elimu**: miaka 4 (mchana) au miaka 5 (likizo)\nUPI: Advanced Diploma ya mchana na ya jioni; B-Tech ni ya mwaka 1. Sina ratiba kamili.",
    "durations_general": "**Muda ULK:** Elimu miaka 4 (mchana) / 5 (likizo); Economics, Accounting, Finance, International Relations, Development Studies na Law miaka 3; "
                         "Computer Science miaka 4; Masters/MBA miaka 2.\n**UPI:** Advanced Diploma miaka 3; B-Tech mwaka 1.",
    "admission_ug": "**Mahitaji ya kujiunga na Shahada ya kwanza (ULK):**\n1. Nakala ya cheti cha sekondari iliyothibitishwa na mthibitishaji\n2. Equivalence kwa cheti cha nje (www.irembo.gov.rw)\n"
                    "3. Bima ya afya: 80,000 Rwf (lazima kwa wanafunzi wa kimataifa)\n4. Nakala ya kitambulisho/pasipoti\nUsajili: 45,000 Rwf (kadi ya mwanafunzi imejumuishwa).",
    "admission_masters": "**Mahitaji ya kujiunga na Masters (ULK):**\n1. Nakala zilizothibitishwa za cheti cha sekondari, shahada na matokeo\n2. Equivalence kwa shahada ya nje (www.irembo.gov.rw)\n"
                         "3. Kwa mahitaji kamili tembelea www.hec.gov.rw\n4. Nakala ya kitambulisho/pasipoti\n5. Ada hulipwa kwa moduli: 160,000 Rwf\n6. Kuhuisha usajili (baada ya mwaka 1): 45,000 Rwf\n"
                         "7. Bima ya afya: 80,000 Rwf (wanafunzi wa kimataifa)",
    "admission_general": "**Kujiunga na ULK:**\n*Shahada ya kwanza:* nakala ya cheti cha sekondari iliyothibitishwa; equivalence kwa cheti cha nje (www.irembo.gov.rw); nakala ya kitambulisho/pasipoti; "
                         "bima 80,000 Rwf kwa wanafunzi wa kimataifa.\n*Masters:* nakala zilizothibitishwa za vyeti na matokeo; equivalence ikiwa ni ya nje; kitambulisho/pasipoti; 160,000 Rwf kwa moduli.\n"
                         "Usajili: 45,000 Rwf. Sina hatua za kuomba - andika info@ulk.ac.rw. (UPI: usajili 45,000 Rwf; bima 80,000 Rwf kwa wageni; polytechnic.institute@ulk.ac.rw.)",
    "equivalence": "Ikiwa cheti au shahada yako ni **ya nje**, unahitaji **equivalence** unayoipata kwa kuomba kupitia **www.irembo.gov.rw**. Kwa mahitaji ya Masters tazama pia **www.hec.gov.rw**.",
    "medical_insurance": "**Bima ya afya: 80,000 Rwf**, ni lazima kwa **wanafunzi wa kimataifa** (ULK na UPI).",
    "registration_fee": "**Ada ya usajili: 45,000 Rwf** (kadi ya mwanafunzi imejumuishwa) ULK na UPI. Kwa wanafunzi wa Masters, **kuhuisha usajili** (baada ya mwaka 1) ni **45,000 Rwf**.",
    "fees_overview": "**Muhtasari wa ada (kwa mwaka isipokuwa imeelezwa):**\n• Usajili: 45,000 Rwf\n• Elimu: 420,000-540,000 Rwf kulingana na programu na kampasi\n"
                     "• Economics, Finance, Accounting, Int. Relations, Development Studies: 510,000-720,000 Rwf; Law: 660,000-720,000 Rwf\n• Computer Science: 540,000-810,000 Rwf\n"
                     "• Masters/MBA: 160,000 Rwf kwa moduli (moduli 10, 14 au 16 kwa miaka 2)\n• UPI Advanced Diploma: 690,000 (mchana) / 750,000 (jioni); B-Tech: 1,200,000 Rwf kwa programu ya mwaka 1\n"
                     "• Bima ya afya (wa kimataifa): 80,000 Rwf\nNitajie programu (na kampasi/mchana/jioni) nikupe kiasi kamili.",
    "fees_same_international": "Ada za utawala na masomo ni **zilezile kwa wanafunzi wa ndani na wa kimataifa**. Wa kimataifa hulipa zaidi **bima ya afya ya 80,000 Rwf**.",
    "refund": "Ada za usajili na masomo **hazirudishwi, isipokuwa pale umelipa mara mbili**.",
    "thesis_fees": "**Usimamizi (tasnifu/mradi), shahada na joho:**\n• ULK, sehemu ya Elimu na Economics/Business: 250,000 Rwf; sehemu ya Sayansi ya Jamii/Law/Science & Technology: 230,000 Rwf "
                   "(thibitisha kwa programu yako na uandikishaji)\n• ULK Masters: 360,000 Rwf\n• UPI Advanced Diploma: 250,000 Rwf\n• UPI B-Tech: 360,000 Rwf",
    "library": "📚 ULK ina **maktaba halisi yenye zaidi ya vitabu 125,591** na **maktaba za kidijitali zenye zaidi ya kompyuta 400**.",
    "hostels": "🏠 ULK ina **hosteli za wanafunzi**, lakini bei na utaratibu wa kuweka nafasi haupo. Wasiliana na kampasi (Kigali: info@ulk.ac.rw; Gisenyi: info.gisenyi@ulk.ac.rw).",
    "upi_departments": "UPI ina **idara mbili**:\n**A. Civil Engineering (CE)** - Construction Technology; Land Survey Engineering.\n"
                       "**B. Electrical and Electronics Engineering (EEE)** - Electrical Technology; Electronics and Telecommunication Technology.\n"
                       "Kila moja ina **Advanced Diploma (A1, miaka 3)** na **B-Tech (A0, mwaka 1)**. UPI pia ina kozi fupi ya Linesman.",
    "upi_programmes": "**Programu za UPI:**\n• **Advanced Diploma (A1)** - miaka 3: Electrical Technology; Electronics & Telecommunication Technology; Construction Technology; Land Survey Engineering. "
                      "690,000 Rwf/mwaka (mchana) au 750,000 Rwf/mwaka (jioni).\n• **Bachelor of Technology / B-Tech (A0)** - mwaka 1, chaguo zilezile nne, 1,200,000 Rwf.\n"
                      "Usimamizi (mradi), shahada na joho: 250,000 Rwf (Advanced Diploma) / 360,000 Rwf (B-Tech).",
    "upi_short_course": "UPI ina **kozi fupi ya Linesman**. Sina muda, ada wala tarehe - wasiliana na polytechnic.institute@ulk.ac.rw au +250 788304086.",
    "link_schoolgear": "🎓 Angalia **ustahiki wa mitihani na alama zako** kwenye SchoolGear:\nhttps://ulk.schoolgear.co.rw",
    "link_attendance": "📝 Sajili kozi zako mtandaoni na uangalie **asilimia ya mahudhurio** hapa:\nhttps://attendance.ulk.ac.rw",
    "link_elearning": "💻 Jukwaa la **E-learning** la ULK:\nhttps://elearningv2.ulk.ac.rw",
    "links_all": "🔗 **Viungo vya wanafunzi wa ULK:**\n• E-learning: https://elearningv2.ulk.ac.rw\n• SchoolGear (ustahiki wa mitihani na alama): https://ulk.schoolgear.co.rw\n• Mahudhurio na usajili wa kozi mtandaoni: https://attendance.ulk.ac.rw",
    "registration_documents": "📄 **Nyaraka zinazohitajika kwa usajili ULK:**\n1. Equivalence (kwa vyeti kutoka nchi nyingine - www.irembo.gov.rw)\n2. Pasipoti halali\n3. Visa\n4. Cheti cha shule ya sekondari\n5. Malipo ya ada ya usajili (45,000 Rwf)\n\nKwa swali lako mahususi, wasiliana na info@ulk.ac.rw.",
    "visa_letter": "🛂 **Mahitaji ya barua ya pendekezo la visa** (wanafunzi wa kimataifa):\n1. Kitambulisho halali cha mwanafunzi\n2. Risiti ya malipo ya ada ya masomo\n3. Risiti ya malipo ya ada ya maombi ya visa\n4. Pasipoti halisi (nakala ya kimwili)\n5. Cheti cha kutokuwa na rekodi ya uhalifu (police clearance)\n\n**Kumbuka:** wanafunzi wote lazima waombe visa za wanafunzi kupitia wakala aliyeidhinishwa na chuo, kwa mujibu wa pendekezo la uhamiaji.",
    "upi_vs_ulk": "• **ULK** - chuo kikuu: Shahada ya kwanza (Elimu, Uchumi na Biashara, Sheria, Sayansi ya Jamii, Computer Science) na Masters/MBA, kampasi za Kigali na Gisenyi.\n"
                  "• **UPI (ULK Polytechnic Institute)** - taasisi ya ufundi: Advanced Diploma (A1, miaka 3) na B-Tech (A0, mwaka 1) katika uhandisi wa ujenzi na umeme & elektroniki.\n"
                  "Chagua kulingana na kama unataka shahada ya chuo kikuu au mafunzo ya ufundi wa vitendo.",
}


# ---- extra small talk (bored, chat, hobbies, meaning of life, study motivation)
PATTERNS.update({'user_bored': ['nimechoka kukaa bila kazi', 'nimechoshwa', 'sina cha kufanya', 'inachosha', 'nimechoka sana sina kitu cha kufanya'], 'chat_request': ['tuzungumze', 'naweza kuzungumza nawe', 'nataka kuzungumza', 'ongea nami', 'tupige stori', 'tuongee kidogo'], 'user_hobby': ['napenda mpira wa miguu', 'napenda muziki', 'nacheza mpira', 'napenda kusoma vitabu', 'napenda filamu', 'napenda michezo', 'napenda kucheza dansi', 'napenda kusafiri'], 'life_meaning': ['maana ya maisha ni nini', 'kwa nini tupo', 'lengo la maisha ni nini', 'furaha ni nini', 'unaamini Mungu'], 'study_motivation': ['nimechoka kusoma', 'sijisikii kusoma', 'sina motisha', 'nipe motisha', 'nahitaji kutiwa moyo', 'kusoma ni ngumu', 'nataka kuacha masomo', 'nimechoka na mitihani']})
ANSWERS.update({'user_bored': 'Umechoshwa? Tubadilishe hilo! 😄 Niombe utani, au tazama masomo ya programu yako, kalenda ya masomo au ada.', 'chat_request': 'Bila shaka, nafurahi kuzungumza! 😊 Najua mengi kuhusu ULK na UPI, lakini niambie unachofikiria.', 'user_hobby': 'Inapendeza! 😊 Mimi ni chatbot tu, siwezi kushiriki, lakini furahia. Kuhusu masomo, niko hapa.', 'life_meaning': 'Swali kubwa! 🤔 Mimi ni chatbot, nawaachia wanafalsafa - kauli mbiu ya ULK, “Science et Conscience”, ni mwanzo mzuri. Nikusaidie nini kuhusu ULK au UPI?', 'study_motivation': 'Unaweza! 💪 Pumzika kidogo, jiwekee lengo dogo leo, na ujizawadi ukimaliza. Kila somo unalomaliza ni hatua kuelekea shahada. Ikiwa ni nzito, ongea na mhadhiri au mshauri.'})


# ---- from the ULK website (phd, social media, online services, international students, facts, hostels, registration extras)
PATTERNS.update({'phd_programme': ['mna PhD', 'PhD katika ULK', 'PhD ya usimamizi wa biashara', 'ada ya PhD ni kiasi gani', 'PhD inachukua muda gani', 'masharti ya kujiunga na PhD', 'shahada ya uzamivu'], 'social_media': ['facebook ya ULK', 'ULK ina mitandao ya kijamii', 'youtube ya ULK', 'twitter ya ULK', 'ukurasa wa facebook wa chuo', 'nawezaje kufuata ULK'], 'online_resources': ['msaada wa kiufundi wa ULK', 'helpdesk ya ULK', 'maktaba ya kidijitali mtandaoni', 'hifadhi ya kidijitali ya utafiti', 'machapisho ya ULK', 'jarida la kisayansi la ULK', 'rasilimali za maktaba ya mtandaoni'], 'intl_students': ['mimi ni mwanafunzi wa kimataifa', 'taarifa kwa wanafunzi wa kimataifa', 'wanafunzi wa kigeni wanapataje visa', 'wiki ya utambulisho', 'mwelekeo kwa wanafunzi wapya', 'nani anasaidia visa'], 'ulk_facts': ['ULK ina walimu wangapi', 'ULK ina kompyuta ngapi', 'wanafunzi wangapi wanapata msaada wa kifedha', 'ULK kwa idadi', 'takwimu za ULK', 'ukweli na namba za ULK']})
ANSWERS.update({'phd_programme': '🎓 **PhD katika Utawala wa Biashara** (tovuti ya ULK):\n• Utaalamu: Uhasibu, Fedha, Usimamizi\n• Muda: miaka 4 - masomo ya wikendi - Kigali - Kiingereza\n• Ada: 12,000,000 RWF\n• Ada ya maombi: 100,000 RWF (hairudishwi)\n• Masharti: shahada ya uzamili katika fani husika (tovuti inasema itathibitishwa), dhana ya utafiti, vyeti na nakala za matokeo, wasifu (CV), barua ya motisha ya utafiti, barua mbili za mapendekezo kutoka kwa wasomi, kitambulisho au pasipoti, uthibitisho wa malipo ya ada ya maombi.\n• Utaratibu: chagua utaalamu, andaa nyaraka, omba kupitia portal ya mtandaoni, kisha mahojiano, uamuzi wa udahili na maelekezo ya usajili.', 'social_media': '🌐 **ULK mtandaoni:**\n• Facebook: https://www.facebook.com/ulknews.ulk\n• Twitter/X: https://twitter.com/ulk_info\n• YouTube: https://www.youtube.com/channel/UCD0nQ8PBTdjfQp2CB8JlWtg\n• Flickr (picha): https://www.flickr.com/photos/143119478@N06/albums\n• Tovuti: https://ulk.ac.rw', 'online_resources': '💻 **Huduma za mtandaoni (tovuti ya ULK):**\n• Msaada (helpdesk): https://support.ulk.ac.rw\n• Rasilimali za maktaba ya kielektroniki: https://ulk.ac.rw/e-library-resources/\n• Maktaba ya kidijitali: https://ulk.ac.rw/digital-library-2/ (viungo vya Library Genesis na Perlego)\n• Hifadhi ya utafiti: http://drepository.ulk.ac.rw:8080/xmlui/\n• Machapisho: https://ulk.ac.rw/publications/ na https://ulk.ac.rw/scientific-journals/', 'intl_students': '🌍 **Wanafunzi wa kimataifa (tovuti ya ULK):**\n• Ofisi ya Masuala ya Wanafunzi inasaidia wanafunzi wa kimataifa kupata visa (niulize kuhusu *barua ya pendekezo la visa*).\n• Wanafunzi wapya hushiriki **wiki ya utambulisho**: ziara ya chuo, maelezo ya idara na kukutana na wanafunzi wa zamani.\n• Malazi: hosteli Gisenyi; Kigali chuo kinasaidia kupata makazi nafuu karibu.\n• Udahili: masharti ya Wizara ya Elimu au equivalence kwa wageni.\nMawasiliano: info@ulk.ac.rw', 'ulk_facts': '📊 **ULK kwa namba (tovuti):** ilianzishwa 1996 • wahitimu 42,958 • walimu 211 • wanafunzi 2,882 wanaopata msaada wa kifedha • kompyuta 1,326.'})
ANSWERS.update({'hostels': '🏠 **Malazi (tovuti ya ULK):**\n• **Gisenyi:** hosteli zipo kwa wanafunzi wa ndani na wa kimataifa. Ada ya kila mwezi inajumuisha maji, umeme, intaneti ya wireless na milo (kiasi hakijachapishwa mtandaoni).\n• **Kigali:** bado hakuna hosteli - timu ya chuo inasaidia wanafunzi wa kimataifa kupata makazi nafuu karibu.\nKwa bei: info@ulk.ac.rw (Kigali); info.gisenyi@ulk.ac.rw (Gisenyi).'})
_r = ANSWERS['registration_documents']
ANSWERS['registration_documents'] = (_r[0] if isinstance(_r, list) else _r) + '\n\nTovuti ya ULK inaongeza: nakala ya cheti iliyothibitishwa na mthibitishaji, fomu ya usajili iliyojazwa, picha nne za pasipoti, nakala ya kitambulisho na uthibitisho wa malipo ya ada ya usajili. Usajili wa kuchelewa: andikia Kamati ya Udahili ukitoa sababu, ndani ya siku kumi na tano baada ya mwisho wa kipindi cha usajili.'


ANSWERS['language'] = '**Kozi zote hufundishwa kwa Kiingereza**, isipokuwa kozi za lugha kama Kifaransa au Kinyarwanda zinazofundishwa kwa lugha hizo. ULK pia ina mchanganyiko wa elimu kama Kiingereza & Kifaransa, Kiingereza & Kinyarwanda na Kiingereza & Kiswahili.\n\nChatbot inaelewa na kujibu kwa **English, Français, Kinyarwanda, Kiswahili na العربية** - andika kwa lugha yako nami nitajibu kwa hiyo (au sema "ongea Kiingereza").'

PATTERNS['language'] = list(PATTERNS.get('language', [])) + ['mnafundisha kwa lugha gani', 'kozi zinafundishwa kwa lugha gani', 'mnafundisha kwa kiingereza', 'masomo ni kwa kiingereza', 'lugha ya kufundishia ni ipi', 'mnafundisha kwa kifaransa', 'kila kitu kinafundishwa kwa kiingereza']

# UPI programmes laid out like the ULK list: fields (departments) first, then levels and fees
ANSWERS["upi_programmes"] = '**Programu za UPI (ULK Polytechnic Institute):**\n• *Civil Engineering:* Construction Technology; Land Survey Engineering\n• *Electrical & Electronics Engineering:* Electrical Technology; Electronics & Telecommunication Technology\n• *Ngazi:* **Advanced Diploma (A1)** - miaka 3; **Bachelor of Technology / B-Tech (A0)** - mwaka 1. Kila fani ina ngazi zote mbili.\n• *Ada:* Advanced Diploma 690,000 Rwf/mwaka (mchana) au 750,000 Rwf/mwaka (jioni); B-Tech 1,200,000 Rwf. Usimamizi (mradi), shahada na joho: 250,000 Rwf (Advanced Diploma) / 360,000 Rwf (B-Tech).\nPia Bachelor za ULK (sema « orodha ya bachelors ») na Masters/MBA (sema « orodha ya masters »).'
