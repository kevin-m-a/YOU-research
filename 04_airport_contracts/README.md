# 04 Airport contracts: terms at renewal

**Question.** CLEAR rents its lanes from airports. Are airports asking for more when the contracts renew?

**Data.** Contract terms from the public board documents of airport authorities that have renewed or signed since 2023. We searched the public records of the airports where CLEAR+ operates and kept the ones where both the old and the new terms could be read from the documents. Every figure below was checked against the page cited.

- Nashville: [Finance Committee packet, July 9, 2025](https://flynashville.com/wp-content/uploads/2025/07/Finance-Packet-July-9-2025.pdf) (pages 20-21) and [packet of August 6, 2025](https://flynashville.com/wp-content/uploads/2025/08/Finance-Packet-August-6-2025.pdf) (page 3)
- Minneapolis-St. Paul: [December 2020 staff memorandum](https://metroairports.granicus.com/MetaViewer.php?clip_id=1995&meta_id=65536&view_id=4) (page 2) and [October 2025 renewal memorandum](https://metroairports.granicus.com/MetaViewer.php?clip_id=2493&meta_id=117810&view_id=4) (page 1)
- Washington (Reagan National and Dulles): [June 2021 board paper](https://www.mwaa.com/sites/mwaa.com/files/legacyfiles/BOD/2021-06/tab_6_recommendaton_to_award_a_sole_source_contract_for_management_and_operation_of_a_registered_traveler_program_at_ronald_reagan_washington_national_and_washington_dulles_international_airports.pdf) (pages 6-7) and [Resolution 26-7](https://www.mwaa.com/sites/mwaa.com/files/Reslution%2026-7.pdf)
- Fort Lauderdale: [2023 agreement](https://broward.legistar1.com/broward/attachments/6b32031b-00f3-4bb2-b596-1af8a8e322db.pdf) (PDF page 16)
- San Francisco: [Airport Commission minutes, November 3, 2026](https://www.flysfo.com/sites/default/files/2026-11/m110326.pdf) (page 12), the [request for proposals of April 2026](https://www.flysfo.com/registered-traveler-service-lease) (PDF page 6) and the [Series 2026CDE official statement](https://www.flysfo.com/sites/default/files/2026-06/Series%202026CDE%20OS.pdf) (PDF page 99, note 8). The commission awarded the new lease to CLEAR's operating company on November 3, 2026; it still needs approval by the Board of Supervisors.
- John Wayne: [second amendment, September 2026](https://ocagendaext.oc.gov/ExtDocViewer/fb282fe5-6996-4a9c-918d-a0daa8a77c92) (pages 4 and 6)
- San Jose: [City Council action request, file 25-1099, October 21, 2025](https://sanjose.legistar.com/View.ashx?GUID=B2D6C5AF-687A-4A92-9C33-2A6E42E34A75&ID=14849983&M=F)
- Orlando: [board minutes, July 16, 2025](https://assets.ctfassets.net/qiecpoxp4bka/4jyOzTcuE6GuQ6yILGF9wN/ef0e72a9de476187da730e11a1115f92/Board_Meeting_Minutes_20250716.pdf) (page 3)
- Baltimore: [Maryland Board of Public Works agenda, April 2, 2025](https://msa.maryland.gov/megafile/msa/speccol/sc5300/sc5339/000113/027400/027451/20250541e.pdf) (PDF page 62)

**Method.** For each airport, record the term that changed, its value before and after, and the document and page.

**Result.**

| Airport | Effective | Term | Prior contract | New contract | Economics for CLEAR |
|---|---|---|---|---|---|
| Nashville | Aug 2025 | Share of catchment revenue | 10.0% (years 3-5) | 11.5% (12.5% if the checkpoint layout changes) | Worsening |
| Nashville | Aug 2025 | Annual minimum | $452,066 (year 5) | $550,000, then the greater of the prior minimum or 85% of gross receipts | Worsening |
| Minneapolis-St. Paul | Jan 2026 | Annual minimum | $425,000 | $1,600,000 | Worsening |
| Washington | 2026 | First-year minimum | $1,330,000 | $4,100,144 | Worsening |
| John Wayne | Sep 2026 | Monthly minimum | None | $18,750 | Worsening |
| San Francisco | Nov 2026 (awarded) | Annual minimum | $1,800,000 (fiscal 2024-25) | $5,000,000 | Worsening |
| San Francisco | Nov 2026 (awarded) | Share of gross revenue | 12.5% | 12.5% up to $40 million, 15% above | Worsening |
| Orlando | Sep 2025 | Share of gross receipts | 12.5% | 12.5%, renewed to 2030 on the existing terms | Same |
| San Jose | Oct 2025 | Share of gross revenue | 12% | 12% (TSA PreCheck fee raised from 10% to 12%) | Same |

Of the seven airport authorities where both the old and the new terms are public, five took more at renewal and two kept the core terms. This is the memo's Exhibit 5. Baltimore (a fixed $1,000,000 minimum against 11% of catchment revenue, May 2025) and Fort Lauderdale (2023) are in the data file but are not classified, because only their current terms are public.

**Limits.**

- A higher minimum is not higher expense where the percentage fee already exceeds it.
- Washington's rule for later years (the greater of 85% of prior-year fees or 103% of the prior minimum) is the same in the 2021 and 2026 contracts. Only the starting minimum changed, and the 2021 contract also had a per-verification fee of $1.00 to $1.75 that the 2026 resolution does not repeat. The two are not a like-for-like cost comparison.
- Nashville's old minimum already reset each year to 80% of the prior year's gross revenue.
- San Francisco's change is small in dollars. At 2025 sales of $46.4 million the old 12.5% rate is about $5.8 million and the new terms about $6.0 million, and the new $5 million minimum is below what CLEAR already pays. The lease was awarded on November 3, 2026 and still needs approval by the Board of Supervisors. San Jose's increase applies only to TSA PreCheck enrollments.

**Files.**
- `data/contract_terms.csv`: every term, with our classification, the document, page and link for each row. It also has Fort Lauderdale, whose 2023 agreement set a minimum that can only rise, and Baltimore.

**To check.** Open `data/contract_terms.csv` and compare each row with the page cited in its `document` column.
