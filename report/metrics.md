# Evaluation report - ULK & UPI chatbot

Active components: MLP (TF-IDF) + word2vec.
The questions were written separately from the training phrases. **Caveat:** during development some failed questions were used to add training phrases, so these numbers are somewhat optimistic - for the final report, write ~100 brand-new questions (ideally collected from real students) and run this script on them.

**Overall intent accuracy: 293/313 = 93.6%**  ·  macro-F1 over intents: 0.930

## Accuracy per language (language detected by the bot, or given in the test)

| Language | Questions | Correct | Accuracy |
|---|---|---|---|
| ar | 18 | 17 | 94.4% |
| en | 235 | 219 | 93.2% |
| fr | 22 | 20 | 90.9% |
| rw | 20 | 19 | 95.0% |
| sw | 18 | 18 | 100.0% |

## Accuracy per test set

| Test set | Questions | Correct | Accuracy |
|---|---|---|---|
| evaluate | 79 | 79 | 100.0% |
| paraphrase_test | 59 | 51 | 86.4% |
| paraphrase_test2 | 60 | 54 | 90.0% |
| fresh_test | 40 | 37 | 92.5% |
| fresh_multilingual | 30 | 29 | 96.7% |
| evaluate_multilingual | 45 | 43 | 95.6% |

## Most frequent confusions (expected → predicted)

- greeting → how_are_you: 2×
- greeting → school_education: 1×
- thanks → prog_fees: 1×
- about → prog_info: 1×
- mission → vision: 1×
- admission_ug → registration_documents: 1×
- prog_info → about: 1×
- upi_programmes → bachelor_list: 1×
- link_attendance → not_in_brochure: 1×
- campuses → not_in_brochure: 1×

## Weakest intents (support ≥ 2, lowest F1)

| Intent | Support | Precision | Recall | F1 |
|---|---|---|---|---|
| prog_info | 8 | 0.60 | 0.75 | 0.67 |
| masters_list | 4 | 0.75 | 0.75 | 0.75 |
| how_are_you | 4 | 0.67 | 1.00 | 0.80 |
| not_in_brochure | 4 | 0.67 | 1.00 | 0.80 |
| registration_documents | 2 | 0.67 | 1.00 | 0.80 |
| school_education | 2 | 0.67 | 1.00 | 0.80 |
| upi_programmes | 6 | 1.00 | 0.67 | 0.80 |
| user_sad | 3 | 1.00 | 0.67 | 0.80 |

## Error analysis

20 wrong answers (all in errors.csv). Typical causes:

- **Overlapping intents** (e.g. mission vs objectives, upi_programmes vs upi_departments): the questions are legitimately close.
- **Out-of-vocabulary wording / slang** in greetings and small talk (few training phrases).
- **Programme named without a clear question word** is routed by the programme rules, not the classifier.

Low-confidence wrong answers (conf < 0.5) fall back to retrieval or 'I'm not sure', which is the intended safe behaviour:

- 13 of 20 errors had confidence < 0.5 (handled by the fallback).

### The errors

| Question | Expected | Predicted | Conf. |
|---|---|---|---|
| yo, anybody home? | greeting | school_education | 0.22 |
| much obliged | thanks | prog_fees | 0.49 |
| tell me the history of the institution | about | prog_info | 0.42 |
| what is your vision | mission | vision | 0.79 |
| what paperwork is needed for a degree application | admission_ug | registration_documents | 0.34 |
| give me an overview of the software engineering degree | prog_info | about | 0.79 |
| what kind of courses does upi teach | upi_programmes | bachelor_list | 0.26 |
| how do i see how often i have attended class | link_attendance | not_in_brochure | 0.52 |
| do you have a site in the north of the country | campuses | not_in_brochure | 0.29 |
| what do masters applicants have to provide | admission_masters | masters_list | 0.49 |
| what does the international relations degree involve | prog_info | school_law | 0.43 |
| what diplomas are offered at upi | upi_programmes | campus_programmes | 0.28 |
| who won the football match yesterday | out_of_scope | prog_info | 1.00 |
| i am very worried about my results | user_sad | link_schoolgear | 0.36 |
| what is the polytechnic trying to achieve | mission | objectives | 0.54 |
| can i do an mba at ulk | masters_list | prog_info | 0.36 |
| what does civil engineering department include | upi_departments | prog_info | 0.46 |
| Salut, je cherche des informations sur l'université | about | greeting | 0.79 |
| Bonjour, comment allez-vous aujourd'hui ? | greeting | how_are_you | 0.45 |
| مرحبا، كيف حالك اليوم؟ | greeting | how_are_you | 0.79 |

## Confusion matrix

![confusion matrix](confusion_matrix.png)
