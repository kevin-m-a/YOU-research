# 01 Search: interest in the product vs. interest in cancelling it

**Question.** Two government shutdowns lengthened airport security lines in late 2025 and early 2026, and CLEAR+ sign-ups jumped. Did interest in cancelling fall back afterwards the way interest in the product did?

**Data.** Google Trends, United States, monthly, January 2019 to November 2026, for two search terms: "clear plus" and "cancel clear membership". Each term was exported on its own on November 25, 2026, so Google scales each to its own peak month (= 100). Google Trends is built from a sample of searches, so an export made on another day will differ by a point or two; the files here are the ones the memo used.

**Method.** Levels cannot be compared across terms, so each term is shown as a multiple of its own 2024 average and the two are compared on growth. The July-to-November average of each term is compared with the same months a year earlier.

**Result.**

| July to November average | "clear plus" | "cancel clear membership" |
|---|---:|---:|
| 2025 (Google index) | 11.6 | 56.6 |
| 2026 (Google index) | 13.0 | 90.0 |
| Change | +12% | +59% |
| November 2026, multiple of 2024 average | 1.4x | 2.7x |

The two terms moved together from 2023 through 2025. "clear plus" peaked at 11.3x its 2024 average in April 2026 and was back near its earlier level by July. "cancel clear membership" peaked in June 2026 and has stayed close to that level since. 

**Limits.** Search interest is not cancellations, and CLEAR had about 14% more members to search than a year earlier.

**Files.**
- `data/google_trends_monthly.csv`: the two exports side by side.
- `search_interest.py`: the averages, the rebasing and the chart.
- `output/search_index_2024_100.csv`: each term with its 2024 average set to 100; divide by 100 for the multiples in the chart.
- `chart_search_interest.png`: Exhibit 2 in the memo.

**To check.** From the top folder, run `python 01_search/search_interest.py`. It reads this folder's `data/` and prints the figures above.
