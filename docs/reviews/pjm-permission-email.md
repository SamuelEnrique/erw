# Draft: a non-member asking to publish figures derived from PJM public data

Written by session 205 (12 October 2026) for Samuel to send himself, from his own address. Nothing here was sent. Fill what stands in brackets first.

Why it is needed: The Data Miner 2 agreement lets members republish data and prohibits non-members from doing so. The ERW holds PJM's capacity auction prices, internal, and asks PJM for nothing today (the chain's rule: no PJM data request). The page names no person; Member Relations is a guess, not from the page. The price of membership is not on the page read.

The sentence (https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.ashx, read 2026-10-12 at 09:55 UTC): "Permitted Use. Subject to Section 2 below, you may use the Data and the Tools for your internal business use or commercial purposes, including publishing and making derivatives of the Data, Members may republish data, however non-members are specifically prohibited from republishing data."

---

**To:** PJM Member Relations

**Subject:** A non-member asking to publish figures derived from PJM public data

Hello,

I am Samuel [surname], [role and affiliation]. I run the Energy Research Warehouse (ERW), an open record of the US energy system: prices, flows, projects and policy, each number traced to its source. The code and the documentation are public at github.com/SamuelEnrique/erw.

What we hold of yours: the clearing prices of your capacity auctions, from the public results you post. We hold them internally and publish none of them.

What I am asking for:

- Tell me whether a non-member may publish figures derived from your public data (averages, comparisons with other regions, charts), with attribution, without republishing the data.
- If that needs a membership or a redistribution license, tell me which, and what it costs.
- If it is allowed: read your public data by script within your limit of six requests a minute for non-members.

What we offer:

- Attribution to PJM beside every figure, in the words you prefer.
- A link to your own page for every series, so a reader goes to you for the data itself.
- No redistribution of your raw files or tables. We publish what we compute from them.
- Any request rate, time of day or file route you set. If you would rather we used a bulk file or an API key, we will.

Your terms prohibit a non-member from republishing data, so we publish nothing of PJM's and request nothing until you answer.

Thank you.

Samuel [surname]
[role, affiliation, postal address]
[your address]

---

## Draft of 14 December 2026 (chain 910): whether a non-member research project may show figures derived from PJM's public capacity auction results, and what a license or a membership costs

Written by chain 910, session 23005, for the owner to send himself if he chooses. The counts are printed by `runs/c910/license_holdings.py` (its output: `docs/state/c910/license_holdings.txt`); the pages read today are in `docs/state/c910/license_requests.md`.

- **Held today:** 2 tables, both internal (`coverage.csv` as committed on 11 December 2026; `license_tables.csv`, 5 December 2026). `pjm_rpm_capacity_prices`: 234 rows, last run 2026-12-11T15:00:19Z. `iso_all_capacity_prices`: 692 rows for four grids; the register does not split PJM's share (the letter of 13 November counted 234). No row of `license_status.csv` names PJM.
- **Shown:** nothing, both tables are internal. The daily run still requests one PJM file, the RPM clearing price workbook on www.pjm.com (`warehouse/run_daily.sh`, the step `capacity_prices`; `warehouse/connectors/capacity_prices.py`). The draft of 12 October says "we publish nothing of PJM's and request nothing until you answer"; the second half does not match the register, so the letter below states the daily read instead.
- **The sentence, as read today** (https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.ashx, 2026-12-14 at 11:29 UTC; 104,439 bytes, the same file as reads 15 and 1702 by its sha256): "Permitted Use. Subject to Section 2 below, you may use the Data and the Tools for your internal business use or commercial purposes, including publishing and making derivatives of the Data, Members may republish data, however non-members are specifically prohibited from republishing data." PJM's legal page (https://www.pjm.com/m/About-PJM/Legal, 11:30 UTC) adds: "Access to this website does not confer any license or ownership interest in either the form or content of the website".
- **Changed since the draft of 12 October:** the sentence, nothing. The legal page has moved: https://www.pjm.com/about-pjm/legal (read 1701, 13 November) answers "Page Not Found" today, and the page stands at https://www.pjm.com/m/About-PJM/Legal. The addressee: that draft's "Member Relations" was a guess; the legal page names the General Counsel (first recorded on 13 November in `docs/reviews/licenses/pjm-permission-letter.md`, a later letter that this section leaves as it is).
- **The contact:** no page read names a contact for permission or for data licensing. The nearest that PJM's own page names is general: "Any and all inquiries regarding this disclaimer should be addressed to: General Counsel, PJM Interconnection, 2750 Monroe Blvd., Audubon, PA 19403" (https://www.pjm.com/m/About-PJM/Legal, 14 December 2026; the disclaimer holds the no-license sentence; no e-mail address is printed for that office). For the membership question only, PJM's contact directory (https://www.pjm.com/m/About-PJM/Communications/Contact-Us, 14 December 2026) names "Membership | membershipforms@pjm.com", "to ask questions specific to the PJM membership process or about becoming a PJM member", and Member Services, custsvc@pjm.com, (610) 666-8980 or (866) 400-8980.
- **The price:** not read today (the membership page is outside the pages this chain allowed for PJM). The record of 13 November (read 1707, `docs/licenses_costs.md`): associate member USD 2,500 a year, voting member USD 5,000 a year. Whether an associate member counts as a "Member" for republishing is not stated on any page read; the letter asks.

**To:** General Counsel, PJM Interconnection, 2750 Monroe Blvd., Audubon, PA 19403 (by post; a copy of the membership question may go to membershipforms@pjm.com)

**Subject:** A non-member research project asking whether it may show figures derived from PJM's public capacity auction results

Hello,

I am [name], [role and affiliation]. I work on the Energy Research Warehouse (ERW), a citable record of the US energy system, built as a Stanford independent study. It is an open research project and sells nothing. Its code is public at [repository address].

The ERW holds one PJM series: the Base Residual Auction clearing prices by LDA, from the RPM clearing price summary workbook on pjm.com (234 values, delivery years from 2007/08). It is kept internal.

Your Data Miner 2 terms say "non-members are specifically prohibited from republishing data", and your legal page says that access to the website confers no license. The ERW is not a member. So I ask:

- May a non-commercial, open research record show figures derived from PJM's public data (these prices, averages, comparisons with other regions, charts), with PJM named as the source?
- If that needs a license or a membership: which one, and at what price? Would Associate Member status be enough?
- Which request rate or route do you prefer? Today the ERW reads that one workbook once a day.

The ERW offers: attribution in your words; a link to PJM's page beside every series; no redistribution of your raw files, if you prefer; any rate limit you set.

Nothing of PJM's is shown until you answer.

Thank you,

[name]
[role and affiliation]
[address]

Not sent. The earlier draft above stands as written on its date.
