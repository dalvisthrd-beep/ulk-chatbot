"""Language switching: per-message detection, explicit switch requests, mixed greeting + question, follow-ups across languages."""
from bot import ChatBot
b = ChatBot(seed=1)
CASES = [  # (conversation, expected (lang, intent) of the LAST message)
    (["Hello", "Bonjour, combien coûte le droit à Gisenyi ?"], ("fr", "prog_fees")),
    (["Bonjour, combien coûte le droit à Gisenyi ?", "and how long is it?"], ("en", "prog_duration")),
    (["how much is law", "et en soirée ?"], ("fr", "followup:prog_fees")),
    (["speak english"], ("en", "language_switch")), (["parlez anglais"], ("en", "language_switch")),
    (["en français svp"], ("fr", "language_switch")), (["parlez vous francais"], ("fr", "language_switch")),
    (["vuga ikinyarwanda"], ("rw", "language_switch")), (["ongea kiswahili"], ("sw", "language_switch")),
    (["تحدث بالعربية"], ("ar", "language_switch")), (["do you teach in english"], ("en", "language")),
    (["hello, je veux savoir les frais"], ("fr", "fees_overview")), (["hello, nataka kujua ada"], ("sw", "fees_overview")),
    (["hello, mwiriwe nifuza kwiyandikisha"], ("rw", "admission_general")),
    (["nataka kusoma sheria"], ("sw", "prog_info")), (["Ada ya sheria ni kiasi gani?"], ("sw", "prog_fees")),
    (["vous enseignez en quelle langue"], ("fr", "language")), (["mnafundisha kwa lugha gani"], ("sw", "language")),
    (["hari ururimi rwigishwamo"], ("rw", "language")), (["هل الدراسة بالإنجليزية"], ("ar", "language")),
    (["Hello", "Murakoze"], ("rw", "thanks")), (["Hello", "نشكرك"], ("ar", "thanks")),
]
ok = 0
for qs, exp in CASES:
    s = b.new_session()
    for q in qs:
        r, m = b.respond(q, s)
    got = (m["lang"], m["intent"])
    ok += got == exp
    if got != exp:
        print("FAIL", qs, "expected", exp, "got", got)
print(f"LANGUAGE SWITCHING: {ok}/{len(CASES)}")
