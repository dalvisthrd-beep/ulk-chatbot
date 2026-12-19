"""Knowledge from the generated Q&A dataset (1,255 questions) - question types, translations and answer builders.

What is here
  * TPL        question templates in English, French, Kinyarwanda, Kiswahili and Arabic (used to train the intent models)
  * training_examples()   (lang, tag, text) triples for train.py
  * answer()   builders for the new intents: prog_school, prog_apply, prog_nodata, office_info, office_policy, applicant_country
  * office_directory.csv / qa_data/topics.csv  are read at run time (edit them, no retraining needed)

Honesty rule: office e-mails / phones that are NOT in the brochures or the website are shown with a "please confirm" note
until `status` in office_directory.csv is changed to `verified`.
"""
import csv
import os
import random
import re

from i18n import fold

HERE = os.path.dirname(os.path.abspath(__file__))
OFFICES_CSV = os.path.join(HERE, "office_directory.csv")
TOPICS_CSV = os.path.join(HERE, "qa_data", "topics.csv")

NEW_TAGS = ["prog_school", "prog_apply", "prog_nodata", "office_info", "office_policy", "applicant_country"]
# tags that keep their meaning when a programme name is present (not turned into prog_fees / prog_info)
KEEP_WITH_PROGRAMME = set(NEW_TAGS) | {"founded", "intl_students", "language"}

# ----------------------------------------------------------------------------- templates ({p} programme, {o} office, {t} topic ...)
TPL = {
 "en": {
  "prog_info": ["does ulk offer {p}", "is {p} available at ulk", "do you have {p} at ulk", "does ulk offer a {p}"],
  "prog_school": ["which school oversees {p} at ulk", "which faculty is {p} in", "which school teaches {p}", "who runs the {p} programme"],
  "prog_campus": ["what study sessions are available for {p} at ulk", "on which ulk campus can i study {p}", "can i study {p} in the evening or weekend at ulk",
                  "when are classes scheduled for {p} at ulk", "are weekend classes available for {p} at ulk"],
  "thesis_fees": ["does the {p} at ulk require a dissertation or thesis"],
  "prog_apply": ["what are the entry requirements for {p} at ulk", "how do i apply for {p} at ulk", "what are the admission documents needed for {p} at ulk", "what are the admission requirements for {p}", "how do i enrol in {p}"],
  "language": ["is {p} taught in english at ulk", "what if i studied in french and want to enroll in {p} at ulk", "can i study {p} in french"],
  "prog_duration": ["how long does it take to complete {p} at ulk", "how long does the {p} take at université libre de kigali"],
  "academic_calendar": ["when are the intakes for {p} at ulk", "does {p} at ulk include an internship or final project", "when does {p} start"],
  "intl_students": ["can international students apply for {p} at ulk", "can foreign degree holders apply for {p} at ulk"],
  "contact": ["who do i contact about {p} admissions at ulk", "who do i contact for {p} admissions at ulk"],
  "prog_nodata": ["can i pay tuition in installments for {p} at ulk", "can i transfer credits into {p} at ulk from another university", "what is the attendance policy for students in {p} at ulk"],
  "founded": ["is {p} accredited at ulk"],
  "office_info": ["how can i contact {o} at ulk", "what is the email address for {o} at ulk", "what is the phone number for {o} at ulk",
                  "what issues does {o} handle at ulk", "who should i reach out to at ulk for admissions, transcripts, course registration and exam eligibility",
                  "who should i reach out to at ulk for {s}"],
  "office_policy": ["what is ulk's policy regarding {t}", "how does {t} work at ulk", "who handles {t} at ulk", "where can i get official help with {t} at ulk",
                    "what steps should a ulk student follow for {t}", "can you explain the rules for {t} at ulk", "how do i apply or register for {t} at ulk",
                    "what office approves {t} at ulk", "are there deadlines for {t} at ulk", "what documents are needed for {t} at ulk",
                    "can international students access {t} at ulk", "what happens if i miss the deadline for {t} at ulk", "is there a fee associated with {t} at ulk",
                    "how long does processing take for {t} at ulk", "can evening and weekend students use {t} at ulk", "where do i submit forms for {t} at ulk",
                    "what should i do if i have an issue with {t} at ulk"],
  "applicant_country": ["i am an applicant from {c}. how do i apply for a {l} program at ulk", "i am from {c} how can i apply for {l} at ulk", "applying from {c} for {l} at ulk"],
  "intake_when": ["can i join the {mo} intake for {mode} classes at ulk {c}", "when is the {mo} intake at ulk"],
  "registration_documents": ["what documents do i need to apply for the {mo} intake at ulk {c} ({mode} program)"],
  "hostels": ["does ulk {c} offer a {r} in its student hostels"],
 },
 "fr": {
  "prog_info": ["est-ce que l'ulk propose le programme {p}", "l'ulk offre-t-elle le programme {p}", "est-ce que l'ulk propose {p}", "{p} est-il disponible à l'ulk", "avez-vous {p} à l'ulk"],
  "prog_school": ["quelle faculté gère {p} à l'ulk", "dans quelle école est {p}", "quelle école enseigne {p}"],
  "prog_campus": ["quelles sessions d'étude pour {p} à l'ulk", "sur quel campus puis-je étudier {p}", "puis-je étudier {p} le soir ou le week-end à l'ulk",
                  "quand sont programmés les cours de {p} à l'ulk", "les cours du week-end sont-ils disponibles pour {p} à l'ulk"],
  "thesis_fees": ["{p} à l'ulk exige-t-il un mémoire ou une thèse"],
  "prog_apply": ["comment postuler pour {p} à l'ulk", "quels documents d'admission pour {p} à l'ulk", "quelles sont les conditions d'inscription pour {p} à l'ulk", "comment m'inscrire en {p}", "quelles sont les conditions d'entrée pour {p} à l'ulk"],
  "language": ["{p} est-il enseigné en anglais à l'ulk", "j'ai étudié en français et je veux m'inscrire en {p} à l'ulk", "puis-je étudier {p} en français"],
  "prog_duration": ["combien de temps dure {p} à l'ulk"],
  "academic_calendar": ["quand sont les rentrées pour {p} à l'ulk", "{p} comprend-il un stage ou un projet de fin d'études à l'ulk", "quand commence {p}"],
  "intl_students": ["les étudiants internationaux peuvent-ils postuler pour {p} à l'ulk", "les titulaires d'un diplôme étranger peuvent-ils postuler pour {p} à l'ulk"],
  "contact": ["qui contacter pour les admissions en {p} à l'ulk", "qui contacter pour les admissions de {p} à l'ulk"],
  "prog_nodata": ["puis-je payer les frais de {p} par tranches à l'ulk", "puis-je transférer des crédits vers {p} depuis une autre université", "quelle est la politique de présence pour {p} à l'ulk"],
  "founded": ["{p} est-il accrédité à l'ulk"],
  "office_info": ["comment contacter {o} à l'ulk", "quelle est l'adresse e-mail de {o} à l'ulk", "quel est le numéro de téléphone de {o}", "quels sujets {o} traite-t-il à l'ulk",
                  "qui contacter à l'ulk pour les admissions, relevés de notes, inscription aux cours et éligibilité aux examens"],
  "office_policy": ["quelle est la politique de l'ulk concernant {t}", "comment fonctionne {t} à l'ulk", "quel bureau gère {t} à l'ulk", "où obtenir de l'aide pour {t} à l'ulk",
                    "comment fonctionne la procédure pour {t} à l'ulk", "où déposer une demande pour {t} à l'ulk", "comment obtenir de l'aide sur {t} à l'ulk", "quel bureau gère {t} à l'université libre de kigali",
                    "quelles sont les règles concernant {t} à l'ulk", "y a-t-il des délais pour {t} à l'ulk", "quels documents faut-il pour {t} à l'ulk",
                    "qui contacter à kigali ou gisenyi pour {t}", "que faire si j'ai un problème avec {t}", "les étudiants du soir et du week-end ont-ils accès à {t} à l'ulk"],
  "applicant_country": ["je suis candidat de {c}. comment postuler à un programme de {l} à l'ulk", "je viens de {c} comment m'inscrire en {l} à l'ulk"],
  "intake_when": ["puis-je rejoindre la rentrée de {mo} pour les cours du {mode} à l'ulk {c}", "quand est la rentrée de {mo} à l'ulk"],
  "registration_documents": ["quels documents pour la rentrée de {mo} à l'ulk {c} ({mode})"],
  "hostels": ["l'ulk {c} propose-t-elle {r} dans ses résidences étudiantes"],
 },
 "rw": {
  "prog_info": ["ulk ifite {p}", "ese {p} irahari muri ulk", "mufite {p} muri ulk"],
  "prog_school": ["ni ishuri irihe ryigisha {p} muri ulk", "{p} iri mu ishami irihe", "ni ishami irihe rishinzwe {p}"],
  "prog_campus": ["{p} yigishwa mu masaha ayahe muri ulk", "ni ku yihe kampusi nasomera {p}", "nshobora kwiga {p} nimugoroba cyangwa muri weekend muri ulk"],
  "prog_apply": ["nasaba nte kwiga {p} muri ulk", "ni izihe mpapuro zisabwa kugira ngo niyandikishe muri {p}", "ni ibihe bisabwa kwinjira muri {p} muri ulk", "niyandikisha nte muri {p}", "ni ibihe bisabwa kugira ngo niyandikishe muri {p}"],
  "thesis_fees": ["{p} muri ulk isaba igitabo cy'ubushakashatsi cyangwa thesis"],
  "language": ["{p} yigishwa mu cyongereza muri ulk", "niga mu gifaransa nshaka kwiyandikisha muri {p} muri ulk", "nshobora kwiga {p} mu gifaransa"],
  "prog_duration": ["{p} imara igihe kingana iki muri ulk", "{p} ni imyaka ingahe"],
  "academic_calendar": ["amasomo ya {p} atangira ryari muri ulk", "{p} irimo kwimenyereza umwuga cyangwa umushinga wa nyuma muri ulk", "ni ryari batangira kwakira abanyeshuri ba {p}"],
  "intl_students": ["abanyeshuri b'abanyamahanga bashobora gusaba kwiga {p} muri ulk"],
  "contact": ["nabariza nde ku byerekeye kwiyandikisha muri {p} muri ulk"],
  "prog_nodata": ["nshobora kwishyura amafaranga y'ishuri ya {p} mu byiciro muri ulk", "nshobora kwimura amanota ya kaminuza indi njya muri {p}", "politiki yo kwitabira amasomo muri {p} ni iyihe"],
  "founded": ["{p} yemewe na leta muri ulk"],
  "office_info": ["nabona nte {o} muri ulk", "imeri ya {o} ni iyihe", "nimero ya telefoni ya {o} ni iyihe", "{o} ishinzwe iki muri ulk",
                  "nabariza nde ku byerekeye kwiyandikisha, impapuro z'amanota, kwiyandikisha mu masomo no kwemererwa gukora ibizamini muri ulk"],
  "office_policy": ["politiki ya ulk ku {t} ni iyihe", "{t} ikorwa ite muri ulk", "ni ibiro biki bishinzwe {t} muri ulk", "nakura he ubufasha kuri {t} muri ulk",
                    "ni izihe mpapuro zikenewe kuri {t}", "hari igihe ntarengwa kuri {t} muri ulk", "nabariza nde ku byerekeye {t} i kigali cyangwa i gisenyi",
                    "nkore iki mfite ikibazo kuri {t}", "abanyeshuri b'nimugoroba na weekend bashobora gukoresha {t}"],
  "applicant_country": ["ndi umunyeshuri uturuka muri {c}. nasaba nte kwiga {l} muri ulk", "naturutse muri {c} nasaba nte {l} muri ulk"],
  "intake_when": ["nshobora kwinjira mu cyiciro cya {mo} cy'amasomo ya {mode} muri ulk {c}", "icyiciro cya {mo} gitangira ryari muri ulk"],
  "registration_documents": ["ni izihe mpapuro nkeneye ku cyiciro cya {mo} muri ulk {c} ({mode})"],
  "hostels": ["ulk {c} ifite {r} mu icumbi ry'abanyeshuri"],
 },
 "sw": {
  "prog_info": ["je ulk inatoa {p}", "{p} inapatikana ulk", "mna {p} ulk"],
  "prog_school": ["ni shule gani inasimamia {p} ulk", "{p} iko katika kitivo gani", "ni idara gani inafundisha {p}"],
  "prog_campus": ["ni vipindi gani vya masomo vinapatikana kwa {p} ulk", "naweza kusoma {p} katika kampasi gani", "naweza kusoma {p} jioni au wikendi ulk"],
  "prog_apply": ["naombaje kusoma {p} ulk", "ni nyaraka gani za udahili zinahitajika kwa {p} ulk", "mahitaji ya kujiunga na {p} ulk ni yapi", "najiandikishaje kwa {p}", "ni masharti gani ya kuingia {p} ulk"],
  "thesis_fees": ["je {p} ulk inahitaji tasnifu au thesis"],
  "language": ["je {p} inafundishwa kwa kiingereza ulk", "nilisoma kwa kifaransa nataka kujiunga na {p} ulk", "naweza kusoma {p} kwa kifaransa"],
  "prog_duration": ["{p} inachukua muda gani kukamilika ulk", "{p} ni miaka mingapi"],
  "academic_calendar": ["udahili wa {p} unaanza lini ulk", "je {p} inajumuisha mafunzo kwa vitendo au mradi wa mwisho ulk", "{p} inaanza lini"],
  "intl_students": ["je wanafunzi wa kimataifa wanaweza kuomba {p} ulk"],
  "contact": ["nawasiliana na nani kuhusu udahili wa {p} ulk"],
  "prog_nodata": ["naweza kulipa ada ya {p} kwa awamu ulk", "naweza kuhamisha mikopo ya masomo kwenda {p} kutoka chuo kingine", "sera ya mahudhurio kwa wanafunzi wa {p} ni ipi ulk"],
  "founded": ["je {p} imeidhinishwa ulk"],
  "office_info": ["naweza kuwasiliana na {o} ulk vipi", "barua pepe ya {o} ni ipi", "namba ya simu ya {o} ni ipi", "{o} inashughulikia masuala gani ulk",
                  "nani wa kuwasiliana naye ulk kuhusu udahili, nakala za matokeo, usajili wa kozi na ustahiki wa mitihani"],
  "office_policy": ["sera ya ulk kuhusu {t} ni ipi", "{t} inafanyaje kazi ulk", "ofisi gani inashughulikia {t} ulk", "naweza kupata msaada wapi kuhusu {t} ulk",
                    "ni nyaraka gani zinahitajika kwa {t}", "kuna tarehe za mwisho kwa {t} ulk", "nawasiliana na nani kuhusu {t} kigali au gisenyi",
                    "nifanye nini nikiwa na tatizo na {t}", "je wanafunzi wa jioni na wikendi wanaweza kutumia {t}"],
  "applicant_country": ["mimi ni mwombaji kutoka {c}. naombaje programu ya {l} ulk", "natoka {c} naombaje {l} ulk"],
  "intake_when": ["naweza kujiunga na udahili wa {mo} kwa masomo ya {mode} ulk {c}", "udahili wa {mo} ni lini ulk"],
  "registration_documents": ["nyaraka gani nahitaji kwa udahili wa {mo} ulk {c} ({mode})"],
  "hostels": ["je ulk {c} ina {r} katika mabweni ya wanafunzi"],
 },
 "ar": {
  "prog_info": ["هل تقدم ulk برنامج {p}", "هل {p} متاح في ulk", "هل لديكم {p}"],
  "prog_school": ["أي كلية تشرف على {p} في ulk", "في أي كلية يدرس {p}", "أي مدرسة تدرس {p}"],
  "prog_campus": ["ما هي فترات الدراسة المتاحة لـ {p} في ulk", "في أي حرم جامعي يمكنني دراسة {p}", "هل يمكنني دراسة {p} مساء أو في عطلة نهاية الأسبوع في ulk"],
  "prog_apply": ["كيف أقدم على {p} في ulk", "ما هي وثائق القبول المطلوبة لـ {p} في ulk", "ما هي شروط القبول في {p}", "كيف أسجل في {p}", "ما هي متطلبات الدخول إلى {p} في ulk"],
  "thesis_fees": ["هل يتطلب {p} في ulk رسالة أو أطروحة"],
  "language": ["هل يدرس {p} باللغة الإنجليزية في ulk", "درست بالفرنسية وأريد التسجيل في {p} في ulk", "هل يمكنني دراسة {p} بالفرنسية"],
  "prog_duration": ["كم تستغرق دراسة {p} في ulk", "كم سنة {p}"],
  "academic_calendar": ["متى موعد القبول في {p} في ulk", "هل يتضمن {p} تدريباً أو مشروع تخرج في ulk", "متى يبدأ {p}"],
  "intl_students": ["هل يمكن للطلاب الدوليين التقديم على {p} في ulk"],
  "contact": ["بمن أتصل بخصوص القبول في {p} في ulk"],
  "prog_nodata": ["هل يمكنني دفع رسوم {p} على أقساط في ulk", "هل يمكنني نقل الساعات المعتمدة إلى {p} من جامعة أخرى", "ما هي سياسة الحضور لطلاب {p} في ulk"],
  "founded": ["هل {p} معتمد في ulk"],
  "office_info": ["كيف أتواصل مع {o} في ulk", "ما هو البريد الإلكتروني لـ {o}", "ما هو رقم هاتف {o}", "ما هي المسائل التي يتولاها {o} في ulk",
                  "بمن أتصل في ulk بخصوص القبول وكشوف الدرجات وتسجيل المقررات وأهلية الامتحان"],
  "office_policy": ["ما هي سياسة ulk بخصوص {t}", "كيف يعمل {t} في ulk", "أي مكتب يتولى {t} في ulk", "أين أجد مساعدة بخصوص {t}", "ما هي الوثائق المطلوبة لـ {t}",
                    "هل هناك مواعيد نهائية لـ {t} في ulk", "بمن أتصل بخصوص {t} في كيغالي أو غيسيني", "ماذا أفعل إذا واجهت مشكلة في {t}",
                    "هل يمكن لطلاب المساء والعطلة الاستفادة من {t}"],
  "applicant_country": ["أنا متقدم من {c}. كيف أقدم على برنامج {l} في ulk", "أنا من {c} كيف أسجل في {l} في ulk"],
  "intake_when": ["هل يمكنني الانضمام إلى دفعة {mo} لدراسة {mode} في ulk {c}", "متى تبدأ دفعة {mo} في ulk"],
  "registration_documents": ["ما الوثائق المطلوبة للتقديم لدفعة {mo} في ulk {c} ({mode})"],
  "hostels": ["هل توفر ulk {c} {r} في سكن الطلاب"],
 },
}

PROGS = ["Law", "Data Science", "Accounting", "Economics", "Networking", "Software Engineering", "Finance", "International Relations", "Development Studies",
         "Mathematics and Physics", "English and French", "MBA Marketing", "Master of Governance", "Construction Technology", "Land Survey Engineering",
         "Electrical Technology", "Bachelor of Economics", "Bachelor of Management", "Bachelor of Rural Development", "Biology and Chemistry", "Computer Science"]
PROGS_LONG = ["Bachelor of Science in Data Science", "Bachelor of Science in Software Engineering", "Bachelor of Science in Computer Networking", "Bachelor of Science in Computer Science",
              "Bachelor of Laws (LL.B) - Public Law", "Advanced Diploma (A1) in Land Surveying", "Advanced Diploma (A1) in Civil Engineering", "MBA in Finance", "MBA in Marketing",
              "MBA in Human Resource Management", "Master of Science in Internet Systems", "Master of Arts in Governance", "Master of Science in Economics", "Master of Science in Accounting",
              "Master of Laws (LL.M) in International Economic & Business Law", "PhD in Business Administration", "Bachelor of Development Studies", "Bachelor of International Relations"]
COUNTRIES = ["DRC (Congo)", "Burundi", "Uganda", "Kenya", "Tanzania", "Cameroon", "Chad", "Gabon", "Nigeria", "France", "Belgium"]
LEVELS = {"en": ["undergraduate bachelor's", "master's", "phd"], "fr": ["licence (bachelor)", "master", "doctorat (phd)"], "rw": ["kaminuza (bachelor)", "masters", "phd"],
          "sw": ["shahada ya kwanza (bachelor)", "masters", "phd"], "ar": ["البكالوريوس", "الماجستير", "الدكتوراه (phd)"]}
MODES = {"en": ["day", "evening", "weekend"], "fr": ["jour", "soir", "week-end"], "rw": ["amanywa", "nimugoroba", "weekend"], "sw": ["mchana", "jioni", "wikendi"], "ar": ["نهاري", "مسائي", "نهاية الأسبوع"]}
ROOMS = {"en": ["private single room", "double-occupancy room", "four-occupancy shared room"],
         "fr": ["une chambre individuelle", "une chambre double", "une chambre partagée à quatre"],
         "rw": ["icyumba cy'umuntu umwe", "icyumba cy'abantu babiri", "icyumba gisangiwe n'abantu bane"],
         "sw": ["chumba cha mtu mmoja", "chumba cha watu wawili", "chumba cha pamoja cha watu wanne"],
         "ar": ["غرفة فردية", "غرفة مزدوجة", "غرفة مشتركة لأربعة"]}
MONTHS = {  # month number -> names (en, fr, rw, sw, ar)
    1: ["january", "janvier", "mutarama", "januari", "يناير"], 2: ["february", "février", "gashyantare", "februari", "فبراير"],
    3: ["march", "mars", "werurwe", "machi", "مارس"], 4: ["april", "avril", "mata", "aprili", "أبريل"], 5: ["may", "mai", "gicurasi", "mei", "مايو"],
    6: ["june", "juin", "kamena", "juni", "يونيو"], 7: ["july", "juillet", "nyakanga", "julai", "يوليو"], 8: ["august", "août", "kanama", "agosti", "أغسطس"],
    9: ["september", "septembre", "nzeri", "septemba", "سبتمبر"], 10: ["october", "octobre", "ukwakira", "oktoba", "أكتوبر"],
    11: ["november", "novembre", "ugushyingo", "novemba", "نوفمبر"], 12: ["december", "décembre", "ukuboza", "desemba", "ديسمبر"]}
LANG_IDX = {"en": 0, "fr": 1, "rw": 2, "sw": 3, "ar": 4}

# ----------------------------------------------------------------------------- policy topics: names in 5 languages + where the verified answer already lives
TOPICS = [  # (english name as in the dataset, fr, rw, sw, ar, route to an existing intent or None)
 ("tuition fee structure", "structure des frais de scolarité", "imiterere y'amafaranga y'ishuri", "muundo wa ada za masomo", "هيكل الرسوم الدراسية", "fees_overview"),
 ("installment payment plan", "plan de paiement échelonné", "uburyo bwo kwishyura mu byiciro", "mpango wa malipo kwa awamu", "خطة السداد بالتقسيط", None),
 ("academic transcript request", "demande de relevé de notes", "gusaba impapuro z'amanota", "ombi la nakala ya matokeo", "طلب كشف الدرجات", None),
 ("degree certificate collection", "retrait du diplôme", "kwakira impamyabumenyi", "kuchukua cheti cha shahada", "استلام شهادة التخرج", None),
 ("course add or drop deadline", "date limite pour ajouter ou abandonner un cours", "igihe ntarengwa cyo kongeramo cyangwa kuvanamo isomo", "tarehe ya mwisho ya kuongeza au kuacha kozi", "الموعد النهائي لإضافة أو حذف مقرر", "academic_calendar"),
 ("special or supplementary exams", "examens spéciaux ou de rattrapage", "ibizamini byihariye cyangwa byo kwiyongera", "mitihani maalum au ya marudio", "الامتحانات الخاصة أو التكميلية", "academic_calendar"),
 ("internship and industrial attachment", "stage et attachement industriel", "kwimenyereza umwuga", "mafunzo kwa vitendo", "التدريب الميداني", "academic_calendar"),
 ("final year dissertation defense", "soutenance du mémoire de fin d'année", "kwiregura umushinga wa nyuma", "utetezi wa tasnifu ya mwaka wa mwisho", "مناقشة مشروع التخرج", "academic_calendar"),
 ("student ID card replacement", "remplacement de la carte d'étudiant", "gusimbuza ikarita y'umunyeshuri", "kubadilisha kadi ya mwanafunzi", "استبدال بطاقة الطالب", None),
 ("library borrowing and e-resources", "emprunt à la bibliothèque et ressources électroniques", "kuguza ibitabo no gukoresha ibitabo byo ku ikoranabuhanga", "kukopa vitabu maktabani na rasilimali za kielektroniki", "استعارة الكتب من المكتبة والموارد الإلكترونية", "library"),
 ("Student Portal login and Wi-Fi access", "connexion au portail étudiant et accès Wi-Fi", "kwinjira ku rubuga rw'abanyeshuri no gukoresha wifi", "kuingia kwenye tovuti ya wanafunzi na wifi", "تسجيل الدخول إلى بوابة الطالب والواي فاي", "links_all"),
 ("academic suspension or deferment", "suspension ou report des études", "guhagarika cyangwa gusubika amasomo", "kusimamisha au kuahirisha masomo", "إيقاف الدراسة أو تأجيلها", None),
 ("credit transfer from another university", "transfert de crédits depuis une autre université", "kwimura amanota ya kaminuza indi", "uhamisho wa mikopo kutoka chuo kingine", "نقل الساعات المعتمدة من جامعة أخرى", None),
 ("scholarship and tuition discount criteria", "critères de bourse et de réduction des frais", "ibisabwa kubona buruse no kugabanyirizwa amafaranga", "vigezo vya udhamini na punguzo la ada", "معايير المنح والخصم على الرسوم", None),
 ("English bridging program schedule", "calendrier du programme d'anglais intensif", "gahunda y'amasomo y'icyongereza yihuta", "ratiba ya programu ya kiingereza", "جدول برنامج اللغة الإنجليزية التمهيدي", None),
 ("alumni degree verification for employers", "vérification des diplômes des anciens pour les employeurs", "gusuzuma impamyabumenyi z'abize ku bakoresha", "uthibitisho wa shahada za wahitimu kwa waajiri", "التحقق من شهادات الخريجين لأصحاب العمل", None),
 ("student guild (AGEULK) and sports clubs", "association des étudiants (AGEULK) et clubs sportifs", "ihuriro ry'abanyeshuri (AGEULK) n'amakipe ya siporo", "chama cha wanafunzi (AGEULK) na vilabu vya michezo", "اتحاد الطلاب (AGEULK) والنوادي الرياضية", None),
 ("campus health clinic and counseling", "clinique du campus et conseil psychologique", "ivuriro rya kaminuza n'ubujyanama", "zahanati ya chuo na ushauri nasaha", "العيادة الصحية في الحرم والإرشاد", None),
 ("weekend program class hours", "horaires des cours du programme week-end", "amasaha y'amasomo ya weekend", "saa za masomo ya wikendi", "ساعات دراسة برنامج عطلة نهاية الأسبوع", "study_modes"),
 ("evening program class hours", "horaires des cours du programme du soir", "amasaha y'amasomo ya nimugoroba", "saa za masomo ya jioni", "ساعات دراسة البرنامج المسائي", "study_modes"),
]

# ----------------------------------------------------------------------------- training data
def training_examples(seed=11):
    """(lang, tag, text) for every template, filled with varied programmes / topics / offices / countries / months."""
    rng = random.Random(seed)
    out = []
    offs = [o["office"] for o in load_offices()] or ["Academic Affairs (Kigali)"]
    base_off = sorted({re.sub(r"\s*\(.*?\)", "", o) for o in offs})
    svc = [re.sub(r"^Assists students and applicants with ", "", o.get("services", "")) for o in load_offices() if o.get("services")] or ["admissions"]
    for lang, groups in TPL.items():
        li = LANG_IDX[lang]
        for tag, temps in groups.items():
            for t in temps:
                reps = 6 if "{p}" in t else 5
                for _ in range(reps):
                    topic = rng.choice(TOPICS)
                    tname = topic[0] if (li == 0 or rng.random() < 0.5) else topic[li]      # the dataset keeps the topic name in English inside French text
                    mo = rng.choice(list(MONTHS.values()))[li]
                    s = t.format(p=rng.choice(PROGS + PROGS_LONG), o=rng.choice(offs + base_off), t=tname, s=rng.choice(svc), c=rng.choice(COUNTRIES if "{l}" in t else ["kigali", "gisenyi"]),
                                 l=rng.choice(LEVELS[lang]), mo=mo, mode=rng.choice(MODES[lang]), r=rng.choice(ROOMS[lang]))
                    s = " ".join(s.split())
                    if rng.random() < 0.25:
                        s = s.replace(" at ulk", " at université libre de kigali").replace("à l'ulk", "à l'université libre de kigali")
                    out.append((lang, "academic_calendar" if tag == "intake_when" else tag, s))
    return out


def en_patterns(tag, n=40, seed=3):
    """English sentences for kb_intents (the English model is trained from INTENTS)."""
    return [t for l, g, t in training_examples(seed) if l == "en" and g == tag][:n]


# ----------------------------------------------------------------------------- data files (re-read when edited)
_cache = {}


def _csv(path):
    try:
        m = os.path.getmtime(path)
    except OSError:
        return []
    hit = _cache.get(path)
    if hit and hit[0] == m:
        return hit[1]
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    _cache[path] = (m, rows)
    return rows


def load_offices():
    return _csv(OFFICES_CSV)


def load_topics():
    return {r["topic"].lower(): r for r in _csv(TOPICS_CSV)}


# ----------------------------------------------------------------------------- answer texts
UI = {
 "en": dict(which="Which one would you like? Available options: {opts}. Please tell me the one you want.", school="**{p}** is offered by the **{s}** ({inst}).", apply_head="**How to apply for {p}**", foreign="🌍 As a foreign applicant you also need the equivalence of your certificate - see the equivalence details below.",
            unconf="⚠️ This detail is not yet officially confirmed - please confirm with the office before relying on it.",
            handles="Handles", email="E-mail", phone="Phone", office_for="The office named for this is", no_rules="I don't have the rules for **{t}**.",
            also="For other questions use the general contacts:", general="info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi)",
            no_march="📅 The 2026-2027 academic calendar does not list a **{m}** intake. Intakes listed in the calendar are shown below.", ask_prog="Which programme do you mean? 🤔 For example: *Law*, *Data Science*, *Accounting*.",
            level_u="undergraduate", level_m="Master's", level_p="PhD"),
 "fr": dict(which="Lequel souhaitez-vous ? Options disponibles : {opts}. Dites-moi celui que vous voulez.", school="**{p}** est proposé par la **{s}** ({inst}).", apply_head="**Comment postuler pour {p}**", foreign="🌍 En tant que candidat étranger, vous avez aussi besoin de l'équivalence de votre diplôme - voir les détails ci-dessous.",
            unconf="⚠️ Cette information n'est pas encore officiellement confirmée - veuillez la confirmer auprès du bureau.",
            handles="Traite", email="E-mail", phone="Téléphone", office_for="Le bureau indiqué pour cela est", no_rules="Je n'ai pas les règles concernant **{t}**.",
            also="Pour d'autres questions, utilisez les contacts généraux :", general="info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi)",
            no_march="📅 Le calendrier académique 2026-2027 ne mentionne pas de rentrée en **{m}**. Les rentrées listées dans le calendrier sont indiquées ci-dessous.", ask_prog="De quel programme parlez-vous ? 🤔 Par exemple : *Droit*, *Data Science*, *Comptabilité*.",
            level_u="licence", level_m="Master", level_p="doctorat"),
 "rw": dict(which="Ni irihe wifuza? Amahitamo ahari: {opts}. Mbwira iryo ushaka.", school="**{p}** yigishwa n'**{s}** ({inst}).", apply_head="**Uko wasaba {p}**", foreign="🌍 Nk'umunyamahanga ukenera n'ibyemezo by'uko impamyabumenyi yawe ihwanye (equivalence) - reba ibisobanuro hepfo.",
            unconf="⚠️ Aya makuru ntaremezwa ku mugaragaro - mubaze ibiro mbere yo kuyiringira.",
            handles="Ibyo ishinzwe", email="Imeri", phone="Telefoni", office_for="Ibiro byavuzwe kuri ibi ni", no_rules="Amategeko ya **{t}** simyafite.",
            also="Ku bindi bibazo koresha aho kuvugana hasanzwe:", general="info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi)",
            no_march="📅 Kalendari y'amasomo 2026-2027 ntigaragaza itangira ry'**{m}**. Ibyiciro biri muri kalendari biragaragara hepfo.", ask_prog="Murashaka kuvuga porogaramu iyihe? 🤔 Urugero: *Law*, *Data Science*, *Accounting*.",
            level_u="kaminuza", level_m="Masters", level_p="PhD"),
 "sw": dict(which="Unataka ipi? Chaguo zilizopo: {opts}. Niambie unayotaka.", school="**{p}** inatolewa na **{s}** ({inst}).", apply_head="**Jinsi ya kuomba {p}**", foreign="🌍 Kama mwombaji wa kigeni unahitaji pia usawa (equivalence) wa cheti chako - tazama maelezo hapa chini.",
            unconf="⚠️ Taarifa hii bado haijathibitishwa rasmi - tafadhali thibitisha na ofisi.",
            handles="Inashughulikia", email="Barua pepe", phone="Simu", office_for="Ofisi iliyotajwa kwa hili ni", no_rules="Sina sheria za **{t}**.",
            also="Kwa maswali mengine tumia mawasiliano ya jumla:", general="info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi)",
            no_march="📅 Kalenda ya masomo 2026-2027 haionyeshi udahili wa **{m}**. Udahili ulioorodheshwa kwenye kalenda umeonyeshwa hapa chini.", ask_prog="Unamaanisha programu gani? 🤔 Mfano: *Law*, *Data Science*, *Accounting*.",
            level_u="shahada ya kwanza", level_m="Masters", level_p="PhD"),
 "ar": dict(which="أي واحد تريد؟ الخيارات المتاحة: {opts}. أخبرني بما تريد.", school="يقدّم **{p}** في **{s}** ({inst}).", apply_head="**كيفية التقديم على {p}**", foreign="🌍 بصفتك متقدماً أجنبياً تحتاج أيضاً إلى معادلة شهادتك - انظر التفاصيل أدناه.",
            unconf="⚠️ هذه المعلومة لم تؤكد رسمياً بعد - يرجى التأكد من المكتب.",
            handles="يتولى", email="البريد الإلكتروني", phone="الهاتف", office_for="المكتب المذكور لهذا الأمر هو", no_rules="ليست لدي قواعد **{t}**.",
            also="لأسئلة أخرى استخدم وسائل الاتصال العامة:", general="info@ulk.ac.rw (كيغالي) · info.gisenyi@ulk.ac.rw (غيسيني)",
            no_march="📅 التقويم الأكاديمي 2026-2027 لا يذكر دفعة **{m}**. الدفعات المدرجة في التقويم مذكورة أدناه.", ask_prog="أي برنامج تقصد؟ 🤔 مثلاً: *القانون*، *علوم البيانات*، *المحاسبة*.",
            level_u="البكالوريوس", level_m="الماجستير", level_p="الدكتوراه"),
}

OFFICE_ALIASES = [  # (regex over folded text, office base name)
    (r"academic affairs|affaires academiques|ibyerekeye amasomo|masuala ya kitaaluma|الشؤون الاكاديميه", "Academic Affairs"),
    (r"administration|finance|financ|ubukungu|fedha|imari|المال", "Administration & Finance"),
    (r"research|postgraduate|recherche|ubushakashatsi|utafiti|البحث|الدراسات العليا", "Research & Postgraduate Studies"),
    (r"student services|services aux etudiants|serivisi z.abanyeshuri|huduma za wanafunzi|شؤون الطلاب|خدمات الطلاب", "Student Services"),
    (r"centre of languages|center of languages|centre de langues|indimi|lugha|اللغات", "Centre of Languages"),
    (r"department of computer science|computer science|informatique|ikoranabuhanga|sayansi ya kompyuta|علوم الحاسوب", "Department of Computer Science"),
]


def _campus_of(text, session, ent):
    t = fold(text)
    if "gisenyi" in t or "غيسيني" in text:
        return "Gisenyi"
    if "kigali" in t or "كيغالي" in text:
        return "Kigali"
    return (getattr(ent, "campus", None) or (session or {}).get("campus") or None)


def _office_card(o, U):
    ok = (o.get("status") or "").strip().lower() == "verified"
    lines = [f"**{o['office']}**", f"• {U['email']}: {o['email']}", f"• {U['phone']}: {o['phone']}"]
    if o.get("services"):
        lines.append(f"• {U['handles']}: {o['services']}")
    return "\n".join(lines), ok


def office_answer(text, lang, ent, session):
    U = UI.get(lang, UI["en"])
    t = fold(text)
    base = None
    for rx, name in OFFICE_ALIASES:
        if re.search(rx, t) or re.search(rx, text.lower()):
            base = name
            break
    base = base or "Academic Affairs"
    campus = _campus_of(text, session, ent)
    offs = [o for o in load_offices() if o["office"].startswith(base)]
    if campus:
        narrowed = [o for o in offs if f"({campus})" in o["office"]] or [o for o in offs if "(" not in o["office"]]
        offs = narrowed or offs
    if not offs:
        return U["no_rules"].format(t=base) + "\n" + U["also"] + " " + U["general"]
    cards, allok = [], True
    for o in offs:
        c, ok = _office_card(o, U)
        cards.append(c)
        allok = allok and ok
    out = "\n\n".join(cards)
    if not allok:
        out += "\n\n" + U["unconf"]
    return out


def topic_of(text):
    """Find the policy topic named in the question (any of the 5 languages)."""
    t = fold(text) + " " + text.lower()
    for row in TOPICS:
        rx = TOPIC_RX.get(row[0])
        if rx and re.search(rx, t):
            return row
    best, score = None, 0
    for row in TOPICS:
        for name in row[:5]:
            toks = [w for w in re.findall(r"[\w']+", fold(name)) if len(w) > 3]
            if not toks:
                continue
            hit = sum(1 for w in toks if w[:5] in t)
            sc = hit / len(toks)
            if sc > score and hit >= min(2, len(toks)):
                best, score = row, sc
    return best if score >= 0.6 else None


def policy_answer(text, lang, bot, session, ent):
    """Returns (reply, routed_tag). Uses an existing verified answer when there is one; otherwise names the office (flagged)."""
    U = UI.get(lang, UI["en"])
    row = topic_of(text)
    if row is None:
        return None, None
    li = LANG_IDX[lang]
    name = row[li]
    route = row[5]
    tp = load_topics().get(row[0].lower())
    parts = []
    if route:
        return None, route                                   # the caller answers with that verified intent
    parts.append(U["no_rules"].format(t=name))
    if tp:
        off = tp["responsible_office"]
        parts.append(f"{U['office_for']} **{off}**. {U['unconf']}")
    parts.append(U["also"] + " " + U["general"])
    return "\n\n".join(parts), None


LEVEL_RX = [("phd", re.compile(r"phd|doctorat|doctorate|دكتوراه|dogiteri")), ("master", re.compile(r"master|msc|mba|mast[eè]re|ماجستير"))]


def level_of(text):
    t = text.lower() + " " + fold(text)
    for k, rx in LEVEL_RX:
        if rx.search(t):
            return k
    return "bachelor"


def intake_note(text, lang):
    """If the question names a month that is not an intake month in the academic calendar (e.g. March), say so first."""
    t = text.lower()
    asked = None
    for num, names in MONTHS.items():
        if any(re.search(r"(?<![\w])" + re.escape(n) + r"(?![\w])", t) for n in names):
            asked = num
            break
    if asked is None:
        return ""
    try:
        import kb_calendar
        rows = kb_calendar._load()["rows"]
        months = {r["start"].month for r in rows if r["cat"] == "intake"}
    except Exception:
        return ""
    if asked in months:
        return ""
    U = UI.get(lang, UI["en"])
    return U["no_march"].format(m=MONTHS[asked][LANG_IDX[lang]].capitalize()) + "\n\n"


# ----------------------------------------------------------------------------- programmes named in the dataset but absent from the brochures
UNVERIFIED_CSV = os.path.join(HERE, "qa_data", "programmes_unverified.csv")
USE_UNVERIFIED_PROGRAMMES = False     # programmes that are not in the brochures are left out: the bot treats them as unknown programmes


def unverified_programme(text):
    """Row of qa_data/programmes_unverified.csv whose name appears in the text (only used when the brochure programme list has no match)."""
    t = fold(text)
    for r in _csv(UNVERIFIED_CSV):
        rx = r.get("match_regex") or ""
        if rx and re.search(rx, t):
            return r
    return None


UNV = {
 "en": "**{n}** is not among the programmes I have ({s}; campus: {c}; sessions: {x}), so I can't confirm it or give its fees. Please check with admissions: info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi).",
 "fr": "**{n}** ne fait pas partie des programmes que j'ai ({s} ; campus : {c} ; sessions : {x}) : je ne peux donc ni le confirmer ni donner ses frais. Renseignez-vous auprès des admissions : info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi).",
 "rw": "**{n}** ntiri mu masomo mfite ({s}; kampusi: {c}; amasaha: {x}), ntabwo rero nshobora kubyemeza cyangwa kuvuga amafaranga yayo. Mubaze ubuyobozi bw'abakirwa: info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi).",
 "sw": "**{n}** haimo kwenye programu nilizo nazo ({s}; kampasi: {c}; vipindi: {x}), kwa hiyo siwezi kuthibitisha wala kutaja ada zake. Tafadhali uliza udahili: info@ulk.ac.rw (Kigali) · info.gisenyi@ulk.ac.rw (Gisenyi).",
 "ar": "**{n}** ليس ضمن البرامج المتوفرة لدي ({s}؛ الحرم: {c}؛ الفترات: {x})، لذلك لا أستطيع تأكيده أو ذكر رسومه. يرجى سؤال قسم القبول: info@ulk.ac.rw (كيغالي) · info.gisenyi@ulk.ac.rw (غيسيني).",
}


def unverified_answer(row, lang):
    return UNV.get(lang, UNV["en"]).format(n=row["name"], s=row["school"], c=row["campuses"], x=row["sessions"])


# ----------------------------------------------------------------------------- rule layer on top of the neural intent (office / topic / applicant wording)
TOPIC_RX = {
 "academic transcript request": r"transcript|releves? de notes|impapuro z.amanota|nakala ya matokeo|كشف الدرجات|كشف درجات",
 "degree certificate collection": r"degree certificate|collect.{0,20}(degree|certificate)|retrait du diplome|kwakira impamyabumenyi|kuchukua cheti|شهادة التخرج",
 "student ID card replacement": r"id card|student card|carte d.etudiant|ikarita y.umunyeshuri|kadi ya mwanafunzi|بطاقة الطالب",
 "scholarship and tuition discount criteria": r"scholarship|bourse|buruse|udhamini|منحة|منح دراسية",
 "academic suspension or deferment": r"defer|suspen|report des etudes|gusubika|kuahirisha|تأجيل",
 "campus health clinic and counseling": r"clinic|counsel|clinique|ivuriro|zahanati|عيادة",
 "student guild (AGEULK) and sports clubs": r"ageulk|student guild|sports clubs?",
 "credit transfer from another university": r"credit transfer|transfer (my )?credits|transfert de credits|kwimura amanota|uhamisho wa mikopo|نقل الساعات",
 "alumni degree verification for employers": r"alumni|verif\w* (of )?(my |a )?degree|verification des diplomes",
 "installment payment plan": r"instal+ments?|par tranches|mu byiciro|kwa awamu|تقسيط|أقساط",
}
OVERRIDABLE = {"contact", "capabilities", "creator", "out_of_scope", "hostels", "intl_students", "prog_campus", "followup", "office_info", "prog_fees", "link_schoolgear", "admission_general",
               "founded", "fees_overview", "bank", "prog_info", "about"}
OFFICE_WORD = re.compile(r"office|department|service|bureau|centre|center|ibiro|ofisi|idara|مكتب|قسم|مركز|desk|directorate|directorat")
CONTACT_WORD = re.compile(r"e-?mail|mail\b|phone|telephone|contact|number|imeri|nimero|barua|namba|simu|reach|بريد|هاتف|رقم|اتصل|تواصل|adresse")
COUNTRY_RX = re.compile(r"burundi|ugand|ouganda|kenya|tanzani|cameroo?n|cameroun|\bchad\b|tchad|gabon|nigeria|\bfrance\b|belgi|\bcongo\b|\bdrc\b|\brdc\b|somali|ethiopi|south sudan|sudan|بوروندي|أوغندا|كينيا|تنزانيا|الكاميرون|تشاد|الغابون|نيجيريا|فرنسا|بلجيكا|الكونغو")
APPLY_TAGS = ("admission_general", "admission_ug", "admission_masters", "prog_apply", "prog_info", "registration_fee",
              "out_of_scope", "not_in_brochure", "contact", "followup", "enquiry")
APPLY_NOT = re.compile(r"contact|\bwho\b|\bqui\b|international|foreign|phone|e-?mail|t[ée]l[ée]phone|numero|nomero|imeri|\bsimu|هاتف|بريد|document|fee|cost|how much|combien|frais|amafaranga|ada")
FIELD_GROUPS = [   # broad field words that fit several programmes -> the bot lists them and asks which one (ids only from the verified programme list)
    (re.compile(r"\bbusiness|\bgestion\b|affaires|biashara|ubucuruzi|الاعمال|الأعمال|ادارة الاعمال"), ["b_econ", "b_fin", "b_acc", "master_mba_gen"]),
    (re.compile(r"\beducation\b|\bteach|enseign|\bpedagog|kwigisha|ualimu|elimu|التعليم|تربية|تعليم"), ["edu_bio_chem", "edu_math_phys", "edu_cs_phys", "edu_geo_hist", "edu_eng_fr", "edu_eng_kin", "edu_eng_kis"]),
    (re.compile(r"engineer|ingeni|ubwubatsi|uhandisi|هندس"), ["adv_elec", "adv_elect", "adv_cons", "adv_survey"]),
    (re.compile(r"\blaw\b|\bdroit\b|amategeko|sheria|القانون|قانون"), ["b_law", "master_pil", "master_iebl"]),
]


def field_group(text_folded):
    """Programmes of a broad field named in the text ('business', 'education', 'engineering', 'law'), or []"""
    from kb_programmes import BY_ID
    for rx, ids in FIELD_GROUPS:
        if rx.search(text_folded):
            return [BY_ID[i] for i in ids if i in BY_ID]
    return []


APPLY_WORD = re.compile(r"appl|enter|get into|join|admission|admit|enrol|postul|inscri|entrer|admis|nasaba|naomba|jiunga|kujiunga|kwiyandikisha|kwiga|nshaka|أقدم|ادخل|أدخل|التسجيل|القبول|الالتحاق")
STUDY_WORD = re.compile(r"master|msc|mba|phd|doctor|bachelor|undergrad|licence|degree|programme|program|دكتوراه|ماجستير|بكالوريوس|masters")


SCHOOL_WORD = re.compile(r"\b(?:faculty|faculte|school|ecole|kitivo|shule|ishuri|ishami|idara)\b|كلية|مدرسة")
INTAKE_WORD = re.compile(r"intake|rentree|udahili|itangira|cohort|دفعة|session start")


GREET_START = re.compile(r"^\s*(?:hello|hi|hey|good (?:morning|afternoon|evening)|bonjour|bonsoir|salut|muraho|mwiriwe|mwaramutse|habari|jambo|salam|marhaba|مرحبا|مرحباً|السلام عليكم|اهلا|أهلا)\b", re.I)
JOKE_RX = re.compile(r"\bjoke\b|blague|urwenya|utani|نكتة")
BANK_RX = re.compile(r"\bbank\b|banque|compte bancaire|konti ya banki|konti|akaunti ya benki|account number|الحسابات البنكية|حساب بنكي|الحساب البنكي")
MASTER_DOC_RX = re.compile(r"\b(?:master'?s?|mba|msc)\b.*\b(?:documents?|requirements?|required|requis)\b|\b(?:documents?|requirements?|required|requis)\b.*\b(?:master'?s?|mba|msc)\b")
CERT_WORD = re.compile(r"certificate|diplom|degree|impamyabumenyi|cheti|شهادة|certificat|dipl[oô]me")


HOSTEL_RX = re.compile(r"\bsleep|accommodation|lodging|dorm|hostel|housing|logement|dormir|kuraramo|aho kuba|malazi|kulala|سكن|اسكن|مبيت")
FEE_WORD = re.compile(r"\bfees?\b|frais|amafaranga|\bada\b|ada ya|ushuru|رسوم|\bprice|\bcost|prix|igiciro|gharama|\bpay|charge|tuition|levy|payment|tarif")
WHO_RX = re.compile(r"who should i|who do i|who can i|reach out to|qui contacter|a qui|à qui|nabariza nde|nande|nani wa kuwasiliana|من أسأل|مع من")


COURSE_WORD = re.compile(r"module|course|unit|subject|cours\\b|matière|somo|kozi|masomo|مواد|مقرر|مادة|المقررات")


UPI_PROG_W = re.compile(r"program|filiere|formation|cours\b|courses|amasomo|masomo|kozi|برنامج|برامج|مواد")
UPI_FEE_W = re.compile(r"frais|cout|tarif|\bprix|\bfees?\b|\bcost|amafaranga|ibiciro|igiciro|gharama|\bada\b|\bbei\b|رسوم|تكلف")
UPI_ADM_W = re.compile(r"admission|inscri|postul|\bappl|admit|kwiyandikisha|kwiga|udahili|kuomba|التسجيل|القبول")
UPI_INFO_W = re.compile(r"info|renseign|present|c est quoi|qu est|parle|\babout\b|tell me|describe|ukeneye|taarifa|معلومات|عن ")
UPI_SKIP = ("contact", "campuses", "greeting", "thanks", "goodbye", "academic_calendar", "durations_general", "registration_documents", "bank", "visa_letter")
UPI_OTHER_W = re.compile(r"\bmission|\bvision|history|histoire|valeurs|values|philosoph|recteur|rector|director|directeur|departement|department|duree|duration|contact|campus|calendar|calendrier")


def upi_route(text, tag, ent, conf):
    """UPI is also called the Polytechnic / l'Institut polytechnique: general UPI questions the net is unsure about get a UPI answer
    (the 'upi_programmes' answer holds the programmes, durations and fees of UPI)."""
    if ent.inst != "upi" or ent.progs or tag in UPI_SKIP:
        return None
    t = fold(text) + " " + text.lower()
    if tag in ("admission_general", "admission_ug") and UPI_ADM_W.search(t):
        return "admission_ug"                                  # UPI admission (not the ULK text), whatever the confidence
    if conf < 0.7 and re.search(r"contact|telephone|phone|e-?mail|adresse|address|numero|nomero|imeri|\bsimu|هاتف|بريد", t):
        return "contact"
    if conf < 0.7 and re.search(r"duree|duration|how long|imyaka|igihe|muda|مدة", t):
        return "upi_programmes"
    if conf >= 0.7 or UPI_OTHER_W.search(t):
        return None
    if UPI_ADM_W.search(t):
        return "admission_ug"
    if UPI_FEE_W.search(t) or UPI_PROG_W.search(t) or UPI_INFO_W.search(t):
        return "upi_programmes"
    return None


GREET_EXTRA = re.compile(r"^\W*(yo|hiya|howdy|sup|anybody|anyone|is anyone|is anybody|are you there)\b", re.I)
PHONE_RX = re.compile(r"phone (lines?|numbers?)|telephone|call (the|your) (university|school|office)|numero de (telephone|tel)|numeros? de telephone", re.I)
MASTERS_APPL_RX = re.compile(r"(master'?s?|postgrad\w*|mba)\W+(applicants?|candidates?|students?)\b.*\b(provide|submit|bring|need|require\w*|documents?)|\b(provide|submit|bring)\b.*\b(master'?s?|mba)\b.*\b(applic\w+|admission)", re.I)
PURPOSE_RX = re.compile(r"\b(your|the university'?s?|ulk'?s?|the polytechnic'?s?|upi'?s?) (main )?(purpose|aim|goal|objectives?)\b|trying to achieve|what (is|are) (ulk|the university|the polytechnic|upi) (for|about)\b", re.I)


def route_override(text, tag, ent, conf=1.0):
    """Return a better intent for wording the neural net tends to confuse, or None."""
    t = fold(text) + " " + text.lower()
    nwords = len(text.split())
    up = upi_route(text, tag, ent, conf)
    if up:
        return up
    if tag in ("out_of_scope", "user_fine", "user_bored", "chat_request") and GREET_START.match(text) and nwords <= 5:
        return "greeting"
    if conf < 0.7 and tag in ("out_of_scope", "not_in_brochure", "user_fine", "chat_request") and GREET_EXTRA.match(text) and nwords <= 5:
        return "greeting"
    if conf < 0.7 and tag in ("out_of_scope", "not_in_brochure", "bank", "office_info", "prog_info") and PHONE_RX.search(t) and not ent.progs:
        return "contact"
    if conf < 0.7 and tag in ("masters_list", "registration_documents", "admission_ug", "admission_general", "out_of_scope") and MASTERS_APPL_RX.search(text) and not ent.progs:
        return "admission_masters"
    if conf < 0.7 and tag in ("life_meaning", "out_of_scope", "not_in_brochure", "about", "vision") and PURPOSE_RX.search(t) and not ent.progs:
        return "mission"
    if tag in ("out_of_scope", "user_fine", "chat_request") and JOKE_RX.search(t):
        return "joke"
    if conf < 0.7 and BANK_RX.search(t) and tag != "contact":
        return "bank"
    if conf < 0.7 and MASTER_DOC_RX.search(t) and not ent.progs and tag in ("registration_documents", "admission_ug", "admission_general", "out_of_scope"):
        return "admission_masters"
    if COUNTRY_RX.search(t) and CERT_WORD.search(t) and not APPLY_WORD.search(t) and not ent.progs and tag not in ("equivalence", "visa_letter", "applicant_country") and tag not in ("greeting", "thanks", "goodbye"):
        return "equivalence"
    if ent.progs and tag in ("office_policy", "office_info") and not topic_of(text) and APPLY_WORD.search(t):
        return "prog_apply"
    if ent.progs and tag in OVERRIDABLE - {"prog_fees", "prog_info", "intl_students"} and SCHOOL_WORD.search(t):
        return "prog_school"
    if tag not in ("greeting", "thanks", "goodbye", "affirm", "joke", "bank", "registration_documents", "admission_ug", "admission_masters", "fees_overview", "registration_fee") and not re.search(r"document|pièces|dossier|nyandiko|nyaraka|وثائق|مستندات", t) and INTAKE_WORD.search(t) and any(
            re.search(r"(?<![\w])" + re.escape(n) + r"(?![\w])", t) for names in MONTHS.values() for n in names):
        return "academic_calendar"
    base = None
    for rx, name in OFFICE_ALIASES + [(r"imari|ibiro by.imari|ofisi ya fedha", "Administration & Finance")]:
        if re.search(rx, t):
            base = name
            break
    if base and OFFICE_WORD.search(t) and CONTACT_WORD.search(t) and tag in OVERRIDABLE | {"fees_overview", "bank", "prog_info"}:
        return "office_info"
    if COUNTRY_RX.search(t) and APPLY_WORD.search(t) and STUDY_WORD.search(t) and not ent.progs and tag not in ("greeting", "thanks", "goodbye", "applicant_country", "equivalence", "visa_letter"):
        return "applicant_country"
    if tag in ("hostels", "campuses", "not_in_brochure", "out_of_scope") and conf < 0.7 and HOSTEL_RX.search(t):
        return "hostels"
    if tag in ("language", "out_of_scope", "not_in_brochure", "prog_info") and COURSE_WORD.search(t) and re.search(r"بايثون|بيثون|python|الإحصاء|تعلم الآلة|الحوسبة السحابية|منهجية البحث", t):
        return "course_search"
    if tag == "registration_fee" and APPLY_WORD.search(t) and not FEE_WORD.search(t) and not ent.progs:
        return "admission_general"
    if text.count(",") >= 2 and WHO_RX.search(t) and not ent.progs and tag in OVERRIDABLE | {"office_policy", "office_info"}:
        return "office_info"
    if tag in OVERRIDABLE and not ent.progs and not (tag == "office_info" and text.count(",") >= 2):
        for name, rx in TOPIC_RX.items():
            if re.search(rx, t):
                return "office_policy"
    return None


def office_line(text, lang):
    """For topics answered from verified brochure data: add which office the dataset names (flagged as unconfirmed)."""
    row = topic_of(text)
    if row is None:
        return ""
    tp = load_topics().get(row[0].lower())
    if not tp:
        return ""
    U = UI.get(lang, UI["en"])
    return f"\n\n{U['office_for']} **{tp['responsible_office']}**. {U['unconf']}"


# ----------------------------------------------------------------------------- "is civil / electrical engineering available?" (UPI departments)
DEPT_CIVIL = re.compile(r"genie civil|ingenierie civile|civil engineering|ubwubatsi|uhandisi wa ujenzi|الهندسة المدنية|هندسة مدنية")
DEPT_ELEC = re.compile(r"genie electrique|ingenierie electrique|electrical engineering|electrical and electronics|uhandisi wa umeme|الهندسة الكهربائية|هندسة كهربائية")
DEPT_OTHER = re.compile(r"frais|cout|combien|fees?\b|cost|price|amafaranga|ibiciro|ada\b|bei\b|رسوم|سعر|duree|duration|how long|imyaka|miaka|مدة|"
                        r"module|cours\b|courses|inscri|postul|admission|appl|kwiyandikisha|kuomba|التسجيل|القبول|contact|campus|kigali|gisenyi|ou se|où|where|"
                        r"horaire|bourse|scholarship|master|licence|bachelor|b-?tech|diplom|diploma")
YES_DEPT = {"en": "Yes, UPI offers it.", "fr": "Oui, l'UPI le propose.", "rw": "Yego, UPI irabyigisha.", "sw": "Ndiyo, UPI inatoa.", "ar": "نعم، يقدّمه UPI."}


def dept_answer(text, lang, static_answer):
    """Plain availability question about civil or electrical engineering at UPI -> 'yes' + that department's programmes (verified text)."""
    t = fold(text) + " " + text.lower()
    if DEPT_OTHER.search(t):
        return None
    civil, elec = DEPT_CIVIL.search(t), DEPT_ELEC.search(t)
    if bool(civil) == bool(elec):
        return None
    lines = static_answer.split("\n")
    if len(lines) < 4:
        return None
    return YES_DEPT.get(lang, YES_DEPT["en"]) + "\n" + lines[1 if civil else 2] + "\n" + lines[3]
