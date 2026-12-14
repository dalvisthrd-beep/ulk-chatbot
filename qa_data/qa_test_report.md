# Q&A dataset test: 1012/1015 = 99.7%

| type | lang | correct | total |
|---|---|---|---|
| applicant_country | en | 33 | 33 |
| hostel | en | 6 | 6 |
| intake | en | 56 | 56 |
| office_info | en | 40 | 40 |
| office_info | fr | 20 | 20 |
| policy_topic | en | 259 | 260 |
| policy_topic | fr | 140 | 140 |
| programme | en | 342 | 344 |
| programme | fr | 116 | 116 |

## Failures (3)

* Q391 [programme] Can international students apply for Advanced Diploma (A1) in Land Surveying at ULK? -> expected ['intl_students'], got **prog_nodata** (0.43)
* Q551 [programme] Does ULK offer a PhD in Business Administration? -> expected ['prog_info'], got **phd_programme** (0.7)
* Q1146 [policy_topic] Who handles student guild (AGEULK) and sports clubs at ULK? -> expected ['office_policy'], got **not_in_brochure** (0.48)
