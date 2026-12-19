"""Guided enquiry flow: multi-turn conversations in 5 languages. Each case = (messages, [(expected intent of the LAST reply, text that must appear)]).
    python enquiry_test.py [-v]
"""
import datetime as dt
import sys

import kb_calendar
from bot import ChatBot

CASES = [
    (["My daughter is interested in the csse programme", "Gisenyi", "Evening"], "enquiry_done", ["Software Engineering", "11 January 2027", "Gisenyi", "Documents needed", "tomorrow", "info.gisenyi@ulk.ac.rw"]),
    (["I'm interested in studying", "law", "Kigali", "day"], "enquiry_done", ["Bachelor of Law", "11 January 2027"]),
    (["Je suis intéressé par le programme d'ingénierie logicielle à Kigali, jour"], "enquiry_done", ["11 janvier 2027", "Prochaine rentrée"]),
    (["Ninshishikajwe n'amasomo ya MBA", "Finance"], "enquiry_done", ["MBA", "Itangira rikurikira"]),
    (["Nina mtoto wangu anavutiwa na electrical technology UPI", "Advanced Diploma", "Mchana"], "enquiry_done", ["Udahili ujao", "Electrical Technology"]),
    (["أنا مهتم بدراسة القانون في كيغالي", "نهاري"], "enquiry_done", ["الدفعة القادمة", "يناير"]),
    (["My son is interested in electrical technology at UPI", "btech"], "enquiry_done", ["B-Tech", "Next intake", "tomorrow", "polytechnic.institute@ulk.ac.rw"]),
    (["I am interested in Education in Biology and Chemistry at Gisenyi"], "enquiry_done", ["Kigali Campus only", "Next intake"]),
    (["I'm interested in studying", "what is the capital of France"], "out_of_scope", ["outside"]),
    (["I'm interested in studying", "hello"], "greeting", []),
    (["I'm interested in the fees of law"], "prog_fees", ["Tuition"]),
    (["I'm interested in nursing"], None, ["don't have a programme"]),
    (["My daughter is interested in the csse programme", "Gisenyi", "Evening", "and the fees?"], "prog_fees", ["Software Engineering", "Tuition"]),
    (["How much is Law at Gisenyi?"], "prog_fees", ["Tuition"]),
    (["hello, mwiriwe nifuza kwiyandikisha"], "admission_general", []),
    (["Can you give me my document checklist?", "undergraduate", "foreign"], "checklist_done", ["Equivalence", "Medical insurance", "tomorrow"]),
    (["checklist for a PhD, certificate from Rwanda"], "checklist_done", ["concept note", "100,000 RWF"]),
    (["Liste des documents pour un master, diplôme étranger"], "checklist_done", ["Équivalence", "160 000 Rwf"]),
    (["أريد قائمة الوثائق", "ماجستير", "رواندا"], "checklist_done", ["قائمة وثائقك", "160,000"]),
    (["orodha ya nyaraka", "UPI", "kigeni"], "checklist_done", ["Bima ya afya", "polytechnic.institute@ulk.ac.rw"]),
    (["document checklist", "what is the capital of France"], "out_of_scope", []),
    (["What documents do I need to register?"], "registration_documents", []),
    (["give me my document checklist", "Do you teach in English?"], "language", []),
    (["I'm interested in studying", "How much is law at Gisenyi?"], "prog_fees", ["Tuition"]),
    (["My daughter is interested in the csse programme", "What is the capital of France?"], "out_of_scope", []),
    (["I want to apply for computer science"], "prog_apply", ["Which one", "Networking", "Software Engineering", "Data Science"]),
    (["I want to apply for computer science", "networking"], "prog_apply", ["How to apply for Bachelor of Computer Science in Networking"]),
    (["je veux m'inscrire en computer science", "data science"], "prog_apply", ["Data Science", "Comment postuler"]),
    (["I want to apply for business", "accounting"], "prog_apply", ["Bachelor of Accounting"]),
    (["I want to apply for education"], "prog_apply", ["Which one", "Biology and Chemistry", "English and French"]),
    (["Who do I contact about Computer Science admissions?"], "contact", []),
    (["programme de l'UPI"], "upi_programmes", ["Programmes de l'UPI"]),
    (["J'ai besoin d'informations concernant l'institut polytechnique de ulk"], "upi_programmes", ["Programmes de l'UPI"]),
    (["frais de l'institut polytechnique"], "upi_programmes", ["690 000"]),
    (["admission à l'institut polytechnique"], "admission_ug", ["UPI"]),
    (["contacts de l'institut polytechnique"], "contact", ["polytechnic.institute@ulk.ac.rw"]),
    (["ibiciro bya UPI"], "upi_programmes", ["UPI"]),
    (["la filière génie civil est disponible ?"], "upi_departments", ["Oui", "Technologie de la construction"]),
    (["do you have civil engineering"], "upi_departments", ["Yes", "Construction Technology", "Land Survey"]),
    (["génie électrique disponible ?"], "upi_departments", ["Oui", "Technologie électrique"]),
    (["génie civil frais"], "prog_fees", ["Frais"]),
    (["j'ai un baccalauréat en économie, dans quel département puis-je aller ?"], "advice", ["Bachelor of Economics", "Bachelor of Finance", "Bachelor of Accounting", "Master"]),
    (["I have a bac in finance, what can I study?"], "advice", ["Bachelor of Finance", "Bachelor of Accounting", "Bachelor of Economics"]),
    (["I love computers, what should I study?"], "advice", ["Software Engineering", "Networking", "Data Science"]),
    (["j'ai une licence en droit, que puis-je faire ensuite ?"], "advice", ["Public International Law", "Bachelor of Law"]),
    (["nize ndangije muri physics, nakwiga iki?"], "advice", ["Mathematics and Physics"]),
    (["tell me about the bachelor of finance"], "prog_info", ["Related options", "Bachelor of Economics"]),
    (["fees of finance"], "prog_fees", ["Tuition"]),
]

if __name__ == "__main__":
    b = ChatBot(seed=1)
    ok = 0
    for msgs, want, texts in CASES:
        s = b.new_session()
        for q in msgs:
            r, m = b.respond(q, s)
        good = (want is None or m["intent"] == want) and all(x in r for x in texts)
        ok += good
        if not good or "-v" in sys.argv:
            print("OK " if good else "x  ", msgs, "->", m["intent"], "|", r[:100].replace("\n", " "))
    d = kb_calendar.next_intakes("en", dt.date(2027, 6, 8), 2)
    ok2 = bool(d) and d[0][0] == dt.date(2027, 9, 6)
    print(f"next-intake date logic (after 8 Jun 2027 -> 6 Sep 2027): {'OK' if ok2 else 'FAIL'}")
    print(f"GUIDED ENQUIRY + CHECKLIST: {ok + ok2}/{len(CASES) + 1}")
