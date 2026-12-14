"""Unseen paraphrases written with different words than the training phrases (tests meaning, not exact wording)."""
import sys

from bot import ChatBot

T = [("good evening to you", "greeting"), ("yo, anybody home?", "greeting"), ("cheers for the assistance", "thanks"), ("much obliged", "thanks"),
("farewell for now", "goodbye"), ("catch you later", "goodbye"), ("who built you", "creator"), ("are you a real person", "bot_name"),
("when was the university established", "founded"), ("what year did ulk open its doors", "founded"), ("tell me the history of the institution", "about"),
("what is your vision", "mission"), ("what does the university stand for", "values"),
("which numbers can i dial to reach the university", "contact"), ("how can i get in touch with the administration", "contact"),
("on which streets are your campuses", "campuses"), ("do you have a branch outside kigali", "campuses"),
("what paperwork is needed for a degree application", "admission_ug"), ("entry criteria for a postgraduate degree", "admission_masters"),
("what do i have to submit to apply to ulk", "admission_general"), ("how do i get my foreign certificate recognised", "equivalence"),
("what is the application charge", "registration_fee"), ("is there a cheap programme", "fee_extremes"), ("what is the cheapest course you offer", "fee_extremes"),
("can i get my money back if i withdraw", "refund"), ("which account do i deposit school fees into", "bank"),
("do you have a reading room with books", "library"), ("is accommodation available for students", "hostels"),
("what is the amount to pay for the law degree in kigali", "prog_fees"), ("how expensive is accounting in the evening", "prog_fees"),
("how many years does the networking degree last", "prog_duration"), ("length of the law bachelor", "prog_duration"),
("is economics taught in gisenyi", "prog_campus"), ("where can i attend the finance degree", "prog_campus"),
("give me an overview of the software engineering degree", "prog_info"), ("i am keen on studying data science", "prog_info"),
("what are the polytechnic departments", "upi_departments"), ("what kind of courses does upi teach", "upi_programmes"),
("what masters programmes are available", "masters_list"), ("what is the duration of postgraduate studies", "durations_general"),
("who can i talk to about my fees", "contact"), ("what is the stock price of tesla", "out_of_scope"),
("what is the capital of france", "out_of_scope"), ("tell me something amusing", "joke"), ("you are really smart", "compliment"),
("i feel down today", "user_sad"), ("how are things with you", "how_are_you"),
("when does the new academic year commence", "academic_calendar"), ("what dates are the vacations", "academic_calendar"),
("which date is the commencement ceremony", "academic_calendar"), ("where do i check whether i am allowed to sit exams", "link_schoolgear"),
("where can i see my grades online", "link_schoolgear"), ("where do i enrol for my modules", "link_attendance"),
("how do i see how often i have attended class", "link_attendance"), ("where do i find the online learning site", "link_elearning"),
("what paperwork do i bring to register", "registration_documents"), ("what do i need for a student visa", "visa_letter"),
("list the units taught in the second year of networking", "course_modules"), ("what subjects will i take in year one of law", "course_modules")]

if __name__ == "__main__":
    b = ChatBot(seed=1)
    ok = 0
    for q, e in T:
        _, m = b.respond(q, b.new_session())
        ok += m["intent"] == e
        if m["intent"] != e and "-v" in sys.argv:
            print("x", q, "| expected", e, "| got", m["intent"], round(m["confidence"], 2))
    print(f"PARAPHRASE TEST (unseen, different wording): {ok}/{len(T)} = {ok / len(T):.1%}")
