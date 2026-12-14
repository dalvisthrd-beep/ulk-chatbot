"""Unseen-question tests for French, Kinyarwanda, Kiswahili and Arabic (intent + exact figures + reply language)."""
import re, sys
from bot import ChatBot
from i18n import detect

# (question, expected intent, expected language)
T = [
 # French
 ("Bonjour, comment allez-vous aujourd'hui ?", "greeting", "fr"), ("Merci infiniment", "thanks", "fr"), ("Au revoir et à demain", "goodbye", "fr"),
 ("Quelles sont les conditions pour s'inscrire en licence ?", "admission_ug", "fr"), ("Combien coûte la licence en droit à Gisenyi le soir ?", "prog_fees", "fr"),
 ("Quelle est la durée du master en gouvernance ?", "prog_duration", "fr"), ("Où puis-je payer mes frais de scolarité ?", "bank", "fr"),
 ("Quel est le numéro de téléphone du campus de Gisenyi ?", "contact", "fr"), ("Quelle est la mission de l'UPI ?", "mission", "fr"),
 ("Y a-t-il une bibliothèque à l'université ?", "library", "fr"), ("Combien d'étudiants ont obtenu leur diplôme à l'ULK ?", "graduates", "fr"),
 ("Quel est le programme le moins cher ?", "fee_extremes", "fr"),
 # Kinyarwanda
 ("Muraho, mumeze mute?", "greeting", "rw"), ("Murakoze cyane kumfasha", "thanks", "rw"), ("Ibisabwa kugira ngo niyandikishe muri bachelor ni ibihe?", "admission_ug", "rw"),
 ("Amafaranga y'amategeko i Gisenyi nimugoroba ni angahe?", "prog_fees", "rw"), ("Master ya governance imara igihe kingana iki?", "prog_duration", "rw"),
 ("Nishyura he amafaranga y'ishuri?", "bank", "rw"), ("Nimero za telefoni za Gisenyi ni izihe?", "contact", "rw"), ("Inshingano ya UPI ni iyihe?", "mission", "rw"),
 ("Mufite isomero?", "library", "rw"), ("ULK yashinzwe mu ruhe rwego rw'umwaka?", "founded", "rw"), ("Ni irihe somo rihendutse cyane?", "fee_extremes", "rw"),
 # Kiswahili
 ("Habari za asubuhi, ninaweza kuuliza kitu?", "greeting", "sw"), ("Asante sana kwa msaada wako", "thanks", "sw"), ("Mahitaji ya kujiunga na shahada ya kwanza ni yapi?", "admission_ug", "sw"),
 ("Ada ya sheria Gisenyi jioni ni kiasi gani?", "prog_fees", "sw"), ("Masters ya utawala inachukua miaka mingapi?", "prog_duration", "sw"),
 ("Nilipe wapi ada ya masomo?", "bank", "sw"), ("Nambari ya simu ya Gisenyi ni ipi?", "contact", "sw"), ("Dhamira ya UPI ni nini?", "mission", "sw"),
 ("Je, chuo kina maktaba?", "library", "sw"), ("Wahitimu wa ULK ni wangapi?", "graduates", "sw"), ("Ni programu ipi ya bei nafuu zaidi?", "fee_extremes", "sw"),
 # Arabic
 ("مرحبا، كيف حالك اليوم؟", "greeting", "ar"), ("شكرا جزيلا على مساعدتك", "thanks", "ar"), ("ما هي شروط القبول في مرحلة البكالوريوس؟", "admission_ug", "ar"),
 ("كم رسوم دراسة القانون في غيسيني مسائي؟", "prog_fees", "ar"), ("كم تستغرق دراسة الماجستير في الحوكمة؟", "prog_duration", "ar"),
 ("أين أدفع الرسوم الدراسية؟", "bank", "ar"), ("ما رقم هاتف حرم غيسيني؟", "contact", "ar"), ("ما هي رسالة UPI؟", "mission", "ar"),
 ("هل توجد مكتبة في الجامعة؟", "library", "ar"), ("كم عدد خريجي ULK؟", "graduates", "ar"), ("ما أرخص برنامج؟", "fee_extremes", "ar"),
]
# (question, digits that must appear) - separators removed before comparing
F = [
 ("Combien coûte le droit à Gisenyi le soir ?", ["720000"]), ("Quels sont les frais de la comptabilité à Kigali ?", ["660000", "720000"]),
 ("Quel est le coût du MBA marketing ?", ["2560000"]), ("Combien d'étudiants ont obtenu leur diplôme à l'ULK ?", ["42958"]),
 ("Quel est le montant de l'assurance maladie ?", ["80000"]), ("Quels sont les frais d'inscription ?", ["45000"]),
 ("Amafaranga ya data science i Gisenyi ni angahe?", ["540000", "600000"]), ("Kwiyandikisha bigura angahe?", ["45000"]),
 ("Abarangije muri ULK ni bangahe?", ["42958"]), ("Konti za banki za Kigali ni izihe?", ["4012211287137"]),
 ("Ada ya data science Kigali ni kiasi gani?", ["750000", "810000"]), ("Bima ya afya ni kiasi gani?", ["80000"]),
 ("Wahitimu wa UPI ni wangapi?", ["2346"]), ("Akaunti za benki za Gisenyi ni zipi?", ["4006211289277"]),
 ("كم رسوم المحاسبة في غيسيني؟", ["510000", "570000"]), ("كم رسوم التسجيل؟", ["45000"]), ("كم عدد خريجي UPI؟", ["2346"]),
 ("ما هي الحسابات البنكية لحرم كيغالي؟", ["4012211287137"]), ("كم رسوم mba تسويق؟", ["2560000"]), ("كم التأمين الصحي؟", ["80000"]),
]
CONV = [  # multi-turn context in each language
 [("Combien coûte le droit ?", "660000"), ("et à Gisenyi ?", "720000")],
 [("Amafaranga y'amategeko ni angahe?", "660000"), ("none i Gisenyi?", "720000")],
 [("Ada ya sheria ni kiasi gani?", "660000"), ("na Gisenyi?", "720000")],
 [("كم رسوم القانون؟", "660000"), ("وفي غيسيني؟", "720000")],
]
b = ChatBot(seed=1); ok = 0
for q, e, l in T:
    r, m = b.respond(q, b.new_session()); good = (m["intent"] == e or (e == "greeting" and m["intent"] == "how_are_you")) and m["lang"] == l
    ok += good
    if not good: print("✗", q, "| expected", e, l, "| got", m["intent"], m["lang"], m["confidence"])
print(f"INTENT + LANGUAGE (unseen, {len(T)} questions): {ok}/{len(T)} = {ok/len(T):.1%}")
fo = 0
for q, ds in F:
    r = b.reply(q, b.new_session()); flat = re.sub(r"[,\s  .]", "", r)
    miss = [d for d in ds if d not in flat]
    fo += not miss
    if miss: print("✗ fact", q, miss, "\n    ", r.replace("\n", " | ")[:200])
print(f"FIGURES CORRECT: {fo}/{len(F)}")
co = 0
for conv in CONV:
    s = b.new_session(); good = True
    for q, d in conv:
        r = re.sub(r"[,\s]", "", b.reply(q, s)); good &= d in r
    co += good
    if not good: print("✗ conversation", conv)
print(f"MULTI-TURN CONTEXT: {co}/{len(CONV)}")
