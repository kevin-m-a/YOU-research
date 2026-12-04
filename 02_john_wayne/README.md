# 02 John Wayne Airport: lane use against CLEAR's forecast

**Question.** CLEAR no longer reports how often members use it. At an airport that publishes monthly use, how does it compare with what CLEAR projected and with the minimum in its license?

**Data.** Orange County, California runs John Wayne Airport (SNA) and publishes CLEAR's monthly new enrollments and verifications in its staff reports. CLEAR opened there on September 24, 2025. The table covers September 2025 to May 2026; September is a partial month and is left out. The 2025 license sets monthly benchmarks of 300 enrollments and 25,000 verifications.

- [License and proposal, June 2025](https://files.ocair.com/media/2025-05/Approve%20Biometric%20Verification%20Services%20License%20with%20AlClear%2C%20LLC.pdf?VersionId=G1oaio63Q664vf.E44jVTT8r_1.JYWrP) (benchmarks on PDF page 24)
- [Staff report, September 15, 2026](https://ocagendaext.oc.gov/ExtDocViewer/71d08414-5dc2-4e3a-8d3e-7da1bd9d139f) (monthly table on PDF page 3)
- [Staff report, August 25, 2026](https://ocagendaext.oc.gov/ExtDocViewer/82da4159-880e-4fde-a9b3-56f58d444cd3) (the same table)

**Method.** Average monthly verifications over the eight full months and compare them with CLEAR's forecast (560,000 in twelve months, or 46,667 a month) and with the license benchmark of 25,000 a month. Sign-ups are compared with their benchmark of 300 a month.

**Result.**

| October 2025 to May 2026 | Monthly average | Compared with | Difference |
|---|---:|---:|---:|
| Verifications | 20,193 | 46,667 (CLEAR's forecast) | -57% |
| Verifications | 20,193 | 25,000 (license benchmark) | -19% |
| New enrollments | 864 | 300 (license benchmark) | 2.9x |

The forecast is in the county staff report in the June 2025 license package: "Clear projects it will process 560,000 unique member verifications in a 12-month period" (PDF page 2). The best month, May 2026, annualizes to 51% below it. Verifications were also below the license benchmark in all eight months. The memo's Exhibit 3 shows monthly verifications against the forecast.

**Limits.** It is one airport in its first eight months, and use was rising: verifications went from 19,750 in October to 22,822 in May. The forecast was part of CLEAR's proposal to win the license, and it is measured against the whole airport while CLEAR operates in one terminal. Sign-ups ran well above their benchmark, so the finding is about use per member, not about demand to join; it does not measure renewals. The county renewed the license for two years in September 2026 and described the pilot as a success.

**Files.**
- `data/sna_monthly.csv`: the county's monthly table.
- `benchmarks.py`: the averages, the comparison with the forecast and the chart.
- `output/share_of_benchmark.csv`: each month as a share of the license benchmarks and of the forecast.
- `chart_john_wayne.png`: Exhibit 3 in the memo.

**To check.** From the top folder, run `python 02_john_wayne/benchmarks.py`. It reads this folder's `data/` and prints the figures above.
