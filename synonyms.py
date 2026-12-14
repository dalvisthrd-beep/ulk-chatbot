"""General-purpose synonym / related-word groups used as extra training text for word2vec.

Words in the same group are put in each other's context, so the model learns that they mean (nearly) the same.
Edit this file to teach the bot new ways students phrase things, then run `python train_semantic.py` (about 1 minute).
"""
GROUPS = [
    # politeness / small talk
    "hello hi hey greetings good morning good afternoon good evening howdy yo hiya welcome",
    "thanks thank you thankful grateful appreciate appreciated cheers much obliged kind of you",
    "bye goodbye farewell see you later catch you later take care so long talk soon",
    "how are you how is it going how are things what's up how do you do how have you been",
    "joke funny amusing humour laugh make me laugh comedy",
    "smart clever intelligent brilliant great awesome amazing wonderful helpful excellent",
    "sad down unhappy depressed upset stressed worried anxious feeling low",
    "who made you who built you who created you creator developer author maker",
    "robot bot chatbot assistant machine ai artificial intelligence real person human",
    # money
    "price cost fee fees charge charges tuition amount pay payment expensive costs rate tariff",
    "cheap cheapest affordable low cost inexpensive lowest budget economical",
    "expensive costly highest priciest most expensive",
    "refund reimburse money back return payment withdraw quit cancel",
    "bank account deposit transfer pay into send money slip receipt",
    "scholarship bursary grant financial aid sponsorship discount waiver",
    # admission
    "apply application admission enrol enroll enrolment register registration sign up join entry admit intake",
    "requirements criteria conditions needed required must documents paperwork papers submit bring present supply",
    "certificate diploma degree transcript result results qualification high school secondary a-level",
    "equivalence recognition recognised recognized validate validation foreign abroad",
    "visa passport permit immigration international foreign student letter recommendation",
    "undergraduate bachelor bachelors first degree licence",
    "postgraduate masters master graduate mba msc postgrad",
    # study
    "course courses module modules subject subjects unit units curriculum syllabus taught teach study learn programme program major",
    "duration length last takes long years period time how many years how long semester term",
    "year one first year year 1 freshman year two second year year 2 year three third year year 3 final year fourth year",
    "lecturer teacher professor instructor faculty staff",
    "department school faculty college institute polytechnic",
    "internship attachment placement practicum training industrial work experience",
    "dissertation thesis research project final project capstone",
    # exams and portals
    "exam exams examination test tests assessment assessments sit eligibility eligible allowed clearance",
    "marks grades grade scores results score transcript cat coursework",
    "attendance present absent attended classes percentage rate",
    "elearning e-learning online learning platform moodle virtual lectures notes materials",
    "portal website site link url page web address online system",
    # calendar
    "calendar schedule timetable dates date planning academic year",
    "start begin commence commencement opening open starts begins",
    "end finish close ends finishes conclusion",
    "holiday holidays vacation vacations break breaks recess christmas",
    "graduation graduate ceremony commencement convocation",
    # campus life
    "hostel hostels accommodation housing dorm dormitory residence boarding lodging room sleep stay",
    "library libraries books reading digital library study room",
    "campus campuses branch branches site location where located address place city",
    "contact reach call phone telephone number email mail get in touch talk speak administration office",
    "evening night part time weekend day morning holidays session mode",
    "kigali gisenyi rubavu nyabihu campus",
    # about
    "history founded established started opened created year origin background",
    "mission vision goal objective aim purpose values principles philosophy",
    "about overview introduction tell me describe information details",
    "law legal justice jurisprudence",
    "economics economy finance financial banking accounting accountancy",
    "networking network cybersecurity security internet telecommunications",
    "software engineering programming coding development computer science informatics",
    "data science analytics machine learning artificial intelligence statistics",
    "construction building civil engineering survey surveying",
    "electrical electronics electricity power telecommunication",
    "education teaching teacher pedagogy",
    # french
    "bonjour salut bonsoir coucou allo",
    "merci remercie reconnaissant gratitude",
    "prix coût cout frais tarif montant payer scolarité scolarite",
    "inscription inscrire admission candidature postuler",
    "cours modules matières matieres programme filière filiere",
    "durée duree combien années ans longtemps",
    "examens examen évaluation evaluation notes résultats resultats",
    "logement hébergement hebergement résidence residence dortoir",
    "bibliothèque bibliotheque livres lecture",
    "contact joindre appeler téléphone telephone adresse courriel",
    "vacances congé conge noël noel calendrier dates",
    # kinyarwanda
    "muraho mwaramutse mwiriwe bite amakuru salut",
    "murakoze mwarakoze urakoze ndabashimiye",
    "amafaranga igiciro ikiguzi kwishyura umusanzu",
    "kwiyandikisha kwiyandikisha kwinjira gusaba",
    "amasomo isomo modul ibyigwa",
    "ibizamini ikizamini amanota ibisubizo",
    "icumbi aho kurara amacumbi ububiko bwibitabo isomero",
    "ibiruhuko ikiruhuko noheli ingengabihe amatariki",
    # swahili
    "habari hujambo mambo salaam",
    "asante shukrani ahsante",
    "bei gharama ada malipo kulipa",
    "kujisajili usajili kujiunga maombi",
    "kozi masomo moduli somo",
    "mitihani mtihani alama matokeo",
    "hosteli malazi makazi maktaba vitabu",
    "likizo mapumziko kalenda tarehe ratiba",
    # arabic
    "مرحبا اهلا السلام عليكم صباح الخير مساء الخير",
    "شكرا شكرًا متشكر ممتن",
    "رسوم تكلفة سعر ثمن مصاريف دفع",
    "تسجيل قبول التحاق تقديم",
    "مقررات مواد مادة دورات برنامج تخصص",
    "امتحان امتحانات اختبار درجات نتائج علامات",
    "سكن مبيت اقامة مكتبة كتب",
    "عطلة اجازة تقويم موعد تاريخ",
]


def sentences():
    """Yield token lists: each group once whole, plus shuffled windows so every pair of members co-occurs."""
    import random
    from i18n import tokenize
    rng = random.Random(7)
    for g in GROUPS:
        words = g.split()
        yield tokenize(g)
        for _ in range(6):
            w = words[:]
            rng.shuffle(w)
            yield tokenize(" ".join(w[:8]))
