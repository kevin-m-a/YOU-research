# 03 San Francisco: growth in one of CLEAR's oldest markets

**Question.** How fast is CLEAR growing in a market where it has operated for many years?

**Data.** San Francisco International Airport published its registered traveler concessionaire's sales in Appendix C, page 2 of its April 2026 request for proposals for the Registered Traveler Service Lease (PDF page 156). The concessionaire is Alclear, CLEAR's operating company. The airport notes that it does not warrant the figures.

The appendix does not define "sales". We read it as the gross revenue on which CLEAR pays the airport rent, for two reasons:

- The lease defines that revenue as enrollment and renewal fees from members who enroll "in person at the Airport or at such other non-airport locations" in nine named Bay Area counties, plus renewals from members "previously classified as San Francisco International Airport enrollees", plus other revenue from CLEAR's operations at the airport (draft lease in the request for proposals, section 4.1(a), PDF pages 68-69; the 2018 lease has the same wording). A member who enrolls at another airport, including Oakland or San Jose, is outside that wording.
- The rent CLEAR paid matches. The airport's 2026 bond statement shows concession revenue from Alclear of $4,024,000, $4,729,000 and $5,435,000 in the fiscal years to June 2023, 2024 and 2025 (PDF page 99). At the 2018 lease's 12.5% of gross revenue, that implies sales of $32.2 million, $37.8 million and $43.5 million. Averaging the two calendar years each fiscal year covers gives $32.3 million, $38.6 million and $43.6 million from the appendix.

- [SFO Registered Traveler Service Lease](https://www.flysfo.com/registered-traveler-service-lease) (request for proposals, April 2026)
- [Series 2026CDE official statement](https://www.flysfo.com/sites/default/files/2026-06/Series%202026CDE%20OS.pdf) (top ten sources of concession revenue, PDF page 99)
- [Airport Commission minutes, November 3, 2026](https://www.flysfo.com/sites/default/files/2026-11/m110326.pdf) (page 12)

**Method.** Year-on-year growth in the published sales. The table gives 2019 and then 2022 to 2025, so growth is shown from 2023.

**Result.**

| Calendar year | Sales | Growth |
|---|---:|---:|
| 2019 | $21,768,725 | |
| 2022 | $28,445,502 | |
| 2023 | $36,234,782 | +27.4% |
| 2024 | $40,917,028 | +12.9% |
| 2025 | $46,369,198 | +13.3% |

Growth halved in 2024 and did not recover in 2025.

**Limits.** Sales were still growing, and the figures include price increases and renewals, so they are not a count of members or of lane use. They can also include revenue other than CLEAR+ fees: at the November 2026 commission meeting the airport's revenue director said gross sales were rising "potentially driven by the addition of services such as TSA PreCheck". At the same meeting she put current sales at "slightly above $42 million", which we cannot reconcile with the $46.4 million shown for 2025. The series ends before the 2026 shutdown.

**Files.**
- `data/sfo_alclear_sales.csv`
- `sales_growth.py`: the growth rates and the chart.
- `output/sfo_sales_growth.csv`
- `chart_sfo_sales.png`: Exhibit 4 in the memo.

**To check.** From the top folder, run `python 03_san_francisco/sales_growth.py`. It reads this folder's `data/` and prints the figures above.
