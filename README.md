# CLEAR Secure (YOU): research data and code

Data work behind our short recommendation on CLEAR Secure (December 2026). Each folder answers one question with data we collected or rebuilt ourselves.

| # | Folder | Question | Result |
|---|---|---|---|
| 1 | [01_search](01_search) | Did interest in cancelling CLEAR+ fall back after the 2026 shutdown the way interest in the product did? | No. Since July 2026, searches for "clear plus" are 12% above a year earlier; searches for "cancel clear membership" are 59% above. |
| 2 | [02_john_wayne](02_john_wayne) | At an airport that publishes monthly use, how does it compare with CLEAR's own forecast? | Lane use averaged 20,193 a month, 57% below CLEAR's forecast and 19% below the benchmark in its license. |
| 3 | [03_san_francisco](03_san_francisco) | How fast is CLEAR growing in one of its oldest markets? | Sales growth fell from 27% in 2023 to 13% in 2024 and 2025. |
| 4 | [04_airport_contracts](04_airport_contracts) | Are airports asking for more when contracts renew? | Five of the seven airport authorities with public before-and-after terms took more, including Nashville (share from 10% to 11.5%) and Minneapolis (minimum from $425,000 to $1.6 million). Orlando and San Jose kept their core terms. |
| 5 | [05_winback_emails](05_winback_emails) | What does CLEAR offer a member who leaves? | Ten offers in three months, from $169 on the day of cancellation to $149 and two free months. |
| 6 | [06_trial_offer](06_trial_offer) | Was CLEAR giving the product away during the 2026 shutdown? | Its website offered new members three months free on March 10 and 13, 2026. |
| 7 | [07_signups_marketing](07_signups_marketing) | Excluding the shutdown, how many members does CLEAR sign up, and at what marketing cost? | 1.8 to 2.3 million a year since 2022, no more in 2026 than in 2022; marketing per sign-up rose from $18 to $32. |

## How to use this repository

**To read the work.** Start with the table above. Each folder's README gives the question, the data, the method and the result on one page, with links to the source documents. Nothing needs to be run.

**To check a number.** Every figure in the Result column comes from the data file in that folder. Five folders have a script that reads the file and prints the figures quoted in the memo; the other two are tables you can read directly. Clone the repository and run a script from the top folder.

```
git clone https://github.com/kevin-m-a/YOU-research.git
cd YOU-research
pip install matplotlib
python 01_search/search_interest.py
```

| Folder | Script | What it prints |
|---|---|---|
| 01_search | `search_interest.py` | July-to-November search interest for each term, 2025 and 2026, and the change |
| 02_john_wayne | `benchmarks.py` | Average monthly verifications against CLEAR's forecast and the license benchmark; sign-ups against their benchmark |
| 03_san_francisco | `sales_growth.py` | Sales and growth by year |
| 04_airport_contracts | none | The table is `data/contract_terms.csv` |
| 05_winback_emails | `offer_timeline.py` | Number of offers, days covered and the lowest price offered |
| 06_trial_offer | none | The pop-up text is `data/march_2026_popup.csv` |
| 07_signups_marketing | `signups_marketing.py` | Sign-ups, sign-ups excluding shutdown joiners and marketing spend per sign-up, by year |

Python 3.11 or later. Each run takes a few seconds and rewrites the folder's `output/` file and chart.

**To check a source.** Each README links the public documents the data was taken from, with the page number where it helps. The airport figures can be read off those documents in a few minutes.

**To update it.** The data files are small and plain. Add the new months or rows to the file in `data/` and run the script again. For the search data, export each term on its own from Google Trends (United States, 2019 to the present) so that the scaling matches.

**What is not here.** Source documents (they are linked), licensed data, the financial model and the memo itself.

## Sources

- Google Trends, United States, monthly, exported November 25, 2026.
- Orange County (John Wayne Airport) staff reports and license documents, 2025 and 2026.
- San Francisco International Airport, Registered Traveler Service Lease request for proposals.
- Airport authority board documents for Nashville, Minneapolis-St. Paul, Washington, San Francisco, San Jose, Fort Lauderdale, Orlando and Baltimore.
- CLEAR Secure annual and quarterly reports (members, retention, sales and marketing expense).
- Marketing emails from CLEAR to one former member.
- CLEAR's website pop-up settings, as saved by the Wayback Machine.

Source documents are linked, not stored here.

Kevin Ma, Columbia Business School, December 2026. For discussion only; not investment advice.
