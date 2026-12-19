"""French language pack."""
UI = dict(
    tuition="Frais de scolarité :", per_year="par an", whole="(pour tout le programme)",
    modules_line="– {mod} Rwf par module × {n} modules = {tot} Rwf sur {dur} (total calculé ; frais d'inscription et de mémoire en plus)",
    thesis="– Encadrement (mémoire/projet), diplôme & toge : {amt} Rwf",
    not_listed="– Non proposé au campus de {campus} (proposé uniquement à : {known}).",
    no_mode="– Aucune option « {mode} » n'est indiquée pour ce programme (disponible : {avail}).",
    duration="Durée : {d}", level="Niveau : {x}", school="École/Département : {x}", campus_line="Campus : {x}", and_=" et ",
    only="{c} uniquement", offered_both="Proposé aux campus de {a} et {b}", offered_only="Proposé uniquement au campus de {a}",
    yes_avail="Oui, disponible au campus de {c}.", no_avail="Non - proposé uniquement au campus de {x}.",
    no_campus="Je n'ai pas le campus de ce programme - renseignez-vous auprès de l'administration.", note="Remarque : {x}",
    reg="Inscription : {r} Rwf (carte d'étudiant incluse).", renew=" Renouvellement de l'inscription après 1 an : {r} Rwf.",
    intl=" Les étudiants internationaux paient aussi {m} Rwf d'assurance maladie. Les frais sont les mêmes pour les étudiants nationaux et internationaux.",
    hint="ℹ️ L'ULK propose aussi des Masters au nom similaire ({x}). Dites par ex. « Master de … » pour les obtenir.",
    ask_prog="De quel programme parlez-vous ? 🤔 Par exemple : *Droit*, *Data Science*, *Comptabilité*, *MBA Finance*, *Éducation en anglais et français*, "
             "*Technologie électrique (UPI)*. Vous pouvez ajouter le campus (Kigali / Gisenyi) et Jour / Soir.",
    unknown="Je ne suis pas sûr d'avoir compris 🤔. Je peux répondre sur l'ULK et l'UPI : programmes, frais, admission, campus, contacts, comptes bancaires, "
            "bibliothèque, logements, mission/vision de l'UPI… Pouvez-vous reformuler ?",
    found="Voici ce que j'ai trouvé :", empty="Écrivez quelque chose et je ferai de mon mieux 😊",
    phones="Téléphones", email="E-mail", website="Site web", kigali_h="ULK Campus de Kigali", gisenyi_h="ULK Campus de Gisenyi",
    upi_h="ULK Polytechnic Institute (UPI)", pobox="B.P.",
    bank_all="Les frais de scolarité se paient sur ces comptes bancaires :", bank_k="Campus de Kigali (aussi indiqués pour l'UPI)",
    bank_g="Campus de Gisenyi", bank_upi="Comptes bancaires de l'UPI :",
    bank_note="Veuillez confirmer les coordonnées bancaires auprès de l'université avant de payer. Les frais d'inscription et "
              "académiques ne sont pas remboursables, sauf en cas de double paiement.",
    cp_head="Campus de {c} - programmes de Bachelor :",
    cp_note="Les Masters/MBA et l'Advanced Diploma/B-Tech de l'UPI n'ont pas encore de campus attribué - demandez à l'administration où ils sont enseignés.",
    ex_based="D'après les frais annuels{scope} :", ex_scope=" au campus de {c}", lowest="Le plus bas", highest="Le plus élevé (par an)",
    rwf_year="Rwf par an", bt="Le B-Tech de l'UPI coûte {a} Rwf pour tout le programme d'un an (montant unique le plus élevé).",
    ex_masters="Les Masters/MBA sont facturés par module (160 000 Rwf, 10 à 16 modules).", no_fees="Je n'ai pas trouvé de frais correspondants.",
    labels={"Day": "Jour", "Evening & Weekend": "Soir & week-end", "Evening": "Soir", "Day programme": "Programme de jour",
            "Evening programme": "Programme du soir", "1-year programme": "Programme d'1 an",
            "Day (4 yrs) / Holidays (5 yrs)": "Jour (4 ans) / Vacances (5 ans)"},
    dur={"3 years": "3 ans", "4 years": "4 ans", "2 years": "2 ans", "1 year": "1 an",
         "4 years (day) or 5 years (holidays)": "4 ans (jour) ou 5 ans (vacances)"},
    notes={"Offered at Kigali Campus only.": "Proposé uniquement au campus de Kigali.",
           "Officially listed as 'Bachelor of Education in International Relations'.":
               "Officiellement intitulé « Bachelor of Education in International Relations ».",
           "Officially listed as 'Bachelor of Education in Development Studies'.":
               "Officiellement intitulé « Bachelor of Education in Development Studies »."},
)

CAMPUS = {"kigali": "Kigali", "gisenyi": "Gisenyi"}
MODE = {"jour": "day", "journee": "day", "jours": "day", "soir": "evening", "soiree": "evening", "soirs": "evening",
        "weekend": "evening", "week": "evening", "vacances": "holiday", "vacance": "holiday"}
LEVEL = dict(master=r"mastere?s?|master", bachelor=r"licence|licences", advdip=r"diplome avance|diplome superieur",
             btech=r"bachelor de technologie")

# (programme ids, aliases written as space separated tokens - accents are stripped automatically)
ALIASES = [
    (["cs_se"], ["ingenierie logicielle", "ingenierie du logiciel", "developpement logiciel"]),
    (["b_law", "master_pil"], ["droit"]), (["master_pil"], ["droit international public"]),
    (["b_acc", "master_acc", "mba_acc"], ["comptabilite"]), (["mba_acc"], ["mba comptabilite"]),
    (["b_econ", "master_econ"], ["economie", "sciences economiques"]),
    (["b_ir"], ["relations internationales"]), (["b_dev", "master_dev"], ["etudes developpement", "developpement"]),
    (["cs_ds"], ["science donnees", "sciences donnees"]), (["cs_net"], ["reseaux", "reseau informatique"]),
    (["cs_se", "master_se"], ["genie logiciel"]), (["cs_net", "cs_se", "cs_ds"], ["informatique"]),
    (["edu_cs_phys"], ["informatique physique"]),
    (["edu_bio_chem"], ["biologie chimie", "biologie", "chimie"]), (["edu_math_phys"], ["mathematiques physique", "mathematiques"]),
    (["edu_cs_phys", "edu_math_phys"], ["physique"]), (["edu_geo_hist"], ["geographie histoire", "geographie", "histoire"]),
    (["edu_eng_fr"], ["anglais francais", "francais"]), (["edu_eng_kin"], ["anglais kinyarwanda"]),
    (["edu_eng_kis"], ["anglais kiswahili", "swahili"]),
    (["mba_mkt"], ["mba marketing"]), (["mba_hr"], ["ressources humaines", "gestion ressources humaines"]),
    (["mba_psc"], ["achats", "chaine approvisionnement"]), (["mba_pm"], ["gestion projet", "gestion projets"]),
    (["master_gov"], ["gouvernance"]), (["master_mba_gen"], ["administration affaires"]),
    (["master_is"], ["systemes internet"]),
    (["adv_cons", "bt_cons", "adv_survey", "bt_survey"], ["genie civil"]), (["adv_cons", "bt_cons"], ["construction"]),
    (["adv_survey", "bt_survey"], ["topographie", "geometre", "genie topographique"]),
    (["adv_elec", "bt_elec"], ["technologie electrique", "electricite", "electrique"]),
    (["adv_elect", "bt_elect"], ["electronique", "telecommunications"]),
    (["adv_elec", "bt_elec", "adv_elect", "bt_elect"], ["genie electrique", "electrique electronique"]),
]

PATTERNS = {
    "greeting": ["bonjour", "salut", "bonsoir", "coucou", "bonjour a tous", "salut le bot", "allo", "hello", "bonne journée"],
    "how_are_you": ["comment ça va", "ça va", "comment allez-vous", "tu vas bien", "comment vas-tu", "la forme", "quoi de neuf"],
    "user_fine": ["je vais bien", "ça va bien merci", "très bien merci", "tout va bien", "je suis en forme", "pas mal"],
    "bot_name": ["comment tu t'appelles", "qui es-tu", "tu es qui", "quel est ton nom", "tu es un robot", "es-tu humain", "présente-toi", "vous êtes qui"],
    "capabilities": ["que peux-tu faire", "aide-moi", "aide", "comment peux-tu m'aider", "de quoi peux-tu parler", "quelles questions puis-je poser",
                     "j'ai besoin d'aide", "menu", "qu'est-ce que tu sais faire"],
    "thanks": ["merci", "merci beaucoup", "merci bien", "je vous remercie", "super merci", "merci pour ton aide", "mille mercis"],
    "goodbye": ["au revoir", "à bientôt", "bonne soirée", "à plus tard", "bonne nuit", "salut à la prochaine", "je m'en vais", "c'est tout"],
    "compliment": ["tu es génial", "bravo", "bon travail", "très bien", "excellent", "tu es très utile", "super", "parfait"],
    "affirm": ["oui", "d'accord", "ok", "bien sûr", "oui s'il vous plaît", "exactement", "volontiers"],
    "negate": ["non", "non merci", "pas vraiment", "rien", "non c'est bon", "pas maintenant"],
    "out_of_scope": ["quel temps fait-il", "qui est le président", "capitale de la france", "comment faire du riz", "écris un programme python",
                     "qui a gagné la coupe du monde", "prix du bitcoin", "raconte une histoire", "quelle heure est-il", "dernières nouvelles"],
    "not_in_brochure": ["quelle est la date limite d'inscription", "y a-t-il des bourses",
                        "prix du logement", "comment aller au campus en bus", "puis-je payer par mobile money", "y a-t-il une salle de sport",
                        "emploi du temps des cours"],
    "about": ["qu'est-ce que l'ulk", "parlez-moi de l'université", "présentation de l'ulk", "c'est quoi l'upi", "parle-moi de l'institut polytechnique",
              "informations générales", "l'ulk est-elle privée", "décris l'université"],
    "founded": ["l'ulk est-elle reconnue par l'état", "université reconnue par le gouvernement", "l'upi est-il reconnu", "quand l'ulk a-t-elle été fondée", "année de création", "quand l'upi a-t-il été créé", "l'ulk est-elle accréditée", "histoire de l'ulk",
                "depuis quand existe l'université", "quelle loi régit l'upi"],
    "graduates": ["combien de diplômés", "nombre de diplômés de l'ulk", "combien d'étudiants ont terminé", "combien de nationalités", "y a-t-il des étudiants étrangers",
                  "diplômés de l'upi"],
    "motto": ["quelle est la devise", "devise de l'ulk", "devise de l'upi", "quel est le slogan", "science et conscience"],
    "values": ["quelles sont les valeurs", "valeurs de l'ulk", "principes et valeurs", "valeurs de l'upi", "intégrité humilité détermination excellence"],
    "vision": ["quelle est la vision", "vision de l'upi", "énoncé de vision", "que veut devenir l'upi", "vision de l'institut"],
    "mission": ["quelle est la mission", "mission de l'upi", "mission de l'institut polytechnique", "pourquoi l'upi existe", "énoncé de mission"],
    "objectives": ["quels sont les objectifs", "objectifs de l'upi", "buts de l'institut", "liste des objectifs"],
    "philosophy": ["quelle est la philosophie", "philosophie de l'upi", "en quoi croit l'upi", "foi en dieu", "l'université est-elle religieuse"],
    "campuses": ["où se trouve l'ulk", "combien de campus", "quels sont les campus", "adresse de l'université", "y a-t-il un campus à gisenyi", "localisation de l'ulk",
                 "où est l'upi"],
    "contact": ["numéro de téléphone du campus de gisenyi", "téléphone du campus de kigali", "e-mail du campus de gisenyi", "quel est le numéro de téléphone", "comment contacter l'ulk", "numéro de téléphone de l'ulk", "adresse e-mail de l'université", "coordonnées", "site web de l'ulk",
                "contact de l'upi", "contact du campus de gisenyi", "comment vous joindre"],
    "schools": ["quelles écoles a l'ulk", "liste des facultés", "combien d'écoles", "quelles sont les facultés", "départements de l'ulk"],
    "school_education": ["parlez-moi de l'école d'éducation", "programmes en éducation", "formations pour devenir enseignant", "je veux devenir professeur"],
    "school_economics": ["école d'économie et d'études commerciales", "programmes de commerce", "quelles formations en gestion et économie"],
    "school_law": ["école de droit", "que proposez-vous en droit", "je veux devenir avocat", "faculté de droit"],
    "school_social": ["école des sciences sociales", "programmes de sciences sociales", "formations en relations internationales"],
    "school_science_tech": ["école des sciences et technologies", "programmes d'informatique", "formations en informatique", "que puis-je étudier en informatique",
                            "j'aime les ordinateurs que puis-je étudier"],
    "bachelor_list": ["quels programmes de bachelor proposez-vous", "liste de toutes les formations", "que puis-je étudier à l'ulk", "quels diplômes de licence",
                      "quelles filières existent", "tous les programmes"],
    "masters_list": ["quels masters proposez-vous", "liste des masters", "programmes de mba", "formations de troisième cycle", "je veux faire un master",
                     "quelles spécialités de mba"],
    "study_modes": ["peut-on étudier en soirée", "étudier le soir est-ce possible", "cours en soirée", "y a-t-il des cours du soir et du week-end", "programme de soirée", "avez-vous des cours du soir", "cours le week-end", "programme des vacances", "puis-je étudier en travaillant", "quels sont les modes d'étude",
                    "jour ou soir"],
    "durations_general": ["combien d'années dure une licence", "durée des programmes", "combien de temps pour finir", "durée du master", "combien d'années d'études"],
    "campus_programmes": ["quels programmes à gisenyi", "quelles formations au campus de kigali", "que peut-on étudier à gisenyi", "programmes par campus"],
    "admission_ug": ["conditions d'admission en licence", "que faut-il pour s'inscrire en bachelor", "documents pour l'admission", "pièces à fournir pour la licence",
                     "je viens de finir le lycée que dois-je fournir"],
    "admission_masters": ["conditions d'admission en master", "documents pour le master", "que faut-il pour un mba", "admission en troisième cycle"],
    "admission_general": ["conditions d'admission", "comment rejoindre l'ulk", "comment s'inscrire", "je veux m'inscrire à l'université", "comment postuler",
                          "procédure d'inscription"],
    "equivalence": ["qu'est-ce que l'équivalence", "j'ai un diplôme étranger", "comment obtenir l'équivalence", "reconnaissance d'un diplôme étranger",
                    "équivalence irembo"],
    "medical_insurance": ["assurance maladie", "combien coûte l'assurance maladie", "l'assurance est-elle obligatoire", "assurance santé pour étudiants étrangers"],
    "registration_fee": ["quels sont les frais d'inscription", "quel est le montant des frais d'inscription", "frais d'inscription", "combien coûte l'inscription", "prix de la carte d'étudiant", "renouvellement de l'inscription", "combien pour s'inscrire"],
    "fees_overview": ["quels sont les frais de scolarité", "combien coûtent les études", "frais de scolarité", "combien je paie", "structure des frais", "l'ulk est-elle chère"],
    "fees_same_international": ["les étrangers paient-ils plus", "frais pour étudiants internationaux", "les frais sont-ils les mêmes pour les étrangers",
                                "frais nationaux et internationaux"],
    "refund": ["les frais sont-ils remboursables", "politique de remboursement", "puis-je être remboursé", "double paiement", "remboursement des frais"],
    "thesis_fees": ["frais d'encadrement du mémoire", "frais de diplôme et de toge", "combien coûte la remise du diplôme", "frais de fin d'études", "prix de la toge"],
    "bank": ["comptes bancaires", "où payer les frais", "numéro de compte pour le paiement", "quelles banques puis-je utiliser", "comment payer les frais de scolarité",
             "compte equity", "coordonnées bancaires"],
    "library": ["y a-t-il une bibliothèque à l'université", "y a-t-il une bibliothèque", "bibliothèque de l'université", "l'ulk a-t-elle une bibliothèque", "combien de livres à la bibliothèque", "bibliothèque numérique", "combien d'ordinateurs en bibliothèque", "ressources de la bibliothèque"],
    "hostels": ["l'ulk a-t-elle des logements", "logement étudiant", "où loger comme étudiant", "résidence universitaire", "foyers pour étudiants"],
    "upi_departments": ["quels départements à l'upi", "départements de l'institut polytechnique", "génie civil et génie électrique", "quelles formations d'ingénieur", "que puis-je étudier à l'upi"],
    "upi_programmes": ["quels programmes propose l'upi", "qu'est-ce que l'advanced diploma", "qu'est-ce que le b-tech", "différence entre diplôme avancé et b-tech", "niveaux a0 et a1"],
    "upi_short_course": ["formation de monteur de lignes", "cours courts à l'upi", "formation linesman", "avez-vous des formations courtes"],
    "upi_vs_ulk": ["différence entre l'ulk et l'upi", "l'upi fait-elle partie de l'ulk", "université ou polytechnique", "ulk ou upi"],
    "fee_extremes": ["quel est le programme le moins cher", "la formation la plus chère", "frais les plus bas", "quel diplôme coûte le plus", "programmes abordables"],
    "prog_fees": ["combien coûte {p}", "frais de {p}", "prix de {p}", "quel est le tarif de {p} {c}"],
    "link_schoolgear": ["lien pour vérifier mes notes", "où voir mes résultats", "éligibilité aux examens", "puis-je passer les examens", "lien schoolgear", "où consulter mes points"],
    "link_attendance": ["où m'inscrire à un cours", "lien d'inscription aux cours en ligne", "où voir mon pourcentage de présence", "lien des présences", "inscription aux modules en ligne"],
    "link_elearning": ["lien e-learning", "où est la plateforme e-learning", "lien pour les cours en ligne", "accéder à l'e-learning", "supports de cours en ligne"],
    "links_all": ["donnez-moi tous les liens", "liens utiles pour les étudiants"],
    "academic_calendar": ["calendrier académique", "quel est le calendrier académique", "calendrier universitaire 2026-2027", "quand commence l'année académique", "quand commence le semestre", "quand les cours commencent-ils", "date de la rentrée", "dates des rentrées", "quand est la rentrée de janvier", "quand sont les examens", "dates des examens", "période d'évaluation", "quand est la remise des diplômes", "date de la remise des diplômes", "date de la cérémonie de graduation", "quand sont les vacances", "vacances de noël", "jours fériés", "quand finit l'année académique", "date des stages", "date limite des soutenances", "dates importantes"],
    "registration_documents": ["documents nécessaires pour l'inscription", "quels documents pour m'inscrire", "documents requis pour l'inscription à l'ulk", "que dois-je apporter pour m'inscrire", "liste des documents d'inscription", "ai-je besoin d'un passeport pour m'inscrire", "pièces à fournir pour l'inscription"],
    "visa_letter": ["conditions pour la lettre de recommandation de visa", "comment obtenir une lettre de recommandation pour le visa", "lettre de visa", "documents pour la lettre de recommandation de visa", "je veux un visa étudiant", "exigences visa étudiant", "je suis étudiant international et j'ai besoin d'un visa"],
    "course_modules": ["quels sont les modules de l'année 2 en génie logiciel", "liste des cours de l'année 1", "modules du génie logiciel", "que va-t-on étudier en année 3", "cours de la deuxième année", "modules par année", "matières de la première année", "programme des cours de la dernière année"],
    "course_search": ["quel cours enseigne python", "où puis-je apprendre le machine learning", "y a-t-il un module sur le cloud computing", "quel cours couvre la méthodologie de recherche", "quels modules parlent d'entrepreneuriat", "quel module traite des statistiques", "en quelle année étudie-t-on les bases de données"],
    "followup": ["et à gisenyi", "et le soir", "et à kigali", "et pour le programme de jour", "qu'en est-il des vacances", "et au campus de gisenyi ?"],
}

TEMPLATES = {
    "prog_fees": ["combien coûte {p}", "frais de scolarité de {p}", "prix de {p} {c}", "combien dois-je payer pour {p} {m}", "{p} frais", "{p} tarif {c} {m}",
                  "quels sont les frais pour {p} à {c}", "combien coûte {p} le {m}", "coût de {p}"],
    "prog_duration": ["quelle est la durée de {p}", "combien d'années pour {p}", "{p} durée", "combien de temps dure {p}", "combien de temps pour étudier {p}"],
    "prog_campus": ["{p} est-il disponible à {c}", "peut-on étudier {p} à {c}", "quel campus propose {p}", "où étudier {p}", "{p} est enseigné où"],
    "prog_info": ["parlez-moi de {p}", "proposez-vous {p}", "avez-vous {p}", "je veux étudier {p}", "informations sur {p}", "détails de {p}", "je suis intéressé par {p}", "c'est quoi {p}"],
}
PHRASES = dict(p=["le droit", "la comptabilité", "l'économie", "la finance", "le data science", "le génie logiciel", "les réseaux", "la technologie électrique",
                  "le génie civil", "le mba marketing", "le master de gouvernance", "l'informatique"],
               c=["", "", "kigali", "gisenyi", "à gisenyi", "au campus de kigali"], m=["", "", "jour", "soir", "weekend", "vacances"])

ANSWERS = {
    "greeting": ["Bonjour ! 👋 Je suis l'assistant ULK & UPI. Posez-moi vos questions sur les programmes, les frais, l'admission, les campus ou les contacts.",
                 "Salut ! 😊 Comment puis-je vous aider au sujet de Kigali Independent University (ULK) ou de ULK Polytechnic Institute (UPI) ?"],
    "how_are_you": "Je vais très bien, merci ! 😊 Comment puis-je vous aider ?",
    "user_fine": "Ravi de l'entendre ! 😊 Que souhaitez-vous savoir sur l'ULK ou l'UPI ?",
    "bot_name": "Je suis l'assistant ULK & UPI 🤖 - un chatbot qui utilise le TAL et un réseau de neurones profond entraîné sur les informations officielles 2026-2027 de l'ULK et de l'UPI. "
                "Je réponds sur les programmes, les frais, l'admission, les campus et les contacts.",
    "capabilities": "Je peux vous aider sur :\n• Les programmes (licence, master, MBA, Advanced Diploma & B-Tech de l'UPI) et leur durée\n"
                    "• Les frais de scolarité et d'inscription, par campus et par mode (jour / soir)\n• Les conditions d'admission\n"
                    "• Les comptes bancaires • Les campus, contacts, bibliothèque, logements\n• La vision, la mission, la philosophie et les valeurs de l'UPI\n\n"
                    "Essayez : « Combien coûte le droit à Gisenyi le soir ? » ou « Quelle est la mission de l'UPI ? »",
    "thanks": ["Avec plaisir ! 😊 Autre chose ?", "Je suis content d'avoir aidé ! N'hésitez pas à poser d'autres questions."],
    "goodbye": ["Au revoir ! 👋 Bienvenue à l'ULK - que Dieu vous bénisse.", "À bientôt ! 😊"],
    "compliment": "Merci, c'est gentil ! 😊 Que puis-je faire d'autre ?",
    "affirm": "Très bien ! Que voulez-vous savoir ?",
    "negate": "Pas de problème ! Si vous avez d'autres questions, n'hésitez pas. 😊",
    "out_of_scope": "Cela dépasse ce que je sais 🤔. Je ne couvre que Kigali Independent University (ULK) et ULK Polytechnic Institute (UPI) - programmes, frais, "
                    "admission, campus et contacts. Essayez l'un de ces sujets !",
    "not_in_brochure": "Je n'ai pas cette information 📄, et je ne veux pas deviner. Contactez directement l'ULK :\n"
                       "• Kigali : info@ulk.ac.rw - 0788304086\n• Gisenyi : info.gisenyi@ulk.ac.rw - 0788308792\n• UPI : polytechnic.institute@ulk.ac.rw - +250 788304086\nSite : www.ulk.ac.rw",
    "about": "🎓 **Kigali Independent University ULK** est une université privée accréditée et leader, fondée en 1996. À ce jour, 42 958 étudiants de plus de 25 nationalités "
             "y ont obtenu leur diplôme. Devise : *Science & Conscience*. Deux campus (Kigali et Gisenyi), cinq écoles délivrant des Bachelors (Éducation ; Économie & Gestion ; Droit ; "
             "Sciences sociales ; Sciences & Technologie) et 16 Masters/MBA.\n🛠️ **ULK Polytechnic Institute (UPI)** est un établissement supérieur technique privé fondé le 2 octobre 2014 : "
             "Advanced Diploma (A1) et Bachelor of Technology (B-Tech, A0) en génie civil et en génie électrique et électronique, plus une formation courte de monteurs de lignes. "
             "2 346 diplômés de plus de 25 pays. Devise : *Science, Conscience and Skills*.",
    "founded": "• **ULK** - fondée en **1996** ; université privée accréditée et leader.\n• **UPI** - fondé le **2 octobre 2014** ; régi par la loi n° 010/2021 du 16/2/2021 "
               "et les arrêtés ministériels n° 001/MINEDUC/2021 et n° 003/MINEDUC/2021 du 20/10/2021 (organisation de l'éducation, normes d'éducation et cadre rwandais des qualifications).",
    "graduates": "• ULK : **42 958 diplômés** de plus de 25 nationalités\n• UPI : **2 346 diplômés** (depuis 2014) de plus de 25 pays\nTous deux accueillent des candidats nationaux et internationaux.",
    "motto": "• ULK : **« Science & Conscience »**\n• UPI : **« Science, Conscience and Skills »**",
    "values": "L'ULK et l'UPI reposent sur quatre valeurs : **Intégrité, Humilité, Détermination et Excellence**.",
    "vision": "**Vision de l'UPI :** conformément à la vision du Gouvernement du Rwanda de promouvoir les compétences pratiques, ULK Polytechnic Institute veut devenir un institut "
              "remarquable d'excellence, avec des compétences pratiques et des étudiants très motivés dotés de hautes valeurs éthiques. (Je n'ai pas d'énoncé de vision pour l'ULK.)",
    "mission": "**Mission de l'UPI :** éduquer, enseigner, mener des projets techniques et servir la communauté ; donner aux étudiants des compétences compétitives, créatives et "
               "innovantes pour trouver des solutions sur le marché du travail. (Je n'ai pas d'énoncé de mission pour l'ULK.)",
    "objectives": "**Objectifs de l'UPI :**\n• Renforcer les capacités par des compétences pratiques\n• Promouvoir l'innovation de projets au service de la communauté\n"
                  "• Former des techniciens moyens pour répondre aux besoins de la communauté\n• Rendre service à la communauté\n"
                  "• Former des techniciens compétents ayant des valeurs morales et civiques\n• Former des techniciens créatifs et auto-employés",
    "philosophy": "**Philosophie de l'UPI :**\n1. Avoir foi en Dieu\n2. Connaître sa mission sur terre\n3. Vivre des valeurs éthiques\n4. Avoir des pensées positives",
    "campuses": "L'ULK a **deux campus** :\n• **Campus de Kigali** - B.P. 2280 Kigali\n• **Campus de Gisenyi** - B.P. 243 Gisenyi\n"
                "Aucun campus n'est indiqué pour l'UPI : polytechnic.institute@ulk.ac.rw, +250 788304086, www.ulkpolytechnic.ac.rw.",
    "schools": "L'ULK compte **cinq écoles** délivrant des Bachelors :\nA. **École d'Éducation**\nB. **École d'Économie et d'Études commerciales** (Économie, Comptabilité, Finance)\n"
               "C. **École de Droit**\nD. **École des Sciences sociales** (Relations internationales, Études du développement)\n"
               "E. **École des Sciences et Technologie** (Informatique : Réseaux, Génie logiciel, Data Science)\nPlus 16 Masters/MBA. L'UPI est distinct : génie civil et génie électrique & électronique.",
    "school_education": "**École d'Éducation** (4 ans jour / 5 ans vacances) :\n*Sciences de l'éducation* : Biologie & Chimie (campus de Kigali uniquement) - 540 000 Rwf/an ; "
                        "Mathématiques & Physique et Informatique & Physique - 540 000 Kigali / 450 000 Gisenyi\n"
                        "*Langues et sciences humaines* - 450 000 Kigali / 420 000 Gisenyi par an : Géographie & Histoire ; Anglais & Français ; Anglais & Kinyarwanda ; Anglais & Kiswahili",
    "school_economics": "**École d'Économie et d'Études commerciales** (3 ans) : Bachelor en **Économie**, **Comptabilité** et **Finance**.\n"
                        "Par an : Kigali - 660 000 (jour) / 720 000 (soir & week-end) ; Gisenyi - 510 000 (jour) / 570 000 (soir & week-end) Rwf.",
    "school_law": "**École de Droit** : **Bachelor of Law** (3 ans). Par an : 660 000 Rwf (jour) / 720 000 Rwf (soir & week-end) à Kigali et à Gisenyi. "
                  "Masters liés : Droit international public ; Économie internationale & droit des affaires.",
    "school_social": "**École des Sciences sociales** (3 ans) : **Relations internationales** et **Études du développement**. Par an : Kigali - 660 000 (jour) / 720 000 (soir & week-end) ; "
                     "Gisenyi - 510 000 (jour) / 570 000 (soir & week-end) Rwf.",
    "school_science_tech": "**École des Sciences et Technologie - Informatique** : Bachelor of Computer Science (4 ans), spécialité **Réseaux**, **Génie logiciel** ou **Data Science**.\n"
                           "Par an : Kigali - 750 000 (jour) / 810 000 (soir) ; Gisenyi - 540 000 (jour) / 600 000 (soir) Rwf.",
    "bachelor_list": "**Bachelors de l'ULK (Kigali & Gisenyi) :**\n• *Éducation :* Biologie & Chimie (Kigali uniquement) ; Mathématiques & Physique ; Informatique & Physique ; Géographie & Histoire ; "
                     "Anglais & Français ; Anglais & Kinyarwanda ; Anglais & Kiswahili\n• *Économie & Gestion :* Économie ; Comptabilité ; Finance\n• *Droit*\n"
                     "• *Sciences sociales :* Relations internationales ; Études du développement\n• *Informatique :* Réseaux ; Génie logiciel ; Data Science\n"
                     "Aussi : Masters/MBA (« liste des masters ») et Advanced Diploma/B-Tech de l'UPI (« programmes de l'UPI »).",
    "masters_list": "**Masters de l'ULK (2 ans, 160 000 Rwf par module) :**\n*10 modules :* Administration des affaires ; Finance ; Comptabilité ; Sciences économiques (MSc) ; Gouvernance ; "
                    "Études du développement ; Droit international public ; Économie internationale & droit des affaires ; Systèmes Internet (MSc)\n"
                    "*16 modules (MBA) :* Finance ; Marketing ; Comptabilité ; Gestion de projet ; Gestion des ressources humaines ; Achats & chaîne d'approvisionnement\n"
                    "*14 modules :* MSc en génie logiciel\nEncadrement (mémoire), diplôme & toge : 360 000 Rwf.",
    "study_modes": "Modes d'études à l'ULK :\n• **Jour** et **Soir & week-end** (Économie, Finance, Comptabilité, Relations internationales, Études du développement, Droit ; Informatique : jour et soir)\n"
                   "• **Éducation** : 4 ans (jour) ou 5 ans (vacances)\nÀ l'UPI : programmes de **jour** et **du soir** pour l'Advanced Diploma ; le B-Tech dure 1 an. Je n'ai pas les horaires exacts.",
    "durations_general": "**Durées à l'ULK :** Éducation 4 ans (jour) / 5 ans (vacances) ; Économie, Comptabilité, Finance, Relations internationales, Études du développement et Droit 3 ans ; "
                         "Informatique 4 ans ; Masters/MBA 2 ans.\n**UPI :** Advanced Diploma 3 ans ; B-Tech 1 an.",
    "admission_ug": "**Admission en licence (ULK) :**\n1. Copie notariée du diplôme de fin d'études secondaires\n2. Équivalence si certificat étranger (www.irembo.gov.rw)\n"
                    "3. Assurance maladie : 80 000 Rwf (obligatoire pour les étudiants internationaux)\n4. Copie de la carte d'identité/passeport\nInscription : 45 000 Rwf (carte d'étudiant incluse).",
    "admission_masters": "**Admission en master (ULK) :**\n1. Copies certifiées du diplôme secondaire, du diplôme de licence et des relevés de notes\n2. Équivalence si diplôme étranger (www.irembo.gov.rw)\n"
                         "3. Pour les conditions, voir www.hec.gov.rw\n4. Copie de la carte d'identité/passeport\n5. Frais par module : 160 000 Rwf\n"
                         "6. Renouvellement d'inscription (après 1 an) : 45 000 Rwf\n7. Assurance maladie : 80 000 Rwf (étudiants internationaux)",
    "admission_general": "**Pour rejoindre l'ULK :**\n*Licence :* copie notariée du diplôme secondaire ; équivalence pour un certificat étranger (www.irembo.gov.rw) ; copie ID/passeport ; "
                         "assurance maladie 80 000 Rwf pour les étudiants internationaux.\n*Master :* copies certifiées du diplôme secondaire, de la licence et des relevés ; équivalence si étranger ; ID/passeport ; "
                         "160 000 Rwf par module.\nInscription : 45 000 Rwf. Je n'ai pas la procédure de candidature - écrivez à info@ulk.ac.rw. "
                         "(UPI : inscription 45 000 Rwf ; assurance 80 000 Rwf pour étrangers ; contactez polytechnic.institute@ulk.ac.rw.)",
    "equivalence": "Si votre certificat ou diplôme est **étranger**, il faut une **équivalence**, que l'on obtient via **www.irembo.gov.rw**. Pour les conditions de master, voir aussi **www.hec.gov.rw**.",
    "medical_insurance": "**Assurance maladie : 80 000 Rwf**, obligatoire pour les **étudiants internationaux** (ULK et UPI).",
    "registration_fee": "**Frais d'inscription : 45 000 Rwf** (carte d'étudiant incluse) à l'ULK et à l'UPI. Pour les étudiants de master, le **renouvellement de l'inscription** (après 1 an) est de **45 000 Rwf**.",
    "fees_overview": "**Aperçu des frais (par an sauf mention) :**\n• Inscription : 45 000 Rwf\n• Éducation : 420 000-540 000 Rwf selon programme et campus\n"
                     "• Économie, Finance, Comptabilité, Relations int., Études du développement : 510 000-720 000 Rwf ; Droit : 660 000-720 000 Rwf\n• Informatique : 540 000-810 000 Rwf\n"
                     "• Masters/MBA : 160 000 Rwf par module (10, 14 ou 16 modules sur 2 ans)\n• UPI Advanced Diploma : 690 000 (jour) / 750 000 (soir) ; B-Tech : 1 200 000 Rwf pour le programme d'1 an\n"
                     "• Assurance maladie (internationaux) : 80 000 Rwf\nDites-moi un programme (et campus/jour/soir) pour les chiffres exacts.",
    "fees_same_international": "Les frais administratifs et de scolarité sont **les mêmes pour les étudiants nationaux et internationaux**. Les internationaux paient en plus **80 000 Rwf d'assurance maladie**.",
    "refund": "Les frais d'inscription et académiques ne sont **pas remboursables, sauf en cas de double paiement**.",
    "thesis_fees": "**Encadrement (mémoire/projet), diplôme & toge :**\n• ULK, section Éducation et Économie/Gestion : 250 000 Rwf ; section Sciences sociales/Droit/Sciences & Technologie : 230 000 Rwf "
                   "(à confirmer pour votre programme auprès des admissions)\n• ULK Masters : 360 000 Rwf\n• UPI Advanced Diploma : 250 000 Rwf\n• UPI B-Tech : 360 000 Rwf",
    "library": "📚 L'ULK dispose d'une **bibliothèque physique de plus de 125 591 titres** et de **bibliothèques numériques avec plus de 400 ordinateurs**.",
    "hostels": "🏠 L'ULK a des **résidences étudiantes**, mais sans prix ni modalités de réservation. Contactez le campus (Kigali : info@ulk.ac.rw ; Gisenyi : info.gisenyi@ulk.ac.rw).",
    "upi_departments": "L'UPI a **deux départements** :\n**A. Génie civil (CE)** - Technologie de la construction ; Génie topographique (Land Survey Engineering).\n"
                       "**B. Génie électrique et électronique (EEE)** - Technologie électrique ; Électronique et télécommunications.\n"
                       "Chacun existe en **Advanced Diploma (A1, 3 ans)** et en **B-Tech (A0, 1 an)**. L'UPI propose aussi une formation courte : monteur de lignes.",
    "upi_programmes": "**Programmes de l'UPI :**\n• **Advanced Diploma (A1)** - 3 ans : Technologie électrique ; Électronique & télécommunications ; Technologie de la construction ; Land Survey Engineering. "
                      "690 000 Rwf/an (jour) ou 750 000 Rwf/an (soir).\n• **Bachelor of Technology / B-Tech (A0)** - 1 an, mêmes quatre options, 1 200 000 Rwf.\n"
                      "Encadrement (projet), diplôme & toge : 250 000 Rwf (Advanced Diploma) / 360 000 Rwf (B-Tech).",
    "upi_short_course": "L'UPI propose une **formation courte : monteur de lignes (Training of Linesmen)**. Je n'ai ni la durée, ni les frais, ni les dates - contactez polytechnic.institute@ulk.ac.rw ou +250 788304086.",
    "link_schoolgear": "🎓 Vérifiez votre **éligibilité aux examens et vos notes** sur SchoolGear :\nhttps://ulk.schoolgear.co.rw",
    "link_attendance": "📝 Inscrivez-vous à vos cours en ligne et consultez votre **pourcentage de présence** ici :\nhttps://attendance.ulk.ac.rw",
    "link_elearning": "💻 Plateforme **E-learning** de l'ULK :\nhttps://elearningv2.ulk.ac.rw",
    "links_all": "🔗 **Liens étudiants ULK :**\n• E-learning : https://elearningv2.ulk.ac.rw\n• SchoolGear (éligibilité aux examens et notes) : https://ulk.schoolgear.co.rw\n• Présences et inscription aux cours en ligne : https://attendance.ulk.ac.rw",
    "registration_documents": "📄 **Documents nécessaires pour l'inscription à l'ULK :**\n1. Équivalence (pour les diplômes d'un autre pays - www.irembo.gov.rw)\n2. Passeport en cours de validité\n3. Visa\n4. Diplôme de fin d'études secondaires\n5. Paiement des frais d'inscription (45 000 Rwf)\n\nPour votre cas précis, écrivez à info@ulk.ac.rw.",
    "visa_letter": "🛂 **Conditions pour la lettre de recommandation de visa** (étudiants internationaux) :\n1. Carte d'étudiant valide\n2. Reçu de paiement des frais de scolarité\n3. Reçu de paiement des frais de demande de visa\n4. Passeport original (copie physique)\n5. Certificat de bonne conduite (casier judiciaire / police clearance)\n\n**Note :** tous les étudiants doivent demander leur visa d'étudiant par l'intermédiaire de l'agent agréé de l'université, conformément à la recommandation de l'immigration.",
    "upi_vs_ulk": "• **ULK** - université : Bachelors (Éducation, Économie & Gestion, Droit, Sciences sociales, Informatique) et Masters/MBA, campus de Kigali et Gisenyi.\n"
                  "• **UPI (ULK Polytechnic Institute)** - établissement technique : Advanced Diploma (A1, 3 ans) et B-Tech (A0, 1 an) en génie civil et génie électrique & électronique.\n"
                  "Choisissez selon que vous voulez un diplôme universitaire ou une formation technique pratique.",
}


# ---- extra small talk (bored, chat, hobbies, meaning of life, study motivation)
PATTERNS.update({'user_bored': ["je m'ennuie", 'je suis ennuyé', "je n'ai rien à faire", "c'est ennuyeux", "je m'ennuie à mourir", 'ennuyé là'], 'chat_request': ['on peut discuter', 'discutons', 'parle-moi', 'je veux discuter', 'on peut parler', 'tu veux discuter avec moi', 'bavardons un peu', "est-ce qu'on peut papoter"], 'user_hobby': ["j'aime le football", "j'adore la musique", 'je joue au foot', "j'aime le basket", 'mon loisir est la lecture', "j'aime les films", "j'adore le sport", "j'aime programmer", "j'aime voyager"], 'life_meaning': ['quel est le sens de la vie', 'pourquoi sommes-nous ici', "c'est quoi la vie", 'quel est le but de la vie', "qu'est-ce que le bonheur", 'crois-tu en dieu'], 'study_motivation': ["j'en ai marre d'étudier", "je n'ai pas envie d'étudier", "je n'ai plus de motivation", 'motive-moi', "j'ai besoin de motivation", 'encourage-moi', 'les études sont difficiles', 'je veux abandonner mes études', 'je suis épuisé par les examens']})
ANSWERS.update({'user_bored': "S'ennuyer ? Changeons ça ! 😄 Demandez-moi une blague, ou découvrez les modules de votre programme, le calendrier académique ou les frais.", 'chat_request': "Bien sûr, avec plaisir ! 😊 Je suis surtout fort pour l'ULK et l'UPI, mais dites-moi ce qui vous passe par la tête.", 'user_hobby': "Ça a l'air sympa ! 😊 Je ne suis qu'un chatbot, je ne peux pas participer, mais profitez-en bien. Pour tout ce qui concerne les études, je suis là.", 'life_meaning': "Grande question ! 🤔 Je suis un chatbot, je laisse cela aux philosophes - la devise de l'ULK, « Science et Conscience », est un bon début. Comment puis-je vous aider pour l'ULK ou l'UPI ?", 'study_motivation': "Vous y arriverez ! 💪 Faites une courte pause, fixez-vous un petit objectif pour aujourd'hui et récompensez-vous ensuite. Chaque module validé vous rapproche du diplôme. Si c'est trop lourd, parlez à un enseignant ou à un conseiller."})


# ---- from the ULK website (phd, social media, online services, international students, facts, hostels, registration extras)
PATTERNS.update({'phd_programme': ['proposez-vous un doctorat', "doctorat à l'ulk", 'phd en administration des affaires', 'combien coûte le doctorat', 'durée du doctorat', "conditions d'admission au doctorat", 'programme de doctorat'], 'social_media': ["facebook de l'ulk", "l'ulk est-elle sur les réseaux sociaux", "chaîne youtube de l'ulk", "twitter de l'ulk", "page facebook de l'université", "où suivre l'ulk"], 'online_resources': ["support technique de l'ulk", "helpdesk de l'ulk", 'bibliothèque numérique en ligne', 'dépôt numérique de recherche', "publications de l'ulk", "revue scientifique de l'ulk", 'ressources électroniques'], 'intl_students': ['je suis étudiant international', 'informations pour les étudiants étrangers', 'comment obtenir un visa étudiant', "semaine d'intégration", 'orientation des nouveaux étudiants', 'qui aide pour le visa'], 'ulk_facts': ["combien d'enseignants a l'ulk", "combien d'ordinateurs a l'ulk", "combien d'étudiants reçoivent une aide financière", "l'ulk en chiffres", "statistiques de l'ulk", "chiffres clés de l'ulk"]})
ANSWERS.update({'phd_programme': "🎓 **PhD en administration des affaires** (site de l'ULK) :\n• Spécialisations : comptabilité, finance, management\n• Durée : 4 ans - cours le week-end - campus de Kigali - en anglais\n• Frais de scolarité : 12 000 000 RWF\n• Frais de dossier : 100 000 RWF (non remboursables)\n• Conditions : un master dans un domaine pertinent (le site indique « à confirmer »), une note conceptuelle de recherche, relevés et diplômes, CV, lettre de motivation de recherche, deux lettres de recommandation académiques, carte d'identité ou passeport, preuve de paiement des frais de dossier.\n• Procédure : choisir une spécialisation, préparer le dossier, candidater via le portail en ligne, puis convocation à l'entretien, décision d'admission et instructions d'inscription.", 'social_media': "🌐 **L'ULK en ligne :**\n• Facebook : https://www.facebook.com/ulknews.ulk\n• Twitter/X : https://twitter.com/ulk_info\n• YouTube : https://www.youtube.com/channel/UCD0nQ8PBTdjfQp2CB8JlWtg\n• Flickr (photos) : https://www.flickr.com/photos/143119478@N06/albums\n• Site : https://ulk.ac.rw", 'online_resources': "💻 **Services en ligne (site de l'ULK) :**\n• Support (helpdesk) : https://support.ulk.ac.rw\n• Ressources de la bibliothèque électronique : https://ulk.ac.rw/e-library-resources/\n• Bibliothèque numérique : https://ulk.ac.rw/digital-library-2/ (liens vers Library Genesis et Perlego)\n• Dépôt numérique (recherche) : http://drepository.ulk.ac.rw:8080/xmlui/\n• Publications et revue scientifique : https://ulk.ac.rw/publications/ et https://ulk.ac.rw/scientific-journals/", 'intl_students': "🌍 **Étudiants internationaux (site de l'ULK) :**\n• Le Bureau des affaires estudiantines aide les étudiants internationaux à obtenir leur visa (demandez-moi la *lettre de recommandation de visa*).\n• Les nouveaux étudiants participent à une **semaine d'intégration** : visite du campus, présentation des départements et rencontre avec les anciens.\n• Logement : résidences à Gisenyi ; à Kigali, l'université aide à trouver un logement abordable à proximité.\n• Admission : conditions du Ministère de l'Éducation ou équivalence pour les étrangers.\nContact : info@ulk.ac.rw", 'ulk_facts': "📊 **L'ULK en chiffres (site) :** fondée en 1996 • 42 958 diplômés • 211 enseignants • 2 882 étudiants bénéficiant d'une aide financière • 1 326 ordinateurs."})
ANSWERS.update({'hostels': "🏠 **Logement (site de l'ULK) :**\n• **Campus de Gisenyi :** des résidences sont disponibles pour les étudiants locaux et internationaux. Le loyer mensuel couvre eau, électricité, internet sans fil et repas (montant non publié).\n• **Campus de Kigali :** pas encore de résidences - une équipe aide les étudiants internationaux à trouver un logement abordable à proximité.\nPour les prix : info@ulk.ac.rw (Kigali) ; info.gisenyi@ulk.ac.rw (Gisenyi)."})
_r = ANSWERS['registration_documents']
ANSWERS['registration_documents'] = (_r[0] if isinstance(_r, list) else _r) + "\n\nLe site de l'ULK mentionne aussi : photocopie légalisée du diplôme, formulaire d'inscription rempli, quatre photos d'identité, copie de la carte d'identité et preuve de paiement des frais d'inscription. Inscription tardive : écrire au Comité d'admission en indiquant les motifs, dans les quinze jours suivant la fin de la période d'inscription."


ANSWERS['language'] = "**Tous les cours sont dispensés en anglais**, sauf les cours de langues comme le français ou le kinyarwanda, enseignés dans ces langues. L'ULK propose aussi des combinaisons en éducation comme Anglais & Français, Anglais & Kinyarwanda et Anglais & Kiswahili.\n\nLe chatbot comprend et répond en **English, Français, Kinyarwanda, Kiswahili et العربية** - écrivez dans votre langue et je réponds dans la même (ou dites « parlez anglais »)."

PATTERNS['language'] = list(PATTERNS.get('language', [])) + ['vous enseignez en quelle langue', 'en quelle langue sont les cours', 'les cours sont-ils en anglais', 'les cours sont en français ou en anglais', "quelle est la langue d'enseignement", 'enseignez-vous en anglais', 'les cours sont donnés en quelle langue', 'est-ce que tout est enseigné en anglais']

for _t,_v in {'bank': ['où régler les frais de scolarité', 'comment payer mes frais à la banque', 'sur quel compte verser les frais'], 'about': ["salut, parle-moi de l'université", "bonjour, présentez-moi l'université", "salut, qu'est-ce que l'ULK"], 'upi_programmes': ["quels programmes propose l'UPI", 'quelles filières offre le polytechnique', "les programmes de l'institut polytechnique"], 'prog_duration': ['quelle est la durée du B-Tech', 'la durée de la formation B-Tech en années']}.items():
    PATTERNS[_t] = list(PATTERNS.get(_t, [])) + _v

PATTERNS['followup'] = list(PATTERNS.get('followup', [])) + ["et la durée", "et la durée ?", "et combien de temps", "et la durée du programme", "et les frais", "et pour le soir", "et à gisenyi"]

# UPI programmes laid out like the ULK list: fields (departments) first, then levels and fees
ANSWERS["upi_programmes"] = "**Programmes de l'UPI (ULK Polytechnic Institute) :**\n• *Génie civil :* Technologie de la construction ; Génie topographique (Land Survey Engineering)\n• *Génie électrique & électronique :* Technologie électrique ; Électronique & télécommunications\n• *Niveaux :* **Advanced Diploma (A1)** - 3 ans ; **Bachelor of Technology / B-Tech (A0)** - 1 an. Chaque filière existe aux deux niveaux.\n• *Frais :* Advanced Diploma 690 000 Rwf/an (jour) ou 750 000 Rwf/an (soir) ; B-Tech 1 200 000 Rwf. Encadrement (projet), diplôme & toge : 250 000 Rwf (Advanced Diploma) / 360 000 Rwf (B-Tech).\nAussi : Bachelors de l'ULK (« liste des bachelors ») et Masters/MBA (« liste des masters »)."
