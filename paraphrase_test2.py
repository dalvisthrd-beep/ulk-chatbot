"""Second unseen set of rephrased questions (written after the synonym list was fixed, different wording again)."""
import sys

from bot import ChatBot

T = [("good day to you", "greeting"), ("hiya there", "greeting"), ("i am grateful for your help", "thanks"), ("that was helpful, thank you so much", "thanks"),
("i am leaving now, see you", "goodbye"), ("talk to you later", "goodbye"), ("what's your name", "bot_name"), ("which company developed you", "creator"),
("in which year was the university set up", "founded"), ("is ulk a public or private institution", "about"),
("what are the phone lines of the university", "contact"), ("send me the email address of the school", "contact"),
("where can i find your campuses", "campuses"), ("do you have a site in the north of the country", "campuses"),
("what documents does a bachelor applicant need", "admission_ug"), ("what do masters applicants have to provide", "admission_masters"),
("how can i have my diploma from abroad recognised", "equivalence"), ("how much is the registration charge", "registration_fee"),
("which degree costs the least", "fee_extremes"), ("what is the most pricey programme", "fee_extremes"),
("is it possible to get my tuition back", "refund"), ("which bank should i pay school fees into", "bank"),
("can students borrow books on campus", "library"), ("do you provide student housing", "hostels"),
("what do i pay for the bachelor in finance in gisenyi", "prog_fees"), ("price of the accounting degree for the weekend session", "prog_fees"),
("how long is the data science degree", "prog_duration"), ("how many years should i study law", "prog_duration"),
("can i do software engineering in gisenyi", "prog_campus"), ("at which campus is the economics degree offered", "prog_campus"),
("i would like details about the networking degree", "prog_info"), ("what does the international relations degree involve", "prog_info"),
("which technical departments exist at the polytechnic", "upi_departments"), ("what diplomas are offered at upi", "upi_programmes"),
("what postgraduate degrees do you have", "masters_list"), ("how long are the masters studies", "durations_general"),
("what is the weather in london", "out_of_scope"), ("who won the football match yesterday", "out_of_scope"),
("make me laugh", "joke"), ("you did great", "compliment"), ("i am very worried about my results", "user_sad"),
("what's new with you", "how_are_you"),
("when does the university year commence", "academic_calendar"), ("what are the dates of the festive break", "academic_calendar"),
("when is the degree award ceremony in kigali", "academic_calendar"), ("link to see if i can write the exams", "link_schoolgear"),
("where do i see my marks", "link_schoolgear"), ("where can i sign up for my courses online", "link_attendance"),
("how can i see my class attendance rate", "link_attendance"), ("give me the e-learning website", "link_elearning"),
("which papers should i bring for enrolment", "registration_documents"), ("what documents are required for a student visa letter", "visa_letter"),
("show me the units of year 3 in data science", "course_modules"), ("which subjects are taught in first year of economics", "course_modules"),
("what is your purpose", "mission"), ("what are the main values of the institution", "values"),
("is there a place to study quietly with books", "library"), ("where can i stay as a student from another city", "hostels"),
("how much money must i pay for the msc in economics", "prog_fees"), ("what is the cost of the mba in project management", "prog_fees")]

if __name__ == "__main__":
    b = ChatBot(seed=1)
    ok = 0
    for q, e in T:
        _, m = b.respond(q, b.new_session())
        ok += m["intent"] == e
        if m["intent"] != e and "-v" in sys.argv:
            print("x", q, "| expected", e, "| got", m["intent"], round(m["confidence"], 2))
    print(f"PARAPHRASE TEST 2 (unseen, different wording): {ok}/{len(T)} = {ok / len(T):.1%}")
