"""A new academic year: the admin imports next year's calendar (different dates/names) and the bot follows it; stale calendar handling."""
import os, sys, shutil
os.environ.setdefault("ULK_NO_LABSE", "1"); os.environ.setdefault("ULK_NO_TRANSFORMER", "1"); os.environ["ULK_ADMIN_PASSWORD"] = "pw-test-1"
os.environ.pop("DATABASE_URL", None)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import app as appmod, bot, kb_calendar
cal = os.path.join(HERE, "academic_calendar.csv"); keep = open(cal, "rb").read()
c = appmod.app.test_client(); c.post("/admin/login", json={"password": "pw-test-1"})
b = bot.ChatBot(seed=1)
ok = fails = 0
def check(n, cond):
    global ok, fails
    ok += bool(cond); fails += not cond; print(("ok  " if cond else "x   ") + n)
def ask(day, q, s=None):
    os.environ["ULK_TODAY"] = day; r, m = b.respond(q, s or b.new_session()); return m["intent"], str(r)
NEW = """# title: ULK Academic Calendar 2026-2027
start,end,category,en,fr
2027-09-06,,intake,Commencement of Year 1 classes (September intake),Début des cours de 1re année (rentrée de septembre)
2027-09-13,2027-12-12,teaching,Teaching & assessment for all years,Enseignement et évaluation pour toutes les années
2027-10-20,,holiday,Public holiday - Special Day,Jour férié - Journée spéciale
2027-12-13,2028-01-09,break,Break - End of year holidays,Pause - vacances de fin d'année
2028-01-10,2028-05-14,teaching,Teaching & assessment for all years (semester 2),Enseignement et évaluation (semestre 2)
2028-08-31,,end,End of the academic year 2027-2028,Fin de l'année académique 2027-2028
"""
try:
    r = c.post("/admin/csv/calendar/import", json={"text": NEW.replace("2027-09-13,2027-12-12", "13/09/2027,2027-12-12"), "mode": "replace"}); check("a wrong date is refused and nothing is changed", r.status_code == 400 and open(cal, "rb").read() == keep)
    r = c.post("/admin/csv/calendar/import", json={"text": "hello", "mode": "replace"}); check("not a CSV is refused", r.status_code == 400)
    r = c.post("/admin/csv/calendar/import", json={"text": NEW, "mode": "replace"}); j = r.get_json(); check("new year imported (replace)", r.status_code == 200 and j["rows"] == 6)
    i, a = ask("2027-10-20", "Do we have class today?"); check("new public holiday known", "Special Day" in a and "No classes" in a)
    i, a = ask("2027-12-20", "Are we on vacation now?"); check("new break + resume date from the new file", a.startswith("Yes") and "10/01/2028" in a)
    i, a = ask("2028-02-10", "I am in master, do we have class today?"); check("new teaching period, master on a Thursday", a.startswith("No class") and "12/02/2028" in a)
    i, a = ask("2028-02-12", "I am in master, do we have class today?"); check("master on Saturday of the new year", a.startswith("Yes"))
    i, a = ask("2027-10-01", "show the academic calendar"); check("title shows the academic year in force, not the typed one", "2027-2028" in a and "2026-2027" not in a.split("\n")[0])
    i, a = ask("2027-10-01", "do you have a march intake?"); check("no-intake message uses the current year", "2026-2027" not in a)
    i, a = ask("2028-09-15", "Do we have class today?"); check("calendar ran out: says the new year is not added", "not been added" in a and "31/08/2028" in a)
    i, a = ask("2028-09-15", "when is the next intake"); check("calendar ran out on a date question: note shown", "not been added" in a)
    r = c.post("/admin/csv/calendar/import", json={"text": "start,end,category,en\n2028-09-04,,intake,Commencement of Year 1 classes (September intake)\n2028-09-11,2028-12-10,teaching,Teaching & assessment", "mode": "append"}); j = r.get_json()
    check("append adds rows and warns when the calendar is short", j["ok"] and j["rows"] == 8)
    i, a = ask("2028-09-15", "Do we have class today?"); check("after adding the next year: answers again", a.startswith("Yes"))
    r = c.post("/admin/csv/calendar", json={"rows": [["2020-01-01", "", "event", "old", "", "", "", ""]]}); check("saving an old-only calendar warns", "no dates from today" in (r.get_json().get("warn") or ""))
finally:
    open(cal, "wb").write(keep)
    shutil.rmtree(os.path.join(HERE, "backups"), ignore_errors=True)
print(f"CALENDAR YEAR CHANGE: {ok}/{ok + fails}")
