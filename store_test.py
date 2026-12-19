"""Durable storage tests with a local SQLite file standing in for Postgres (same code path except the driver)."""
import json, os, shutil, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import store, usage_log
ok = fails = 0
def check(name, cond):
    global ok, fails
    ok += bool(cond); fails += not cond
    print(("ok  " if cond else "x   ") + name)
def w(p, t): open(p, "w", encoding="utf-8", newline="").write(t)
def r(p): return open(p, encoding="utf-8", newline="").read()

tmp = tempfile.mkdtemp(); store.HERE = tmp; usage_log.HERE = tmp; usage_log.DIR = os.path.join(tmp, "logs"); usage_log.TURNS = os.path.join(usage_log.DIR, "conversations.txt")
db = os.path.join(tmp, "x.db")
os.environ.pop("DATABASE_URL", None)
check("no DATABASE_URL: disabled, push is a no-op", not store.enabled() and store.push("taught_answers.csv") == "")
os.environ["DATABASE_URL"] = "sqlite:///" + db
store._ready[0] = False; store._repo_sha.clear()
w(os.path.join(tmp, "taught_answers.csv"), "question,lang,answer\n"); w(os.path.join(tmp, "custom_programmes.csv"), "title\n")
store._snapshot()                                           # "deployed" versions
check("enabled with a URL", store.enabled() and store.driver() == "sqlite")
# admin edits
w(os.path.join(tmp, "taught_answers.csv"), "question,lang,answer\nis there a pool,en,Yes - at Gisenyi.\n")
w(os.path.join(tmp, "custom_programmes.csv"), "title\nBachelor of Nursing Science\n")
w(os.path.join(tmp, "admin_password.json"), json.dumps({"salt": "aa", "hash": "bb"}))
check("push ok", store.push("taught_answers.csv") == "" and store.push("custom_programmes.csv") == "" and store.push("admin_password.json") == "")
# conversation logs
usage_log.log_turn("s1", "How much is law?", "Law costs ...", {"lang": "en", "intent": "prog_fees", "confidence": 0.9})
usage_log.log_turn("s1", "thanks", "You're welcome", {"lang": "en", "intent": "thanks", "confidence": 0.9})
usage_log.log_feedback("down", "bad q", "bad a", "en", "x")
usage_log.log_unanswered("zzz", {"lang": "en", "intent": "out_of_scope", "confidence": 0.1}, "no answer found")
store.flush()
check("turns and logs written in the background", store.STATUS["queued_ok"] >= 4 and store.STATUS["queued_failed"] == 0)
# a deploy: the disk is reset to the repository version
for f in ("taught_answers.csv", "custom_programmes.csv", "admin_password.json"): os.remove(os.path.join(tmp, f))
shutil.rmtree(os.path.join(tmp, "logs"))
w(os.path.join(tmp, "taught_answers.csv"), "question,lang,answer\n"); w(os.path.join(tmp, "custom_programmes.csv"), "title\n")
store.restore()
check("after a deploy: taught answer restored", "is there a pool" in r(os.path.join(tmp, "taught_answers.csv")))
check("after a deploy: added programme restored", "Nursing Science" in r(os.path.join(tmp, "custom_programmes.csv")))
check("after a deploy: admin password restored", json.loads(r(os.path.join(tmp, "admin_password.json")))["hash"] == "bb")
turns = [json.loads(l) for l in r(os.path.join(tmp, "logs", "conversations.txt")).splitlines() if l.strip()]
check("after a deploy: conversation history restored in order", [t["question"] for t in turns] == ["How much is law?", "thanks"])
check("after a deploy: feedback and unanswered restored", "bad q" in r(os.path.join(tmp, "logs", "feedback.csv")) and "zzz" in r(os.path.join(tmp, "logs", "unanswered.csv")))
check("restore reports what it did", store.STATUS["restored_files"] == 3 and store.STATUS["restored_turns"] == 2)
# developer changes a file in the repo after the admin edit: the repository version wins
w(os.path.join(tmp, "taught_answers.csv"), "question,lang,answer\nnew repo row,en,From the repo\n")
store._repo_sha.clear(); store.restore()
check("a newer repository file is kept (database copy ignored, noted)", "new repo row" in r(os.path.join(tmp, "taught_answers.csv")) and any("taught_answers" in n for n in store.STATUS["notes"]))
# clearing
usage_log.clear_turns(); usage_log.clear("feedback")
for f in os.listdir(os.path.join(tmp, "logs")): os.remove(os.path.join(tmp, "logs", f))
store.restore()
check("clearing the history also clears the database copy", r(os.path.join(tmp, "logs", "conversations.txt")) == "" and "bad q" not in r(os.path.join(tmp, "logs", "feedback.csv")))
# test() and failure tolerance
ok_, msg = store.test(); check("admin test: round trip works", ok_ and "Connected" in msg)
os.environ["DATABASE_URL"] = "sqlite:////nonexistent_dir/zzz/x.db"; store._ready[0] = False
warn = store.push("custom_programmes.csv"); check("database unreachable: push returns a warning, no exception", "NOT in the database" in warn)
store.restore(); check("database unreachable: restore keeps the files", "new repo row" in r(os.path.join(tmp, "taught_answers.csv")) and store.STATUS["last_error"])
usage_log.log_turn("s2", "q", "a", {"lang": "en"}); check("database unreachable: logging does not raise", True)
ok_, msg = store.test(); check("admin test reports the failure", not ok_)
os.environ["ULK_DB"] = "0"; check("ULK_DB=0 switches it off", not store.enabled())
shutil.rmtree(tmp, ignore_errors=True)
print(f"DURABLE STORAGE: {ok}/{ok + fails}")
