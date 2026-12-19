"""Text normalisation, spelling repair and entity extraction (programme / campus / study mode / level / institution).

The neural intent classifier never sees raw programme names: they are replaced by placeholders
("progtok", "campustok", "modetok") so one question pattern such as "how much is <programme> at <campus>"
generalises to every programme in the brochures (delexicalisation).
"""
import difflib
import re
from dataclasses import dataclass, field

from kb_programmes import PROGRAMMES, BY_ID
import i18n
from i18n import tokenize, fold, arabic_variants

CAMPUS_WORDS = {"kigali": "Kigali", "gisenyi": "Gisenyi", "rubavu": "Gisenyi"}
MODE_WORDS = {"day": "day", "daytime": "day", "evening": "evening", "evenings": "evening",
              "weekend": "evening", "weekends": "evening", "holiday": "holiday", "holidays": "holiday"}
WEAK = {"history", "internet", "software", "network", "relations", "survey", "topology", "english", "electric",
        "telecom", "civil", "supply", "chain", "human", "resource", "project", "science", "systems", "business",
        "construction", "physics", "math", "maths", "french", "mathematics", "chemistry", "biology"}
KEEP = {"mba", "msc"}   # level words stay visible to the classifier

CAMPUS_WORDS.update({fold(k): v for k, v in i18n.EXTRA_CAMPUS.items()})
MODE_WORDS.update({fold(k): v for k, v in i18n.EXTRA_MODE.items()})

ALIAS_LIST = [(p, tuple(al)) for p in PROGRAMMES for al in p["aliases"]]
for _ids, _als in i18n.EXTRA_ALIASES:                      # programme names in French / Kinyarwanda / Kiswahili / Arabic
    for _id in _ids:
        for _a in _als:
            _t = tuple(tokenize(_a))
            if _t:
                ALIAS_LIST.append((BY_ID[_id], _t))
VOCAB = sorted({t for _, al in ALIAS_LIST for t in al} | set(CAMPUS_WORDS) | set(MODE_WORDS) |
               {"masters", "diploma", "bachelor", "undergraduate", "postgraduate", "linesman", "technology"})
VOCAB_SET = set(VOCAB)
_ALIAS_BASE = list(ALIAS_LIST)
_VOCAB_BASE = set(VOCAB)


def _rebuild_custom():
    """Programmes added on the admin page: tokenise their names, add them to the name index and the spelling vocabulary (in place)."""
    extra = []
    for p in PROGRAMMES:
        if p.get("custom"):
            p["aliases"] = [t for t in (tuple(tokenize(a)) for a in p["alias_raw"]) if t]
            extra += [(p, t) for t in p["aliases"]]
    ALIAS_LIST[:] = _ALIAS_BASE + extra
    VOCAB[:] = sorted(_VOCAB_BASE | {t for _, al in extra for t in al})
    VOCAB_SET.clear()
    VOCAB_SET.update(VOCAB)


import kb_programmes as _kbp
_kbp.ON_CHANGE.append(_rebuild_custom)
_rebuild_custom()


def norm_tokens(text):
    return tokenize(text)


# Ordinary words that look like a programme word but must never be "corrected" into one (match != math).
NO_SNAP = set("match matches matched matching march marks marked mark watch watched winner winners player players league score scores goals goal "
              "ticket tickets movie movies music songs price prices bitcoin crypto stock stocks weather".split())


def correct(tokens):
    """Repair typos by snapping unknown words (>=5 letters) to the closest brochure word."""
    out = []
    for t in tokens:
        if len(t) >= 5 and t not in VOCAB_SET and t not in NO_SNAP and t.isascii():
            m = difflib.get_close_matches(t, VOCAB, n=1, cutoff=0.86)
            if m and m[0][0] == t[0]:
                t = m[0]
        out.append(t)
    return out


def level_cue(text):
    t = fold(text)
    cue = set()
    for pk in i18n.PACKS.values():
        for lv, rx in pk.LEVEL.items():
            if re.search(rx, t):
                cue |= {"master", "mba"} if lv in ("master", "mba") else {lv}
    if re.search(r"\bbtech\b|bachelor of technology|\ba0\b", t):
        cue.add("btech")
    if re.search(r"advanced diploma|\bdiploma\b|\ba1\b", t):
        cue.add("advdip")
    if re.search(r"\b(master|masters|master s|msc|mba|postgraduate|post graduate)\b", t):
        cue |= {"master", "mba"}
    if "btech" in cue and "bachelor" in cue:
        cue.discard("bachelor")
    if not cue and re.search(r"\b(bachelor|bachelors|bachelor s|undergraduate)\b", t):
        cue.add("bachelor")
    return cue


def detect_inst(text, progs=()):
    t = fold(text)
    if re.search(r"\bupi\b|polytechni|politekni|بوليتكنيك|المعهد|معهد|\bbtech\b|advanced diploma|linesm[ae]n|civil engineering|electrical and electronics|"
                 r"genie civil|ubwubatsi|uhandisi ujenzi|الهندسه المدنيه",
                 t):
        return "upi"
    if progs and all(p["inst"] == "upi" for p in progs):
        return "upi"
    if re.search(r"\bulk\b|kigali independent|\buniversity\b|universite|kaminuza|chuo kikuu|الجامعه", t):
        return "ulk"
    return None


@dataclass
class Ent:
    tokens: list = field(default_factory=list)
    progs: list = field(default_factory=list)
    campus: str = None
    mode: str = None
    cue: set = field(default_factory=set)
    inst: str = None
    hint: str = None
    delex: str = ""


def extract(text):
    toks = correct(norm_tokens(text))
    tokset = set()
    for t in toks:
        tokset |= arabic_variants(t)
    best, delex_tokens = {}, set()
    for p, al in ALIAS_LIST:
        if all(t in tokset for t in al):
            best[p["id"]] = max(best.get(p["id"], 0), len(al))
            if len(al) >= 2 or al[0] not in WEAK:
                delex_tokens |= set(al)
    cue = level_cue(text)
    cands = best
    if cue:
        f = {i: s for i, s in cands.items() if BY_ID[i]["level"] in cue}
        if f:
            cands = f
    progs, hint = [], None
    if cands:
        top = max(cands.values())
        ids = [i for i, s in cands.items() if s == top]
        if not cue and any(BY_ID[i]["level"] == "bachelor" for i in ids) and \
                any(BY_ID[i]["level"] != "bachelor" for i in ids):
            others = [BY_ID[i]["title"] for i in ids if BY_ID[i]["level"] != "bachelor"]
            hint = "; ".join(others)
            ids = [i for i in ids if BY_ID[i]["level"] == "bachelor"]
        progs = [BY_ID[i] for i in ids]
    campus = next((CAMPUS_WORDS[t] for t in toks if t in CAMPUS_WORDS), None)
    mode = next((MODE_WORDS[t] for t in toks if t in MODE_WORDS), None)

    out = []
    for t in toks:
        if t in delex_tokens and t not in KEEP:
            x = "progtok"
        elif t in CAMPUS_WORDS:
            x = "campustok"
        elif t in MODE_WORDS:
            x = "modetok"
        else:
            x = t
        if x == "progtok" and out and out[-1] in ("progtok", "and", "or") and \
                (out[-1] == "progtok" or (len(out) > 1 and out[-2] == "progtok")):
            if out[-1] in ("and", "or"):
                out.pop()
            continue
        out.append(x)
    return Ent(tokens=toks, progs=progs, campus=campus, mode=mode, cue=cue,
               inst=detect_inst(text, progs), hint=hint, delex=" ".join(out))
