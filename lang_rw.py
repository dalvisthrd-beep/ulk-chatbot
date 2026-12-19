"""Kinyarwanda language pack.  (Please have a native speaker review the wording.)"""
UI = dict(
    tuition="Amafaranga y'ishuri:", per_year="ku mwaka", whole="(ku masomo yose)",
    modules_line="– {mod} Rwf kuri buri modile × modile {n} = {tot} Rwf mu {dur} (igiteranyo cyabazwe; amafaranga yo kwiyandikisha n'ay'umushinga ntabarirwamo)",
    thesis="– Gukurikirana umushinga/igitabo cy'ubushakashatsi, impamyabumenyi n'ikanzu: {amt} Rwf",
    not_listed="– Ntibitangirwa muri Kampusi ya {campus} (bitangwa gusa muri: {known}).",
    no_mode="– Nta buryo bwa '{mode}' bugaragara kuri aya masomo (buhari: {avail}).",
    duration="Igihe: {d}", level="Ikiciro: {x}", school="Ishuri/Ishami: {x}", campus_line="Kampusi: {x}", and_=" na ",
    only="{c} gusa", offered_both="Bitangwa muri Kampusi ya {a} na {b}", offered_only="Bitangwa muri Kampusi ya {a} gusa",
    yes_avail="Yego, bihari muri Kampusi ya {c}.", no_avail="Oya - bitangirwa muri Kampusi ya {x} gusa.",
    no_campus="Sinzi kampusi itangirwamo aya masomo - baza ubuyobozi.", note="Icyitonderwa: {x}",
    reg="Kwiyandikisha: {r} Rwf (harimo ikarita y'umunyeshuri).", renew=" Kongera kwiyandikisha nyuma y'umwaka 1: {r} Rwf.",
    intl=" Abanyeshuri mpuzamahanga bishyura kandi {m} Rwf y'ubwishingizi bwo kwivuza. Amafaranga angana ku banyarwanda no ku banyamahanga.",
    hint="ℹ️ ULK ifite kandi amasomo ya Masters afite izina risa ({x}). Vuga nka « Master of … » kugira ngo uyabone.",
    ask_prog="Ni ayahe masomo ushaka kuvuga? 🤔 Urugero: *Law*, *Data Science*, *Accounting*, *MBA Finance*, *Education in English & French*, "
             "*Electrical Technology (UPI)*. Ushobora kongeraho kampusi (Kigali / Gisenyi) na Day / Evening.",
    unknown="Simbyumvise neza 🤔. Nshobora gusubiza ibibazo kuri ULK na UPI: amasomo, amafaranga, kwinjira, kampusi, uko bagera, konti za banki, "
            "isomero, icumbi, intego/icyerekezo bya UPI… Wabimbwira ukundi?",
    found="Dore ibyo nabonye:", empty="Andika icyo ushaka maze nkugerageze gufasha 😊",
    phones="Telefoni", email="Imeri", website="Urubuga", kigali_h="ULK Kampusi ya Kigali", gisenyi_h="ULK Kampusi ya Gisenyi",
    upi_h="ULK Polytechnic Institute (UPI)", pobox="P.O. Box",
    bank_all="Amafaranga y'ishuri yishyurwa kuri izi konti za banki:", bank_k="Kampusi ya Kigali (zigaragara no kuri UPI)",
    bank_g="Kampusi ya Gisenyi", bank_upi="Konti za banki za UPI:",
    bank_note="Banza wemeze konti n'ishuri mbere yo kwishyura. Amafaranga yo kwiyandikisha n'ay'amasomo ntasubizwa, "
              "keretse iyo wishyuye kabiri.",
    cp_head="Kampusi ya {c} - amasomo ya Bachelor:",
    cp_note="Amasomo ya Masters/MBA na Advanced Diploma/B-Tech ya UPI ntarahabwa kampusi runaka - baza ubuyobozi aho yigishirizwa.",
    ex_based="Hashingiwe ku mafaranga y'umwaka{scope}:", ex_scope=" muri Kampusi ya {c}", lowest="Make cyane", highest="Menshi cyane (ku mwaka)",
    rwf_year="Rwf ku mwaka", bt="B-Tech ya UPI ni {a} Rwf ku masomo y'umwaka 1 yose (umubare umwe munini cyane).",
    ex_masters="Masters/MBA yishyurwa kuri buri modile (160,000 Rwf, modile 10 kugeza kuri 16).", no_fees="Simbonye amafaranga ahuye.",
    labels={"Day": "Amanywa", "Evening & Weekend": "Nimugoroba & Weekend", "Evening": "Nimugoroba", "Day programme": "Amasomo y'amanywa",
            "Evening programme": "Amasomo y'nimugoroba", "1-year programme": "Amasomo y'umwaka 1",
            "Day (4 yrs) / Holidays (5 yrs)": "Amanywa (imyaka 4) / Mu biruhuko (imyaka 5)"},
    dur={"3 years": "imyaka 3", "4 years": "imyaka 4", "2 years": "imyaka 2", "1 year": "umwaka 1",
         "4 years (day) or 5 years (holidays)": "imyaka 4 (amanywa) cyangwa imyaka 5 (mu biruhuko)"},
    notes={"Offered at Kigali Campus only.": "Bitangwa muri Kampusi ya Kigali gusa."},
)

CAMPUS = {"kigali": "Kigali", "gisenyi": "Gisenyi", "rubavu": "Gisenyi"}
MODE = {"manywa": "day", "amanywa": "day", "nimugoroba": "evening", "weekend": "evening", "impera": "evening",
        "ikiruhuko": "holiday", "ibiruhuko": "holiday", "biruhuko": "holiday"}
LEVEL = dict(master=r"masters?|icyiciro cya gatatu", bachelor=r"icyiciro cya mbere|bachelor", advdip=r"diploma ihanitse", btech=r"btech")

ALIASES = [
    (["b_law", "master_pil"], ["amategeko", "mategeko"]), (["master_pil"], ["amategeko mpuzamahanga"]),
    (["b_acc", "master_acc", "mba_acc"], ["ibaruramari", "accounting"]), (["mba_acc"], ["mba ibaruramari"]),
    (["b_econ", "master_econ"], ["ubukungu"]), (["b_fin", "master_fin"], ["imari", "ubukungu bw imari"]),
    (["b_ir"], ["ububanyi amahanga", "imibanire mpuzamahanga"]), (["b_dev", "master_dev"], ["iterambere", "amasomo iterambere"]),
    (["cs_ds"], ["siyansi amakuru", "ubumenyi amakuru"]), (["cs_net"], ["imiyoboro", "urusobe"]),
    (["cs_net", "cs_se", "cs_ds"], ["ikoranabuhanga", "mudasobwa"]), (["edu_cs_phys"], ["mudasobwa fiziki"]),
    (["edu_bio_chem"], ["ibinyabuzima ubutabire", "ibinyabuzima", "ubutabire"]), (["edu_math_phys"], ["imibare fiziki", "imibare"]),
    (["edu_cs_phys", "edu_math_phys"], ["fiziki"]), (["edu_geo_hist"], ["geografiya amateka", "geografiya", "amateka"]),
    (["edu_eng_fr"], ["icyongereza igifaransa", "igifaransa"]), (["edu_eng_kin"], ["icyongereza ikinyarwanda"]),
    (["edu_eng_kis"], ["icyongereza igiswahili", "igiswahili"]),
    (["mba_mkt"], ["mba marketing", "gucuruza"]), (["mba_hr"], ["abakozi", "imicungire abakozi"]),
    (["mba_psc"], ["amasoko", "ubutumire"]), (["mba_pm"], ["imicungire imishinga", "imishinga"]),
    (["master_gov"], ["imiyoborere"]), (["master_mba_gen"], ["imicungire ubucuruzi", "ubucuruzi"]),
    (["adv_cons", "bt_cons", "adv_survey", "bt_survey"], ["ubwubatsi", "ubwubatsi bw imiturire"]), (["adv_cons", "bt_cons"], ["gutunganya inyubako"]),
    (["adv_survey", "bt_survey"], ["gupima ubutaka", "ubutaka"]),
    (["adv_elec", "bt_elec"], ["amashanyarazi", "ikoranabuhanga amashanyarazi"]),
    (["adv_elect", "bt_elect"], ["elegitoronike", "itumanaho"]),
    (["adv_elec", "bt_elec", "adv_elect", "bt_elect"], ["amashanyarazi elegitoronike"]),
]

PATTERNS = {
    "greeting": ["muraho mumeze mute", "muraho, mumeze mute", "muraho", "mwaramutse", "mwiriwe", "muraho neza", "mwiriwe neza", "mwaramutse neza", "bite", "muraho se", "amakuru yawe"],
    "how_are_you": ["amakuru", "amakuru yawe", "umeze ute", "murumeze mute", "uraho se", "ni amakuru ki", "amakuru yanyu", "ese uri sawa"],
    "user_fine": ["ni meza", "ndi neza", "meze neza", "ni byiza", "ndiho", "nimeza urakoze", "ndumva meze neza"],
    "bot_name": ["witwa nde", "uri nde", "izina ryawe ni irihe", "uri robo", "uri umuntu", "wivuge", "ni nde uvugisha", "uri iki"],
    "capabilities": ["ushobora gukora iki", "mfasha", "ubufasha", "wamfasha ute", "nabaza iki", "ni iki ushobora gusubiza", "nkeneye ubufasha", "ni ibihe bibazo nakubaza"],
    "thanks": ["murakoze", "murakoze cyane", "urakoze", "urakoze cyane", "ndabashimiye", "murakoze kumfasha", "mbashimiye"],
    "goodbye": ["murabeho", "tuzongera tuvugane", "ijoro ryiza", "tuzabonana", "nigendeye", "tuzaba tubonana", "ni byo birahagije", "ntacyo nsigaje"],
    "compliment": ["uri umuhanga", "mwiza cyane", "wakoze neza", "ni byiza cyane", "ushoboye", "uramfashije cyane", "ni byiza"],
    "affirm": ["yego", "sawa", "ni byo", "ok", "nibyo rwose", "yego nyabuneka", "komeza"],
    "negate": ["oya", "oya urakoze", "nta kindi", "sinshaka", "ntacyo", "oya murakoze"],
    "out_of_scope": ["ikirere cyifashe gute", "perezida w'u rwanda ni nde", "umurwa mukuru w'ubufaransa", "ni nde watsinze igikombe cy'isi", "mbwira inkuru",
                     "ni saa ngahe", "ibyamamare bya none", "uko nteka umuceri", "igiciro cya bitcoin"],
    "not_in_brochure": ["itariki ntarengwa yo kwiyandikisha", "hari buruse", "ingengabihe y'amasomo", "ikiguzi cy'icumbi",
                        "nagera ku ishuri nte", "nshobora kwishyura mobile money", "hari siporo"],
    "about": ["ULK ni iki", "mbwira kuri ULK", "mbwira kuri kaminuza", "UPI ni iki", "mbwira kuri polytechnic", "amakuru rusange", "ULK ni iya leta cyangwa ni iyigenga", "sobanura kaminuza"],
    "founded": ["ULK yatangiye ryari", "ULK yashinzwe ryari", "UPI yashinzwe ryari", "ULK yemewe na leta", "amateka ya ULK", "kaminuza imaze imyaka ingahe", "itegeko rigenga UPI"],
    "graduates": ["abarangije muri ULK ni bangahe", "umubare w'abarangije", "abanyeshuri barangije ni bangahe", "ni ibihugu bingahe", "hari abanyeshuri b'abanyamahanga", "abarangije muri UPI"],
    "motto": ["intego ya ULK ni iyihe", "intego ya UPI", "ijambo ry'ishuri", "science and conscience", "intego y'ishuri"],
    "values": ["indangagaciro z'ishuri", "indangagaciro za ULK", "indangagaciro za UPI", "ubunyangamugayo kwicisha bugufi", "ni izihe ndangagaciro"],
    "vision": ["icyerekezo cya UPI ni iki", "icyerekezo cy'ishuri", "icyerekezo", "UPI ishaka kuba iki", "vision ya UPI"],
    "mission": ["inshingano ya UPI ni iyihe", "icyo UPI ishinzwe", "inshingano y'ikigo", "mission ya UPI", "kuki UPI ibaho"],
    "objectives": ["intego za UPI ni izihe", "ibyo UPI igamije", "objectives za UPI", "urutonde rw'intego"],
    "philosophy": ["filozofiya ya UPI", "imyemerere ya UPI", "UPI yizera iki", "kwizera imana", "ishuri rishingiye ku idini"],
    "campuses": ["ULK iri he", "ULK ifite kampusi zingahe", "kampusi ziri he", "aderesi ya kaminuza", "hari kampusi i Gisenyi", "UPI iherereye he", "ULK ikorera he"],
    "contact": ["nahamagara ULK nte", "nimero ya telefoni ya ULK", "imeri ya kaminuza", "uko twabavugisha", "urubuga rwa ULK", "aho wabariza UPI", "nimero za Gisenyi", "mu bashe"],
    "schools": ["ULK ifite amashuri angahe", "urutonde rw'amashami", "ni ayahe mashuri ahari", "amashami ya ULK", "amashuri yose"],
    "school_education": ["mbwira ishuri ry'uburezi", "amasomo y'uburezi", "nshaka kuba umwarimu", "amasomo yo kwigisha"],
    "school_economics": ["ishuri ry'ubukungu n'ubucuruzi", "amasomo y'ubucuruzi", "amasomo y'ubukungu"],
    "school_law": ["ishuri ry'amategeko", "mufite amasomo y'amategeko", "nshaka kuba umunyamategeko", "ishami ry'amategeko"],
    "school_social": ["ishuri ry'amasomo mbonezamubano", "amasomo y'imibanire", "amasomo y'ububanyi n'amahanga"],
    "school_science_tech": ["ishuri ry'ubumenyi n'ikoranabuhanga", "amasomo ya computer science", "ndashaka kwiga ikoranabuhanga", "nakwiga iki muri computer science"],
    "bachelor_list": ["ni ayahe masomo ya bachelor mufite", "urutonde rw'amasomo yose", "nakwiga iki muri ULK", "ni izihe mpamyabumenyi", "amasomo mutanga"],
    "masters_list": ["ni ayahe masters mufite", "urutonde rwa masters", "amasomo ya mba", "nshaka kwiga masters", "ni ayahe masomo y'icyiciro cya gatatu"],
    "study_modes": ["mufite amasomo ya nimugoroba", "amasomo ya weekend", "amasomo yo mu biruhuko", "nakwiga nkora", "ni ubuhe buryo bwo kwiga", "amanywa cyangwa nimugoroba"],
    "durations_general": ["bachelor imara imyaka ingahe", "amasomo amara igihe kingana iki", "masters imara imyaka ingahe", "nzarangiza nyuma y'imyaka ingahe"],
    "campus_programmes": ["ni ayahe masomo atangirwa i Gisenyi", "amasomo atangirwa kuri kampusi ya Kigali", "nakwigira iki i Gisenyi", "amasomo kuri buri kampusi"],
    "admission_ug": ["ibisabwa kwinjira muri bachelor", "ibyangombwa byo kwiyandikisha muri bachelor", "nkeneye iki kugira ngo niyandikishe", "ibisabwa ku mwaka wa mbere", "narangije secondaire nkeneye iki"],
    "admission_masters": ["ibisabwa kwinjira muri masters", "ibyangombwa bya masters", "ibisabwa kuri mba", "kwiyandikisha muri masters"],
    "admission_general": ["ibisabwa kwinjira", "nakwinjira nte muri ULK", "nakwiyandikisha nte", "ndashaka kwiga muri ULK", "uko kwiyandikisha bikorwa", "nasaba nte"],
    "equivalence": ["equivalence ni iki", "mfite impamyabumenyi yo mu mahanga", "nabona equivalence nte", "kwemeza impamyabumenyi y'amahanga", "irembo equivalence"],
    "medical_insurance": ["ubwishingizi bwo kwivuza", "ubwishingizi ni angahe", "ubwishingizi ni itegeko", "ubwishingizi bw'abanyeshuri b'abanyamahanga"],
    "registration_fee": ["amafaranga yo kwiyandikisha", "kwiyandikisha ni angahe", "ikarita y'umunyeshuri ni angahe", "kongera kwiyandikisha", "nishyura angahe niyandikisha"],
    "fees_overview": ["amafaranga y'ishuri ni angahe", "kwiga bigura angahe", "school fees", "nishyura angahe", "ULK ihenze", "ibiciro by'amasomo", "amafaranga y'amashuri"],
    "fees_same_international": ["abanyamahanga bishyura menshi", "amafaranga y'abanyamahanga", "amafaranga angana ku banyamahanga", "abanyarwanda n'abanyamahanga bishyura angana"],
    "refund": ["amafaranga arasubizwa", "politiki yo gusubiza amafaranga", "nasubizwa amafaranga", "nishyuye kabiri", "gusubizwa amafaranga"],
    "thesis_fees": ["amafaranga yo gukurikirana umushinga", "amafaranga y'impamyabumenyi n'ikanzu", "kurangiza kwiga bigura angahe", "ikanzu ni angahe", "amafaranga yo kurangiza"],
    "bank": ["konti za banki", "nishyura he amafaranga y'ishuri", "numero ya konti yo kwishyuriraho", "ni izihe banki nakoresha", "nishyura nte amafaranga y'ishuri", "konti ya equity"],
    "library": ["mufite isomero", "isomero rihari", "hari isomero muri kaminuza", "ULK ifite isomero", "ibitabo biri mu isomero ni bingahe", "isomero rya digitale", "mudasobwa ziri mu isomero", "isomero ni rinini"],
    "hostels": ["ULK ifite amacumbi", "icumbi ry'abanyeshuri", "nakodesha he", "amacumbi y'abanyeshuri", "nacumbika he"],
    "upi_departments": ["UPI ifite amashami angahe", "amashami ya polytechnic", "ubwubatsi n'amashanyarazi", "ni ayahe masomo y'ubwubatsi", "nakwiga iki muri UPI"],
    "upi_programmes": ["ni ayahe masomo mufite muri UPI", "amasomo ya UPI ni ayahe", "UPI yigisha iki", "UPI itanga amasomo ahe", "advanced diploma ni iki", "b-tech ni iki", "itandukaniro rya advanced diploma na b-tech", "ikiciro cya a0 na a1"],
    "upi_short_course": ["amasomo magufi muri UPI", "amahugurwa ya linesman", "mufite amahugurwa magufi", "linesman training"],
    "upi_vs_ulk": ["itandukaniro rya ULK na UPI", "UPI ni iya ULK", "kaminuza cyangwa polytechnic", "ULK cyangwa UPI"],
    "fee_extremes": ["ni irihe somo rihendutse cyane", "irihe somo rihendutse", "amasomo ahendutse cyane ni ayahe", "amasomo ahenze cyane", "amafaranga make cyane", "ni irihe somo rihenze", "amasomo atari ayo guhenda"],
    "link_schoolgear": ["link yo kureba amanota yanjye", "nareba he amanota", "nareba nte niba nemerewe gukora ibizamini", "link ya schoolgear", "kureba ibisubizo by'ibizamini", "uburenganzira bwo gukora ibizamini"],
    "link_attendance": ["niyandikisha he mu isomo", "link yo kwiyandikisha mu masomo online", "nareba he ijanisha ry'ukuhaba", "link ya attendance", "kwiyandikisha mu mamodile"],
    "link_elearning": ["link ya elearning", "elearning iri he", "link y'amasomo online", "nabona he ibikoresho by'amasomo", "gukoresha elearning"],
    "links_all": ["mpa link zose", "link z'abanyeshuri"],
    "academic_calendar": ["ingengabihe y'umwaka w'amashuri", "kalendari ya ULK", "umwaka w'amashuri utangira ryari", "amasomo atangira ryari", "igihembwe gitangira ryari", "abinjira bashya batangira ryari", "ibizamini ni ryari", "amatariki y'ibizamini", "umuhango wo gutanga impamyabumenyi ni ryari", "itariki y'impamyabumenyi", "ibiruhuko ni ryari", "ikiruhuko cya Noheli", "umwaka w'amashuri urangira ryari", "kwimenyereza umwuga ni ryari", "itariki ntarengwa yo kuburanira", "amatariki y'ingenzi"],
    "registration_documents": ["ibyangombwa bisabwa mu kwiyandikisha", "nkeneye iki ngo niyandikishe", "impapuro zikenewe mu kwiyandikisha", "ibyangombwa byo kwiyandikisha muri ULK", "urutonde rw'ibyangombwa byo kwiyandikisha", "nkeneye pasiporo kugira ngo niyandikishe"],
    "visa_letter": ["ibisabwa ku rwandiko rwo gusaba visa", "nabona nte urwandiko rwa visa", "urwandiko rwa visa", "ibyangombwa by'urwandiko rwa visa", "nkeneye visa y'umunyeshuri", "ibisabwa kuri visa y'abanyeshuri", "ndi umunyeshuri w'umunyamahanga nkeneye visa"],
    "course_modules": ["amasomo y'umwaka wa 2 muri software engineering", "urutonde rw'amasomo y'umwaka wa 1", "amasomo ya software engineering", "tuziga iki mu mwaka wa 3", "amasomo y'umwaka wa kabiri", "amasomo ya buri mwaka", "amasomo y'umwaka wa nyuma"],
    "course_search": ["ni irihe somo ryigisha python", "nabona he isomo rya machine learning", "hari isomo ryerekeye cloud computing", "ni irihe somo ryigisha ubushakashatsi", "amasomo yerekeye ubwikorezi bwa business", "ni irihe somo rivuga kuri statistics"],
    "followup": ["no muri Gisenyi", "none nimugoroba", "no muri Kigali", "none ay'amanywa", "none mu biruhuko", "no kuri kampusi ya Gisenyi"],
}

TEMPLATES = {
    "prog_fees": ["{p} ni angahe", "amafaranga ya {p}", "{p} igura angahe {c}", "nishyura angahe kuri {p} {m}", "ikiguzi cya {p}", "amafaranga y'ishuri rya {p} {c} {m}",
                  "{p} ni angahe i {c}", "{p} {m} ni angahe"],
    "prog_duration": ["{p} imara igihe kingana iki", "{p} imara imyaka ingahe", "igihe cya {p}", "{p} ni imyaka ingahe", "nzamara igihe kingana iki niga {p}"],
    "prog_campus": ["{p} iboneka i {c}", "nakwiga {p} i {c}", "ni iyihe kampusi itanga {p}", "{p} yigishirizwa he", "{p} ihari muri {c}"],
    "prog_info": ["mbwira kuri {p}", "mufite {p}", "mutanga {p}", "ndashaka kwiga {p}", "amakuru kuri {p}", "ndifuza {p}", "{p} ni iki"],
}
PHRASES = dict(p=["amategeko", "ibaruramari", "ubukungu", "data science", "software engineering", "networking", "amashanyarazi", "ubwubatsi", "mba marketing",
                  "ububanyi n'amahanga", "iterambere", "computer science"],
               c=["", "", "kigali", "gisenyi", "Gisenyi", "Kigali"], m=["", "", "amanywa", "nimugoroba", "weekend", "ibiruhuko"])

ANSWERS = {
    "greeting": ["Muraho! 👋 Ndi umufasha wa ULK & UPI. Mbaza ku masomo, amafaranga, kwinjira, kampusi cyangwa uko tugera.",
                 "Muraho neza! 😊 Nakugirira nte akamaro kuri Kigali Independent University (ULK) cyangwa ULK Polytechnic Institute (UPI)?"],
    "how_are_you": "Ndi nzima, urakoze kubaza! 😊 Nakufasha iki?",
    "user_fine": "Ndabyishimiye! 😊 Wifuza kumenya iki kuri ULK cyangwa UPI?",
    "bot_name": "Ndi umufasha wa ULK & UPI 🤖 - robo ikoresha NLP n'urusobe rw'imitsi rwimbitse (deep learning) rwatojwe ku makuru yemewe ya 2026-2027 ya ULK na UPI. "
                "Nsubiza ku masomo, amafaranga, kwinjira, kampusi n'uko tugera.",
    "capabilities": "Nshobora gufasha kuri:\n• Amasomo (bachelor, master, MBA, Advanced Diploma & B-Tech ya UPI) n'igihe amara\n"
                    "• Amafaranga y'ishuri n'ayo kwiyandikisha, kuri buri kampusi no ku buryo bwo kwiga (amanywa / nimugoroba)\n• Ibisabwa kwinjira\n"
                    "• Konti za banki • Kampusi, uko tugera, isomero, amacumbi\n• Icyerekezo, inshingano, filozofiya n'indangagaciro bya UPI\n\n"
                    "Gerageza: « Law i Gisenyi nimugoroba ni angahe? » cyangwa « Inshingano ya UPI ni iyihe? »",
    "thanks": ["Murakoze cyane! 😊 Hari ikindi nakumarira?", "Nishimiye kugufasha! Ongera ubaze igihe cyose."],
    "goodbye": ["Murabeho! 👋 Murakaza neza muri ULK.", "Tuzongera tuvugane! 😊"],
    "compliment": "Urakoze cyane! 😊 Hari ikindi nakumarira?",
    "affirm": "Sawa! Wifuza kumenya iki?",
    "negate": "Nta kibazo! Nugira ikindi kibazo uzambaze. 😊",
    "out_of_scope": "Ibyo ntabizi 🤔. Mvuga gusa kuri Kigali Independent University (ULK) na ULK Polytechnic Institute (UPI) - amasomo, amafaranga, kwinjira, kampusi n'uko tugera.",
    "not_in_brochure": "Ayo makuru ntayo mfite 📄, kandi sinshaka kubeshya. Baza ULK ubwayo:\n• Kigali: info@ulk.ac.rw - 0788304086\n"
                       "• Gisenyi: info.gisenyi@ulk.ac.rw - 0788308792\n• UPI: polytechnic.institute@ulk.ac.rw - +250 788304086\nUrubuga: www.ulk.ac.rw",
    "about": "🎓 **Kigali Independent University ULK** ni kaminuza yigenga yemewe kandi ikomeye, yashinzwe mu **1996**. Kugeza ubu abanyeshuri **42,958** bo mu bihugu birenga 25 barangije muri ULK. "
             "Intego: *Science & Conscience*. Ifite kampusi ebyiri (Kigali na Gisenyi), amashuri atanu atanga Bachelor (Uburezi; Ubukungu n'Ubucuruzi; Amategeko; Amasomo mbonezamubano; "
             "Ubumenyi n'Ikoranabuhanga) na Masters/MBA 16.\n🛠️ **ULK Polytechnic Institute (UPI)** ni ikigo cy'amashuri makuru ya tekiniki cyigenga cyashinzwe ku itariki 2 Ukwakira 2014: "
             "Advanced Diploma (A1) na B-Tech (A0) mu bwubatsi no mu mashanyarazi & elegitoronike, hamwe n'amahugurwa magufi ya linesman. Abarangije 2,346 bo mu bihugu birenga 25. "
             "Intego: *Science, Conscience and Skills*.",
    "founded": "• **ULK** - yashinzwe mu **1996**; ni kaminuza yigenga yemewe kandi ikomeye.\n• **UPI** - yashinzwe ku itariki **2 Ukwakira 2014**; igengwa n'itegeko n° 010/2021 ryo ku wa 16/2/2021 "
               "n'amabwiriza ya Minisitiri n° 001/MINEDUC/2021 na n° 003/MINEDUC/2021 yo ku wa 20/10/2021 (imitunganyirize y'uburezi, ibipimo by'uburezi na Rwanda Qualification Framework).",
    "graduates": "• ULK: abarangije **42,958** bo mu bihugu birenga 25\n• UPI: abarangije **2,346** (kuva 2014) bo mu bihugu birenga 25\nYombi yakira abanyeshuri b'abanyarwanda n'abanyamahanga.",
    "motto": "• ULK: **« Science & Conscience »**\n• UPI: **« Science, Conscience and Skills »**",
    "values": "ULK na UPI byubakiye ku ndangagaciro enye: **Ubunyangamugayo (Integrity), Kwicisha bugufi (Humility), Kudacika intege (Determination) n'Indashyikirwa (Excellence)**.",
    "vision": "**Icyerekezo cya UPI:** hakurikijwe icyerekezo cya Leta y'u Rwanda cyo guteza imbere ubumenyi ngiro, ULK Polytechnic Institute igamije kuba ikigo cy'indashyikirwa gifite abanyeshuri bafite "
              "ubumenyi ngiro, bashishikaye kandi bafite indangagaciro z'imyitwarire myiza. (Nta cyerekezo cya ULK mfite.)",
    "mission": "**Inshingano ya UPI:** kwigisha, gukora imishinga ya tekiniki no gukorera abaturage; guha abanyeshuri ubumenyi buhangana, buhanga udushya kandi bubafasha gukemura ibibazo by'isoko ry'umurimo. "
               "(Nta nshingano ya ULK mfite.)",
    "objectives": "**Intego za UPI:**\n• Kongera ubushobozi hifashishijwe ubumenyi ngiro\n• Guteza imbere imishinga y'udushya ifitiye abaturage akamaro\n"
                  "• Gutegura abatekinisiye bo hagati bakenewe n'abaturage\n• Gukorera abaturage\n• Gutegura abatekinisiye bashoboye bafite indangagaciro z'ubumuntu n'iz'ubwenegihugu\n"
                  "• Gutegura abatekinisiye bahanga udushya kandi bishyira bakizana",
    "philosophy": "**Filozofiya ya UPI:**\n1. Kwizera Imana\n2. Kumenya inshingano yawe ku isi\n3. Kubaho mu ndangagaciro z'imyitwarire myiza\n4. Kugira ibitekerezo byiza",
    "campuses": "ULK ifite **kampusi ebyiri**:\n• **Kampusi ya Kigali** - P.O. Box 2280 Kigali\n• **Kampusi ya Gisenyi** - P.O. Box 243 Gisenyi\n"
                "Nta kampusi ya UPI yatanzwe: polytechnic.institute@ulk.ac.rw, +250 788304086, www.ulkpolytechnic.ac.rw.",
    "schools": "ULK ifite **amashuri atanu** atanga Bachelor:\nA. **Ishuri ry'Uburezi**\nB. **Ishuri ry'Ubukungu n'Ubucuruzi** (Economics, Accounting, Finance)\nC. **Ishuri ry'Amategeko**\n"
               "D. **Ishuri ry'Amasomo mbonezamubano** (International Relations, Development Studies)\nE. **Ishuri ry'Ubumenyi n'Ikoranabuhanga** (Computer Science: Networking, Software Engineering, Data Science)\n"
               "Hiyongereho Masters/MBA 16. UPI irihariye: Civil Engineering na Electrical & Electronics Engineering.",
    "school_education": "**Ishuri ry'Uburezi** (imyaka 4 amanywa / 5 mu biruhuko):\n*Sciences in Education:* Biology & Chemistry (Kampusi ya Kigali gusa) - 540,000 Rwf ku mwaka; Mathematics & Physics na "
                        "Computer Science & Physics - 540,000 Kigali / 450,000 Gisenyi\n*Languages & Humanities:* 450,000 Kigali / 420,000 Gisenyi ku mwaka: Geography & History; English & French; "
                        "English & Kinyarwanda; English & Kiswahili",
    "school_economics": "**Ishuri ry'Ubukungu n'Ubucuruzi** (imyaka 3): Bachelor ya **Economics**, **Accounting** na **Finance**.\nKu mwaka: Kigali - 660,000 (amanywa) / 720,000 (nimugoroba & weekend); "
                        "Gisenyi - 510,000 (amanywa) / 570,000 (nimugoroba & weekend) Rwf.",
    "school_law": "**Ishuri ry'Amategeko**: **Bachelor of Law** (imyaka 3). Ku mwaka: 660,000 Rwf (amanywa) / 720,000 Rwf (nimugoroba & weekend) i Kigali no i Gisenyi. "
                  "Masters zijyanye: Public International Law; International Economics & Business Law.",
    "school_social": "**Ishuri ry'Amasomo mbonezamubano** (imyaka 3): **International Relations** na **Development Studies**. Ku mwaka: Kigali - 660,000 (amanywa) / 720,000 (nimugoroba & weekend); "
                     "Gisenyi - 510,000 (amanywa) / 570,000 (nimugoroba & weekend) Rwf.",
    "school_science_tech": "**Ishuri ry'Ubumenyi n'Ikoranabuhanga - Computer Science**: Bachelor ya Computer Science (imyaka 4) muri **Networking**, **Software Engineering** cyangwa **Data Science**.\n"
                           "Ku mwaka: Kigali - 750,000 (amanywa) / 810,000 (nimugoroba); Gisenyi - 540,000 (amanywa) / 600,000 (nimugoroba) Rwf.",
    "bachelor_list": "**Amasomo ya Bachelor muri ULK (Kigali & Gisenyi):**\n• *Uburezi:* Biology & Chemistry (Kigali gusa); Mathematics & Physics; Computer Science & Physics; Geography & History; "
                     "English & French; English & Kinyarwanda; English & Kiswahili\n• *Ubukungu n'Ubucuruzi:* Economics; Accounting; Finance\n• *Amategeko:* Law\n"
                     "• *Amasomo mbonezamubano:* International Relations; Development Studies\n• *Computer Science:* Networking; Software Engineering; Data Science\n"
                     "Hariho kandi Masters/MBA (vuga « urutonde rwa masters ») na Advanced Diploma/B-Tech ya UPI (vuga « amasomo ya UPI »).",
    "masters_list": "**Masters za ULK (imyaka 2, 160,000 Rwf kuri buri modile):**\n*Modile 10:* Business Administration; Finance; Accounting; Science in Economics (MSc); Governance; Development Studies; "
                    "Public International Law; International Economics & Business Law; Science in Internet Systems (MSc)\n*Modile 16 (MBA):* Finance; Marketing; Accounting; Project Management; "
                    "Human Resource Management; Procurement & Supply Chain Management\n*Modile 14:* MSc Software Engineering\nGukurikirana umushinga, impamyabumenyi n'ikanzu: 360,000 Rwf.",
    "study_modes": "Uburyo bwo kwiga muri ULK:\n• **Amanywa** na **Nimugoroba & Weekend** (Economics, Finance, Accounting, International Relations, Development Studies, Law; Computer Science: amanywa na nimugoroba)\n"
                   "• **Uburezi**: imyaka 4 (amanywa) cyangwa imyaka 5 (mu biruhuko)\nMuri UPI: Advanced Diploma y'amanywa n'iya nimugoroba; B-Tech imara umwaka 1. Amasaha nyayo y'amasomo simfite.",
    "durations_general": "**Igihe muri ULK:** Uburezi imyaka 4 (amanywa) / 5 (mu biruhuko); Economics, Accounting, Finance, International Relations, Development Studies na Law imyaka 3; "
                         "Computer Science imyaka 4; Masters/MBA imyaka 2.\n**UPI:** Advanced Diploma imyaka 3; B-Tech umwaka 1.",
    "admission_ug": "**Ibisabwa kwinjira muri Bachelor (ULK):**\n1. Kopi y'impamyabumenyi y'amashuri yisumbuye yemejwe na noteri\n2. Equivalence niba ufite impamyabumenyi y'amahanga (www.irembo.gov.rw)\n"
                    "3. Ubwishingizi bwo kwivuza: 80,000 Rwf (ku banyeshuri mpuzamahanga)\n4. Kopi y'indangamuntu/pasiporo\nKwiyandikisha: 45,000 Rwf (harimo ikarita y'umunyeshuri).",
    "admission_masters": "**Ibisabwa kwinjira muri Masters (ULK):**\n1. Kopi zemejwe z'impamyabumenyi y'amashuri yisumbuye, iya kaminuza n'amanota\n2. Equivalence niba ufite impamyabumenyi y'amahanga (www.irembo.gov.rw)\n"
                         "3. Ibisabwa byose urabisanga kuri www.hec.gov.rw\n4. Kopi y'indangamuntu/pasiporo\n5. Amafaranga yishyurwa kuri buri modile: 160,000 Rwf\n"
                         "6. Kongera kwiyandikisha (nyuma y'umwaka 1): 45,000 Rwf\n7. Ubwishingizi bwo kwivuza: 80,000 Rwf (abanyeshuri mpuzamahanga)",
    "admission_general": "**Kwinjira muri ULK:**\n*Bachelor:* kopi y'impamyabumenyi y'amashuri yisumbuye yemejwe na noteri; equivalence ku mpamyabumenyi y'amahanga (www.irembo.gov.rw); kopi y'indangamuntu/pasiporo; "
                         "ubwishingizi 80,000 Rwf ku banyamahanga.\n*Masters:* kopi zemejwe z'impamyabumenyi n'amanota; equivalence niba ari iy'amahanga; indangamuntu/pasiporo; 160,000 Rwf kuri buri modile.\n"
                         "Kwiyandikisha: 45,000 Rwf. Simfite uko gusaba bikorwa - andikira info@ulk.ac.rw. (UPI: kwiyandikisha 45,000 Rwf; ubwishingizi 80,000 Rwf ku banyamahanga; polytechnic.institute@ulk.ac.rw.)",
    "equivalence": "Niba impamyabumenyi yawe ari **iy'amahanga**, ukeneye **equivalence** ushobora kubona usabye kuri **www.irembo.gov.rw**. Ku bisabwa kuri Masters reba kandi **www.hec.gov.rw**.",
    "medical_insurance": "**Ubwishingizi bwo kwivuza: 80,000 Rwf**, bwishyurwa n'**abanyeshuri mpuzamahanga** (ULK na UPI).",
    "registration_fee": "**Kwiyandikisha: 45,000 Rwf** (harimo ikarita y'umunyeshuri) muri ULK na UPI. Ku banyeshuri ba Masters, **kongera kwiyandikisha** (nyuma y'umwaka 1) ni **45,000 Rwf**.",
    "fees_overview": "**Incamake y'amafaranga (ku mwaka keretse byavuzwe):**\n• Kwiyandikisha: 45,000 Rwf\n• Uburezi: 420,000-540,000 Rwf bitewe n'amasomo na kampusi\n"
                     "• Economics, Finance, Accounting, Int. Relations, Development Studies: 510,000-720,000 Rwf; Law: 660,000-720,000 Rwf\n• Computer Science: 540,000-810,000 Rwf\n"
                     "• Masters/MBA: 160,000 Rwf kuri buri modile (modile 10, 14 cyangwa 16 mu myaka 2)\n• UPI Advanced Diploma: 690,000 (amanywa) / 750,000 (nimugoroba); B-Tech: 1,200,000 Rwf ku masomo y'umwaka 1\n"
                     "• Ubwishingizi (abanyamahanga): 80,000 Rwf\nNtegera izina ry'amasomo (na kampusi/amanywa/nimugoroba) mbahe imibare nyayo.",
    "fees_same_international": "Amafaranga y'ubuyobozi n'ay'ishuri **angana ku banyeshuri b'abanyarwanda n'abanyamahanga**. Abanyamahanga bongeraho **ubwishingizi bwo kwivuza bwa 80,000 Rwf**.",
    "refund": "Amafaranga yo kwiyandikisha n'ay'amasomo **ntasubizwa, keretse iyo wishyuye kabiri**.",
    "thesis_fees": "**Gukurikirana umushinga/igitabo, impamyabumenyi n'ikanzu:**\n• ULK, Uburezi na Economics/Business: 250,000 Rwf; Amasomo mbonezamubano/Law/Science & Technology: 230,000 Rwf "
                   "(emeza n'ubuyobozi ku masomo yawe)\n• ULK Masters: 360,000 Rwf\n• UPI Advanced Diploma: 250,000 Rwf\n• UPI B-Tech: 360,000 Rwf",
    "library": "📚 ULK ifite **isomero ry'ibitabo bifatika birenga 125,591** na **amasomero ya digitale afite mudasobwa zirenga 400**.",
    "hostels": "🏠 ULK ifite **amacumbi y'abanyeshuri**, ariko ibiciro n'uko bakodesha ntibigaragara. Baza kampusi (Kigali: info@ulk.ac.rw; Gisenyi: info.gisenyi@ulk.ac.rw).",
    "upi_departments": "UPI ifite **amashami abiri**:\n**A. Civil Engineering (CE)** - Construction Technology; Land Survey Engineering.\n"
                       "**B. Electrical and Electronics Engineering (EEE)** - Electrical Technology; Electronics and Telecommunication Technology.\n"
                       "Buri shami rifite **Advanced Diploma (A1, imyaka 3)** na **B-Tech (A0, umwaka 1)**. UPI ifite kandi amahugurwa magufi ya Linesman.",
    "upi_programmes": "**Amasomo ya UPI:**\n• **Advanced Diploma (A1)** - imyaka 3: Electrical Technology; Electronics & Telecommunication Technology; Construction Technology; Land Survey Engineering. "
                      "690,000 Rwf ku mwaka (amanywa) cyangwa 750,000 Rwf (nimugoroba).\n• **Bachelor of Technology / B-Tech (A0)** - umwaka 1, amasomo ane amwe, 1,200,000 Rwf.\n"
                      "Gukurikirana umushinga, impamyabumenyi & ikanzu: 250,000 Rwf (Advanced Diploma) / 360,000 Rwf (B-Tech).",
    "upi_short_course": "UPI ifite **amahugurwa magufi ya Linesman**. Simfite igihe, amafaranga cyangwa amatariki - vugana na polytechnic.institute@ulk.ac.rw cyangwa +250 788304086.",
    "link_schoolgear": "🎓 Kureba **niba wemerewe gukora ibizamini n'amanota yawe** koresha SchoolGear:\nhttps://ulk.schoolgear.co.rw",
    "link_attendance": "📝 Kwiyandikisha mu masomo yawe online no kureba **ijanisha ry'ukuhaba** koresha:\nhttps://attendance.ulk.ac.rw",
    "link_elearning": "💻 Urubuga rwa **E-learning** rwa ULK:\nhttps://elearningv2.ulk.ac.rw",
    "links_all": "🔗 **Link z'abanyeshuri ba ULK:**\n• E-learning: https://elearningv2.ulk.ac.rw\n• SchoolGear (kwemererwa ibizamini n'amanota): https://ulk.schoolgear.co.rw\n• Ukuhaba no kwiyandikisha mu masomo online: https://attendance.ulk.ac.rw",
    "registration_documents": "📄 **Ibyangombwa bikenewe mu kwiyandikisha muri ULK:**\n1. Equivalence (ku mpamyabumenyi zo mu kindi gihugu - www.irembo.gov.rw)\n2. Pasiporo igifite agaciro\n3. Visa\n4. Impamyabumenyi y'amashuri yisumbuye\n5. Kwishyura amafaranga yo kwiyandikisha (45,000 Rwf)\n\nKubibazo byihariye, wandikire info@ulk.ac.rw.",
    "visa_letter": "🛂 **Ibisabwa ku rwandiko rwemeza visa** (abanyeshuri b'abanyamahanga):\n1. Ikarita y'umunyeshuri igifite agaciro\n2. Inyemezabwishyu y'amafaranga y'ishuri\n3. Inyemezabwishyu y'amafaranga yo gusaba visa\n4. Pasiporo y'umwimerere (iy'impapuro)\n5. Icyemezo cy'imyitwarire myiza gitangwa na Polisi (police clearance)\n\n**Icyitonderwa:** abanyeshuri bose bagomba gusaba visa y'abanyeshuri banyuze ku mukozi wemewe wa kaminuza, nk'uko bisabwa na Immigration.",
    "upi_vs_ulk": "• **ULK** - kaminuza: Bachelor (Uburezi, Ubukungu n'Ubucuruzi, Amategeko, Amasomo mbonezamubano, Computer Science) na Masters/MBA, kampusi za Kigali na Gisenyi.\n"
                  "• **UPI (ULK Polytechnic Institute)** - ikigo cya tekiniki: Advanced Diploma (A1, imyaka 3) na B-Tech (A0, umwaka 1) mu bwubatsi no mu mashanyarazi & elegitoronike.\n"
                  "Hitamo bitewe n'uko ushaka impamyabumenyi ya kaminuza cyangwa amahugurwa ya tekiniki.",
}


# ---- extra small talk (bored, chat, hobbies, meaning of life, study motivation)
PATTERNS.update({'user_bored': ['ndarambiwe', 'nta cyo mfite cyo gukora', 'biraransetsa', 'ndumva ndambiwe cyane', 'ndarambiwe none'], 'chat_request': ['twaganira', 'dushobora kuganira', 'ndashaka kuganira', 'ganira nanjye', 'turaganira se', 'twaganira gato'], 'user_hobby': ["nkunda umupira w'amaguru", 'nkunda umuziki', 'nkina umupira', 'nkunda gusoma', 'nkunda filimi', 'nkunda siporo', 'nkunda kubyina', 'nkunda gutembera'], 'life_meaning': ['ubuzima busobanura iki', 'kuki turiho', "intego y'ubuzima ni iyihe", 'ibyishimo ni iki', 'wemera Imana'], 'study_motivation': ['narambiwe kwiga', 'sinshaka kwiga', 'nta mbaraga mfite zo kwiga', 'mpa inkunga', 'nkeneye inkunga yo kwiga', 'kwiga biragoye', 'nshaka kureka kwiga', "naniwe n'ibizamini"]})
ANSWERS.update({'user_bored': "Urarambiwe? Reka tubikosore! 😄 Ntuma ngusekeshe, cyangwa urebe amasomo y'ishami ryawe, kalendari y'amashuri cyangwa amafaranga.", 'chat_request': 'Yego rwose, ndishimye! 😊 Nzi cyane ibya ULK na UPI, ariko mbwira icyo utekereza.', 'user_hobby': "Biranejeje! 😊 Ndi chatbot gusa, sinshobora kubyitabira, ariko ubyishimire. Ku bijyanye n'amasomo, ndi hano.", 'life_meaning': 'Ni ikibazo kinini! 🤔 Ndi chatbot, ndakirekera abahanga mu bya filozofiya - intego ya ULK, “Science et Conscience”, ni intangiriro nziza. Nagufasha iki kuri ULK cyangwa UPI?', 'study_motivation': 'Urabishobora! 💪 Humura gato, ihe intego nto uyu munsi, wishimire nurangiza. Buri somo urangije ni intambwe ugana kuri dipolome. Niba biremereye, baza umwarimu cyangwa umujyanama.'})


# ---- from the ULK website (phd, social media, online services, international students, facts, hostels, registration extras)
PATTERNS.update({'phd_programme': ['mufite PhD', 'PhD muri ULK', "PhD mu icungamutungo n'ubuyobozi", 'PhD ni angahe', 'PhD imara igihe kingana iki', 'ibisabwa kugira ngo niyandikishe muri PhD', 'dogiteri muri ULK'], 'social_media': ['facebook ya ULK', 'ULK ifite imbuga nkoranyambaga', 'youtube ya ULK', 'twitter ya ULK', 'urubuga rwa facebook rwa kaminuza', 'uko nakurikira ULK'], 'online_resources': ['ubufasha bwa tekiniki bwa ULK', 'helpdesk ya ULK', 'isomero rya digitale kuri interineti', 'aho ubushakashatsi bubikwa', 'ibyasohotse bya ULK', "ikinyamakuru cya ULK cy'ubushakashatsi", 'ibitabo bya elegitoronike'], 'intl_students': ["ndi umunyeshuri w'umunyamahanga", "amakuru y'abanyeshuri b'abanyamahanga", 'uko abanyamahanga babona viza', 'icyumweru cyo kwakira abashya', 'ubufasha ku banyeshuri bashya', 'ni nde utanga ubufasha kuri viza'], 'ulk_facts': ['ULK ifite abarimu bangahe', 'ULK ifite mudasobwa zingahe', "abanyeshuri bafashwa mu by'amafaranga ni bangahe", 'ULK mu mibare', 'imibare ya ULK', 'amakuru ya ULK mu mibare']})
ANSWERS.update({'phd_programme': "🎓 **PhD mu Micungire y'Ubucuruzi** (urubuga rwa ULK):\n• Amashami: Ibaruramari, Imari, Imicungire\n• Igihe: imyaka 4 - amasomo ku mpera z'icyumweru - Kigali - Icyongereza\n• Amafaranga y'ishuri: 12,000,000 RWF\n• Amafaranga yo gusaba: 100,000 RWF (ntasubizwa)\n• Ibisabwa: impamyabumenyi y'ikirenga (Master) mu rwego rujyanye (urubuga rwanditse ko bizemezwa), inyandiko y'igitekerezo cy'ubushakashatsi, ibyemezo n'impamyabumenyi, CV, ibaruwa y'ubushake, amabaruwa abiri y'abarimu abagusabira, indangamuntu cyangwa pasiporo, icyemezo cy'ubwishyu bwo gusaba.\n• Uko bikorwa: hitamo ishami, tegura inyandiko, usabe kuri portal, ukurikireho ikiganiro, icyemezo cyo kukwakira n'amabwiriza yo kwiyandikisha.", 'social_media': '🌐 **ULK kuri interineti:**\n• Facebook: https://www.facebook.com/ulknews.ulk\n• Twitter/X: https://twitter.com/ulk_info\n• YouTube: https://www.youtube.com/channel/UCD0nQ8PBTdjfQp2CB8JlWtg\n• Flickr (amafoto): https://www.flickr.com/photos/143119478@N06/albums\n• Urubuga: https://ulk.ac.rw', 'online_resources': "💻 **Serivisi zo kuri interineti (urubuga rwa ULK):**\n• Ubufasha (helpdesk): https://support.ulk.ac.rw\n• Ibitabo bya elegitoronike: https://ulk.ac.rw/e-library-resources/\n• Isomero rya digitale: https://ulk.ac.rw/digital-library-2/ (rifite amahuza ya Library Genesis na Perlego)\n• Ububiko bw'ubushakashatsi: http://drepository.ulk.ac.rw:8080/xmlui/\n• Ibyasohotse: https://ulk.ac.rw/publications/ na https://ulk.ac.rw/scientific-journals/", 'intl_students': "🌍 **Abanyeshuri b'abanyamahanga (urubuga rwa ULK):**\n• Ibiro bishinzwe iby'abanyeshuri bifasha abanyamahanga kubona viza (mbaza *ibaruwa yo gusaba viza*).\n• Abanyeshuri bashya bagira **icyumweru cyo kumenyera**: gusura ikigo, kumenya amashami no guhura n'abasanzwe.\n• Icumbi: i Gisenyi hari amacumbi; i Kigali kaminuza ifasha kubona icumbi ritavunanye hafi.\n• Kwakirwa: ibisabwa na Minisiteri y'Uburezi cyangwa equivalence ku banyamahanga.\nTwandikire: info@ulk.ac.rw", 'ulk_facts': "📊 **ULK mu mibare (urubuga):** yashinzwe 1996 • abarangije 42,958 • abarimu 211 • abanyeshuri bafashwa mu by'amafaranga 2,882 • mudasobwa 1,326."})
ANSWERS.update({'hostels': "🏠 **Icumbi (urubuga rwa ULK):**\n• **Gisenyi:** hari amacumbi y'abanyeshuri bo mu gihugu n'abanyamahanga. Amafaranga ya buri kwezi arimo amazi, amashanyarazi, interineti n'amafunguro (umubare ntutangazwa kuri interineti).\n• **Kigali:** nta macumbi arahaba - itsinda rya kaminuza rifasha abanyamahanga kubona icumbi ritavunanye hafi.\nKubaza ibiciro: info@ulk.ac.rw (Kigali); info.gisenyi@ulk.ac.rw (Gisenyi)."})
_r = ANSWERS['registration_documents']
ANSWERS['registration_documents'] = (_r[0] if isinstance(_r, list) else _r) + "\n\nUrubuga rwa ULK rwongeraho: kopi y'impamyabumenyi yemejwe na noteri, ifishi yo kwiyandikisha yuzuye, amafoto ane ya pasiporo, kopi y'indangamuntu n'icyemezo cy'ubwishyu bwo kwiyandikisha. Kwiyandikisha utinze: andikira Komite y'Ibyakirwa ugaragaza impamvu, mu minsi cumi n'itanu nyuma y'igihe cyo kwiyandikisha."


ANSWERS['language'] = '**Amasomo yose yigishwa mu Cyongereza**, uretse amasomo y\'indimi nk\'Igifaransa cyangwa Ikinyarwanda yigishwa muri izo ndimi. ULK ifite kandi amashami nka Icyongereza & Igifaransa, Icyongereza & Ikinyarwanda n\'Icyongereza & Igiswahili.\n\nChatbot yumva kandi ikasubiza mu **English, Français, Kinyarwanda, Kiswahili na العربية** - andika mu rurimi rwawe nanjye nsubize mu rwo (cyangwa vuga ngo "vuga Icyongereza").'

PATTERNS['language'] = list(PATTERNS.get('language', [])) + ['hari ururimi rwigishwamo', 'amasomo yigishwa mu rurimi rwiki', 'mwigisha mu cyongereza', 'amasomo yose ni mu cyongereza', 'mwigisha mu gifaransa', 'ururimi rukoreshwa mu masomo ni uruhe', 'amasomo ni mu cyongereza cyangwa mu kinyarwanda']

# UPI programmes laid out like the ULK list: fields (departments) first, then levels and fees
ANSWERS["upi_programmes"] = '**Amasomo ya UPI (ULK Polytechnic Institute):**\n• *Civil Engineering:* Construction Technology; Land Survey Engineering\n• *Electrical & Electronics Engineering:* Electrical Technology; Electronics & Telecommunication Technology\n• *Urwego:* **Advanced Diploma (A1)** - imyaka 3; **Bachelor of Technology / B-Tech (A0)** - umwaka 1. Buri shami rifite izo nzego zombi.\n• *Amafaranga:* Advanced Diploma 690,000 Rwf ku mwaka (amanywa) cyangwa 750,000 Rwf (nimugoroba); B-Tech 1,200,000 Rwf. Gukurikirana umushinga, impamyabumenyi & ikanzu: 250,000 Rwf (Advanced Diploma) / 360,000 Rwf (B-Tech).\nHariho kandi Bachelor za ULK (vuga « urutonde rwa bachelors ») na Masters/MBA (vuga « urutonde rwa masters »).'
