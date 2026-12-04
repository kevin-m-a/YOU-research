# 07 Sign-ups and marketing: is CLEAR finding new members, and at what cost?

**Question.** CLEAR reports net adds, not sign-ups. Excluding the 2026 shutdown, how many members does it sign up each year, and what does each one cost in marketing?

**Data.** Active CLEAR+ members and sales and marketing expense from the Company's annual and quarterly reports (member counts as recast in the 2025 annual report). Retention rates and the number of shutdown joiners are our estimates.

**Method.** Sign-ups are net adds plus the members who left. Members who left are the members at the start of the year times one minus retention. The retention rates are from our member model, which is fitted to the retention the Company published until it stopped (net member retention of 91.9%, 86.3% and 81.4% for 2022 to 2024, and gross dollar retention for 2025). Shutdown joiners (95,000 in the fourth quarter of 2025 and 400,000 in the first quarter of 2026) are taken out, and marketing expense is divided by what remains. The third quarter of 2026 uses the quarterly version of the same model.

**Result.**

| | Sign-ups (000s) | Excluding shutdown joiners (000s) | Marketing expense ($M) | Per sign-up |
|---|---:|---:|---:|---:|
| 2022 | 2,340 | 2,340 | 41.7 | $18 |
| 2023 | 2,106 | 2,106 | 43.5 | $21 |
| 2024 | 1,771 | 1,771 | 48.8 | $28 |
| 2025 | 1,866 | 1,771 | 54.4 | $31 |
| 2026E | 2,523 | 2,123 | 70.7 | $33 |
| Q3 2026 | 551 | 551 | 17.7 | $32 |

Excluding shutdown joiners, sign-ups have been between 1.8 million and 2.3 million a year since 2022 and were no higher in 2026 than in 2022, while marketing spend per sign-up rose from $18 to $32 in the third quarter of 2026.

**Limits.** Sign-ups are derived, not reported, so they move with the retention estimate: one point of retention is about 70,000 sign-ups a year. The 400,000 shutdown joiners in early 2026 is a judgment from seasonality; a second method, from the Company's comments on bookings, gives 190,000 to 250,000, which would put 2026 at about 2.3 million. And 2026 includes our estimate for the fourth quarter.

**Files.**
- `data/signups_marketing.csv`: members, net adds, the retention used, shutdown joiners and marketing expense by year.
- `data/q3_2026.csv`: the same for the third quarter of 2026.
- `signups_marketing.py`: the arithmetic.
- `output/marketing_per_sign_up.csv`

**To check.** From the top folder, run `python 07_signups_marketing/signups_marketing.py`. It reads this folder's `data/` and prints the figures above. No packages are needed.
