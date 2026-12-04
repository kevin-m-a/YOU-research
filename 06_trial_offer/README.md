# 06 Trial offer: three months free during the 2026 shutdown

**Question.** CLEAR counts members on a free trial as active members. Was it offering free trials while security lines were at their worst?

**Data.** The settings file for the pop-up on CLEAR's website, as saved by the Wayback Machine on March 10 and March 13, 2026, during the Department of Homeland Security shutdown. The two capture addresses are in `data/archive_captures.csv`.

**Method.** Read the text and link fields that were switched on in the saved settings.

**Result.** Both captures show the same pop-up:

- "Spring Break travel is here. Try CLEAR+ for 3 months free."
- "Join our email list to get this limited time offer—exclusive to new Members."
- A "Claim Offer" button linking to CLEAR's enrollment page with offer code PRODGSB261.

The pop-up was not in the captures of February 20 or March 20, 2026. This shows the offer was advertised. It does not show how many people took it.

**Files.**
- `data/march_2026_popup.csv`: the fields that were switched on.
- `data/archive_captures.csv`: the two Wayback Machine captures.

**To check.** Open either address in `data/archive_captures.csv`; the saved settings file contains the text quoted above.
