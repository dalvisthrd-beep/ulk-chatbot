"""Programmes added on the admin page (custom_programmes.csv) are used live, without restart: add, ask, remove."""
import os, sys, time, shutil
os.environ.setdefault("ULK_NO_LABSE", "1"); os.environ.setdefault("ULK_NO_TRANSFORMER", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot, kb_programmes as k, kb_courses as kc, admin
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
    # modules for an admin-added programme, written with its plain name (not the id)
    cc_bytes = open(kc.PATH, "rb").read(); cc = cc_bytes.decode("utf-8-sig")
    open(k.CUSTOM_PATH, "w", encoding="utf-8-sig").write(head + ROW)
    open(kc.PATH, "w", encoding="utf-8-sig").write(cc.rstrip("\n") + "\nNursing,1,1,,Human Anatomy,,,\nNursing,1,1,,Community Health,,,\n")
    time.sleep(1.1)
    i, r = ask("what modules are in nursing year 1?"); check("modules by programme name", "Human Anatomy" in r and "Community Health" in r)
    i, r = ask("modules de soins infirmiers année 1"); check("modules in French", "Human Anatomy" in r and "Année 1" in r)
    i, r = ask("which course teaches anatomy?"); check("topic search finds it", "Human Anatomy" in r)
    check("admin accepts the name", not admin.validate("courses", ["programme_id", "year", "module"], [["Nursing", "1", "X"]]))
    check("admin rejects unknown", bool(admin.validate("courses", ["programme_id", "year", "module"], [["Zzz", "1", "X"]])))
    open(kc.PATH, "wb").write(cc_bytes)
finally:
    open(k.CUSTOM_PATH, "w", encoding="utf-8-sig").write(keep)
print(f"CUSTOM PROGRAMMES: {ok}/{ok + fails}")
