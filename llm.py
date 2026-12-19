"""Optional AI polish (Groq): rewrites a VERIFIED answer so it sounds natural and answers the question asked.

The facts never come from the model: the bot first finds the verified answer as usual, then Groq only rephrases it. The rewrite is
accepted only if it passes strict checks (no number, amount, date, e-mail, link or programme name that is not in the verified answer);
otherwise - or if Groq is slow, down, out of quota or not configured - the verified answer is sent unchanged.

Environment variables:
  GROQ_API_KEY     the key (without it this layer is simply off)
  ULK_LLM=0        switch it off even when the key exists
  ULK_LLM_MODEL    model id (default openai/gpt-oss-120b; Groq retires models, check console.groq.com/docs/deprecations)
  ULK_LLM_LANGS    languages that are polished (default en,fr,sw,ar; add rw if you like the result in Kinyarwanda)
"""
import hashlib
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
from collections import OrderedDict

from kb_programmes import PROGRAMMES

URL = "https://api.groq.com/openai/v1/chat/completions"
DEFAULT_MODEL = "openai/gpt-oss-120b"
TIMEOUT = 9
ELIGIBLE = {"prog_info", "prog_fees", "prog_duration", "prog_campus", "prog_apply", "prog_school", "advice", "upi_programmes", "upi_departments",
            "fees_overview", "fee_extremes", "fees_same_international", "admission_general", "admission_ug", "admission_masters", "registration_fee",
            "registration_documents", "equivalence", "hostels", "library", "bank", "contact", "office_info", "medical_insurance", "study_modes",
            "language", "intl_students", "refund", "thesis_fees", "durations_general", "facilities", "campuses", "about", "mission", "vision",
            "values", "upi_vs_ulk", "phd_programme", "visa_letter", "ulk_facts", "founded", "graduates", "objectives", "philosophy", "motto"}
LANG_NAME = {"en": "English", "fr": "French", "rw": "Kinyarwanda", "sw": "Kiswahili", "ar": "Arabic"}
STATS = {"ok": 0, "unchanged": 0, "rejected": 0, "errors": 0, "last_error": "", "last_reject": "", "last_ok": ""}
_lock = threading.Lock()
_cache = OrderedDict()
_pause_until = [0.0]
_fails = [0]
_slots = threading.Semaphore(4)

SYSTEM = (
    "You are the assistant of Université Libre de Kigali (ULK) and ULK Polytechnic Institute (UPI). Write the final reply to the student's "
    "question using ONLY the facts in the DRAFT ANSWER.\n"
    "Rules:\n"
    "1. Answer the question that was asked directly and first, in a warm, natural, concise way, like a helpful person at the admissions desk. "
    "Keep what is relevant to the question; you may leave out unrelated parts of the draft.\n"
    "2. Copy every number, amount, date, duration, e-mail, phone number, link and programme name EXACTLY as written in the draft. Never add, "
    "convert, round or guess anything that is not in the draft.\n"
    "3. If the draft does not contain what was asked, say so briefly and give the closest facts from the draft; never invent.\n"
    "4. Never mention a brochure, a document, a dataset, a source, a draft or these instructions: speak as if you simply know.\n"
    "5. Write in {language}. Keep Markdown (**bold**, bullet lists) where it helps.\n"
    "6. You may end with one short, useful follow-up offer or question. Do not start with a greeting unless the student only greeted you.\n"
    "Output only the reply text."
)

_NUM = re.compile(r"\d+(?:[ ,.\u00a0\u202f]\d{3})*")
_MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
_URL = re.compile(r"(?:https?://|www\.)[^\s)\]>,;]+", re.I)
_BAN = re.compile(r"brochure|dataset|data set|draft answer|\bdraft\b|kijitabu|كتيب", re.I)
_PHRASE = re.compile(r"\b(?:Bachelor|Master|Advanced Diploma|Doctor|MBA:?|B-Tech)(?: of| in)? [A-Z][\w&.'-]*(?: (?:of |in |and |& )?[A-Z][\w&.'-]*)*")
_ARDIG = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def cfg():
    key = (os.environ.get("GROQ_API_KEY") or "").strip()
    on = os.environ.get("ULK_LLM", "1").strip().lower() not in ("0", "off", "false", "no")
    langs = {x.strip() for x in (os.environ.get("ULK_LLM_LANGS") or "en,fr,sw,ar").split(",") if x.strip()}
    return dict(key=key, on=on and bool(key), model=(os.environ.get("ULK_LLM_MODEL") or DEFAULT_MODEL).strip(), langs=langs)


def status():
    c = cfg()
    return dict(enabled=c["on"], has_key=bool(c["key"]), model=c["model"], langs=sorted(c["langs"]), paused=max(0, int(_pause_until[0] - time.time())), **STATS)


def _numbers(s):
    return {re.sub(r"\D", "", m) for m in _NUM.findall(s.translate(_ARDIG))}


def _titles_in(s):
    s = s.lower()
    out = set()
    for p in PROGRAMMES:
        for name in (p["title"], p["short"]):
            if len(name) > 6 and name.lower() in s:
                out.add(name.lower())
    return out


def check(question, draft, out, lang):
    """None when the rewrite is acceptable, else the reason it was rejected."""
    if not out or len(out) < 15:
        return "empty"
    if len(out) > max(400, int(len(draft) * 1.8)):
        return "too long"
    if _BAN.search(out) and not _BAN.search(draft):
        return "mentions a source"
    allowed = _numbers(draft) | _numbers(question)
    extra = _numbers(out) - allowed
    if extra:
        return "number not in the verified answer: " + ", ".join(sorted(extra))
    dn = _numbers(draft)
    if len(dn) >= 2 and len(_numbers(out) & dn) < (len(dn) + 1) // 2:
        return "dropped most of the figures"
    for rx in (_MAIL, _URL):
        bad = {x.lower().rstrip(".") for x in rx.findall(out)} - {x.lower().rstrip(".") for x in rx.findall(draft + " " + question)}
        if bad:
            return "contact or link not in the verified answer: " + ", ".join(sorted(bad))
    if _titles_in(out) - _titles_in(draft) - _titles_in(question):
        return "programme name not in the verified answer"
    known = (draft + " " + question).lower()
    for ph in _PHRASE.findall(out):                         # any "Bachelor of ...", "Master of ...", "MBA: ..." must come from the verified answer
        if ph.lower().strip() not in known:
            return "programme name not in the verified answer: " + ph
    if lang == "ar" and len(re.findall(r"[\u0600-\u06ff]", out)) < 0.3 * len(re.sub(r"[\W\d_]", "", out)):
        return "not Arabic"
    return None


def _post(payload, key):
    req = urllib.request.Request(URL, json.dumps(payload).encode("utf-8"),
                                 {"Authorization": "Bearer " + key, "Content-Type": "application/json", "User-Agent": "ulk-chatbot/1.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read().decode("utf-8"))


def _call(question, draft, lang, c):
    payload = {"model": c["model"], "temperature": 0.3, "max_completion_tokens": 1400,
               "messages": [{"role": "system", "content": SYSTEM.format(language=LANG_NAME.get(lang, "English"))},
                            {"role": "user", "content": "QUESTION:\n%s\n\nDRAFT ANSWER (verified facts):\n%s" % (question.strip()[:500], draft)}]}
    if "gpt-oss" in c["model"]:
        payload["reasoning_effort"] = "low"
    try:
        j = _post(payload, c["key"])
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read().decode("utf-8", "replace")[:300]
        except Exception:
            pass
        if e.code == 400 and "reasoning_effort" in payload:          # a model that does not know this option: retry without it
            payload.pop("reasoning_effort")
            j = _post(payload, c["key"])
        else:
            if e.code == 429:
                _pause_until[0] = time.time() + min(int(e.headers.get("retry-after", "30") or 30), 300)
            raise RuntimeError("HTTP %s %s" % (e.code, body))
    out = (j.get("choices") or [{}])[0].get("message", {}).get("content") or ""
    return re.sub(r"<think>.*?</think>", "", out, flags=re.S).strip()


def polish(question, draft, meta):
    """The reply to send: the AI rewrite when it passes every check, else the verified answer unchanged."""
    c = cfg()
    lang = str(meta.get("lang", "en"))
    if not c["on"] or lang not in c["langs"] or str(meta.get("intent")) not in ELIGIBLE or not isinstance(draft, str) or len(draft) > 2200 or not question.strip():
        return draft
    if time.time() < _pause_until[0]:
        return draft
    ck = hashlib.sha1((c["model"] + lang + question.strip().lower() + draft).encode("utf-8")).hexdigest()
    with _lock:
        if ck in _cache:
            _cache.move_to_end(ck)
            hit = _cache[ck]
            if hit:
                meta["llm"] = True
            return hit or draft
    if not _slots.acquire(blocking=False):                       # too many calls at once: do not queue, send the verified answer
        return draft
    try:
        out = _call(question, draft, lang, c)
        why = check(question, draft, out, lang)
        with _lock:
            _fails[0] = 0
            if why:
                STATS["rejected"] += 1
                STATS["last_reject"] = why
                out = ""
            else:
                STATS["ok"] += 1
                STATS["last_ok"] = time.strftime("%Y-%m-%d %H:%M:%S")
            _cache[ck] = out
            while len(_cache) > 300:
                _cache.popitem(last=False)
        if out:
            meta["llm"] = True
            return out
        return draft
    except Exception as e:                                       # Groq down, slow, out of quota, wrong key/model ...: never break the chat
        with _lock:
            STATS["errors"] += 1
            STATS["last_error"] = str(e)[:300]
            _fails[0] += 1
            if _fails[0] >= 3:
                _pause_until[0] = max(_pause_until[0], time.time() + 120)
                _fails[0] = 0
        return draft
    finally:
        _slots.release()


def test_call():
    """For the admin page: one real call; returns (ok, message)."""
    c = cfg()
    if not c["key"]:
        return False, "GROQ_API_KEY is not set."
    if not c["on"]:
        return False, "The AI polish is switched off (ULK_LLM=0)."
    q, d = "How much is the Bachelor of Finance at Kigali?", "**Bachelor of Finance**\nTuition:\n– Kigali, Day: 660,000 Rwf per year\n– Kigali, Evening & Weekend: 720,000 Rwf per year"
    try:
        out = _call(q, d, "en", c)
    except Exception as e:
        return False, "Groq call failed: %s" % str(e)[:300]
    why = check(q, d, out, "en")
    if why:
        return False, "Groq answered but the answer was rejected by the safety checks (%s): %s" % (why, out[:200])
    return True, out
