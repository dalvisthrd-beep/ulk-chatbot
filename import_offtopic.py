"""Build off-topic example sentences (English / French / Arabic) from Tatoeba sentence pairs.

    python import_offtopic.py ara-eng.zip fra-eng.zip        (or the unzipped ara.txt / fra.txt)

Writes qa_data/offtopic_train_{en,fr,ar}.txt  (used by train.py as "out_of_scope" examples, so everyday sentences are NOT answered with ULK facts)
       qa_data/offtopic_test_{en,fr,ar}.txt   (held out: python offtopic_test.py measures how often the bot wrongly answers them)
Sentences that mention study / money / contact vocabulary are dropped, so real student questions are never trained as off-topic.
Data: Tatoeba (https://tatoeba.org) via manythings.org/anki - licence CC-BY 2.0 (France), attribution: tatoeba.org
"""
import hashlib
import io
import os
import re
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "qa_data")
BLOCK = {
    "en": r"school|universit|college|class|course|study|studi|student|teach|exam|fee|tuition|pay|price|cost|money|apply|degree|librar|campus|hostel|bank|phone|e-?mail|contact|address|admission|regist|\blaw\b|comput|scien|program|ulk|upi|master|bachelor|phd|doctor|kigali|gisenyi|rwanda|lectur|diploma|certificat|enrol|semester|calendar|visa|passport|how much|how long|where can|where is|what time",
    "fr": r"[ée]cole|universit|coll[eè]ge|cours\b|[ée]tud|[ée]tudiant|enseign|examen|frais|payer|prix|co[uû]t|argent|dipl[oô]m|biblioth|campus|banque|t[eé]l[eé]phone|e-?mail|contact|adresse|admission|inscri|\bdroit\b|informatique|science|programme|master|licence|doctor|kigali|gisenyi|rwanda|professeur|certificat|semestre|calendrier|visa|passeport|combien|quand|o[uù] (puis|est|se trouve)",
    "ar": r"جامع|مدرس|كلية|دراس|طالب|رسوم|دفع|سعر|تكلفة|مال|تسجيل|شهادة|مكتبة|بنك|هاتف|بريد|اتصال|عنوان|برنامج|ماجستير|بكالوريوس|دكتور|كيغالي|رواندا|محاضر|امتحان|تأشيرة|جواز|كم |متى|أين",
}
# stricter filter for TRAINING negatives: no questions, greetings, thanks or request words, so real student questions are never pulled towards "off-topic"
STRICT = {
    "en": r"\?|\b(hello|hi|hey|thanks?|thank|please|help|want|need|would like|can i|could i|may i|do you|are you|is there|are there|offer|available|tell me|know)\b",
    "fr": r"\?|merci|bonjour|bonsoir|salut|au revoir|s'il|voudrais|voulez|veux|savoir|aide|besoin|pouvez|peut-on|y a-t-il|est-ce|propos|disponible|dites|\bquel|\bcomment|\bpourquoi|\bqui\b|\boù\b|\bou\b",
    "ar": r"؟|\?|شكر|مرحب|السلام|مساعد|أريد|اريد|أود|هل |كيف|ما هي|ما هو|من فضلك|ممكن|أين|اين|ماذا|لماذا|متى|اخبرني|أخبرني",
}
TRAIN_N = {"en": 600, "fr": 400, "ar": 400}
KEEP = re.compile(r"^[^\d@]{12,70}$")


def read(path):
    if path.endswith(".zip"):
        z = zipfile.ZipFile(path)
        name = next(n for n in z.namelist() if n.endswith(".txt") and not n.startswith("_"))
        return io.TextIOWrapper(z.open(name), encoding="utf-8").read().splitlines()
    return open(path, encoding="utf-8").read().splitlines()


def main(paths):
    pools = {"en": [], "fr": [], "ar": []}
    for p in paths:
        lines = read(p)
        other = "fr" if "fra" in os.path.basename(p) else "ar"
        for ln in lines:
            f = ln.split("\t")
            if len(f) >= 2:
                pools["en"].append(f[0])
                pools[other].append(f[1])
    os.makedirs(OUT, exist_ok=True)
    for lang, sents in pools.items():
        rx = re.compile(BLOCK[lang], re.I)
        good = [s for s in dict.fromkeys(sents) if KEEP.match(s) and len(s.split()) >= 3 and not rx.search(s)]
        srx = re.compile(STRICT[lang], re.I)
        train, test = [], []
        for s in good:
            h = int(hashlib.md5(s.encode()).hexdigest(), 16)
            if h % 10 == 0:
                test.append(s)
            elif not srx.search(s):
                train.append(s)
        train.sort(key=lambda s: hashlib.md5(("t" + s).encode()).hexdigest())      # reproducible random order
        test.sort(key=lambda s: hashlib.md5(("e" + s).encode()).hexdigest())
        open(os.path.join(OUT, f"offtopic_train_{lang}.txt"), "w", encoding="utf-8").write("\n".join(train[:TRAIN_N[lang]]) + "\n")
        open(os.path.join(OUT, f"offtopic_test_{lang}.txt"), "w", encoding="utf-8").write("\n".join(test[:1500]) + "\n")
        print(lang, "usable", len(good), "-> train", min(TRAIN_N[lang], len(train)), ", test", min(1500, len(test)))


if __name__ == "__main__":
    main(sys.argv[1:] or [os.path.join(HERE, "..", "..", "dict_in", "ara", "ara.txt"), os.path.join(HERE, "..", "..", "dict_in", "fra", "fra.txt")])
