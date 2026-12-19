"""Tests of the optional Groq layer WITHOUT calling Groq: a fake local server answers like Groq's chat-completions API."""
import json, os, sys, threading, time
from http.server import BaseHTTPRequestHandler, HTTPServer
os.environ["ULK_NO_LABSE"] = "1"; os.environ["ULK_NO_TRANSFORMER"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm, bot

MODE = {"reply": "", "status": 200, "calls": 0, "auth": None, "ua": None, "reject_effort": False, "payload": None}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0)); body = json.loads(self.rfile.read(n))
        MODE["calls"] += 1; MODE["auth"] = self.headers.get("Authorization"); MODE["ua"] = self.headers.get("User-Agent"); MODE["payload"] = body
        if MODE["reject_effort"] and "reasoning_effort" in body:
            code, out = 400, {"error": {"message": "unknown parameter reasoning_effort"}}
        elif MODE["status"] != 200:
            code, out = MODE["status"], {"error": {"message": "boom"}}
        else:
            code, out = 200, {"choices": [{"message": {"content": MODE["reply"]}}]}
        data = json.dumps(out).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Retry-After", "5"); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)


srv = HTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
llm.URL = "http://127.0.0.1:%d/v1/chat/completions" % srv.server_port
ok = fails = 0
def check(name, cond):
    global ok, fails
    ok += bool(cond); fails += not cond
    print(("ok  " if cond else "x   ") + name)
def reset():
    llm._cache.clear(); llm._pause_until[0] = 0; llm._fails[0] = 0; MODE.update(calls=0, status=200, reject_effort=False)
    for k in llm.STATS: llm.STATS[k] = 0 if isinstance(llm.STATS[k], int) else ""

Q = "How much is the Bachelor of Finance at Kigali?"
D = "**Bachelor of Finance**\nTuition:\n– Kigali, Day: 660,000 Rwf per year\n– Kigali, Evening & Weekend: 720,000 Rwf per year\nRegistration: 45,000 Rwf."
GOOD = "The **Bachelor of Finance** in Kigali costs 660,000 Rwf per year for the day programme and 720,000 Rwf per year for evening & weekend, plus a 45,000 Rwf registration. Would you like the duration too?"
def run(reply, intent="prog_fees", lang="en", q=Q, d=D):
    MODE["reply"] = reply; m = {"intent": intent, "lang": lang}; return llm.polish(q, d, m), m

os.environ.pop("GROQ_API_KEY", None); reset()
r, m = run(GOOD); check("no key: unchanged and no call", r == D and MODE["calls"] == 0 and not m.get("llm"))
os.environ["GROQ_API_KEY"] = "gsk_test"; reset()
r, m = run(GOOD); check("good rewrite is used", r == GOOD and m.get("llm") and MODE["auth"] == "Bearer gsk_test" and "ulk-chatbot" in MODE["ua"])
check("payload: model, system prompt, facts", MODE["payload"]["model"] == "openai/gpt-oss-120b" and "ONLY the facts" in MODE["payload"]["messages"][0]["content"] and D in MODE["payload"]["messages"][1]["content"])
r, m = run(GOOD); check("same question again: cached, no new call", r == GOOD and MODE["calls"] == 1)
reset(); r, m = run(GOOD.replace("660,000", "600,000")); check("changed number -> verified answer", r == D and llm.STATS["rejected"] == 1)
reset(); r, m = run(GOOD + " Write to admissions@example.com."); check("invented e-mail -> verified answer", r == D)
reset(); r, m = run(GOOD + " Also see https://example.org/fees"); check("invented link -> verified answer", r == D)
reset(); r, m = run(GOOD + " The Bachelor of Nursing Science is also available."); check("invented programme -> verified answer", r == D)
reset(); r, m = run(GOOD + " This comes from the brochure."); check("mentions a source -> verified answer", r == D)
reset(); r, m = run("It costs 660,000 Rwf."); check("dropping most figures -> verified answer", r == D)
reset(); r, m = run("<think>hmm</think>" + GOOD); check("reasoning tags removed", r == GOOD)
reset(); r, m = run("Les frais de la **Licence en Finance** à Kigali : 660 000 Rwf par an (jour) et 720 000 Rwf (soir), plus 45 000 Rwf d'inscription.", lang="fr"); check("French number format accepted", m.get("llm") and "660 000" in r)
reset(); r, m = run(GOOD, intent="enquiry"); check("flow intent: not touched, no call", r == D and MODE["calls"] == 0)
reset(); r, m = run(GOOD, lang="rw"); check("Kinyarwanda off by default", r == D and MODE["calls"] == 0)
os.environ["ULK_LLM_LANGS"] = "en,fr,sw,ar,rw"; reset(); r, m = run(GOOD, lang="rw"); check("ULK_LLM_LANGS can add Kinyarwanda", m.get("llm")); os.environ.pop("ULK_LLM_LANGS")
os.environ["ULK_LLM"] = "0"; reset(); r, m = run(GOOD); check("ULK_LLM=0 switches it off", r == D and MODE["calls"] == 0); os.environ.pop("ULK_LLM")
reset(); MODE["status"] = 500; r, m = run(GOOD); check("Groq error -> verified answer, error recorded", r == D and llm.STATS["errors"] == 1 and "500" in llm.STATS["last_error"])
reset(); MODE["status"] = 429; r, m = run(GOOD); check("429 -> verified answer and a pause", r == D and llm._pause_until[0] > time.time()); n = MODE["calls"]; run(GOOD, q="other"); check("paused: no more calls", MODE["calls"] == n)
reset(); MODE["status"] = 500
for i in range(3): run(GOOD, q="q%d" % i)
check("3 errors in a row -> paused 2 minutes", llm._pause_until[0] > time.time() + 100)
os.environ["ULK_LLM_MODEL"] = "openai/gpt-oss-test"; reset(); MODE["reject_effort"] = True; r, m = run(GOOD); check("model without reasoning_effort: retried and works", r == GOOD and MODE["calls"] == 2); os.environ.pop("ULK_LLM_MODEL")
reset(); MODE["reply"] = GOOD
b = bot.ChatBot(); s = b.new_session(); rep, meta = b.respond("How much is the Bachelor of Finance at Kigali?", session=s)
check("whole bot: reply comes from the rewrite for a real question", rep == GOOD or (meta.get("llm") and "660,000" in rep))
reset(); MODE["reply"] = "Sure!"; s = b.new_session(); rep, meta = b.respond("Hello", session=s); check("greeting never goes to Groq", MODE["calls"] == 0)
check("status() reports the state", llm.status()["enabled"] and llm.status()["model"] == "openai/gpt-oss-120b")
os.environ.pop("GROQ_API_KEY", None)
print(f"GROQ LAYER: {ok}/{ok + fails}")
