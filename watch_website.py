"""Re-read the ULK website and flag what changed, so the chatbot does not go stale.

    python watch_website.py                 # check now  -> writes website_changes.md (and keeps snapshots in website_snapshots/)
    python watch_website.py --config my.json   # use another page list

What it does
  1. Downloads each page listed in website_watch.json and keeps only the visible text.
  2. Compares with the previous snapshot: new / removed lines per page.
  3. Extracts e-mails, phone numbers, money amounts (RWF), years and big numbers from every page and flags the ones the chatbot does
     not contain yet (NEW on the site) - these are the facts you should check and add.
  4. Checks the "key facts" you list in the config (fee, phone, e-mail ...): a fact that disappeared from its page is flagged CHANGED.
It never edits the bot by itself - it only reports. Review website_changes.md (or the admin page, tab "Questions, feedback & website").

Schedule it (once a week is enough):
  Windows : Task Scheduler -> Create Basic Task -> Weekly -> Start a program: python  | Arguments: watch_website.py | Start in: this folder
  Linux/Mac: crontab -e   ->   0 7 * * 1  cd /path/to/ulk_chatbot && python3 watch_website.py
Only the Python standard library is used. Be polite: it fetches ~20 pages, one per second.
"""
import difflib
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "website_snapshots")
REPORT = os.path.join(HERE, "website_changes.md")
DEFAULT_CONFIG = os.path.join(HERE, "website_watch.json")


class TextExtractor(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "head", "nav", "footer", "form", "iframe"}
    BLOCK = {"p", "div", "li", "tr", "br", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "table", "ul", "ol", "td", "th"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.out.append(data.strip() + " ")


def visible_text(html):
    p = TextExtractor()
    p.feed(html)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in "".join(p.out).split("\n")]
    seen, res = set(), []
    for ln in lines:
        if len(ln) > 2 and ln not in seen:
            seen.add(ln)
            res.append(ln)
    return "\n".join(res)


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": "ULK-chatbot-watcher/1.0 (+student project)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read(3_000_000)
        enc = r.headers.get_content_charset() or "utf-8"
    return raw.decode(enc, errors="replace")


def slug(url):
    return re.sub(r"[^a-z0-9]+", "_", url.lower().split("://", 1)[-1]).strip("_")[:80] + "_" + hashlib.md5(url.encode()).hexdigest()[:6]


FACT_PATTERNS = {
    "e-mail": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    "phone": re.compile(r"(?:\+?250|0)\s?7\d{2}\s?\d{3}\s?\d{3}"),
    "amount (RWF)": re.compile(r"\b\d{1,3}(?:[,\s]\d{3})+(?:\s?(?:RWF|Rwf|FRW|Frw))?|\b\d+\s?(?:RWF|Rwf|FRW|Frw)\b"),
    "year / period": re.compile(r"\b20[2-3]\d\s?[-/–]\s?20[2-3]\d\b"),
    "link": re.compile(r"https?://[^\s)\"'<>]+"),
}


def norm_num(s):
    return re.sub(r"[\s,.+()-]", "", s.lower())


def bot_knowledge():
    """All text the chatbot can say (answers in 5 languages + CSV files), flattened and normalised for look-ups."""
    texts = []
    try:
        sys.path.insert(0, HERE)
        from kb_intents import INTENTS, ULK_PHONE_K, ULK_PHONE_G, UPI_PHONE
        import i18n
        texts += [ULK_PHONE_K, ULK_PHONE_G, UPI_PHONE]
        for it in INTENTS:
            a = it["answer"]
            texts += list(a.values()) if isinstance(a, dict) else (a if isinstance(a, list) else [a or ""])
        for pk in i18n.PACKS.values():
            for a in pk.ANSWERS.values():
                texts += a if isinstance(a, list) else [a]
        import kb_programmes
        texts.append(json.dumps(kb_programmes.PROGRAMMES, ensure_ascii=False, default=str))
        for p in (os.path.join(HERE, "academic_calendar.csv"), os.path.join(HERE, "course_catalogue.csv"), os.path.join(HERE, "custom_answers.json")):
            if os.path.exists(p):
                texts.append(open(p, encoding="utf-8-sig").read())
        with open(os.path.join(HERE, "bot.py"), encoding="utf-8") as f:
            texts.append(f.read())          # contact e-mails / bank accounts live in bot.py
    except Exception as e:                  # the watcher must still work if an import fails
        print("  (note: could not load all bot knowledge:", e, ")")
    blob = "\n".join(str(t) for t in texts)
    return blob.lower(), norm_num(blob)


def extract_facts(text):
    out = {}
    for kind, rx in FACT_PATTERNS.items():
        vals = {m.group(0).strip().rstrip(".,;") for m in rx.finditer(text)}
        out[kind] = sorted(vals)
    return out


def known(kind, val, blob, nblob):
    if kind in ("e-mail", "link"):
        return val.lower().rstrip("/") in blob
    return norm_num(val) in nblob if len(norm_num(val)) >= 4 else True


def run(config_path=DEFAULT_CONFIG, fetcher=fetch, sleep=1.0, log=print):
    cfg = json.load(open(config_path, encoding="utf-8"))
    os.makedirs(SNAP, exist_ok=True)
    blob, nblob = bot_knowledge()
    stamp = time.strftime("%Y-%m-%d %H:%M")
    sections, summary = [], {"pages": 0, "failed": 0, "changed": 0, "new_pages": 0, "new_facts": 0, "lost_facts": 0}
    for page in cfg["pages"]:
        url, label = page["url"], page.get("label", page["url"])
        summary["pages"] += 1
        try:
            text = visible_text(fetcher(url))
        except (urllib.error.URLError, OSError, ValueError) as e:
            summary["failed"] += 1
            sections.append(f"### ⚠ {label}\n{url}\nCould not be read: {e}\n")
            log(f"  failed  {label}: {e}")
            continue
        path = os.path.join(SNAP, slug(url) + ".txt")
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        open(path, "w", encoding="utf-8").write(text)
        lines = []
        if old is None:
            summary["new_pages"] += 1
            lines.append("First snapshot saved (nothing to compare yet).")
        elif old != text:
            summary["changed"] += 1
            d = [ln for ln in difflib.unified_diff(old.splitlines(), text.splitlines(), lineterm="", n=0) if ln[:1] in "+-" and ln[:3] not in ("+++", "---")]
            lines.append(f"**Text changed** ({sum(1 for x in d if x[0] == '+')} lines added, {sum(1 for x in d if x[0] == '-')} removed):")
            lines += [("  + " if x[0] == "+" else "  - ") + x[1:][:220] for x in d[:40]]
            if len(d) > 40:
                lines.append(f"  ... and {len(d) - 40} more changed lines (see {os.path.basename(path)})")
        facts = extract_facts(text)
        fresh = [(k, v) for k, vs in facts.items() for v in vs if not known(k, v, blob, nblob)]
        fresh = [(k, v) for k, v in fresh if not (k == "link" and not any(h in v for h in ("ulk.", "schoolgear")))]
        if fresh:
            summary["new_facts"] += len(fresh)
            lines.append("**On the site but NOT in the chatbot yet** (check, then add):")
            lines += [f"  • {k}: {v}" for k, v in fresh[:25]]
        for fact in page.get("expect", []):
            if fact.lower() not in text.lower():
                summary["lost_facts"] += 1
                lines.append(f"**⚠ CHANGED?** the bot says “{fact}” but this page no longer contains it - update the bot if the site changed.")
        sections.append(f"### {label}\n{url}\n" + ("\n".join(lines) if lines else "No change.") + "\n")
        log(f"  read    {label}")
        time.sleep(sleep)
    head = (f"# Website check - {stamp}\n\nPages read: {summary['pages']} (failed: {summary['failed']}) · pages with changed text: {summary['changed']} · "
            f"new facts not in the bot: {summary['new_facts']} · facts the bot states that disappeared: {summary['lost_facts']}\n\n"
            "Nothing was changed in the chatbot. Edit the calendar / courses / answers on the admin page, or send me the new facts.\n\n")
    open(REPORT, "w", encoding="utf-8").write(head + "\n".join(sections))
    log(f"Report written: {REPORT}")
    return summary


if __name__ == "__main__":
    cfg = sys.argv[sys.argv.index("--config") + 1] if "--config" in sys.argv else DEFAULT_CONFIG
    s = run(cfg)
    print(s)
