"""Web chat UI.   python app.py   ->  http://127.0.0.1:5000"""
import glob
import os
import uuid

import store
store.restore()          # files and logs come back from the database (if DATABASE_URL is set) before the knowledge modules read them

from flask import Flask, jsonify, request

from bot import ChatBot, CONF_MIN
import admin
import usage_log
from suggestions import ALLOWED_HINTS, HUMAN, suggest

app = Flask(__name__)
admin.register(app)
bot = ChatBot()
from collections import OrderedDict
SESSIONS = OrderedDict()          # conversation memory per browser tab; the oldest are dropped so memory cannot grow forever
MAX_SESSIONS = int(os.environ.get("ULK_MAX_SESSIONS", "2000"))

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ULK & UPI Assistant</title>
<style>
:root{--bg:#f4f6fb;--card:#fff;--ink:#14213d;--muted:#66708a;--brand:#1d4ed8;--accent:#f5b400;--bot:#eef2ff;--line:#e3e8f2}
@media (prefers-color-scheme:dark){:root{--bg:#0e1424;--card:#151d33;--ink:#e8ecf7;--muted:#97a2c0;--brand:#6b9bff;--accent:#f5b400;--bot:#1d2745;--line:#26325a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,Segoe UI,Roboto,sans-serif;height:100dvh;display:flex;justify-content:center}
.app{width:100%;max-width:760px;display:flex;flex-direction:column;height:100dvh;background:var(--card);border-inline:1px solid var(--line)}
header{padding:14px 16px;border-bottom:3px solid var(--accent);display:flex;gap:12px;align-items:center}
.logo{width:40px;height:40px;border-radius:10px;background:var(--brand);color:#fff;display:grid;place-items:center;font-weight:800}
header h1{font-size:17px;margin:0}header p{margin:0;font-size:13px;color:var(--muted)}
#log{flex:1;overflow:auto;padding:16px;display:flex;flex-direction:column;gap:10px}
.m{unicode-bidi:plaintext;max-width:86%;padding:10px 14px;border-radius:16px;white-space:pre-wrap;word-wrap:break-word}
.bot{background:var(--bot);border-bottom-left-radius:4px;align-self:flex-start}
.me{background:var(--brand);color:#fff;border-bottom-right-radius:4px;align-self:flex-end}
.chips{display:flex;flex-wrap:wrap;gap:8px;padding:0 16px 8px}
.chips .hot{background:#f5b400;color:#14213d;border-color:#f5b400;font-weight:600}.chips .person{border-style:dashed}
.fb{display:block;margin-top:6px;font-size:13px;color:var(--muted)}.fb button{border:0;background:transparent;cursor:pointer;font-size:15px;opacity:.6;padding:0 6px 0 0}.fb button:hover{opacity:1}
.chips button{border:1px solid var(--line);background:var(--card);color:var(--ink);padding:6px 12px;border-radius:999px;cursor:pointer;font-size:14px}
.chips button:hover{border-color:var(--brand);color:var(--brand)}
form{display:flex;gap:8px;padding:12px 16px;border-top:1px solid var(--line)}
input{flex:1;padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-size:16px}
input:focus{outline:2px solid var(--brand)}
form button{background:var(--brand);color:#fff;border:0;border-radius:12px;padding:0 20px;font-weight:600;cursor:pointer}
.dots{color:var(--muted)}
#vlang{background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:0 6px;font-size:13px;cursor:pointer}
#mic{background:var(--bg);color:var(--ink);border:1px solid var(--line);width:46px;padding:0;font-size:20px;border-radius:12px;cursor:pointer}
#mic.on{background:#dc2626;color:#fff;border-color:#dc2626;animation:pulse 1.2s infinite}
#mic:disabled{opacity:.4;cursor:not-allowed}
@keyframes pulse{50%{box-shadow:0 0 0 6px rgba(220,38,38,.25)}}
.adminbtn{font-size:13px;color:var(--muted);text-decoration:none;border:1px solid var(--muted);border-radius:8px;padding:5px 10px;white-space:nowrap}.adminbtn:hover{background:var(--accent);color:#fff;border-color:var(--accent)}
.tts{margin-left:auto;font-size:13px;color:var(--muted);display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none}
.status{min-height:20px;padding:0 16px 6px;font-size:13px;color:var(--muted)}
@media (prefers-reduced-motion:reduce){#mic.on{animation:none}}

/* ---- dynamic campus background (photos in static/bg/ - add or remove .jpg files there, no code change needed) */
#bg{position:fixed;inset:0;z-index:-1;overflow:hidden;background:#0e1424}
#bg .s{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;transition:opacity 1.6s ease;transform:scale(1)}
#bg .s.on{opacity:1;animation:kb 12s ease-out forwards}
#bg .s.soft{filter:blur(2px)}
#bg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,20,50,.45),rgba(10,20,50,.25) 40%,rgba(10,20,50,.55))}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.08)}}
body{background:transparent}
.app{background:color-mix(in srgb,var(--card) 86%,transparent);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:0 0 40px rgba(0,0,0,.35)}
#dots{position:fixed;left:14px;bottom:12px;display:flex;gap:5px;z-index:1}
#dots i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.45);display:block}
#dots i.on{background:#f5b400}
@media (max-width:780px){#dots{display:none}.app{background:color-mix(in srgb,var(--card) 90%,transparent)}}
@media (prefers-reduced-motion:reduce){#bg .s{transition:none}#bg .s.on{animation:none}}
</style></head><body><div id="bg" aria-hidden="true"></div><div id="dots" aria-hidden="true"></div><div class="app">
<header><div class="logo">U</div><div><h1>ULK & UPI Assistant</h1></div><label class="tts" title="Read answers aloud in your language"><input type="checkbox" id="tts"> 🔊 Read answers aloud</label><a class="adminbtn" href="/admin" title="Admin login">🔐 Admin</a></header>
<div id="log" aria-live="polite"></div>
<div class="chips" id="chips"></div>
<div class="status" id="status" role="status"></div>
<form id="f"><select id="vlang" title="Voice language" aria-label="Voice language"><option value="en">EN</option><option value="fr">FR</option><option value="rw">RW</option><option value="sw">SW</option><option value="ar">AR</option></select><button type="button" id="mic" title="Speak your question" aria-label="Speak your question">🎤</button><input id="q" dir="auto" autocomplete="off" placeholder="Ask in English, Français, Kinyarwanda, Kiswahili or العربية…" aria-label="Your message"><button>Send</button></form>
</div>
<script>
/* dynamic background: cross-fading campus photos from /bg-list */
(async function(){
  let urls=[];try{urls=await (await fetch('/bg-list')).json()}catch(e){}
  if(!urls.length)return;
  for(let i=urls.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[urls[i],urls[j]]=[urls[j],urls[i]]}
  const bg=document.getElementById('bg'),dots=document.getElementById('dots');
  const layers=urls.map((u,i)=>{const d=document.createElement('div');d.className='s';d.style.backgroundImage='url("'+u+'")';
    const im=new Image();im.onload=()=>{if(im.naturalWidth<900)d.classList.add('soft')};im.src=u;bg.appendChild(d);
    const dot=document.createElement('i');dots.appendChild(dot);return d});
  let k=0;
  function show(n){layers.forEach((l,i)=>{l.classList.toggle('on',i===n);dots.children[i].classList.toggle('on',i===n)})}
  show(0);
  if(matchMedia('(prefers-reduced-motion:reduce)').matches||layers.length<2)return;
  setInterval(()=>{if(document.hidden)return;k=(k+1)%layers.length;show(k)},9000);
})();
</script>
<script>
const log=document.getElementById('log'),q=document.getElementById('q');
let sid=null;try{sid=sessionStorage.getItem('sid')}catch(e){}
if(!sid){sid=Math.random().toString(36).slice(2);try{sessionStorage.setItem('sid',sid)}catch(e){}}
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const md=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\*(.+?)\*/g,'<i>$1</i>').replace(/(https?:\/\/[^\s<)]+)/g,'<a href="$1" target="_blank" rel="noopener noreferrer">$1</a>');
function add(t,who){const d=document.createElement('div');d.className='m '+who;d.dir='auto';d.innerHTML=who==='bot'?md(t):esc(t);log.appendChild(d);log.scrollTop=log.scrollHeight;return d}
function setChips(list,human){const c=document.getElementById('chips');c.innerHTML='';
 if(human&&human.show){const h=document.createElement('button');h.type='button';h.className='hot';h.textContent=human.label;h.onclick=()=>ask(human.ask);c.appendChild(h)}
 list.forEach(t=>{const b=document.createElement('button');b.type='button';b.textContent=t.text;b.onclick=()=>ask(t.text,t.hint);c.appendChild(b)});
 if(human&&!human.show){const h=document.createElement('button');h.type='button';h.className='person';h.textContent=human.label;h.onclick=()=>ask(human.ask);c.appendChild(h)}}
function fb(w,t,j){const s=document.createElement('span');s.className='fb';
 ['up','down'].forEach(r=>{const b=document.createElement('button');b.type='button';b.textContent=r==='up'?'👍':'👎';b.title=r==='up'?'Helpful':'Not helpful';b.setAttribute('aria-label',b.title);
  b.onclick=()=>{fetch('/api/feedback',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({rating:r,question:t,reply:j.reply,lang:j.lang,intent:j.intent})});s.textContent=r==='up'?'Thanks! 👍':'Thanks - noted 👎'};s.appendChild(b)});w.appendChild(s)}
async function ask(t,hint){add(t,'me');const w=add('…','bot');w.classList.add('dots');
 try{const r=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:t,sid,hint})});
 var j=await r.json();w.classList.remove('dots');w.innerHTML=md(j.reply);fb(w,t,j);setChips(j.suggestions||[],j.human)}catch(e){w.textContent='Connection problem - please try again.'}
 log.scrollTop=log.scrollHeight;if(j){if(BCP[j.lang])vl.value=j.lang;speak(j.reply,j.lang)}}
document.getElementById('f').onsubmit=e=>{e.preventDefault();const t=q.value.trim();if(!t)return;q.value='';ask(t)};
['Hello!','Bonjour','Muraho','Habari','مرحبا','How much is Law at Gisenyi?','Combien coûte le droit ?','Amafaranga y\'amategeko','Ada ya sheria','رسوم القانون','Admission requirements','Link to check my marks','Elearning link','Attendance link'].forEach(t=>{
 const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>ask(t);document.getElementById('chips').appendChild(b)});
/* ---------- speech: text-to-speech and speech-to-text in EN, FR, RW, SW, AR (what works depends on the browser / device voices) ---------- */
const mic=document.getElementById('mic'),tts=document.getElementById('tts'),st=document.getElementById('status'),vl=document.getElementById('vlang');
const synth=window.speechSynthesis;
const BCP={en:['en-US'],fr:['fr-FR'],rw:['rw-RW','rw'],sw:['sw-KE','sw-TZ','sw'],ar:['ar-SA','ar']};
const NAME={en:'English',fr:'French',rw:'Kinyarwanda',sw:'Kiswahili',ar:'Arabic'};
function speakable(t,l){t=t.replace(/https?:\/\/\S+/g,{fr:'le lien affiche a l ecran',sw:'kiungo kinaonekana kwenye skrini',rw:'ihuza riri ku ikoraniro',ar:'الرابط المعروض على الشاشة'}[l]||'the link shown on screen').replace(/\*+/g,'').replace(/\bULK\b/g,l==='ar'?'يو إل كي':'U L K').replace(/\bUPI\b/g,'U P I')
  .replace(/\bRwf\b/g,{fr:'francs rwandais',sw:'faranga za Rwanda',rw:'amafaranga y u Rwanda',ar:'فرنك رواندي'}[l]||'Rwandan francs')
  .replace(/[•–]/g,'. ').replace(/www\./g,'w w w point ').replace(/@/g,{fr:' arobase ',ar:' آت '}[l]||' at ').replace(/\.(ac|gov|rw)\b/g,' point $1')
  .replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\uFE0F]/gu,' ');
  if(l!=='ar')t=t.replace(/[\u0600-\u06FF]/g,' ');
  return t.replace(/\s+/g,' ').trim().slice(0,900)}
function pickVoice(l){const vs=synth.getVoices();for(const c of BCP[l]){const k=c.toLowerCase();const v=vs.find(v=>v.lang.toLowerCase().replace('_','-')===k)||vs.find(v=>v.lang.toLowerCase().replace('_','-').startsWith(k.split('-')[0]+'-')||v.lang.toLowerCase()===k.split('-')[0]);if(v)return v}return null}
function speak(t,l){if(!synth||!tts.checked)return;l=BCP[l]?l:'en';synth.cancel();const v=pickVoice(l);
  if(!v&&l!=='en'){st.textContent='No '+NAME[l]+' voice on this device - the answer is shown as text only. (Install a '+NAME[l]+' voice in your system settings to hear it.)';return}
  const u=new SpeechSynthesisUtterance(speakable(t,l));u.lang=v?v.lang:BCP[l][0];u.rate=1;if(v)u.voice=v;synth.speak(u)}
if(!synth){tts.disabled=true;tts.parentElement.title='Speech output is not supported in this browser'}
else{synth.onvoiceschanged=()=>{}}
tts.onchange=()=>{if(!tts.checked&&synth)synth.cancel()};
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;let rec=null,heard='',on=false;
function listen(v){on=v;mic.classList.toggle('on',v);mic.setAttribute('aria-pressed',v)}
if(!SR){mic.disabled=true;vl.disabled=true;mic.title='Speech input is not supported in this browser - try Chrome, Edge or Safari';st.textContent='Voice input needs Chrome, Edge or Safari (you can still type).'}
else{rec=new SR();rec.interimResults=true;rec.continuous=false;rec.maxAlternatives=1;let tried=0;
 rec.onstart=()=>{heard='';st.textContent='Listening… speak in '+NAME[vl.value];listen(true)};
 rec.onresult=e=>{let t='';for(const r of e.results)t+=r[0].transcript;q.value=t;heard=t};
 rec.onerror=e=>{listen(false);st.textContent=e.error==='not-allowed'||e.error==='service-not-allowed'?'Microphone blocked - allow microphone access in your browser.'
   :e.error==='no-speech'?"I didn't hear anything - try again.":e.error==='network'?'Speech recognition needs an internet connection.'
   :e.error==='language-not-supported'?'This browser cannot recognise '+NAME[vl.value]+' speech - please type, or choose another voice language.':'Voice input problem: '+e.error};
 rec.onend=()=>{listen(false);const t=heard.trim();heard='';if(t){st.textContent='';q.value='';ask(t)}};
 mic.onclick=()=>{if(on){rec.stop();return}if(synth)synth.cancel();const l=vl.value;rec.lang=BCP[l][0];try{rec.start()}catch(e){}}}
add("👋 Muraho! Hello! Bonjour! Habari! مرحباً! I'm the **ULK & UPI chatbot**. Ask me anything about ULK - UPI. 🎤",'bot');
</script></body></html>"""


@app.get("/bg-list")
def bg_list():
    """Photos for the animated background: every .jpg/.jpeg/.png/.webp in static/bg/ (add or remove files, no code change)."""
    d = os.path.join(app.static_folder, "bg")
    files = sorted(f for f in os.listdir(d) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))) if os.path.isdir(d) else []
    return jsonify(["/static/bg/" + f for f in files])


@app.get("/")
def index():
    return PAGE


@app.post("/api/chat")
def chat():
    data = request.get_json(force=True, silent=True) or {}
    sid = str(data.get("sid") or uuid.uuid4())
    sess = SESSIONS.get(sid)
    if sess is None:
        sess = SESSIONS[sid] = bot.new_session()
        while len(SESSIONS) > MAX_SESSIONS:
            SESSIONS.popitem(last=False)
    SESSIONS.move_to_end(sid)
    hint = data.get("hint") if data.get("hint") in ALLOWED_HINTS else None
    reply, meta = bot.respond(str(data.get("message", ""))[:500], sess, hint=hint)
    lang = meta.get("lang", "en")
    intent = meta["intent"]
    try:
        usage_log.log_turn(sid, data.get("message", ""), reply, meta)      # conversation database (logs/conversations.txt)
    except OSError:
        pass
    why = (meta.get("reason") or "no answer found" if meta.get("human") else "low confidence" if meta.get("confidence", 1) < CONF_MIN and intent != "out_of_scope"
           else "outside the brochures" if intent in ("not_in_brochure", "out_of_scope") else "")
    if why and data.get("message"):
        usage_log.log_unanswered(data.get("message"), meta, why)
    human = bool(meta.get("human")) or intent in ("not_in_brochure", "insult")
    label, ask = HUMAN.get(lang, HUMAN["en"])
    return jsonify(reply=reply, intent=intent, confidence=meta["confidence"], lang=lang,
                   suggestions=suggest(intent, lang, sess), human={"show": human, "label": label, "ask": ask})


@app.get("/healthz")
def healthz():
    return "ok"


@app.post("/api/feedback")
def feedback():
    d = request.get_json(force=True, silent=True) or {}
    usage_log.log_feedback(d.get("rating"), d.get("question"), d.get("reply"), d.get("lang", ""), d.get("intent", ""))
    return jsonify(ok=True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))                  # Render sets PORT; on your own computer it stays 5000
    app.run(host="0.0.0.0" if os.environ.get("PORT") else "127.0.0.1", port=port, debug=False)
