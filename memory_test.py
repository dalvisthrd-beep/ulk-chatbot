"""Conversation-memory tests: follow-ups that refer to the previous programme / topic ("it", "that one", "and in Gisenyi?")."""
from bot import ChatBot

CONVS = [  # (turns, expected intent of the LAST turn, text that must appear in the last reply)
    (["how much is law at gisenyi", "and the fees for that one?"], "prog_fees", "Law"),
    (["how much is law at gisenyi", "how long is it?"], "prog_duration", "Law"),
    (["tell me about data science", "what modules does it have"], "course_modules", "Data Science"),
    (["tell me about data science", "how much is it"], "prog_fees", "Data Science"),
    (["fees for accounting", "is it taught in the evening?"], "prog_campus", "Accounting"),
    (["when does the academic year start", "and in gisenyi?"], "followup", "Calendar"),
    (["fees for accounting in gisenyi", "who can i talk to about my fees"], "contact", "Gisenyi"),
    (["combien coûte le droit", "et la durée ?"], "prog_duration", "Law"),
    (["combien coûte le droit", "quels sont ses modules"], "course_modules", "Law"),
]
if __name__ == "__main__":
    b = ChatBot(seed=1)
    ok = 0
    for turns, exp, must in CONVS:
        s = b.new_session()
        for t in turns:
            r, m = b.respond(t, s)
        good = m["intent"].split(":")[-1] == exp and must.lower() in r.lower()
        ok += good
        if not good:
            print("x", turns, "->", m["intent"], "|", r[:70].replace("\n", " "))
    print(f"MEMORY CONVERSATIONS: {ok}/{len(CONVS)}")
