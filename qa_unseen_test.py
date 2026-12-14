"""Unseen wording in all five languages for the question types learned from the Q&A dataset (not used in training)."""
from bot import ChatBot

CASES = {
 "en": [("what faculty is law under", "prog_school|school_law"), ("tell me the steps to enrol for accounting at ulk", "prog_apply"), ("are lectures for economics in english", "language"),
        ("what is the email of the finance office in kigali", "office_info"), ("i come from burundi, how do i get into a master's at ulk", "applicant_country"),
        ("is there a march intake", "academic_calendar"), ("what is the phone number of student services gisenyi", "office_info"), ("who do i ask about my transcript", "office_policy"),
        ("is software engineering recognised by the government", "founded"), ("can foreign students join networking", "intl_students")],
 "fr": [("quelle faculté propose le droit", "prog_school"), ("comment s'inscrire en comptabilité à l'ulk", "prog_apply"), ("l'économie est-elle enseignée en anglais", "language"),
        ("quel est le mail du service financier à kigali", "office_info"), ("je viens du burundi, comment entrer en master à l'ulk", "applicant_country"),
        ("y a-t-il une rentrée en mars", "academic_calendar"), ("à qui demander mon relevé de notes", "office_policy")],
 "rw": [("ni ishuri irihe ryigisha Law", "prog_school"), ("nandikira nte kwiga Accounting muri ulk", "prog_apply"), ("Economics yigishwa mu cyongereza", "language"),
        ("imeri y'ibiro by'imari i Kigali ni iyihe", "office_info"), ("ndi umunyeshuri w'i Burundi nshaka masters muri ulk", "applicant_country"),
        ("hari itangira rya werurwe", "academic_calendar"), ("nabariza nde impapuro z'amanota", "office_policy")],
 "sw": [("ni shule gani inafundisha Law", "prog_school"), ("nitajiunga vipi na Accounting ulk", "prog_apply"), ("Economics inafundishwa kwa kiingereza", "language"),
        ("barua pepe ya ofisi ya fedha Kigali", "office_info"), ("natoka Burundi naombaje masters ulk", "applicant_country"),
        ("kuna udahili wa machi", "academic_calendar"), ("nani anashughulikia nakala ya matokeo yangu", "office_policy")],
 "ar": [("أي كلية تدرس Law", "prog_school"), ("كيف أقدم طلب للالتحاق بـ Accounting", "prog_apply"), ("هل Economics تدرس بالإنجليزية", "language"),
        ("ما هو بريد مكتب المالية في كيغالي", "office_info"), ("أنا من بوروندي كيف أدخل الماجستير في ulk", "applicant_country"),
        ("هل توجد دفعة في مارس", "academic_calendar"), ("من أسأل عن كشف درجاتي", "office_policy")],
}
if __name__ == "__main__":
    b = ChatBot(seed=1)
    ok = tot = 0
    for lang, cs in CASES.items():
        lo = 0
        for q, exp in cs:
            r, m = b.respond(q, b.new_session())
            got = m["intent"].replace("followup:", "")
            good = got in exp.split("|")
            lo += good
            if not good:
                print(f"  FAIL [{lang}] {q!r}: expected {exp}, got {got} ({float(m['confidence']):.2f})")
        print(f"{lang}: {lo}/{len(cs)}")
        ok += lo
        tot += len(cs)
    print(f"UNSEEN Q&A WORDING: {ok}/{tot} = {100 * ok / tot:.1f}%")
