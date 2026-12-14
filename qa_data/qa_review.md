# Q&A dataset - import review

1255 questions imported (qa_data/qa_bank.csv). By type: programme 460, policy_topic 400, other 240, office_info 60, intake 56, applicant_country 33, hostel 6

## What the dataset really contains
* Only 194 different answers for 1255 questions - most questions share one template answer.
* The 20 policy topics (tuition fee structure, transcripts, ...) all use the same generic sentence 'administered according to official policies'. That sentence carries no fact, so the bot does **not** repeat it; it only uses the *office* named in it, flagged as unconfirmed.

## Offices (office_directory.csv) - set `status` to `verified` once you have confirmed a row

| office | e-mail | phone | status |
|---|---|---|---|
| Academic Affairs (Kigali) | dakigali@ulk.ac.rw | +250 788 304 086 | verified |
| Academic Affairs (Gisenyi) | dvca-gisenyi@ulk.ac.rw | +250 788 304 171 | unverified |
| Administration & Finance (Kigali) | dir-financekigali@ulk.ac.rw | +250 788 303 670 | unverified |
| Administration & Finance (Gisenyi) | dir-adfinancegisenyi@ulk.ac.rw | +250 788 304 173 | unverified |
| Research & Postgraduate Studies | dir-rcc@ulk.ac.rw | +250 788 304 084 | unverified |
| Student Services (Kigali) | dir-studentskigali@ulk.ac.rw | +250 788 304 616 | unverified |
| Student Services (Gisenyi) | dir-studentsgisenyi@ulk.ac.rw | +250 788 303 718 | unverified |
| Centre of Languages (Kigali) | celakigali@ulk.ac.rw | +250 788 304 086 | unverified |
| Centre of Languages (Gisenyi) | celagisenyi@ulk.ac.rw | +250 788 304 171 | unverified |
| Department of Computer Science (Kigali) | hodcskigali@ulk.ac.rw | +250 788 301 847 | unverified |

## Facts in the dataset that conflict with the brochures / calendar
* **Intakes:** the dataset says *September/October, March and June*. The academic calendar (2026-2027) lists **January, June and September**. No March intake is in the calendar, so the bot answers from the calendar.
* Dataset says admission needs **four passport photos**, a completed form and a *non-refundable* registration fee. The brochure checklist is: equivalence, passport, visa, high-school certificate and the registration fee (45,000 Rwf). The photos are not in the bot (unverified).
* Dataset mentions an **Intensive English Bridging Program** at the Centre of Languages - not in the brochures; not used in answers.
* Dataset says an applicant uses **NESA on Irembo** (secondary certificates) or **HEC** (degrees) for equivalence - not in the bot's sources; not used in answers.
* **Programmes not in the brochures** (6): Bachelor of Management, Bachelor of Rural Development, Bachelor of Sociology, Bachelor of Population Studies, Bachelor of Administrative Sciences, Advanced Diploma (A1) in ICT. Listed in qa_data/programmes_unverified.csv; they are left out: the bot answers as for any programme not in the brochures.
* Hostel answers in the dataset (single / double / four-bed rooms, Wi-Fi, security) are not in the brochures; the bot keeps its website-based hostel answer.

## Questions with an unverified contact detail: 393
(first 15)

* Q401 Does ULK offer a MBA in Finance? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q402 What are the entry requirements for MBA in Finance at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q403 When are classes scheduled for MBA in Finance at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q404 How long does the MBA in Finance take at Université Libre de Kigali? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q405 Does the MBA in Finance at ULK require a dissertation or thesis? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q406 Who do I contact for MBA in Finance admissions at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q407 Can foreign degree holders apply for MBA in Finance at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q408 Are weekend classes available for MBA in Finance at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q409 How do I apply for MBA in Finance at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q410 L'ULK offre-t-elle le programme MBA in Finance ? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q411 Does ULK offer a MBA in Accounting? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q412 What are the entry requirements for MBA in Accounting at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q413 When are classes scheduled for MBA in Accounting at ULK? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q414 How long does the MBA in Accounting take at Université Libre de Kigali? - dir-rcc@ulk.ac.rw; +250 788 304 084
* Q415 Does the MBA in Accounting at ULK require a dissertation or thesis? - dir-rcc@ulk.ac.rw; +250 788 304 084
