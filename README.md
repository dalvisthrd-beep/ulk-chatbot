# ULK & UPI University Chatbot  (English · Français · Kinyarwanda · Kiswahili · العربية)

Answers questions about everything in the two brochures (*Kigali Independent University ULK* and *ULK Polytechnic Institute UPI*, 2026-2027), plus greetings and small talk.

## Run it
```bash
pip install -r requirements.txt
python train.py        # REQUIRED once (~4 min): creates model.pkl (not in the zip, it is 35 MB)
python bot.py          # chat in the terminal   (add --debug to see intent + confidence)
python app.py          # web chat at http://127.0.0.1:5000
python evaluate.py                # English: held-out accuracy + fact checks against the PDFs
python evaluate_multilingual.py   # FR / RW / SW / AR: intents, language detection, exact figures, follow-ups
python fresh_multilingual.py      # second, untouched multilingual question set
```

## How it works (NLP + deep learning)
1. **NLP preprocessing** (`nlp.py`) – lower-casing, tokenising, typo repair against brochure vocabulary
   (`accountin` → `accounting`), entity extraction (programme, campus, Day/Evening, level, ULK vs UPI), and
   *delexicalisation*: programme names become `progtok`, so one learned pattern ("how much is …") works for all 50+ programmes.
2. **Deep neural network** (`train.py`) – TF-IDF word 1-2-grams + character 2-5-grams (typo-robust) → multi-layer
   perceptron (input → 256 → 128 → 67 intents, ReLU, Adam). ~5,400 training sentences (hand-written patterns +
   typo/template augmentation).
3. **Dialogue manager** (`bot.py`) – picks the answer for the predicted intent, fills slots from the entities
   (exact fees by programme/campus/mode), remembers context (*"How much is Law?" → "and in Gisenyi?"*), asks
   *"Which programme?"* when needed, and falls back to TF-IDF retrieval over the brochure text when the network is unsure.
4. **Knowledge base** – `kb_programmes.py` (every programme, duration, fee, thesis fee) and `kb_intents.py`
   (general facts, contacts, bank accounts, UPI vision/mission/philosophy…, small talk).

If something is not in the brochures (deadlines, scholarships, hostel prices…) the bot says so and gives the official contacts instead of guessing.

## Adding / correcting knowledge
Edit `kb_programmes.py` or `kb_intents.py` (add patterns + answer), then `python train.py`.

## Things to confirm
* **Thesis/degree/gown fee layout**: the ULK brochure prints 250,000 Rwf at the foot of the Education / Economics & Business column and
  230,000 Rwf at the foot of the Social Sciences / Law / Science & Technology column. The bot assigns them that way.
* Master's totals (modules × 160,000 Rwf) are **computed** by the bot; the brochure only prints the per-module cost and module count.
* The brochure lists "Bachelor of Education in International Relations / Development Studies"; the bot calls them *Bachelor in …* but mentions the brochure wording.

Deep-learning note: the network is a scikit-learn MLP (PyTorch/TensorFlow weren't available when this was built). `train.py` isolates
the model in `fit()`, so swapping in a PyTorch/BERT classifier later only touches that function.

## Languages
The bot detects the language of **every message** (Arabic by script; otherwise a character n-gram language-ID model plus a function-word lexicon;
short/unclear input keeps the language of the conversation) and answers in that language.
* `lang_fr.py`, `lang_rw.py`, `lang_sw.py`, `lang_ar.py` - one file per language: training questions, programme names
  (e.g. *droit / amategeko / sheria / القانون* → Law), campus & Day/Evening words, and translated answers + card labels.
* The English and the multilingual neural networks are trained separately (`train.py`), so adding languages cannot hurt English accuracy.
* Programme names, school names, bank accounts, phone numbers and e-mails are kept exactly as printed in the brochures.
* Add another language: copy one `lang_xx.py`, register it in `i18n.py`, add a `LEX` word list, run `python train.py`.

**Quality note:** French, Kiswahili and Arabic were written carefully, but Kinyarwanda in particular (and all translated wording) should be
reviewed by a native speaker before public use. Arabic answers are right-to-left in the web page.

## Voice (English only)
The web chat (`python app.py`) has a 🎤 button (speech-to-text) and a "Read answers aloud" switch (text-to-speech), both using the browser's built-in
Web Speech API - no extra Python packages. Speech is English only (`en-US`): replies in French / Kinyarwanda / Kiswahili / Arabic are shown but not read aloud.
* Speech-to-text works in Chrome, Edge and Safari (Chrome/Edge send the audio to the browser vendor's service, so it needs internet). Firefox has no speech recognition - the mic is disabled and typing still works.
* The page must be opened from `http://127.0.0.1:5000` (localhost) or HTTPS, otherwise the browser blocks the microphone.
* Text-to-speech uses the voices installed on the device; ULK/UPI/Rwf are spoken as "U L K", "U P I" and "Rwandan francs".

## Student portal links
The bot gives the official ULK links (supplied by ULK, not taken from the brochures) in all five languages:
- exam eligibility / marks -> SchoolGear: https://ulk.schoolgear.co.rw
- course registration / attendance percentage -> https://attendance.ulk.ac.rw
- e-learning -> https://elearningv2.ulk.ac.rw
- "give me all the links" -> all three.
To change a link, edit the URL in `kb_intents.py` (English) and the matching `link_*` entries in `lang_fr/rw/sw/ar.py`, then run `python train.py`.

## Academic calendar (update every year)
The calendar lives in **`academic_calendar.csv`** (the 2026-2027 calendar from the university PDF). The bot reads it every time it answers, so **you do not need to retrain** when you change it.

Each year: open the CSV in Excel or Notepad, replace the rows, and save as *CSV UTF-8*.
- `start`, `end`: dates as `YYYY-MM-DD` (leave `end` empty for a single-day event)
- `category`: `intake`, `teaching`, `break`, `holiday`, `graduation`, `event`, `end`, `internship` or `defense` (this decides which questions show the row)
- `en`: description (required); `fr`, `rw`, `sw`, `ar`: translations (optional - English is shown if empty)
- the first line `# title: ULK Academic Calendar 2026-2027` is the heading shown to students.

Try it: `python kb_calendar.py graduation`. It answers e.g. "when is graduation at Gisenyi?", "Christmas holidays", "when does the January intake begin?", "academic calendar", in all five languages. The exact exam timetable per course is not in the calendar, so the bot says so and points to the faculty / SchoolGear.

## Documents needed for registration
"What documents do I need to register?" (also in FR / RW / SW / AR) returns the checklist: Equivalence, valid passport, Visa, High school certificate, payment of the registration fees (45,000 Rwf). If the student names Master's or undergraduate, the bot gives the detailed admission requirements instead. To change the list, edit the `registration_documents` answer in `kb_intents.py` and the `registration_documents` entries in `lang_fr/rw/sw/ar.py`, then run `python train.py` (only needed if you change the question phrases; answer text changes only need a restart).

## Visa recommendation letter
Questions like "how do I get a visa recommendation letter?" return the official requirements from the Directorate of Students Affairs announcement (valid student ID card, tuition fees receipt, visa application fee receipt, original passport, police clearance certificate, and the note about applying through the university's authorized agent), in all five languages. Edit the `visa_letter` entries in `kb_intents.py` and `lang_*.py` to change it.

## Course catalogue (modules per programme and year)
`course_catalogue.csv` holds the modules for each programme and year (currently **Bachelor of Computer Science - Software Engineering** and **Data Science** (Years 1-4), **Networking** (Years 1-4), and UPI **Electrical Technology** (Advanced Diploma, Years 1-3) **Economics** (Years 1-3, names only), **International Relations** (Years 1-3) and **Construction Technology** (Advanced Diploma, Years 1-3); Data Science includes semesters, module codes and credits). Questions like "what modules are in year 2 of software engineering?", "and year 4?", "list all modules for software engineering" are answered from it in all five languages. For programmes not in the file the bot says the list is not available yet and gives the contact.

To add programmes or more detail: add rows `programme_id,year,semester,code,module,credits,hours,units` (semester, code, credits, hours and units are optional; units = sub-modules separated by `;`). `programme_id` must match an id in `kb_programmes.py` (e.g. `cs_net`, `cs_ds`). Save as CSV UTF-8. **No retraining needed.** Module names are shown as written in the file (English).

## Semantic layer (Word2Vec) - understanding meaning, not just words
The bot now has a **word2vec** model (skip-gram with negative sampling, written in NumPy because no extra libraries are needed). It is trained by `train_semantic.py` (runs automatically at the end of `python train.py`, or alone in about 1 minute) on: every training phrase in the 5 languages, the knowledge-base answers, programme and module names, and `synonyms.py` (groups of words that mean the same, e.g. *price / cost / fee / tuition*, *hostel / accommodation / housing*).

It is used in three places:
1. **Intent understanding** - a sentence is turned into a vector (IDF-weighted average of its word vectors). A classifier on these vectors is blended with the TF-IDF neural network (60% for English, 20% for the other languages), so a question worded differently from the training phrases still lands on the right intent. Typos of known words are matched to the nearest known word.
2. **Fallback search** - when the network is unsure, the best brochure passage is picked by keywords re-ranked by meaning.
3. **Course search by topic** - "which course teaches Python?", "is there a module on cyber security?", "where can I learn machine learning?" search every module in `course_catalogue.csv` by keyword and by meaning (e.g. *cybersecurity* finds *Cryptography and Network Security*). Works in the 5 languages for English module names.

Teach it new wording: add a line to `synonyms.py` and run `python train_semantic.py` (no need to retrain the main network). `python -c "import pickle;w=pickle.load(open('w2v_model.pkl','rb'))['w2v'];print(w.similar('exam'))"` shows the words it thinks are closest to *exam*.
**Limit:** the vectors are learned only from this chatbot's own text (no internet / pretrained vectors here), so the model knows the university vocabulary well but not general English. If you have pretrained vectors of dimension 64 (`.vec`/`.txt`), `Word2Vec.load_pretrained()` can merge them.
Tests: `paraphrase_test.py` and `paraphrase_test2.py` use rephrased questions the bot has not seen. Set `ULK_NO_SEMANTIC=1` to switch the semantic layer off and compare.


## LaBSE multilingual semantic layer (optional, recommended)

LaBSE (Language-agnostic BERT Sentence Embedding) is a pretrained transformer that puts sentences from ~109 languages
(English, French, Arabic, Kiswahili, Kinyarwanda ...) into one 768-d meaning space. It is used in three places:

1. **Intent classification** - a logistic-regression head on LaBSE embeddings is blended with the MLP
   (`ULK_LABSE_WEIGHT`, default 0.5 for English and `ULK_LABSE_WEIGHT_X` 0.5 for FR/RW/SW/AR).
2. **Knowledge-base fallback** - when the network is unsure, the best brochure paragraph is re-ranked by meaning.
3. **Course search** - "which module teaches python?" also works for words that are not in the module name
   (thresholds `ULK_LABSE_MIN_SEM` 0.55 and `ULK_LABSE_MIN_Z` 2.5).

Setup (once): `pip install sentence-transformers`, then `python train.py` (downloads the ~1.8 GB model the first time,
encodes ~10 000 training sentences and caches them in `labse_cache.pkl`; allow 5-15 minutes on CPU).
Check the gain on your machine: `python labse_check.py` (compares word2vec-only with three LaBSE weights).

Without sentence-transformers (or with `ULK_NO_LABSE=1`) the bot simply keeps using the word2vec layer. If you add new
intents or phrases, retrain with `python train.py`; if you only edit the CSV catalogue / calendar, no retraining is needed.
LaBSE files: `labse.py` (encoder + cache), `labse_model.pkl` (classifier heads), `labse_cache.pkl` (cached vectors).

## Extra small talk
Intents `user_bored`, `chat_request`, `user_hobby`, `life_meaning`, `study_motivation` (5 languages). The bot is still a
scripted assistant, not a free-form chat model.


## Data taken from the ULK website
See `website_sources.md` for every fact taken from https://ulk.ac.rw, the page it came from, where it is classified in the bot
(intents `phd_programme`, `social_media`, `online_resources`, `intl_students`, `ulk_facts`, updated `hostels`,
`registration_documents`, contact e-mails), and the items deliberately left out.


## Ready-to-run package
The package comes in two zips: the code, and `models` (`model.pkl` stored as float16, `w2v_model.pkl`). Unzip both into the same folder and you can run `python app.py` directly. For the LaBSE layer also copy your own `labse_model.pkl` (created by `python train.py` with sentence-transformers installed). The 1.8 GB LaBSE model itself is downloaded from Hugging Face on first start.
Run `python train.py` again only after you add new intents or phrases (or to add the LaBSE layer).


## Dynamic background
The web page shows your campus photos (`static/bg/campus01.jpg` ...) as a slideshow behind the chat: cross-fade every 9 s with a slow zoom,
a dark overlay and a frosted chat panel. To change it, add or delete `.jpg/.png/.webp` files in `static/bg/` and refresh the page (no code change).
Animations are switched off for users with "reduce motion"; the dots (bottom-left, desktop) show which photo is active.


## Admin page, logs and feedback  (http://127.0.0.1:5000/admin)
Start the app with your own password:  `set ULK_ADMIN_PASSWORD=choose-one` (Windows) / `export ULK_ADMIN_PASSWORD=choose-one` (Linux/Mac), then `python app.py`.
Without it a random password is printed in the terminal at start-up. The server only listens on your own computer (127.0.0.1).
* **Academic calendar / Course catalogue** - edit, add and delete rows in a table (with a filter box). Dates, categories and programme ids are checked before saving;
  the old file is kept in `backups/` (last 20). The bot uses the change immediately - no retraining, no restart.
* **Answers** - rewrite the text of any fixed answer (hostels, library, PhD, greetings ...) per language; empty text restores the original (`custom_answers.json`).
* **Questions, feedback & website** - questions the bot could not answer or was unsure about (`logs/unanswered.csv`), thumbs up/down given by users
  (`logs/feedback.csv`), and the website-change report. Only the typed text, language and the bot's guess are stored - no IP, name or account.
  Use these to decide which phrases/facts to add next; new phrases need `python train.py`, new facts in the CSV/answers do not.

## Website watcher
`python watch_website.py` re-reads the pages listed in `website_watch.json` and writes `website_changes.md`: text that changed, new e-mails / phones / amounts
that the bot does not know yet, and facts the bot states that are no longer on the page ("CHANGED?"). It never edits the bot. Schedule it weekly
(Windows Task Scheduler / cron - see the top of the script) or press "Check the website now" on the admin page. Add pages or key facts in `website_watch.json`.

## Conversation
* **Memory** - "and the fees for that one?", "how long is it?", "what modules does it have?", "is it taught in the evening?", "and in Gisenyi?" (also after a calendar
  answer) refer to the programme / topic just discussed (English, French and the other languages). "Who can I talk to about my fees?" gives the campus you asked about.
* **Suggestion buttons** after every answer (5 languages); each button carries the intent it stands for, so it works in any language.
* **Talk to a person** button - highlighted when the bot has no answer or the question is not in the brochures; it shows the contact details.
* **👍 👎** under each answer feed `logs/feedback.csv`.
Tests: `python memory_test.py`.

## Fine-tuned transformer (optional, on your computer)
`pip install torch transformers sentencepiece` then `python train_transformer.py` (DistilBERT-multilingual by default; `--model xlm-roberta-base` for a bigger one).
It creates `transformer_model/` (hundreds of MB - not in the zip). bot.py then blends it with the other models (`ULK_XLMR_WEIGHT`, default 0.5; `ULK_NO_TRANSFORMER=1` switches it off).
`python report_metrics.py --compare` produces `report/metrics.md` (overall + per-language accuracy, per-intent precision/recall/F1, most frequent confusions, error analysis),
`report/confusion_matrix.png`, `report/errors.csv`, and a table comparing MLP+word2vec / +LaBSE / +transformer on the same test questions. A baseline report (without the
optional models) is already in `report/`. Caveat printed in the report: some test failures were used to add training phrases during development, so write ~100 brand-new
questions (ideally from real students) for the final numbers.


## When the bot does not understand
* **Gibberish / keyboard mashing** ("asdkj qwpoe") -> "I didn't understand, could you please rephrase?" with two example questions (5 languages).
* **A programme ULK/UPI do not offer** ("master of astrology", "I want to study medicine") -> "I don't have a programme called **X** at ULK or UPI" followed by the
  available programmes grouped by school (Science & Technology, UPI, Education, Economics, Social Sciences, Law, Master's, MBA, PhD) and the note that for
  scientific programmes admission depends on the marks in the equivalence of the certificate. Detection only fires after a study cue ("study", "fees for", "master of", "frais de", "kwiga", "kusoma" ...) so ordinary words never trigger it; Arabic is not covered yet.
  The alternatives come from kb_programmes.py, so they stay correct when you add programmes. Texts: unknown_help.py.
* **Real examples of each failure**: `python failure_examples.py` (or the admin page, "Questions, feedback & website") lists recent real questions per failure type from the logs
  (not understood, unknown programme, no answer, low confidence, outside the brochures, thumbs down). Tests: `python unknown_test.py`.

## Language switching and voice (EN, FR, RW, SW, AR)
- The language is detected for every message; the reply follows it, and the remembered programme/campus/mode carry across languages. Short messages ("ok", "merci") keep the current language.
- Explicit requests ("speak French", "parlez anglais", "vuga ikinyarwanda", "ongea kiswahili", "تحدث بالعربية") switch the language and are confirmed in it.
- A greeting followed by a question ("hello, je veux savoir les frais") is answered as the question.
- Voice: the language box next to the microphone chooses the speech-recognition language and follows the language of the last answer. "Read answers aloud" speaks each answer in its own language.
  Voice depends on the browser and the voices installed on the device: Chrome/Edge usually support EN, FR, AR and SW; Kinyarwanda recognition/voices are often missing -
  then the page says so and the answer stays as text. Test with `python language_test.py`.

## The generated Q&A dataset (1,255 questions) - how it is used
Source file: `qa_data/original_qa_pairs.txt` (kept unchanged). `python qa_import.py` turns it into data files and a review report (`qa_data/qa_review.md` - READ IT).

| What | Where | Used how |
|---|---|---|
| every question (type, language, status) | `qa_data/qa_bank.csv` | coverage test `python qa_test.py` |
| 10 offices (e-mail, phone, services) | `office_directory.csv` (admin page, tab "Offices") | answers "how can I contact Academic Affairs / email of Student Services ..." |
| 20 policy topics -> responsible office | `qa_data/topics.csv`, `kb_qa.py` | "who handles transcripts / ID card / library ..." |
| 6 programmes not in the brochures | `qa_data/programmes_unverified.csv` | left out on purpose: the bot treats them as programmes ULK does not have (set `USE_UNVERIFIED_PROGRAMMES = True` in kb_qa.py to change) |
| question templates in EN/FR/RW/SW/AR | `kb_qa.py` | training data for the intent models (retrain with `python train.py`) |

**Rule: facts that are not in the brochures / website / calendar are not stated as true.** Offices whose e-mail or phone could not be found in the bot's sources are shown with a "please confirm" note until you set `status` to `verified` (admin page or the CSV; no retraining).
The generic policy answers of the dataset ("administered according to official policies ...") contain no facts, so they are not repeated.
New question types: which school runs a programme, how to apply (by level), office contacts, policy topics, applicants from other countries, intakes (answered from the academic calendar - the dataset's *March* intake is not in the calendar, so the bot says so), hostels.
Tests: `python qa_test.py` (all questions; coverage only - templates were written from the same dataset), `python qa_unseen_test.py` (new wording, 5 languages).
Voice works for all of these in all five languages (browser dependent, see "Language switching and voice").

## Deploy on Render
0. The package comes as two zips (the model is too big for one upload): unzip `..._part1_code.zip`, then unzip `..._part2_model.zip` into the SAME place so that `model.pkl` sits next to `app.py`.
1. Put this folder in a GitHub repository (model.pkl ~32 MB and w2v_model.pkl ~3 MB are included; GitHub allows 100 MB per file). `.gitignore` is ready. Deploy THIS model.pkl: it was saved with the library versions in requirements.txt - a model.pkl you trained yourself with other versions will not load on Render unless you also change requirements.txt to your versions.
2. Render -> New -> Blueprint (reads `render.yaml`), or New -> Web Service with: Build `pip install -r requirements.txt`, Start `gunicorn app:app --workers 1 --threads 4 --timeout 120 --bind 0.0.0.0:$PORT`.
3. LaBSE (measured: 98.8% vs 97.9% on the unseen suites, and 20 vs 45 off-topic sentences wrongly answered out of 1,800) needs about 2 GB RAM and `labse_model.pkl` in the repo, so the free plan (512 MB) must keep `ULK_NO_LABSE=1`; a paid instance can drop it.
4. Environment variables: `ULK_ADMIN_PASSWORD` (choose a strong one - protects /admin), `ULK_SECRET_KEY` (random), `ULK_NO_LABSE=1`, `ULK_NO_TRANSFORMER=1`.
5. Keep ONE worker: conversation memory lives in the process. Library versions are pinned to the ones the models were trained with (scikit-learn pickles break across versions).
6. Free plan: the service sleeps after ~15 min idle (first message is slow) and its disk is erased on every deploy/restart, so edits made on the admin page (calendar, courses, offices, taught answers) and the conversation history are lost. Download `conversations.txt` from the admin page regularly; edit `academic_calendar.csv`, `course_catalogue.csv`, `office_directory.csv`, `taught_answers.csv` in GitHub and redeploy, or add a Render persistent disk (paid) and mount it on this folder.
7. Voice needs HTTPS (Render gives it). Health check: /healthz.
LaBSE / the fine-tuned transformer are too large for the free plan; train them on your computer only if you deploy on a bigger instance.

## Off-topic sentences (Tatoeba)

`import_offtopic.py` builds off-topic sentences from the Tatoeba English-French and English-Arabic files. `train.py` uses them as `out_of_scope` examples, so the bot declines unrelated sentences instead of answering with ULK facts. `offtopic_test.py` measures this on a held-out 10% split.

- Unrelated sentences wrongly answered with a ULK reply: 13.6% before, about 2.4% after (1,800 held-out sentences).
- It adds no ULK knowledge. Language detection was already 97-100% on these sets, so it was not changed.
- A confidence gate (`ULK_CONF_MIN`, default 0.50) sends low-confidence questions to retrieval or the "unsure" reply with a contact button.

Sentences come from Tatoeba (https://tatoeba.org), licensed CC-BY 2.0 FR, via https://www.manythings.org/anki. Keep this attribution if you share the project.

## LaBSE decision
`python labse_check.py [--quick]` compares word2vec only against LaBSE weights 0.3 / 0.5 / 0.7 on the unseen suites and the off-topic set, and saves failing cases to `labse_check_failures.txt`. Weight 0.5 scored best and is the default (`ULK_LABSE_WEIGHT`, `ULK_LABSE_WEIGHT_X`). Run it with `HF_HUB_OFFLINE=1` in a plain terminal (not the debugger).

## Guided enquiry (enquiry.py)
When someone says they, or their child/friend, are interested in studying ("I'm interested in Law", "my daughter wants to study CSSE", "Je suis intéressé par…", and the Kinyarwanda / Kiswahili / Arabic equivalents), the bot walks through programme -> campus -> study mode (it only asks what the programme actually has), then shows an overview of that exact option, **the next intake read from `academic_calendar.csv`** (the first two Year-1 intakes still to come, so it updates itself each year), then the documents/requirements needed to register (ULK bachelor, Master's/MBA or UPI version) and a closing step: visit the campus tomorrow with those documents (no open-day dates exist), with that campus's phone and e-mail. Direct questions ("how much is...", "when...") and unknown fields (e.g. nursing) skip the flow, and any off-topic message leaves it.
`python enquiry_test.py` checks it in the 5 languages. Master's/MBA overviews add "confirm the exact start date with admissions", because the calendar only lists Year-1 bachelor intakes.

## Personalised document checklist (checklist.py)
"Give me my document checklist" (also "liste des documents", "urutonde rw'ibyangombwa", "orodha ya nyaraka", "قائمة الوثائق"): the bot asks the level (undergraduate / Master's-MBA / PhD / UPI) and whether the certificate is from Rwanda or abroad, then lists exactly what that person must bring (equivalence, passport, visa, medical insurance only for foreign applicants...). Every item comes from the verified answers; UPI has no published document list, so it shows the fees and sends the person to UPI. Plain questions such as "what documents do I need to register?" keep their normal answer. UCAS is not used by ULK, and no personal-statement tips are given because the sources have none.

## Conversation database and learning from it
Every turn is appended to `logs/conversations.txt` (one JSON line: time, hashed session, question, language, intent, confidence, first 160 characters of the reply; no IP, name or account). Download it from the admin page (`/admin/conversations.txt`, needs the admin login). On Render's free plan the disk is erased at each deploy, so download it regularly.
To retrain with the questions people really ask:
1. `python learn_from_logs.py` - writes `logs/review.txt` with the questions the bot was unsure about or could not answer.
2. Open it: fix the intent in the first column and delete the leading `?` to confirm, or write `-` to discard.
3. `python learn_from_logs.py --apply` - confirmed lines go to `qa_data/learned_questions.txt`.
4. `python train.py` - retrain (real wording is weighted x3). `python learn_from_logs.py --stats` shows the log numbers.
Only questions you confirmed are learned, so the bot never trains on its own mistakes.

## Teaching the bot new answers (taught_answers.csv)
When the bot does not know something, you can give it the answer. Three ways, all **active immediately, no retraining**:
- **Admin page -> "🎓 Taught answers" tab**: add a row (question, language, answer). Add the same question in several languages to teach it in several languages.
- **Edit `taught_answers.csv`** directly (columns `question,lang,answer`).
- **From the conversation log**: in `logs/review.txt` write `=` in the first column and the answer in the 4th column, then `python learn_from_logs.py --apply`.
A taught question matches paraphrases and small spelling mistakes (character n-gram similarity; filler words such as "is there a" are ignored). It is always used when the match is very close (>= 0.85) and also when the bot is unsure or would say "not in my information" (>= 0.65). Real questions with a confident built-in answer are never hijacked. Very short one-word typos ("gim") may not match: add the typo as another row. `python taught_test.py` checks this.
To change what the bot does with an *existing* answer (fees, contacts...) use the "Answers" tab; to teach it to recognise new wording for an existing intent use `learn_from_logs.py` + `python train.py`.

## Conversation history in the admin page
Admin page -> **🗨 Conversations**: every conversation (one browser session; a pause of over an hour starts a new one), newest first, with message count, languages and a ⚠ count of doubtful answers. Search any word in questions or replies, filter "Needs review", click a conversation to read it as a chat (with intent and confidence of each reply), press **🎓 Teach the right answer** under a doubtful reply to add it to `taught_answers.csv` at once, download everything as `conversations.txt`, or clear it (a `.bak` copy is kept). Names, IP addresses and accounts are never stored; the browser session is stored only as a short hash.


## Adding programmes from the admin page (no code change, no retraining)
Admin page -> **➕ Programmes** -> *+ Add row* -> fill the row -> *Save*. The bot uses it at once, without restart:
- title, short name, level (bachelor / master / mba / phd / advdip / btech), institution (ulk / upi), school or field, duration;
- aliases: other names people use, separated by `;` (e.g. `nursing; soins infirmiers`) - this is how the bot recognises the programme in any language;
- campuses (`Kigali;Gisenyi`) and fees in Rwf per year (`fee_day`, `fee_evening`, or `fee_year`). Leave a fee empty if unknown - the bot will then not state one.
The bot then answers fees, duration, campus, how to apply and the guided enquiry for it, and the programme appears in "list bachelors" / "list masters" / "UPI programmes".
Modules can be added to it in the **Course catalogue** tab (programme_id = `custom_` + the title in small letters with `_`, e.g. `custom_bachelor_of_nursing_science`).
The data lives in `custom_programmes.csv`. On Render's free plan the disk is erased at each deploy: download the file after editing and commit it to GitHub.
Test: `python custom_prog_test.py`.

## Changing the admin password
Log in to `/admin` -> **🔑 Change password** (top right): current password, new one (8 characters or more), new one again. Other browsers that were logged in are logged out. The new password is kept as a salted hash in `admin_password.json` (listed in `.gitignore`, so it is never pushed to GitHub).
On Render's free plan that file is erased at each deploy and the password goes back to the `ULK_ADMIN_PASSWORD` environment variable: for a permanent change, also change `ULK_ADMIN_PASSWORD` in the Render dashboard.
Forgot it? Delete `admin_password.json`, or set `ULK_ADMIN_RESET=1`, and use `ULK_ADMIN_PASSWORD` again.


## AI polish with Groq (optional, ON when the key is set)
The bot finds the **verified answer** exactly as before; Groq only rewrites it so it sounds natural and answers the question that was asked.
Safety checks: the rewrite is used only if every number, amount, date, e-mail, link and programme name in it is in the verified answer (and most of the figures are kept). Otherwise - or if Groq is slow, down, out of quota or the key is wrong - the verified answer is sent unchanged, so the chat never breaks.
- Set `GROQ_API_KEY` in the Render dashboard (Environment). Never write the key in the code or on GitHub. No key = the layer is simply off.
- `ULK_LLM=0` switches it off even with a key. `ULK_LLM_MODEL` changes the model (default `openai/gpt-oss-120b`; Groq retires models, see console.groq.com/docs/deprecations - the older `llama-3.3-70b-versatile` was announced as retired in August 2026). `ULK_LLM_LANGS` lists the polished languages (default `en,fr,sw,ar`; add `rw` if you are happy with the Kinyarwanda result - a native speaker should judge).
- Not polished: greetings, small talk, the guided enquiry, the checklist, long lists, the calendar, module lists and "I did not understand" replies.
- Admin page -> **🤖 AI polish**: status, counters (rewritten / sent unchanged / errors) and a **Test the connection** button. Conversations log which replies were rewritten.
- Groq's free tier has rate limits (about 30 requests/minute and 200,000 tokens/day for the gpt-oss models when this was written). When a limit is hit the verified answers are used.
- The question and the verified answer are sent to Groq; no name, IP or account is sent.
- Test without Groq: `python llm_test.py` (a fake local server).

## Durable storage in Postgres (Neon) - admin edits and conversations survive deploys
Render's free disk is erased at every deploy/restart. With a database the bot keeps a durable copy:
- **Saved in the database:** calendar, course catalogue, offices, added programmes, taught answers, edited answers, the admin password changed on the page, and the conversation history, unanswered questions and feedback.
- **How:** the files stay the live copy. Each admin save is also written to the database; conversation rows are written in the background (the chat never waits for the database); when the app starts it restores everything from the database before it loads its knowledge.
- **Set up:** create a free project on neon.tech, copy the connection string (`postgresql://...`), add it in Render -> Environment as `DATABASE_URL`. Never put it in the code or on GitHub. Without `DATABASE_URL` (or `ULK_DB=0`) nothing changes: files only.
- **If the database is down** or the URL is wrong the bot keeps working with its files; the admin page shows a warning when a save could not be copied to the database.
- **A file you change in the repository** after an admin edit wins over the database copy (your newer commit is kept; the admin page notes it). Edit the same file on the admin page again to make the database follow.
- Admin page -> **🗄 Database**: status, last restore, **Test the database**, **Save all admin files to the database now** (do this once after connecting).
- `sqlite:///file.db` works as a local stand-in. Test: `python store_test.py`.
- Free-tier Neon pauses when idle: the first request after a pause is slightly slower. Check Neon's current free limits when you sign up.

## "Do we have class today?" / "Are we on vacation now?"
The bot knows today's date (Kigali time) and answers from `academic_calendar.csv`: public holiday, break (vacation, with the date classes resume, and any programme still running such as Education holiday classes), or teaching period. Students can say "I am in master" and the bot remembers it for the session: Master's/MBA/PhD classes are weekend-only in `class_schedule.csv` (admin page -> 🗓 Class days: live, saved to the database). Levels not listed there get no weekday rule, only the calendar. Answers always tell the student to check their own timetable for the hours. Test: `python status_test.py`.

## New academic year: updating the calendar
- Admin page -> 📅 Academic calendar -> **📥 Import CSV**: choose the new year's CSV file (or paste it) and pick **Replace all current rows** or **Add to the current rows**. Columns are matched by name (`start,end,category,en` plus optional `fr,rw,sw,ar`). Dates are `YYYY-MM-DD`; category is one of intake, teaching, break, holiday, graduation, event, end, internship, defense. Nothing is saved if one row is wrong (the page lists the problems); a backup of the old file is kept.
- The bot answers "do we have class today / are we on vacation / when is the next intake" from these dates and from today's date, so use the categories `teaching`, `break` and `holiday` for the periods that decide this.
- The year shown in the answers ("Academic Calendar 2026-2027") is computed from today's date, so it cannot stay stuck on last year's label.
- When the calendar has no dates from today on, the bot says the calendar for the new academic year has not been added yet and points to info@ulk.ac.rw. The admin page warns when you save a calendar that ends within 60 days.
- Test: `python calendar_year_test.py`.
