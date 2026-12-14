"""Second, untouched set of multilingual questions (written after the model was fixed)."""
from bot import ChatBot
T = [
 ("Salut, je cherche des informations sur l'université", "about", "fr"), ("Quels sont les frais pour l'informatique le soir à Kigali ?", "prog_fees", "fr"),
 ("Est-ce que l'ULK est reconnue par l'État ?", "founded", "fr"), ("Je voudrais savoir où se trouvent vos campus", "campuses", "fr"),
 ("Quels documents dois-je fournir pour un master ?", "admission_masters", "fr"), ("Combien de temps dure le B-Tech ?", "prog_duration", "fr"),
 ("Peut-on étudier en soirée ?", "study_modes", "fr"), ("Merci beaucoup pour votre aide", "thanks", "fr"),
 ("Mbwira kuri kaminuza ya ULK", "about", "rw"), ("Mfite impamyabumenyi yo muri Uganda, nabigenza nte?", "equivalence", "rw"),
 ("Hari amacumbi y'abanyeshuri?", "hostels", "rw"), ("Ubwishingizi bwo kwivuza ni angahe?", "medical_insurance", "rw"),
 ("Computer science imara imyaka ingahe?", "prog_duration", "rw"), ("Murabeho, tuzongera kuvugana", "goodbye", "rw"),
 ("Niambie kuhusu chuo kikuu cha ULK", "about", "sw"), ("Nina cheti cha Kenya, nifanyeje?", "equivalence", "sw"),
 ("Kuna hosteli za wanafunzi?", "hostels", "sw"), ("Bima ya afya ni kiasi gani?", "medical_insurance", "sw"),
 ("Sayansi ya kompyuta inachukua miaka mingapi?", "prog_duration", "sw"), ("Kwaheri, tutaonana baadaye", "goodbye", "sw"),
 ("حدثني عن جامعة ULK", "about", "ar"), ("لدي شهادة من السودان، كيف أعادلها؟", "equivalence", "ar"),
 ("هل يوجد سكن للطلاب؟", "hostels", "ar"), ("كم قيمة التأمين الصحي؟", "medical_insurance", "ar"),
 ("كم سنة تستغرق دراسة علوم الحاسوب؟", "prog_duration", "ar"), ("إلى اللقاء وشكرا", "goodbye", "ar"),
 ("ما هي قيم المعهد؟", "values", "ar"), ("Ni ayahe masomo mufite muri UPI?", "upi_programmes", "rw"),
 ("Mna kozi gani katika UPI?", "upi_departments", "sw"), ("Quelles formations propose l'UPI ?", "upi_programmes", "fr"),
]
b = ChatBot(seed=1); ok = 0
for q, e, l in T:
    _, m = b.respond(q, b.new_session()); good = m["intent"] == e and m["lang"] == l; ok += good
    if not good: print("✗", q, "| expected", e, l, "| got", m["intent"], m["lang"], m["confidence"])
print(f"FRESH MULTILINGUAL SET: {ok}/{len(T)} = {ok/len(T):.1%}")
