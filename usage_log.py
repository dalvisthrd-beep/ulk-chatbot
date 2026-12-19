"""Small CSV logs for improving the bot: questions it could not answer, and thumbs up/down feedback.
Stored in logs/ next to the code. No IP address, name or account is stored - only the text typed, language and the bot's guess.
Delete the logs/ folder at any time; review it on the admin page."""
import csv
import hashlib
import store
import json
import os
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "logs")
_lock = threading.Lock()
FILES = {"unanswered": ["time", "question", "lang", "intent", "confidence", "why"],
         "feedback": ["time", "rating", "question", "reply", "lang", "intent"]}


def _write(name, row):
    os.makedirs(DIR, exist_ok=True)
    path = os.path.join(DIR, name + ".csv")
    with _lock:
        new = not os.path.exists(path)
        with open(path, "a", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            if new:
                w.writerow(FILES[name])
            w.writerow(row)
    store.add_log(name, row)                                   # durable copy (Postgres), written in the background


def clip(s, n=300):
    return " ".join(str(s or "").split())[:n]


def log_unanswered(question, meta, why):
    _write("unanswered", [time.strftime("%Y-%m-%d %H:%M:%S"), clip(question), meta.get("lang", ""), meta.get("intent", ""), meta.get("confidence", ""), why])


def log_feedback(rating, question, reply, lang="", intent=""):
    _write("feedback", [time.strftime("%Y-%m-%d %H:%M:%S"), "up" if rating == "up" else "down", clip(question), clip(reply, 200), lang, intent])


def read(name, limit=300):
    path = os.path.join(DIR, name + ".csv")
    if not os.path.exists(path):
        return FILES[name], []
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    return (rows[0] if rows else FILES[name]), rows[1:][-limit:][::-1]


def clear(name):
    path = os.path.join(DIR, name + ".csv")
    if os.path.exists(path):
        os.replace(path, path + "." + time.strftime("%Y%m%d-%H%M%S") + ".bak")
    store.clear_log(name)


KINDS = [("not understood", "Gibberish / not understood (bot asked to rephrase)"),
         ("unknown programme", "Programme asked for that ULK/UPI do not offer"),
         ("no answer found", "No answer found (bot said it was not sure)"),
         ("low confidence", "Answered with low confidence (may be wrong)"),
         ("outside the brochures", "Asked about something not in the brochures / outside ULK"),
         ("thumbs down", "Users pressed 👎")]


def examples(per=5):
    """Real examples of each failure type from the logs: {kind: {"label", "count", "rows": [(question, intent, lang)]}}."""
    out = {k: {"label": lab, "count": 0, "rows": []} for k, lab in KINDS}
    _, un = read("unanswered", limit=100000)
    for r in un:                                    # newest first
        r = r + [""] * (6 - len(r))
        k = r[5] if r[5] in out else "no answer found"
        out[k]["count"] += 1
        if len(out[k]["rows"]) < per and r[1] not in [x[0] for x in out[k]["rows"]]:
            out[k]["rows"].append((r[1], r[3], r[2]))
    _, fb = read("feedback", limit=100000)
    for r in fb:
        r = r + [""] * (6 - len(r))
        if r[1] == "down":
            out["thumbs down"]["count"] += 1
            if len(out["thumbs down"]["rows"]) < per:
                out["thumbs down"]["rows"].append((r[2], r[5], r[4]))
    return out


def examples_markdown(per=5):
    L = ["# Real failure examples from the chat logs", ""]
    ex = examples(per)
    if not any(v["count"] for v in ex.values()):
        return "\n".join(L + ["No failures logged yet - run the chatbot with students first (logs/unanswered.csv, logs/feedback.csv)."]) + "\n"
    for v in ex.values():
        L += [f"## {v['label']} - {v['count']} case(s)", ""]
        L += [f"- “{q}”  (bot intent: {i or '-'}, language: {lg or '-'})" for q, i, lg in v["rows"]] or ["- none"]
        L += [""]
    return "\n".join(L)


# ---- every conversation turn, one JSON object per line in logs/conversations.txt (plain text, easy to read and to retrain from)
TURNS = os.path.join(DIR, "conversations.txt")


def log_turn(session_id, question, reply, meta):
    """Append one turn. The session id is hashed (no way back to a person); no IP, name or account is stored."""
    row = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "session": hashlib.sha1(str(session_id).encode()).hexdigest()[:8],
           "question": clip(question, 300), "lang": meta.get("lang", ""), "intent": meta.get("intent", ""),
           "confidence": meta.get("confidence", ""), "reply": str(reply or "")[:2000], "llm": bool(meta.get("llm"))}
    os.makedirs(DIR, exist_ok=True)
    with _lock, open(TURNS, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    store.add_turn(json.dumps(row, ensure_ascii=False))


def read_turns(limit=None):
    if not os.path.exists(TURNS):
        return []
    out = []
    with open(TURNS, encoding="utf-8") as f:
        for ln in f:
            try:
                out.append(json.loads(ln))
            except ValueError:
                continue
    return out[-limit:] if limit else out


LOW_CONF = 0.6
GAP = 3600          # a pause of more than one hour starts a new conversation for the same browser


def is_low(t):
    try:
        low = float(t.get("confidence") or 1) < LOW_CONF
    except ValueError:
        low = False
    return (low or t.get("intent") in ("out_of_scope", "not_in_brochure")) and t.get("intent") != "taught"


def _conversations():
    """All conversations, oldest first: [{"id", "start", "last", "turns": [...]}] (turns of one browser session, split after a long pause)."""
    convs, open_ = [], {}
    for t in read_turns():
        try:
            ts = time.mktime(time.strptime(t["time"], "%Y-%m-%d %H:%M:%S"))
        except (KeyError, ValueError):
            continue
        sid = t.get("session", "?")
        c = open_.get(sid)
        if c is None or ts - c["_ts"] > GAP:
            c = {"id": f"{sid}-{len([x for x in convs if x['sid'] == sid]) + 1}", "sid": sid, "start": t["time"], "turns": []}
            convs.append(c)
            open_[sid] = c
        c["last"], c["_ts"] = t["time"], ts
        c["turns"].append(t)
    return convs


def conversations(q="", flag="", limit=200):
    """Newest first, as short summaries. q: text in any question/reply; flag='review': conversations with a doubtful answer."""
    q = q.strip().lower()
    out = []
    for c in _conversations():
        tt = c["turns"]
        if q and not any(q in (t.get("question", "") + " " + t.get("reply", "")).lower() for t in tt):
            continue
        low = sum(is_low(t) for t in tt)
        if flag == "review" and not low:
            continue
        out.append({"id": c["id"], "start": c["start"], "last": c["last"], "turns": len(tt), "low": low,
                    "langs": sorted({t.get("lang", "") for t in tt if t.get("lang")}), "first": tt[0].get("question", "")[:90]})
    out.sort(key=lambda c: c["last"], reverse=True)
    return out[:limit], len(out)


def conversation(cid):
    for c in _conversations():
        if c["id"] == cid:
            return [dict(t, low=is_low(t)) for t in c["turns"]]
    return None


def clear_turns():
    if os.path.exists(TURNS):
        os.replace(TURNS, TURNS + "." + time.strftime("%Y%m%d-%H%M%S") + ".bak")
    store.clear_turns()
