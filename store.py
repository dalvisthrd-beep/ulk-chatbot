"""Durable storage in Postgres (Neon) so admin edits and conversations survive Render deploys, restarts and the free plan's sleep.

Files stay the live copy (every module keeps reading them as before); the database is the durable copy:
  * after every admin save the file is also written to the database (push);
  * at start-up the files are restored from the database (restore), before the knowledge modules are loaded;
  * every conversation turn / unanswered question / feedback is appended to the database from a background thread.
Without DATABASE_URL, or if the database cannot be reached, nothing changes: the bot works with its files and never fails because of this.

DATABASE_URL: the Neon connection string (postgresql://...). `sqlite:///path/file.db` also works (local tests).
ULK_DB=0 switches it off.  A file edited in the repo after the admin's edit wins over the database copy (the developer's newer commit is kept).
"""
import hashlib
import json
import os
import queue
import sqlite3
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TRACKED = ["academic_calendar.csv", "course_catalogue.csv", "office_directory.csv", "taught_answers.csv", "custom_programmes.csv", "class_schedule.csv",
           "custom_answers.json", "admin_password.json"]
LOGS = {"unanswered": ["time", "question", "lang", "intent", "confidence", "why"],
        "feedback": ["time", "rating", "question", "reply", "lang", "intent"]}
MAX_TURNS = 50000
STATUS = {"restored_at": "", "restored_files": 0, "restored_turns": 0, "restored_logs": 0, "last_error": "", "notes": [], "pushed": 0, "queued_ok": 0, "queued_failed": 0}
_repo_sha = {}
_ready = [False]
_lock = threading.Lock()
_q = queue.Queue(maxsize=5000)
_worker = [None]


def url():
    return os.environ.get("DATABASE_URL", "").strip()


def enabled():
    return bool(url()) and os.environ.get("ULK_DB", "1").strip().lower() not in ("0", "off", "false", "no")


def driver():
    return "sqlite" if url().startswith("sqlite:") else "postgres"


class _Db:
    def __init__(self, con, lite):
        self.con, self.lite = con, lite

    def execute(self, sql, params=()):
        if self.lite:
            cur = self.con.execute(sql.replace("%s", "?"), params)
            self.con.commit()
            return cur
        return self.con.execute(sql, params)

    def close(self):
        try:
            self.con.close()
        except Exception:
            pass


def connect(timeout=8):
    u = url()
    if u.startswith("sqlite:"):
        return _Db(sqlite3.connect(u.split("sqlite:///", 1)[1], timeout=timeout), True)
    import psycopg
    return _Db(psycopg.connect(u, connect_timeout=timeout, autocommit=True, prepare_threshold=None), False)


def _schema(db):
    pk = "integer primary key autoincrement" if db.lite else "bigserial primary key"
    db.execute("CREATE TABLE IF NOT EXISTS kv (name text PRIMARY KEY, content text NOT NULL, base_sha text NOT NULL DEFAULT '', updated_at text NOT NULL DEFAULT '')")
    db.execute("CREATE TABLE IF NOT EXISTS turns (id %s, data text NOT NULL)" % pk)
    db.execute("CREATE TABLE IF NOT EXISTS logs (id %s, kind text NOT NULL, data text NOT NULL)" % pk)


def _open(timeout=8):
    db = connect(timeout)
    if not _ready[0]:
        _schema(db)
        _ready[0] = True
    return db


def _sha(path):
    try:
        with open(path, "rb") as f:
            return hashlib.sha1(f.read()).hexdigest()
    except OSError:
        return ""


def _err(e):
    STATUS["last_error"] = "%s: %s" % (type(e).__name__, str(e)[:250])


def _snapshot():
    for n in TRACKED:
        _repo_sha.setdefault(n, _sha(os.path.join(HERE, n)))


# ------------------------------------------------------------------ files
def push(name):
    """Save one tracked file to the database. Returns '' when fine (or disabled), else a short warning for the admin page."""
    if not enabled():
        return ""
    _snapshot()
    try:
        with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
            content = f.read()
        db = _open()
        try:
            db.execute("INSERT INTO kv(name, content, base_sha, updated_at) VALUES (%s, %s, %s, %s) ON CONFLICT (name) DO UPDATE SET "
                       "content = EXCLUDED.content, base_sha = EXCLUDED.base_sha, updated_at = EXCLUDED.updated_at",
                       (name, content, _repo_sha.get(name, ""), time.strftime("%Y-%m-%d %H:%M:%S")))
        finally:
            db.close()
        STATUS["pushed"] += 1
        return ""
    except Exception as e:
        _err(e)
        return "Saved here, but NOT in the database (%s): it may be lost at the next deploy." % STATUS["last_error"]


def push_all():
    bad = [n for n in TRACKED if os.path.exists(os.path.join(HERE, n)) and push(n)]
    return bad


def restore():
    """At start-up: files and logs come back from the database (before the knowledge modules read their files)."""
    if not enabled():
        return
    _snapshot()
    try:
        db = _open(15)
        try:
            files = 0
            STATUS["notes"] = []
            for name, content, base in db.execute("SELECT name, content, base_sha FROM kv").fetchall():
                if name not in TRACKED:
                    continue
                if base == _repo_sha.get(name, ""):
                    tmp = os.path.join(HERE, name + ".restore")
                    with open(tmp, "w", encoding="utf-8", newline="") as f:
                        f.write(content)
                    os.replace(tmp, os.path.join(HERE, name))
                    files += 1
                else:
                    STATUS["notes"].append("%s was changed in the repository after the last admin edit: the repository version is used." % name)
            os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
            n_turns = db.execute("SELECT count(*) FROM turns").fetchone()[0]
            if n_turns > MAX_TURNS:
                db.execute("DELETE FROM turns WHERE id <= (SELECT max(id) FROM turns) - %s", (MAX_TURNS,))
            rows = db.execute("SELECT data FROM turns ORDER BY id DESC LIMIT %s", (MAX_TURNS,)).fetchall()[::-1]
            with open(os.path.join(HERE, "logs", "conversations.txt"), "w", encoding="utf-8") as f:
                for (d,) in rows:
                    f.write(d + "\n")
            n_logs = 0
            import csv
            for kind, header in LOGS.items():
                lrows = db.execute("SELECT data FROM logs WHERE kind = %s ORDER BY id", (kind,)).fetchall()
                with open(os.path.join(HERE, "logs", kind + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(header)
                    for (d,) in lrows:
                        w.writerow(json.loads(d))
                n_logs += len(lrows)
        finally:
            db.close()
        STATUS.update(restored_at=time.strftime("%Y-%m-%d %H:%M:%S"), restored_files=files, restored_turns=len(rows), restored_logs=n_logs, last_error="")
    except Exception as e:                                       # database down or wrong URL: carry on with the files
        _err(e)


# ------------------------------------------------------------------ logs (background writer: the chat never waits for the database)
def _run():
    while True:
        item = _q.get()
        batch = [item]
        while len(batch) < 50:
            try:
                batch.append(_q.get_nowait())
            except queue.Empty:
                break
        try:
            db = _open()
            try:
                for kind, data in batch:
                    if kind == "turn":
                        db.execute("INSERT INTO turns(data) VALUES (%s)", (data,))
                    else:
                        db.execute("INSERT INTO logs(kind, data) VALUES (%s, %s)", (kind, data))
            finally:
                db.close()
            STATUS["queued_ok"] += len(batch)
        except Exception as e:
            _err(e)
            STATUS["queued_failed"] += len(batch)
            time.sleep(3)
        finally:
            for _ in batch:
                _q.task_done()


def _enqueue(kind, data):
    if not enabled():
        return
    with _lock:
        if _worker[0] is None or not _worker[0].is_alive():
            _worker[0] = threading.Thread(target=_run, daemon=True)
            _worker[0].start()
    try:
        _q.put_nowait((kind, data))
    except queue.Full:
        STATUS["queued_failed"] += 1


def add_turn(json_line):
    _enqueue("turn", json_line)


def add_log(kind, cells):
    _enqueue(kind, json.dumps(list(cells), ensure_ascii=False))


def flush(timeout=10):
    """Wait until queued writes are done (tests, shutdown)."""
    end = time.time() + timeout
    while _q.unfinished_tasks and time.time() < end:
        time.sleep(0.05)


def clear_turns():
    if enabled():
        try:
            db = _open()
            try:
                db.execute("DELETE FROM turns")
            finally:
                db.close()
        except Exception as e:
            _err(e)


def clear_log(kind):
    if enabled():
        try:
            db = _open()
            try:
                db.execute("DELETE FROM logs WHERE kind = %s", (kind,))
            finally:
                db.close()
        except Exception as e:
            _err(e)


# ------------------------------------------------------------------ for the admin page
def test():
    """One real round trip. Returns (ok, message)."""
    if not url():
        return False, "DATABASE_URL is not set."
    if not enabled():
        return False, "The database is switched off (ULK_DB=0)."
    try:
        db = _open(15)
        try:
            db.execute("INSERT INTO kv(name, content, base_sha, updated_at) VALUES (%s, %s, '', '') ON CONFLICT (name) DO UPDATE SET content = EXCLUDED.content", ("__test__", "ok"))
            got = db.execute("SELECT content FROM kv WHERE name = %s", ("__test__",)).fetchone()
            db.execute("DELETE FROM kv WHERE name = %s", ("__test__",))
            files = db.execute("SELECT count(*) FROM kv").fetchone()[0]
            turns = db.execute("SELECT count(*) FROM turns").fetchone()[0]
        finally:
            db.close()
        if not got or got[0] != "ok":
            return False, "Wrote but could not read back."
        return True, "Connected (%s). Saved files: %d, saved conversation turns: %d." % (driver(), files, turns)
    except Exception as e:
        _err(e)
        return False, "Cannot connect: %s" % STATUS["last_error"]


def status():
    return dict(enabled=enabled(), has_url=bool(url()), driver=driver() if url() else "", queue=_q.unfinished_tasks, **STATUS)
