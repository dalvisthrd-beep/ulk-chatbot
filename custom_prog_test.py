"""Programmes added on the admin page (custom_programmes.csv) are used live, without restart: add, ask, remove."""
import os, sys, time, shutil
os.environ.setdefault("ULK_NO_LABSE", "1"); os.environ.setdefault("ULK_NO_TRANSFORMER", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot, kb_programmes as k
b = bot.ChatBot()
keep = open(k.CUSTOM_PATH, encoding="utf-8-sig").read()
head = "\n".join(l for l in keep.split("\n") if l.startswith("#")) + "\n" + ",".join(k.CUSTOM_HEADER) + "\n"
ROW = "Bachelor of Nursing Science,Nursing,bachelor,ulk,School of Health Sciences,4 years,nursing; soins infirmiers,Kigali;Gisenyi,800000,,,\n"
ok = fails = 0
def ask(q):
    r = b.respond(q, session=b.new_session()); return r[1]["intent"], str(r[0])
def check(name, cond):
    global ok, fails
    ok += bool(cond); fails += not cond
    print(("ok  " if cond else "x   ") + name)
try:
    open(k.CUSTOM_PATH, "w", encoding="utf-8-sig").write(head)
    time.sleep(1.1)
    i, r = ask("Do you offer nursing?"); check("before: unknown programme", "Nursing Science" not in r)
    open(k.CUSTOM_PATH, "w", encoding="utf-8-sig").write(head + ROW)
    i, r = ask("Do you offer nursing?"); check("after: found without restart", "Bachelor of Nursing Science" in r)
    i, r = ask("How much is nursing at Gisenyi?"); check("fees", "800,000" in r)
    i, r = ask("combien coûte la licence en soins infirmiers ?"); check("French name + fees", "800,000" in r and "Frais" in r)
    i, r = ask("list bachelors"); check("listed with the ULK bachelors", "Bachelor of Nursing Science" in r)
    time.sleep(1.1)
    open(k.CUSTOM_PATH, "w", encoding="utf-8-sig").write(head)
    i, r = ask("Do you offer nursing?"); check("removed again", "Nursing Science" not in r)
finally:
    open(k.CUSTOM_PATH, "w", encoding="utf-8-sig").write(keep)
print(f"CUSTOM PROGRAMMES: {ok}/{ok + fails}")
