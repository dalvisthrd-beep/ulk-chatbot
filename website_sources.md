# Facts taken from https://ulk.ac.rw (read 5 Dec 2026)

Pages were read one by one; some are cached copies of the site (dates Oct-Dec 2026). Only what the pages state was used.

## A. Added to the chatbot (5 languages: EN, FR, RW, SW, AR)

| # | Fact | Source page | Where it is classified (intent / file) |
|---|------|-------------|----------------------------------------|
| 1 | PhD in Business Administration: specialisations (Accounting, Finance, Management), 4 years, weekend, Kigali, English, tuition 12,000,000 RWF, application fee 100,000 RWF (non-refundable), requirements, process | /phd-programmes/ | new intent `phd_programme` (kb_intents.py, lang_*.py) |
| 2 | Social pages: Facebook, Twitter/X, YouTube, Flickr | /contact-us/ | new intent `social_media` |
| 3 | Helpdesk (support.ulk.ac.rw), e-library resources, digital library (Library Genesis, Perlego), digital repository, publications, scientific journal | home menu, /library/ | new intent `online_resources` |
| 4 | Office of Student Affairs helps with visas; introduction week (campus tour, departments, meeting continuing students); admission needs Ministry requirements / equivalence | /international-students/ | new intent `intl_students` |
| 5 | 211 teaching staff, 2,882 students with financial support, 1,326 computers (+ founded 1996, 42,958 graduates already known) | home page, /phd-programmes/ | new intent `ulk_facts` |
| 6 | Hostels: Gisenyi has hostels (monthly fee covers water, electricity, wireless internet, meals; amount not published); Kigali has none yet, a university team helps international students find housing | /international-students/ | updated answer of intent `hostels` (replaces "has hostels, no details") |
| 7 | Extra registration documents: notarized photocopy of certificate, registration form, 4 passport photos, copy of ID, proof of payment; late registration = written request to the Admissions Committee within 15 days after the registration period | /admission-requirements/ | added to intent `registration_documents` (your own 5-item list stays first) |
| 8 | Extra e-mails: dakigali@ulk.ac.rw (admission Kigali), dvca-gisenyi@ulk.ac.rw (Gisenyi) | /contact-us/ | handler `contact_answer` in bot.py (shown next to the brochure e-mails) |

## B. Already in the bot (not duplicated)
Founded 1996; 42,958 graduates; phone numbers; P.O. Box 2280; 3-year bachelor; master's programmes list (Day/Evening/Weekend, 2 years); master's requirements (Bachelor Honours, English, first instalment, yearly renewal); SchoolGear, e-learning and attendance links; 2026-2027 academic calendar.

## C. Not added - please decide
- **Examination results link** http://mis.ulk.ac.rw/Login.aspx (site menu) - you told me marks are on SchoolGear, so I kept SchoolGear. Tell me if MIS should be added.
- **Graduation statistics page says "more than 41,415"** while the home page says 42,958 - the site disagrees with itself; I kept 42,958.
- **Fee amounts** (Fees Structure page) and **Academic/Internal Regulations** are PDFs I cannot read here - send them if you want them in the bot.
- **News items** (hackathon, UNHCR visit, commemorations) - time-sensitive, left out.
- **Sports, On-campus life, Departments pages** - contain no facts (menu only). **Library page** - no numbers or hours; only "electronic access to catalogues" and that students of other institutions are served.
- **Not yet read**: Policies, Short courses, CPA/CAT, the four school pages, per-programme pages, vacancy announcements, testimonials, staff pages.
- Google Plus link on the contact page is discontinued - not used.
