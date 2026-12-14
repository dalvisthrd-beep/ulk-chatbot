"""Evaluate the chatbot on questions that were NOT used for training.

1. Intent accuracy on a hand-written held-out set.
2. Fact checks: the reply to each question must contain the exact figure/string printed in the brochures.
Run:  python evaluate.py [-v]
"""
import sys

from bot import ChatBot

INTENT_TESTS = [
    # small talk
    ("hello there my friend", "greeting"), ("good evening", "greeting"), ("hey", "greeting"), ("Hi!", "greeting"),
    ("muraho", "greeting"), ("bonjour", "greeting"), ("how are you doing today?", "how_are_you"),
    ("I'm fine, thank you", "user_fine"), ("who are you?", "bot_name"), ("what can you help me with", "capabilities"),
    ("thank you very much", "thanks"), ("thanks a lot!", "thanks"), ("ok bye", "goodbye"), ("see you tomorrow", "goodbye"),
    ("you are great", "compliment"), ("that answer is wrong", "insult"), ("make me smile with a joke", "joke"),
    ("yes please", "affirm"), ("no thanks", "negate"), ("who built this chatbot", "creator"),
    # out of scope / not in brochure
    ("what is the weather in kigali", "out_of_scope"), ("who won the champions league", "out_of_scope"),
    ("write me a poem about love", "out_of_scope"), ("when do classes begin", "academic_calendar"),
    ("is there any scholarship available", "not_in_brochure"),
    # general
    ("tell me something about the university", "about"), ("what is ULK Polytechnic Institute?", "about"),
    ("in which year was the university established", "founded"), ("how many people have graduated from ulk", "graduates"),
    ("what is the motto of the polytechnic", "motto"), ("what values do you stand for", "values"),
    ("what is upi's vision", "vision"), ("tell me the mission of the institute", "mission"),
    ("what are the aims of upi", "objectives"), ("what is the philosophy of upi", "philosophy"),
    ("where are the ulk campuses", "campuses"), ("give me the phone number of the university", "contact"),
    ("what is the email of the gisenyi campus", "contact"), ("which schools are there at ulk", "schools"),
    ("what programmes are in the school of education", "school_education"), ("business school programmes", "school_economics"),
    ("what is taught in the school of law", "school_law"), ("school of social sciences programmes", "school_social"),
    ("what can I study in computer science", "school_science_tech"), ("does ulk have a gym", "not_in_brochure"), ("can i pay by mobile money", "not_in_brochure"),
    ("list all the undergraduate programmes", "bachelor_list"), ("what masters can I do at ulk", "masters_list"),
    ("do you have evening or weekend classes", "study_modes"), ("how many years do degrees take", "durations_general"),
    ("which programmes can I study in gisenyi", "campus_programmes"),
    # admission & fees
    ("what do I need to apply for a bachelor degree", "admission_ug"), ("what documents are required for the master's programme", "admission_masters"),
    ("how can I join ulk", "admission_general"), ("my certificate is from abroad what should i do", "equivalence"),
    ("how much is the health insurance", "medical_insurance"), ("how much must i pay to register", "registration_fee"),
    ("how much are fees at ulk", "fees_overview"), ("do foreigners pay higher tuition", "fees_same_international"),
    ("can i get a refund of my tuition", "refund"), ("what is the cost of the thesis supervision and gown", "thesis_fees"),
    ("which bank account should i use to pay", "bank"), ("tell me about your library", "library"),
    ("are there student hostels", "hostels"), ("what is the difference between ULK and UPI", "upi_vs_ulk"),
    ("what departments are at the polytechnic", "upi_departments"), ("what is the advanced diploma at upi", "upi_programmes"),
    ("do you offer a linesman training", "upi_short_course"), ("what is the cheapest course", "fee_extremes"),
    # programme-specific
    ("how much does law cost at gisenyi", "prog_fees"), ("tuition for data science evening in kigali", "prog_fees"),
    ("fees of the mba in marketing", "prog_fees"), ("cost of b-tech in electrical technology", "prog_fees"),
    ("how long is the bachelor of law", "prog_duration"), ("how many years is the master of governance", "prog_duration"),
    ("is networking available at gisenyi", "prog_campus"), ("which campus offers biology and chemistry", "prog_campus"),
    ("tell me about software engineering", "prog_info"), ("do you offer land survey engineering", "prog_info"),
]

FACT_TESTS = [   # (question, [substrings that must appear], [substrings that must NOT appear])
    ("how much is the PhD at ULK?", ["12,000,000"], []),
    ("does ulk have a facebook page", ["facebook.com/ulknews.ulk"], []),
    ("where is the helpdesk support", ["support.ulk.ac.rw"], []),
    ("is there accommodation in kigali for foreign students", ["no hostels yet"], []),
    ("how many teaching staff does ulk have", ["211"], []),
    ("what documents do I need to register at ULK?", ["notarized", "fifteen days"], []),
    ("tell me about the introduction week", ["introduction week"], []),
    ("email of admission office kigali", ["dakigali@ulk.ac.rw"], []),
    ("when is the graduation ceremony at Gisenyi?", ["18/12/2026"], ["Kigali Campus"]),
    ("when does the January intake begin?", ["11/01/2027"], []),
    ("when does the academic year end?", ["31/08/2027"], []),
    ("what are the christmas holidays?", ["21/12/2026", "03/01/2027"], []),
    ("when is the deadline for defenses?", ["10/10/2027"], []),
    ("quand est la remise des diplômes ?", ["11/12/2026"], []),
    ("متى حفل التخرج", ["11/12/2026"], []),
    ("what documents do I need to register at ULK?", ["Equivalence", "passport", "Visa", "High school certificate", "registration fees"], []),
    ("documents nécessaires pour l'inscription", ["Équivalence", "Passeport", "Visa"], []),
    ("what are the requirements for the visa recommendation letter?", ["Valid student ID card", "Police clearance", "authorized agent"], []),
    ("conditions pour la lettre de recommandation de visa", ["Passeport original", "agent agréé"], []),
    ("what modules are in year 2 of software engineering?", ["C# (C Sharp) Programming", "Mobile Application Development"], ["Calculus"]),
    ("software engineering year 4 courses", ["Research Project for Software Engineering", "E-Commerce"], ["ASP.NET"]),
    ("modules de génie logiciel année 1", ["Calculus", "Année"], []),
    ("what modules are in year 3 of data science?", ["Machine Learning on Cloud Platforms", "CSD308", "Semester 2"], ["Calculus"]),
    ("data science year 4 modules", ["Deep Learning", "[CSD406] (30 credits)"], []),
    ("what modules are in year 3 of electrical technology?", ["Rewind Electrical Machines (15 credits)", "Conduct Industrial Attachment (30 credits)"], ["Calculus"]),
    ("what modules are in year 2 of electrical technology?", ["[ELTPL601] (10 credits, 60 h)", "[CCMIA601] (30 credits, 280 h)"], ["Rewind Electrical Machines"]),
    ("what modules are in year 1 of electrical technology?", ["[ELTNA601] (10 credits, 50 h)", "[CCMCB601] (5 credits, 50 h)"], ["Rewind Electrical Machines"]),
    ("what modules are in year 4 of networking?", ["Wireless Sensor Networks (15 credits, 150 h)", "Computer Forensics (10 credits, 100 h)"], ["Deep Learning"]),
    ("networking year 1 modules", ["Basic English", "Operating Systems"], []),
    ("what modules are in year 3 of networking?", ["Network Penetration and Ethical Hacking (20 credits, 200 h)", "Network Intrusion Detection (15 credits, 150 h)"], ["Deep Learning"]),
    ("what modules are in year 2 of networking?", ["Mobile Computing (20 credits, 200 h)", "Advanced Routing and Switching (10 credits, 100 h)"], ["Deep Learning"]),
    ("what modules are in year 2 of construction technology?", ["Soil Mechanics (10 credits)", "Industrial Attachment Program (30 credits)", "Semester 2"], ["Carpentry"]),
    ("construction year 1 modules", ["Strength of Material (10 credits)", "Plumbing Practice"], []),
    ("what modules are in year 3 of construction technology?", ["Reinforced Concrete Design", "Construct Road"], ["Carpentry"]),
    ("what modules are in year 1 of international relations?", ["Introduction to International Relations (120 h)", "Introduction to Public Law"], ["Carpentry"]),
    ("what modules are in year 2 of international relations?", ["Administrative Law (120 h)", "Theories and Doctrines of International Relations (120 h)", "Social Law"], ["Carpentry"]),
    ("what modules are in year 3 of international relations?", ["Public International Law (120 h)", "Dissertation", "Regional Integration"], ["Carpentry"]),
    ("what modules are in year 2 of economics?", ["Mathematics for Economists", "Introduction to Econometrics"], ["Carpentry"]),
    ("which course teaches python?", ["Python Programming", "Data Science"], ["Carpentry"]),
    ("is there a module on cloud computing?", ["Cloud Computing", "Networking"], []),
    ("which course covers cybersecurity?", ["Cryptography and Network Security"], []),
    ("link to check my marks", ["https://ulk.schoolgear.co.rw"], ["attendance.ulk", "elearningv2"]),
    ("am I eligible for the exam?", ["https://ulk.schoolgear.co.rw"], []),
    ("where do I register for a course", ["https://attendance.ulk.ac.rw"], ["schoolgear"]),
    ("where can I check my attendance percentage", ["https://attendance.ulk.ac.rw"], ["schoolgear"]),
    ("elearning link", ["https://elearningv2.ulk.ac.rw"], ["schoolgear"]),
    ("lien pour vérifier mes notes", ["https://ulk.schoolgear.co.rw"], []),
    ("niyandikisha he mu isomo", ["https://attendance.ulk.ac.rw"], []),
    ("kiungo cha elearning", ["https://elearningv2.ulk.ac.rw"], []),
    ("رابط لمعرفة درجاتي", ["https://ulk.schoolgear.co.rw"], []),
    ("how much is law at gisenyi evening", ["720,000"], ["660,000 Rwf per year\n– Kigali"]),
    ("fees for data science in kigali day", ["750,000"], ["540,000"]),
    ("data science fees at gisenyi", ["540,000", "600,000"], ["750,000"]),
    ("how much is accounting evening gisenyi", ["570,000"], []),
    ("tuition for economics in kigali", ["660,000", "720,000"], []),
    ("how much is the bachelor of education in english and french in gisenyi", ["420,000"], []),
    ("biology and chemistry fees at gisenyi", ["Not listed at Gisenyi", "Kigali"], []),
    ("fees for mathematics and physics", ["540,000", "450,000"], []),
    ("mba marketing cost", ["16 modules", "2,560,000"], []),
    ("master of governance fees", ["10 modules", "1,600,000", "360,000"], []),
    ("msc software engineering tuition", ["14 modules", "2,240,000"], []),
    ("advanced diploma electrical technology fees", ["690,000", "750,000", "250,000"], []),
    ("b-tech construction technology fees", ["1,200,000", "360,000"], []),
    ("how long is data science", ["4 years"], []),
    ("how long is law", ["3 years"], []),
    ("how many years is the mba", ["2 years"], []),
    ("duration of land survey engineering", ["3 years", "1 year"], []),
    ("is biology and chemistry offered in gisenyi", ["No"], []),
    ("which bank accounts for gisenyi", ["000530066946623", "4006211289277"], ["00040-00201556-23"]),
    ("bank accounts for kigali campus", ["00040-00201556-23", "4012211287137"], []),
    ("what is the registration fee", ["45,000"], []),
    ("medical insurance for international students", ["80,000"], []),
    ("when was upi founded", ["2 October 2014"], []),
    ("how many students graduated from ulk", ["42,958", "25"], []),
    ("how many graduates does upi have", ["2,346"], []),
    ("how many books are in the library", ["125,591", "400"], []),
    ("what is the upi motto", ["Science, Conscience and Skills"], []),
    ("what are the values", ["Integrity", "Humility", "Determination", "Excellence"], []),
    ("what is the phone number of the polytechnic", ["788304086", "788304615"], []),
    ("email of the gisenyi campus", ["info.gisenyi@ulk.ac.rw", "0788308792"], []),
    ("what do I need for masters admission", ["160,000", "hec.gov.rw", "45,000"], []),
    ("are fees refundable", ["double payment"], []),
    ("what is the cheapest programme", ["420,000"], []),
    ("which is the most expensive degree", ["810,000", "1,200,000"], []),
    ("what are the upi objectives", ["self-employed"], []),
    ("which law is upi governed by", ["010/2021"], []),
]

CONVERSATIONS = [   # multi-turn context checks: list of (utterance, [must contain])
    [("how much is law", ["Bachelor of Law", "660,000"]), ("and in gisenyi?", ["Gisenyi", "720,000"]),
     ("what about evening", ["720,000"])],
    [("i want to know the fees of my course", ["Which programme"]), ("data science", ["750,000"])],
    [("tell me about data science", ["Data Science", "4 years"]), ("and at gisenyi", ["540,000"])],
    [("what is the fee of finance", ["Bachelor of Finance", "Master"]), ("what about master of finance", ["10 modules", "1,600,000"])],
    [("hi", ["Hello", "Hi", "Hey"]), ("thanks", ["welcome", "Happy", "Murakoze"]), ("bye", ["Bye", "Goodbye", "Murabeho", "Take care"])],
]


def main():
    verbose = "-v" in sys.argv
    bot = ChatBot(seed=1)
    ok = 0
    wrong = []
    for q, exp in INTENT_TESTS:
        _, meta = bot.respond(q, bot.new_session())
        got = meta["intent"]
        if got == exp:
            ok += 1
        else:
            wrong.append((q, exp, got, meta["confidence"]))
    print(f"INTENT ACCURACY (held-out, {len(INTENT_TESTS)} questions): {ok}/{len(INTENT_TESTS)} = {ok / len(INTENT_TESTS):.1%}")
    for w in wrong:
        print("   ✗", w)

    fok, fbad = 0, []
    for q, must, mustnot in FACT_TESTS:
        r = bot.reply(q, bot.new_session())
        miss = [m for m in must if m not in r] + [f"(forbidden) {m}" for m in mustnot if m in r]
        if miss:
            fbad.append((q, miss, r))
        else:
            fok += 1
    print(f"\nFACT CHECKS: {fok}/{len(FACT_TESTS)}")
    for q, miss, r in fbad:
        print("   ✗", q, "->", miss)
        if verbose:
            print("     ", r.replace("\n", " | ")[:400])

    cok = 0
    for conv in CONVERSATIONS:
        s = bot.new_session()
        good = True
        for u, must in conv:
            r = bot.reply(u, s)
            if not any(m in r for m in must) if len(must) > 1 and conv[0][0] in ("hi",) else not all(m in r for m in must):
                good = False
                print("   ✗ conversation:", u, "->", r.replace("\n", " | ")[:300])
        cok += good
    print(f"\nMULTI-TURN CONTEXT: {cok}/{len(CONVERSATIONS)}")


if __name__ == "__main__":
    main()
