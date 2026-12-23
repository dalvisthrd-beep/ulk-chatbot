"""'Do we have class today / are we on vacation now?' answered from today's date + academic_calendar.csv + class_schedule.csv."""
import os, sys
os.environ.setdefault("ULK_NO_LABSE", "1"); os.environ.setdefault("ULK_NO_TRANSFORMER", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot
b = bot.ChatBot(seed=1)
ok = fails = 0
def ask(day, q, s=None):
    os.environ["ULK_TODAY"] = day
    r, m = b.respond(q, s or b.new_session()); return m["intent"], str(r)
def check(name, cond):
    global ok, fails
    ok += bool(cond); fails += not cond
    print(("ok  " if cond else "x   ") + name)
i, r = ask("2026-12-23", "Do we have course now?"); check("Christmas break: no class, resumes 04/01", i == "calendar_status" and "vacation" in r and "04/01/2027" in r)
i, r = ask("2026-12-23", "Are we on vacation now?"); check("vacation: yes + Education still running", r.startswith("Yes") and "Education" in r)
i, r = ask("2026-12-23", "Are on vacation now?"); check("typo form 'Are on vacation now?'", r.startswith("Yes"))
i, r = ask("2027-01-06", "Do we have class today?"); check("teaching weekday: yes", r.startswith("Yes") and "Wednesday" in r)
i, r = ask("2027-01-06", "I am in master, do we have class today?"); check("master on a weekday: no, weekends only", r.startswith("No class") and "Saturday" in r and "09/01/2027" in r)
i, r = ask("2027-01-09", "I am in master, do we have class today?"); check("master on Saturday: yes", r.startswith("Yes") and "Saturday" in r)
i, r = ask("2027-01-08", "Do we have class tomorrow?"); check("tomorrow = Saturday", "Saturday" in r)
i, r = ask("2027-01-06", "Are we on vacation now?"); check("teaching period: not on vacation", r.startswith("No, you are not on vacation"))
i, r = ask("2027-02-01", "Do we have class today?"); check("public holiday: no class", "public holiday" in r and "No classes" in r)
i, r = ask("2026-12-23", "Est-ce qu'on a cours aujourd'hui ?"); check("French", "vacances" in r and "reprennent" in r)
i, r = ask("2026-12-23", "Tuko likizo leo?"); check("Kiswahili", "likizo" in r.lower())
i, r = ask("2026-12-23", "هل نحن في عطلة اليوم؟"); check("Arabic", "إجازة" in r)
s = b.new_session(); ask("2027-01-06", "I am in master", s); i, r = ask("2027-01-06", "do we have class today?", s); check("level remembered in the session", r.startswith("No class"))
i, r = ask("2026-12-23", "when is the christmas holiday"); check("date question still goes to the calendar", i != "calendar_status")
i, r = ask("2026-12-23", "do you have evening classes?"); check("study-mode question unaffected", i != "calendar_status")
i, r = ask("2026-12-23", "how much is the course fee today?"); check("fee question unaffected", i != "calendar_status")
print(f"CLASS STATUS: {ok}/{ok + fails}")
