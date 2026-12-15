# Draft: permission to use NYISO public market data in a research dataset

Written by session 205 (12 October 2026) for Samuel to send himself, from his own address. Nothing here was sent. Fill what stands in brackets first.

Why it is needed: NYISO's legal notice grants no license in the site's content. The ERW holds NYISO's day-ahead and real-time zonal prices, ancillary service prices, zonal load, the interconnection queue and the load queue, and 29 of its public tables rest on them. The notice names nobody to write to: the address has to be chosen by hand (Stakeholder Services is a guess, not from the page).

The sentence (https://www.nyiso.com/legal-notice, read 2026-10-12 at 09:53 UTC): "Access to this Web site does not confer any license or ownership interest in either the form or content of the Web site, including any confidential or proprietary information or intellectual property of any kind or nature, and the NYISO hereby expressly reserves such rights and property in its entirety."

---

**To:** NYISO Stakeholder Services

**Subject:** Permission to use NYISO public market data in a research dataset

Hello,

I am Samuel [surname], [role and affiliation]. I run the Energy Research Warehouse (ERW), an open record of the US energy system: prices, flows, projects and policy, each number traced to its source. The code and the documentation are public at github.com/SamuelEnrique/erw.

What we hold of yours: your public day-ahead and real-time zonal prices, ancillary service prices, zonal load and the interconnection queue, as posted on nyiso.com.

What I am asking for:

- Read those public reports by script, once a day, at a rate you set.
- Publish figures we compute from them (averages, spreads, monthly totals, charts), with attribution to NYISO.
- Keep a copy of each file so that none is requested twice.

What we offer:

- Attribution to NYISO beside every figure, in the words you prefer.
- A link to your own page for every series, so a reader goes to you for the data itself.
- No redistribution of your raw files or tables. We publish what we compute from them.
- Any request rate, time of day or file route you set. If you would rather we used a bulk file or an API key, we will.

Your legal notice says access confers no license, so I am asking before going further. If the answer is no, we will stop the requests and take NYISO out of the public tables.

Thank you.

Samuel [surname]
[role, affiliation, postal address]
[your address]

---

## Draft of 14 December 2026 (chain 910): permission to show figures derived from NYISO's public market data, whether a license or a membership is needed, and its price

Written by chain 910, session 23005, for the owner to send himself if he chooses. The counts are printed by `runs/c910/license_holdings.py` (its output: `docs/state/c910/license_holdings.txt`); the pages read today are in `docs/state/c910/license_requests.md`.

- **Held today:** 35 tables are "license needed" since 2026-10-21, with no permission recorded in any row (`license_status.csv` as committed on 5 December 2026; rows from `coverage.csv` as committed on 11 December 2026). 7 are NYISO's own, 1,202,476 rows: `nyiso_zone_load_hourly` 762,388, `nyiso_as_prices` 293,376, `nyiso_rtm_zone_prices` 105,644, `nyiso_dam_zone_prices` 28,259, `nyiso_dam_cleared_energy` 10,921, `nyiso_interconnection_queue` 1,814, `nyiso_load_queue` 74. In 2 more NYISO is the only publisher that asks: `iso_zone_prices_history` 1,677,533 rows and `battery_stack_review_monthly` 3,744. The other 26 are shared with other grids or outlets (named in the output file, lines H7; the 35 whole tables hold 4,813,677 rows, other publishers' rows included). 5 more tables that name NYISO are internal: `iso_all_capacity_prices` 692 rows, `large_load_waits` 2,745, `large_load_document_verdicts` 427, `large_load_wait_summary` 138 and `news_stories` 34,801.
- **Shown:** a held table is drawn as the words "license needed" in place of its numbers (`site/lib/license.ts`; `docs/licenses.md`, "Settled by a ruling"). The ERW still reads NYISO's reports: the daily run (`nyiso`, last run 2026-12-11T14:34:26Z) and the 15-minute workflow (`.github/workflows/latest-prices.yml`, `warehouse/connectors/latest_prices.py`).
- **The sentence, as read today** (https://www.nyiso.com/legal-notice, 2026-12-14 at 11:29 UTC; found on the page by code): "Access to this Web site does not confer any license or ownership interest in either the form or content of the Web site, including any confidential or proprietary information or intellectual property of any kind or nature, and the NYISO hereby expressly reserves such rights and property in its entirety." The next sentence still forbids republishing "any image or video on this website as a stand-alone file"; data are not named.
- **Changed since the draft of 12 October:** on NYISO's page, nothing (the sentence stands; the robots file of www.nyiso.com is the same 179 bytes as on 13 November and allows the pages read). In the ERW: that draft counts 29 public tables resting on NYISO's data; the register holds 35 as "license needed". The addressee: that draft calls Stakeholder Services "a guess, not from the page"; NYISO's support page, read today, names it as its customer support, so it is now a contact from NYISO's own page, though a general one. A later letter stands in `docs/reviews/licenses/nyiso-permission-letter.md` (13 November); this section leaves it as it is.
- **The contact:** the page names no contact for permission. The legal notice names none at all; the contact page (https://www.nyiso.com/contact-us, 14 December 2026) names 10 Krey Boulevard, Rensselaer, NY 12144, the main switchboard 518.356.6000, and media_relations@nyiso.com for media and for community and government affairs inquiries. The nearest general contact that NYISO's own page names: "Customer Support. We're here to help. Email or call 518.356.6060", where "Email" links to stakeholder_services@nyiso.com, on a page described as "The Stakeholder Services department is available to provide customer service 24 hours a day, 7 days a week, 365 days a year" (https://www.nyiso.com/support, 14 December 2026).
- **Before sending, check the letter's last line against the record.** It speaks of the ERW's pages only. `docs/reviews/held-public-2026-11-30.md` found the held tables readable in the live set with the public key on 30 November (its section 4; closing it "is a person's act"; not checked today), and eight years of NYISO's hourly zone prices in page files of the public repository, which chain 795 emptied the same day (commit `c87c954b6`; the earlier versions are in the repository's history). The Roundups of weeks 39 to 45 printed NYISO's figures and were e-mailed (`docs/reviews/rulings-defaults-2026-11-17.md`, line 432).

**To:** NYISO Customer Support (Stakeholder Services), stakeholder_services@nyiso.com; by post, NYISO, 10 Krey Boulevard, Rensselaer, NY 12144

**Subject:** Permission to show figures derived from NYISO's public market data in an open research record

Hello,

I am [name], [role and affiliation]. I work on the Energy Research Warehouse (ERW), a citable record of the US energy system, built as a Stanford independent study. It is an open research project and sells nothing. Its code is public at [repository address].

From your public reports the ERW holds day-ahead and real-time zonal prices, ancillary service prices, zonal load, day-ahead cleared energy, the interconnection queue and the load queue (7 tables, 1,202,476 rows).

Your legal notice says that access "does not confer any license or ownership interest in either the form or content of the Web site", and names nobody to ask. Please pass this to whoever decides. I ask:

- May a non-commercial, open research record show figures derived from your public data (averages, spreads, comparisons between grids, charts), with NYISO named as the source?
- Does that need a license or a membership, and at what price?
- Which request rate or route do you prefer? Today a script reads your reports once a day, and the newest real-time price every 15 minutes.

The ERW offers: attribution in your words; a link to your page beside every series; no redistribution of your raw files, if you prefer; any rate limit you set.

Until you answer, the ERW's pages show none of NYISO's figures: each reads "license needed".

Thank you,

[name]
[role and affiliation]
[address]

Not sent. The earlier draft above stands as written on its date.
