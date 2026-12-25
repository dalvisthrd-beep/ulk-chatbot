"""Admin page  (http://127.0.0.1:5000/admin): edit the academic calendar, the course catalogue and chatbot answers
without touching code, and review unanswered questions / feedback / the website-change report.

Password: set the environment variable ULK_ADMIN_PASSWORD before starting app.py. If it is not set, a random password is
printed in the terminal when the app starts. The server only listens on 127.0.0.1 (your own computer).
Every save keeps a backup in backups/ (last 20 per file). Calendar and course changes are live immediately (no retraining)."""
import csv
import datetime
import glob
import hashlib
import hmac
import io
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time

from flask import Blueprint, jsonify, request, session

import overrides
import usage_log
from kb_intents import INTENTS
import kb_courses
import kb_programmes
from kb_programmes import BY_ID
import i18n
import llm
import store

HERE = os.path.dirname(os.path.abspath(__file__))
bp = Blueprint("admin", __name__)
PASSWORD = os.environ.get("ULK_ADMIN_PASSWORD") or secrets.token_urlsafe(9)
GENERATED = not os.environ.get("ULK_ADMIN_PASSWORD")
CSVS = {"calendar": "academic_calendar.csv", "courses": "course_catalogue.csv", "offices": "office_directory.csv", "taught": "taught_answers.csv", "programmes": "custom_programmes.csv", "schedule": "class_schedule.csv"}
CATEGORIES = {"intake", "teaching", "break", "holiday", "graduation", "event", "end", "internship", "defense"}
LANGS = ["en", "fr", "rw", "sw", "ar"]


PW_FILE = os.path.join(HERE, "admin_password.json")     # password changed on the admin page (salted hash, never the password itself)


def _saved_pw():
    if os.environ.get("ULK_ADMIN_RESET"):                # emergency: ignore the saved password and use ULK_ADMIN_PASSWORD again
        return None
    try:
        with open(PW_FILE, encoding="utf-8") as f:
            d = json.load(f)
        return bytes.fromhex(d["salt"]), bytes.fromhex(d["hash"])
    except (OSError, ValueError, KeyError):
        return None


def _hash(pw, salt):
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 200_000)


def check_password(pw):
    saved = _saved_pw()
    if saved:
        return hmac.compare_digest(_hash(pw, saved[0]), saved[1])
    return hmac.compare_digest(pw.encode(), PASSWORD.encode())


def pw_version():
    """Changes whenever the password changes, so sessions opened with the old password stop working."""
    saved = _saved_pw()
    return saved[1].hex()[:12] if saved else "env"


def authed():
    return session.get("admin") is True and session.get("pv") == pw_version()


def need_auth(fn):
    def w(*a, **k):
        if not authed():
            return jsonify(error="login required"), 401
        return fn(*a, **k)
    w.__name__ = fn.__name__
    return w


# ------------------------------------------------------------------ csv helpers
def read_csv(name):
    path = os.path.join(HERE, CSVS[name])
    comments, rows = [], []
    with open(path, encoding="utf-8-sig", newline="") as f:
        lines = f.read().splitlines()
    body = []
    for ln in lines:
        (comments if ln.startswith("#") else body).append(ln)
    reader = list(csv.reader(body))
    header = reader[0] if reader else []
    rows = [r + [""] * (len(header) - len(r)) for r in reader[1:] if any(c.strip() for c in r)]
    return comments, header, rows


def backup(path):
    d = os.path.join(HERE, "backups")
    os.makedirs(d, exist_ok=True)
    if os.path.exists(path):
        shutil.copy2(path, os.path.join(d, os.path.basename(path) + "." + time.strftime("%Y%m%d-%H%M%S") + ".bak"))
    olds = sorted(glob.glob(os.path.join(d, os.path.basename(path) + ".*.bak")))
    for o in olds[:-20]:
        os.remove(o)


def validate(name, header, rows):
    errs = []
    kb_programmes.refresh()
    idx = {h: i for i, h in enumerate(header)}
    for n, r in enumerate(rows, 1):
        g = lambda c: r[idx[c]].strip() if c in idx else ""
        if name == "courses":
            if kb_courses.resolve_pid(g("programme_id")) not in BY_ID:
                errs.append(f"row {n}: unknown programme '{g('programme_id')}' - write its id or its exact title/short name as in the Programmes list")
            if not g("year").isdigit() or not 1 <= int(g("year")) <= 6:
                errs.append(f"row {n}: year must be a number 1-6")
            if not g("module"):
                errs.append(f"row {n}: module name is empty")
        elif name == "schedule":
            if g("level").lower() not in ("master", "mba", "phd"):
                errs.append(f"row {n}: level must be master, mba or phd")
            ds = [d.strip().lower()[:3] for d in g("days").split(";") if d.strip()]
            if not ds or any(d not in ("mon", "tue", "wed", "thu", "fri", "sat", "sun") for d in ds):
                errs.append(f"row {n}: days must be mon;tue;wed;thu;fri;sat;sun separated by ;  (e.g. sat;sun)")
        elif name == "programmes":
            if not g("title"):
                errs.append(f"row {n}: the programme title is empty")
            if g("level").lower() not in kb_programmes.LEVELS:
                errs.append(f"row {n}: level '{g('level')}' must be one of {list(kb_programmes.LEVELS)}")
            if g("institution").lower() not in ("ulk", "upi"):
                errs.append(f"row {n}: institution must be ulk or upi")
            for c in ("fee_day", "fee_evening", "fee_year"):
                if g(c) and not g(c).replace(",", "").replace(" ", "").isdigit():
                    errs.append(f"row {n}: {c} must be digits only (Rwf per year)")
            if kb_programmes.custom_id(g("title")) in {p["id"] for p in kb_programmes._BASE}:
                errs.append(f"row {n}: '{g('title')}' already exists in the standard list")
        elif name == "taught":
            if not g("question"):
                errs.append(f"row {n}: the question is empty")
            if g("lang") not in LANGS:
                errs.append(f"row {n}: lang '{g('lang')}' must be one of {LANGS}")
            if not g("answer"):
                errs.append(f"row {n}: the answer is empty")
        elif name == "offices":
            if "@" not in g("email"):
                errs.append(f"row {n}: e-mail '{g('email')}' is not valid")
            if g("status").lower() not in ("verified", "unverified"):
                errs.append(f"row {n}: status must be 'verified' or 'unverified'")
            if not g("office"):
                errs.append(f"row {n}: office name is empty")
        else:
            try:
                s = datetime.date.fromisoformat(g("start"))
                if g("end") and datetime.date.fromisoformat(g("end")) < s:
                    errs.append(f"row {n}: end is before start")
            except ValueError:
                errs.append(f"row {n}: dates must be YYYY-MM-DD (start '{g('start')}', end '{g('end')}')")
            if g("category") not in CATEGORIES:
                errs.append(f"row {n}: category '{g('category')}' must be one of {sorted(CATEGORIES)}")
            if not g("en"):
                errs.append(f"row {n}: the English text is empty")
    return errs[:15]


# ------------------------------------------------------------------ routes
@bp.post("/admin/login")
def login():
    pw = str((request.get_json(silent=True) or {}).get("password", ""))
    if check_password(pw):
        session["admin"] = True
        session["pv"] = pw_version()
        return jsonify(ok=True)
    time.sleep(1.0)
    return jsonify(error="wrong password"), 403


@bp.post("/admin/password")
@need_auth
def change_password():
    d = request.get_json(silent=True) or {}
    cur, new, new2 = str(d.get("current", "")), str(d.get("new", "")), str(d.get("confirm", ""))
    if not check_password(cur):
        time.sleep(1.0)
        return jsonify(error="The current password is wrong."), 403
    if len(new) < 8:
        return jsonify(error="The new password must have at least 8 characters."), 400
    if new != new2:
        return jsonify(error="The two new passwords are not the same."), 400
    if new == cur:
        return jsonify(error="The new password must be different from the current one."), 400
    salt = secrets.token_bytes(16)
    tmp = PW_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"salt": salt.hex(), "hash": _hash(new, salt).hex()}, f)
    os.replace(tmp, PW_FILE)
    store.push("admin_password.json")
    session["pv"] = pw_version()                        # this browser stays logged in; every other session is logged out
    return jsonify(ok=True)


@bp.post("/admin/logout")
def logout():
    session.clear()
    return jsonify(ok=True)


@bp.get("/admin/db")
@need_auth
def db_status():
    return jsonify(store.status())


@bp.post("/admin/db/test")
@need_auth
def db_test():
    ok, msg = store.test()
    return jsonify(works=ok, message=msg, stats=store.status())


@bp.post("/admin/db/backup")
@need_auth
def db_backup():
    bad = store.push_all()
    return jsonify(works=not bad, message="All admin files saved to the database." if not bad else "Not saved: " + ", ".join(bad) + " (" + store.STATUS["last_error"] + ")")


@bp.get("/admin/llm")
@need_auth
def llm_status():
    return jsonify(llm.status())


@bp.post("/admin/llm/test")
@need_auth
def llm_test():
    ok, msg = llm.test_call()
    return jsonify(works=ok, message=msg, stats=llm.status())


@bp.get("/admin/status")
def status():
    return jsonify(authed=authed())


@bp.get("/admin/csv/<name>")
@need_auth
def get_csv(name):
    if name not in CSVS:
        return jsonify(error="unknown file"), 404
    kb_programmes.refresh()
    comments, header, rows = read_csv(name)
    return jsonify(header=header, rows=rows, comments=[c.lstrip("# ").strip() for c in comments][:6],
                   programmes=sorted(BY_ID) if name == "courses" else [], categories=sorted(CATEGORIES))


@bp.post("/admin/csv/<name>")
@need_auth
def save_csv(name):
    if name not in CSVS:
        return jsonify(error="unknown file"), 404
    data = request.get_json(silent=True) or {}
    comments, header, _ = read_csv(name)
    rows = [[str(c).strip() for c in r] for r in data.get("rows", []) if any(str(c).strip() for c in r)]
    rows = [r + [""] * (len(header) - len(r)) for r in rows]
    errs = validate(name, header, rows)
    if errs:
        return jsonify(error="Not saved - please fix:", details=errs), 400
    return jsonify(ok=True, rows=len(rows), warn=_write_csv(name, comments, header, rows))


def _write_csv(name, comments, header, rows):
    """Write a CSV (keeping its comment lines), back it up, copy it to the database. Returns warning text ('' if none)."""
    path = os.path.join(HERE, CSVS[name])
    backup(path)
    buf = io.StringIO()
    for c in comments:
        buf.write(c + "\n")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        f.write(buf.getvalue())
    warn = store.push(CSVS[name]) or ""
    if name == "calendar":
        import kb_calendar
        first, last = kb_calendar.coverage()
        if last is None or last < kb_calendar.today_():
            warn = (warn + " " if warn else "") + "The calendar has no dates from today on: add the new academic year (the bot will say the calendar is not updated)."
        elif (last - kb_calendar.today_()).days < 60:
            warn = (warn + " " if warn else "") + f"The calendar ends on {last:%d/%m/%Y}: remember to add the next academic year."
    return warn


@bp.post("/admin/csv/<name>/import")
@need_auth
def import_csv(name):
    """Paste or upload a whole CSV (e.g. next year's calendar). mode=replace swaps all rows, mode=append adds them. Columns are matched by name."""
    if name not in CSVS:
        return jsonify(error="unknown file"), 404
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).lstrip("\ufeff")
    mode = "append" if data.get("mode") == "append" else "replace"
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    comments, header, old = read_csv(name)
    if len(lines) < 2:
        return jsonify(error="Nothing imported: paste the header line and at least one row.", details=[]), 400
    inc = list(csv.reader(lines))
    ih = [h.strip().lower() for h in inc[0]]
    need = [h for h in header if h in ("start", "category", "en", "title", "level", "programme_id", "year", "module", "question", "answer", "office", "days")][:2]
    missing = [h for h in need if h not in ih]
    if missing:
        return jsonify(error="Not imported - the first line must be the header, with these columns: " + ", ".join(header), details=[f"missing column: {m}" for m in missing]), 400
    pos = {h: ih.index(h) for h in header if h in ih}
    new = [[(r[pos[h]].strip() if h in pos and pos[h] < len(r) else "") for h in header] for r in inc[1:] if any(c.strip() for c in r)]
    rows = (old + new) if mode == "append" else new
    errs = validate(name, header, rows)
    if errs:
        return jsonify(error="Not imported - please fix and paste again:", details=errs), 400
    m = re.search(r"^#\s*title:.*$", text, re.M | re.I)
    if m and comments:
        comments = [m.group(0) if c.lower().startswith("# title:") else c for c in comments]
    return jsonify(ok=True, rows=len(rows), added=len(new), mode=mode, warn=_write_csv(name, comments, header, rows))


def editable_tags():
    out = []
    for it in INTENTS:
        a = it["answer"]
        if it.get("handler") or isinstance(a, dict) or not a:
            continue
        out.append({"tag": it["tag"], "variants": isinstance(a, list) and len(a) > 1})
    return sorted(out, key=lambda x: x["tag"])


def default_answer(tag, lang):
    if lang == "en":
        a = next((i["answer"] for i in INTENTS if i["tag"] == tag), "")
    else:
        a = i18n.PACKS[lang].ANSWERS.get(tag, "")
    if isinstance(a, list):
        a = "\n\n".join(a)
    return a if isinstance(a, str) else ""


@bp.get("/admin/answers")
@need_auth
def answers_list():
    return jsonify(tags=editable_tags(), langs=LANGS, overridden={t: sorted(v) for t, v in overrides.load().items()})


@bp.get("/admin/answer")
@need_auth
def answer_get():
    tag, lang = request.args.get("tag", ""), request.args.get("lang", "en")
    return jsonify(default=default_answer(tag, lang), override=overrides.load().get(tag, {}).get(lang, ""))


@bp.post("/admin/answer")
@need_auth
def answer_save():
    d = request.get_json(silent=True) or {}
    tag, lang, text = d.get("tag", ""), d.get("lang", ""), str(d.get("text", "")).strip()
    if tag not in {t["tag"] for t in editable_tags()} or lang not in LANGS:
        return jsonify(error="unknown intent or language"), 400
    data = overrides.load()
    data = {k: dict(v) for k, v in data.items()}
    path = overrides.PATH
    backup(path)
    if text:
        data.setdefault(tag, {})[lang] = text
    else:
        data.get(tag, {}).pop(lang, None)
        if tag in data and not data[tag]:
            del data[tag]
    warn = overrides.save(data)
    return jsonify(ok=True, warn=warn)


@bp.get("/admin/logs")
@need_auth
def logs():
    out = {}
    for n in ("unanswered", "feedback"):
        h, r = usage_log.read(n)
        out[n] = {"header": h, "rows": r}
    out["examples"] = {k: v for k, v in usage_log.examples(5).items()}
    rep = os.path.join(HERE, "website_changes.md")
    out["website"] = open(rep, encoding="utf-8").read() if os.path.exists(rep) else "No report yet. Click 'Check the website now' (or schedule watch_website.py)."
    return jsonify(out)


@bp.get("/admin/conversations.txt")
@need_auth
def conversations_download():
    from flask import Response
    p = usage_log.TURNS
    txt = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    return Response(txt, mimetype="text/plain; charset=utf-8", headers={"Content-Disposition": "attachment; filename=conversations.txt"})


@bp.get("/admin/conversations")
@need_auth
def conversations_list():
    rows, total = usage_log.conversations(request.args.get("q", ""), request.args.get("flag", ""), 200)
    return jsonify(conversations=rows, total=total, turns=len(usage_log.read_turns()))


@bp.get("/admin/conversation/<cid>")
@need_auth
def conversation_get(cid):
    t = usage_log.conversation(cid)
    return (jsonify(turns=t) if t is not None else (jsonify(error="not found"), 404))


@bp.post("/admin/conversations/clear")
@need_auth
def conversations_clear():
    usage_log.clear_turns()
    return jsonify(ok=True)


@bp.post("/admin/teach")
@need_auth
def teach():
    """Add one taught answer (question, language, answer) straight from a conversation."""
    d = request.get_json(force=True, silent=True) or {}
    q, lang, ans = str(d.get("question", "")).strip(), str(d.get("lang", "")).strip(), str(d.get("answer", "")).strip()
    if not q or not ans or lang not in LANGS:
        return jsonify(error="question, answer and a language (en/fr/rw/sw/ar) are required"), 400
    path = os.path.join(HERE, CSVS["taught"])
    backup(path)
    with open(path, "a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerow([q, lang, ans])
    return jsonify(ok=True, warn=store.push(CSVS["taught"]))


@bp.post("/admin/logs/clear/<name>")
@need_auth
def logs_clear(name):
    if name in ("unanswered", "feedback"):
        usage_log.clear(name)
    return jsonify(ok=True)


@bp.post("/admin/watch")
@need_auth
def watch():
    try:
        p = subprocess.run([sys.executable, os.path.join(HERE, "watch_website.py")], cwd=HERE, capture_output=True, text=True, timeout=240)
        return jsonify(output=(p.stdout + p.stderr)[-3000:])
    except Exception as e:
        return jsonify(output=f"Could not run the check: {e}")


ADMIN_HTML = r"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ULK Bot Admin</title><style>
:root{--bg:#f4f6fb;--card:#fff;--ink:#14213d;--muted:#66708a;--brand:#1d4ed8;--line:#e3e8f2;--bad:#b91c1c;--ok:#15803d}
@media (prefers-color-scheme:dark){:root{--bg:#0e1424;--card:#151d33;--ink:#e8ecf7;--muted:#97a2c0;--brand:#6b9bff;--line:#26325a;--bad:#f87171;--ok:#4ade80}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,Segoe UI,Roboto,sans-serif}
header{background:var(--card);border-bottom:3px solid #f5b400;padding:12px 18px;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
header h1{font-size:18px;margin:0;flex:1}main{max-width:1200px;margin:0 auto;padding:16px}
nav{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px}nav button,.btn{border:1px solid var(--line);background:var(--card);color:var(--ink);padding:8px 14px;border-radius:10px;cursor:pointer;font-size:14px}
nav button.on,.btn.pri{background:var(--brand);color:#fff;border-color:var(--brand)}.btn.del{color:var(--bad)}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:14px}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{border-bottom:1px solid var(--line);padding:3px;text-align:left;vertical-align:top}
th{position:sticky;top:0;background:var(--card);z-index:1}td input{width:100%;min-width:70px;border:1px solid transparent;background:transparent;color:var(--ink);padding:4px;font:inherit}
td input:focus{border-color:var(--brand);background:var(--bg)}.wrap{max-height:62vh;overflow:auto;border:1px solid var(--line);border-radius:8px}
textarea,select,input.t{width:100%;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);padding:8px;font:inherit}textarea{min-height:170px}
.msg{padding:8px 12px;border-radius:8px;margin:8px 0}.msg.bad{background:color-mix(in srgb,var(--bad) 15%,transparent);color:var(--bad)}.msg.ok{background:color-mix(in srgb,var(--ok) 15%,transparent);color:var(--ok)}
.muted{color:var(--muted);font-size:13px}.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0}pre{white-space:pre-wrap;background:var(--bg);padding:10px;border-radius:8px;border:1px solid var(--line)}
#login{max-width:340px;margin:12vh auto}
</style></head><body>
<header><h1>🛠 ULK &amp; UPI Bot - Admin</h1><a class="btn" href="/">← Open the chatbot</a><button class="btn" id="pwb" style="display:none">🔑 Change password</button><button class="btn" id="out" style="display:none">Log out</button></header>
<main id="m"></main>
<script>
const $=s=>document.querySelector(s),m=$('#m');
const api=async(u,o)=>{const r=await fetch(u,o&&{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(o)});let j={};try{j=await r.json()}catch(e){}j._s=r.status;return j};
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function say(el,t,ok,det){el.innerHTML='<div class="msg '+(ok?'ok':'bad')+'">'+esc(t)+(det?'<br>'+det.map(esc).join('<br>'):'')+'</div>'}
async function start(){const s=await api('/admin/status');if(!s.authed)return loginView();$('#out').style.display='';$('#pwb').style.display='';home()}
function loginView(){m.innerHTML='<div class="card" id="login"><h3>Admin login</h3><p class="muted">The password is in the terminal where you started app.py (or the ULK_ADMIN_PASSWORD you set).</p><input class="t" id="pw" type="password" placeholder="Password" autofocus><div class="row"><button class="btn pri" id="go">Log in</button></div><div id="lm"></div></div>';
 const go=async()=>{const r=await api('/admin/login',{password:$('#pw').value});r.ok?start():say($('#lm'),'Wrong password',false)};$('#go').onclick=go;$('#pw').onkeydown=e=>{if(e.key==='Enter')go()}}
$('#out').onclick=async()=>{await api('/admin/logout',{});location.reload()};
$('#pwb').onclick=()=>{m.innerHTML='<nav><button id="bk">← Back</button></nav><div class="card" id="pwc"><h3>Change the admin password</h3><p class="muted">At least 8 characters. Other browsers that are logged in will be logged out. It is stored as a salted hash in admin_password.json (on Render\'s free plan that file is erased at each deploy and the password returns to ULK_ADMIN_PASSWORD).</p><input class="t" id="p0" type="password" placeholder="Current password" autocomplete="current-password"><br><br><input class="t" id="p1" type="password" placeholder="New password" autocomplete="new-password"><br><br><input class="t" id="p2" type="password" placeholder="New password again" autocomplete="new-password"><div class="row"><button class="btn pri" id="ps">Change password</button></div><div id="pr"></div></div>';
 $('#bk').onclick=()=>home();$('#ps').onclick=async()=>{const r=await api('/admin/password',{current:$('#p0').value,new:$('#p1').value,confirm:$('#p2').value});if(r.ok){say($('#pr'),'Password changed ✔ Use the new one next time you log in.',true);$('#p0').value=$('#p1').value=$('#p2').value=''}else say($('#pr'),r.error||'Error',false)}};
const TABS=[['calendar','📅 Academic calendar'],['courses','📚 Course catalogue'],['offices','🏢 Offices (confirm contacts)'],['programmes','➕ Programmes'],['schedule','🗓 Class days'],['taught','🎓 Taught answers'],['answers','💬 Answers'],['conv','🗨 Conversations'],['db','🗄 Database'],['llm','🤖 AI polish'],['logs','📈 Questions, feedback &amp; website']];
function home(t='calendar'){m.innerHTML='<nav>'+TABS.map(x=>'<button data-t="'+x[0]+'" class="'+(x[0]===t?'on':'')+'">'+x[1]+'</button>').join('')+'</nav><div id="tab"></div>';
 m.querySelectorAll('nav button').forEach(b=>b.onclick=()=>home(b.dataset.t));({calendar:()=>csvView('calendar'),courses:()=>csvView('courses'),offices:()=>csvView('offices'),taught:()=>csvView('taught'),programmes:()=>csvView('programmes'),schedule:()=>csvView('schedule'),answers:answersView,conv:convView,llm:llmView,db:dbView,logs:logsView})[t]()}
const W=h=>['module','units','en','fr','rw','sw','ar','title','aliases','school','note'].includes(h)?'min-width:280px':(['year','credits','hours','semester','code','start','end'].includes(h)?'min-width:80px':'');
async function csvView(name){const d=await api('/admin/csv/'+name),T=$('#tab');let H=d.header,R=d.rows;
 T.innerHTML='<div class="card"><p class="muted">'+d.comments.map(esc).join('<br>')+'</p><div class="row"><input class="t" id="flt" placeholder="Filter rows (type any text)..." style="max-width:320px"><button class="btn" id="add">+ Add row</button><button class="btn" id="imp">📥 Import CSV</button><button class="btn pri" id="save">💾 Save</button><span class="muted" id="cnt"></span></div><div id="res"></div><div id="impbox"></div><div class="wrap"><table id="tb"></table></div><p class="muted">Changes are live as soon as you save (no retraining). A backup of the old file is kept in the backups folder.</p></div>';
 const draw=()=>{const f=$('#flt').value.toLowerCase();$('#tb').innerHTML='<tr><th></th>'+H.map(h=>'<th style="'+W(h)+'">'+esc(h)+'</th>').join('')+'</tr>'+R.map((r,i)=>[r,i]).filter(([r])=>!f||r.join(' ').toLowerCase().includes(f)).map(([r,i])=>'<tr><td><button class="btn del" data-i="'+i+'" title="Delete row">✕</button></td>'+r.map((c,j)=>'<td><input style="'+W(H[j])+'" data-i="'+i+'" data-j="'+j+'" value="'+esc(c)+'"></td>').join('')+'</tr>').join('');
  $('#cnt').textContent=R.length+' rows';$('#tb').querySelectorAll('input').forEach(x=>x.oninput=()=>{R[+x.dataset.i][+x.dataset.j]=x.value});
  $('#tb').querySelectorAll('button.del').forEach(b=>b.onclick=()=>{if(confirm('Delete this row?')){R.splice(+b.dataset.i,1);draw()}})};
 $('#flt').oninput=draw;$('#add').onclick=()=>{const last=R[R.length-1]||[];R.push(H.map((h,j)=>name==='courses'&&j<2?last[j]||'':''));$('#flt').value='';draw();$('.wrap').scrollTop=1e9};
 $('#imp').onclick=()=>{const B=$('#impbox');if(B.innerHTML){B.innerHTML='';return}B.innerHTML='<div class="card"><b>📥 Import a whole file (e.g. next year\'s calendar)</b><p class="muted">Choose a CSV file, or paste its text below. The first line must be the header ('+esc(H.join(','))+'); columns are matched by name. Lines starting with # are ignored. Nothing is saved if a row is wrong.</p><input type="file" id="ifile" accept=".csv,.txt"><textarea class="t" id="itxt" rows="6" style="width:100%" placeholder="start,end,category,en,fr,rw,sw,ar&#10;2027-09-06,,intake,Commencement of Year 1 classes..."></textarea><div class="row"><select id="imode"><option value="replace">Replace all current rows</option><option value="append">Add to the current rows</option></select><button class="btn pri" id="igo">Import</button></div><div id="ires"></div></div>';$('#ifile').onchange=e=>{const f=e.target.files[0];if(f){const rd=new FileReader();rd.onload=()=>{$('#itxt').value=rd.result};rd.readAsText(f)}};$('#igo').onclick=async()=>{if($('#imode').value==='replace'&&!confirm('Replace ALL current rows of this file? A backup is kept.'))return;const r=await api('/admin/csv/'+name+'/import',{text:$('#itxt').value,mode:$('#imode').value});r.ok?(say($('#ires'),'Imported ✔ '+r.added+' rows ('+r.rows+' in total). The bot uses it now.'+(r.warn?' ⚠ '+r.warn:''),true),setTimeout(()=>csvView(name),1500)):say($('#ires'),(r.error||'Error')+' '+(r.details||[]).join(' | '),false)}};
 $('#save').onclick=async()=>{const r=await api('/admin/csv/'+name,{rows:R});r.ok?say($('#res'),'Saved ✔ ('+r.rows+' rows). The bot uses it now.'+(name==='programmes'?' Ask the bot about the new programme to check it.':'')+(r.warn?' ⚠ '+r.warn:''),!r.warn):say($('#res'),r.error||'Error',false,r.details)};draw()}
async function answersView(){const d=await api('/admin/answers'),T=$('#tab');
 T.innerHTML='<div class="card"><p class="muted">Change the text of a fixed answer (greeting, hostels, library, PhD, ...). Handler answers built from tables (fees, contacts, calendar, modules) are edited in the other tabs. Saving an empty text removes your change and restores the original. Live immediately.</p><div class="row"><select id="tg" style="max-width:300px">'+d.tags.map(t=>'<option value="'+t.tag+'">'+t.tag+(d.overridden[t.tag]?' ✎':'')+'</option>').join('')+'</select><select id="lg" style="max-width:120px">'+d.langs.map(l=>'<option>'+l+'</option>').join('')+'</select></div><p class="muted">Original text:</p><pre id="def"></pre><p class="muted">Your version (leave empty to use the original):</p><textarea id="txt"></textarea><div class="row"><button class="btn pri" id="sv">💾 Save answer</button></div><div id="res"></div></div>';
 const load=async()=>{const r=await api('/admin/answer?tag='+$('#tg').value+'&lang='+$('#lg').value);$('#def').textContent=r.default||'(no text in this language - English is used)';$('#txt').value=r.override||''};
 $('#tg').onchange=$('#lg').onchange=load;$('#sv').onclick=async()=>{const r=await api('/admin/answer',{tag:$('#tg').value,lang:$('#lg').value,text:$('#txt').value});r.ok?say($('#res'),'Saved ✔',true):say($('#res'),r.error,false)};load()}
async function dbView(){const T=$('#tab'),d=await api('/admin/db');
 T.innerHTML='<div class="card"><h3>🗄 Database (Postgres / Neon)</h3><p class="muted">Admin edits (calendar, courses, offices, programmes, taught answers, edited answers, password) and the conversation history are also kept in the database, so they survive Render deploys and restarts. At start-up the bot restores them from the database.</p><p><b>Status:</b> '+(d.enabled?'<span style="color:#15803d">ON</span> ('+esc(d.driver)+')':'<span style="color:#b91c1c">OFF</span>'+(d.has_url?'':' &middot; set DATABASE_URL in Render'))+(d.restored_at?' &middot; last restore '+esc(d.restored_at)+': '+d.restored_files+' files, '+d.restored_turns+' conversation turns, '+d.restored_logs+' log rows':'')+'</p><p>Saved this run: <b>'+d.pushed+'</b> file saves &middot; <b>'+d.queued_ok+'</b> log rows &middot; failed log rows: <b>'+d.queued_failed+'</b></p>'+(d.last_error?'<p class="muted">Last error: '+esc(d.last_error)+'</p>':'')+(d.notes&&d.notes.length?'<p class="muted">'+d.notes.map(esc).join('<br>')+'</p>':'')+'<div class="row"><button class="btn pri" id="dt">Test the database</button> <button class="btn" id="db">Save all admin files to the database now</button></div><div id="dr"></div></div>';
 $('#dt').onclick=async()=>{say($('#dr'),'Connecting...',true);const r=await api('/admin/db/test',{});say($('#dr'),r.message||('Error '+r._s),!!r.works)};
 $('#db').onclick=async()=>{say($('#dr'),'Saving...',true);const r=await api('/admin/db/backup',{});say($('#dr'),r.message||('Error '+r._s),!!r.works)}}
async function llmView(){const T=$('#tab'),d=await api('/admin/llm');
 T.innerHTML='<div class="card"><h3>🤖 AI polish (Groq)</h3><p class="muted">The bot finds the verified answer first; Groq only rewrites it so it sounds natural and answers the question asked. Any number, contact, link or programme name that is not in the verified answer makes the bot send the verified answer unchanged.</p><p><b>Status:</b> '+(d.enabled?'<span style="color:#15803d">ON</span>':'<span style="color:#b91c1c">OFF</span>')+' &middot; key '+(d.has_key?'set':'<b>missing</b> (set GROQ_API_KEY in Render)')+' &middot; model <code>'+esc(d.model||'')+'</code> &middot; languages '+esc((d.langs||[]).join(', '))+(d.paused?' &middot; paused '+d.paused+' s':'')+'</p><p>Rewritten: <b>'+d.ok+'</b> &middot; sent unchanged after a failed check: <b>'+d.rejected+'</b> &middot; Groq errors: <b>'+d.errors+'</b></p>'+(d.last_error?'<p class="muted">Last error: '+esc(d.last_error)+'</p>':'')+(d.last_reject?'<p class="muted">Last rejected rewrite: '+esc(d.last_reject)+'</p>':'')+'<div class="row"><button class="btn pri" id="lt">Test the connection</button></div><div id="lr"></div></div>';
 $('#lt').onclick=async()=>{$('#lt').disabled=true;say($('#lr'),'Calling Groq...',true);const r=await api('/admin/llm/test',{});$('#lt').disabled=false;say($('#lr'),r.works?'Works ✔ Sample reply: '+r.message:(r.message||'Error '+r._s),!!r.works)}}
async function logsView(){const d=await api('/admin/logs'),T=$('#tab');
 const tbl=(x,n)=>'<div class="card"><div class="row"><b>'+n+' ('+x.rows.length+')</b>'+(x.rows.length?'<button class="btn del" data-c="'+n.split(' ')[0].toLowerCase()+'">Clear (keeps a .bak)</button>':'')+'</div>'+(x.rows.length?'<div class="wrap"><table><tr>'+x.header.map(h=>'<th>'+esc(h)+'</th>').join('')+'</tr>'+x.rows.map(r=>'<tr>'+r.map(c=>'<td>'+esc(c)+'</td>').join('')+'</tr>').join('')+'</table></div>':'<p class="muted">Nothing yet.</p>')+'</div>';
 const exs='<div class="card"><b>Real failure examples by type</b><p class="muted">The most recent questions of each kind - copy them into the training phrases (kb_intents.py / language files) and run python train.py, or into your report.</p>'+Object.values(d.examples).map(v=>'<p><b>'+esc(v.label)+'</b> - '+v.count+' case(s)</p>'+(v.rows.length?'<ul>'+v.rows.map(r=>'<li>“'+esc(r[0])+'” <span class="muted">(intent: '+esc(r[1]||'-')+', '+esc(r[2]||'-')+')</span></li>').join('')+'</ul>':'<p class="muted">none yet</p>')).join('')+'</div>';
 T.innerHTML=exs+tbl(d.unanswered,'Unanswered questions')+tbl(d.feedback,'Feedback (thumbs)')+'<div class="card"><div class="row"><b>Website changes</b><button class="btn pri" id="w">🔄 Check the website now</button></div><div id="wo"></div><pre>'+esc(d.website)+'</pre></div>';
 T.querySelectorAll('button[data-c]').forEach(b=>b.onclick=async()=>{const n=b.dataset.c.startsWith('unanswered')?'unanswered':'feedback';await api('/admin/logs/clear/'+n,{});logsView()});
 $('#w').onclick=async()=>{$('#wo').innerHTML='<p class="muted">Reading the website... (up to 2 minutes)</p>';const r=await api('/admin/watch',{});logsView().then(()=>{$('#wo').innerHTML='<pre>'+esc(r.output)+'</pre>'})}}
const LANGN={en:'English',fr:'Français',rw:'Kinyarwanda',sw:'Kiswahili',ar:'العربية'};
async function convView(){const T=$('#tab');
 T.innerHTML='<div class="card"><div class="row"><b id="ct">Conversations</b><input class="t" id="cq" placeholder="Search words in questions or replies..." style="max-width:300px"><select id="cf" style="max-width:230px"><option value="">All conversations</option><option value="review">Needs review (bot unsure / no answer)</option></select><a class="btn" href="/admin/conversations.txt">⬇ Download .txt</a><button class="btn del" id="cc">Clear all (keeps a .bak)</button></div><p class="muted">Every question people asked and the bot replied. Names, IP addresses and accounts are never stored. Click a conversation to read it; on a doubtful answer press <b>Teach</b> to give the bot the right answer straight away.</p><div class="wrap"><table id="cl"></table></div></div><div id="cv"></div>';
 const load=async()=>{const d=await api('/admin/conversations?q='+encodeURIComponent($('#cq').value)+'&flag='+$('#cf').value);
  $('#ct').textContent=d.total+' conversations ('+d.turns+' messages in total)';
  $('#cl').innerHTML='<tr><th>Last message</th><th>Msgs</th><th>Language</th><th>First question</th><th></th></tr>'+d.conversations.map(c=>'<tr style="cursor:pointer" data-id="'+esc(c.id)+'"><td>'+esc(c.last)+'</td><td>'+c.turns+'</td><td>'+esc(c.langs.map(l=>LANGN[l]||l).join(', '))+'</td><td>'+esc(c.first)+'</td><td>'+(c.low?'<span style="color:var(--bad)">⚠ '+c.low+' to review</span>':'')+'</td></tr>').join('');
  $('#cl').querySelectorAll('tr[data-id]').forEach(r=>r.onclick=()=>thread(r.dataset.id))};
 const thread=async id=>{const d=await api('/admin/conversation/'+encodeURIComponent(id)),V=$('#cv');
  V.innerHTML='<div class="card"><b>Conversation '+esc(id)+'</b><div id="th"></div><div id="tres"></div></div>';
  $('#th').innerHTML=d.turns.map((t,i)=>'<div style="margin:10px 0"><div style="background:color-mix(in srgb,var(--brand) 14%,transparent);padding:8px 12px;border-radius:10px;max-width:80%"><b>'+esc(t.question)+'</b></div><div class="muted" style="margin:2px 0 2px 8px">'+esc(t.time)+' · '+esc(LANGN[t.lang]||t.lang)+' · intent: <b>'+esc(t.intent)+'</b> · confidence '+esc(t.confidence)+(t.low?' · <span style="color:var(--bad)">⚠ doubtful</span>':'')+'</div><div style="background:var(--bg);border:1px solid var(--line);padding:8px 12px;border-radius:10px;max-width:90%;white-space:pre-wrap">'+esc(t.reply)+'</div>'+(t.low?'<button class="btn pri" style="margin-top:6px" data-i="'+i+'">🎓 Teach the right answer</button>':'')+'</div>').join('');
  $('#th').querySelectorAll('button[data-i]').forEach(b=>b.onclick=async()=>{const t=d.turns[+b.dataset.i],a=prompt('Write the correct answer for:\n"'+t.question+'"\n(language: '+(LANGN[t.lang]||t.lang)+')');if(!a)return;
   const r=await api('/admin/teach',{question:t.question,lang:t.lang,answer:a});r.ok?say($('#tres'),'Taught ✔ - the bot answers this immediately. You can edit it in the "Taught answers" tab.',true):say($('#tres'),r.error||'Error',false)});
  V.scrollIntoView({behavior:'smooth'})};
 $('#cq').oninput=$('#cf').onchange=load;$('#cc').onclick=async()=>{if(confirm('Clear all conversations? A .bak copy is kept.')){await api('/admin/conversations/clear',{});convView()}};load()}
start();
</script></body></html>"""


@bp.get("/admin")
def admin_page():
    return ADMIN_HTML


def register(app):
    app.secret_key = app.secret_key or os.environ.get("ULK_SECRET_KEY") or secrets.token_bytes(24)
    app.config.update(SESSION_COOKIE_SAMESITE="Strict", SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SECURE=bool(os.environ.get("RENDER")))
    app.register_blueprint(bp)
    if GENERATED:
        print(f"\n[admin] page: http://127.0.0.1:5000/admin   password (this run): {PASSWORD}\n"
              "        (set the environment variable ULK_ADMIN_PASSWORD to choose your own)\n")
