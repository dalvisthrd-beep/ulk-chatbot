"""Tests for: gibberish -> 'please rephrase'; unknown programme -> 'I don't have a programme called X' + alternatives + equivalence note."""
from bot import ChatBot
GIB = ["asdkj qwpoe zzz", "qwerty", "hhhhhhh", "xzxzxz kkkk"]
UNK = [("how much is the master of astrology", "astrology"), ("i want to study medicine", "medicine"), ("fees for nursing", "nursing"),
       ("do you have pharmacy", "pharmacy"), ("combien coûte le master en astrologie", "astrologie"), ("je voudrais étudier la médecine", "médecine"),
       ("amafaranga ya ubuganga", "ubuganga"), ("ada ya udaktari", "udaktari")]
KNOWN = ["how much is law", "fees for accountng", "fees for international students", "i want to study law in gisenyi", "what is the fee for a phd",
         "tell me about data science", "how much is the registration fee", "what documents do i need to register at ulk", "combien coûte la licence en droit"]
if __name__ == "__main__":
    b = ChatBot(seed=1)
    ok = tot = 0
    for q in GIB:
        r, m = b.respond(q, b.new_session()); tot += 1; g = m.get("reason") == "not understood"; ok += g
        if not g: print("x gibberish:", q, "->", m["intent"])
    for q, term in UNK:
        r, m = b.respond(q, b.new_session()); tot += 1
        g = m.get("reason") == "unknown programme" and f"**{term}**" in r and ("equivalence" in r or "équivalence" in r or "equivalence" in r.lower() or "معادلة" in r)
        ok += g
        if not g: print("x unknown programme:", q, "->", m["intent"], r[:60])
    for q in KNOWN:
        r, m = b.respond(q, b.new_session()); tot += 1; g = m.get("reason") not in ("unknown programme", "not understood"); ok += g
        if not g: print("x false alarm:", q, "->", m.get("reason"))
    print(f"UNKNOWN / GIBBERISH: {ok}/{tot}")
