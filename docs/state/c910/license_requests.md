# Chain 910, part D: the license requests to PJM, ISO-NE and NYISO

Energy Research Warehouse (ERW), chain 910, session 23005, 14 December 2026, the old laptop. Drafts only. **Nothing was sent to anyone:** no e-mail, no form, no message. No model call. Nothing was committed or pushed.

## In short

- **Three drafts, each appended** under "## Draft of 14 December 2026 (chain 910)" at the end of `docs/reviews/pjm-permission-email.md`, `docs/reviews/isone-permission-email.md` and `docs/reviews/nyiso-permission-email.md`. The earlier text of each file stands untouched.
- **All three sentences still stand,** read today on each publisher's own page and looked for by code.
- **The contacts,** each from the publisher's own page today: ISO-NE names info@iso-ne.com for permission (for a graph, chart or image); PJM and NYISO name no contact for permission, so each draft gives the nearest general contact the page names, marked as that.
- **Held, by the registers:** PJM 2 tables, both internal; ISO-NE 30 tables "license needed" and 7 internal; NYISO 35 tables "license needed" and 5 internal. No permission is recorded in any row.
- **Earlier sending:** no file records any letter to these three as sent, or any answer.
- **Robots and terms stopped nothing today.** No host names an agent to refuse; no page asked is disallowed.

## The pages read today

One request an address, no second try, no login, no cookie, no form, no data file, no API. The client name is the chain's reader's, "Mozilla/5.0 (compatible; research reader)" (`runs/c910/fetch.sh`): no name, address or detail of the ERW's owner in any request. A redirect was followed (curl `-L`). Times are UTC, 14 December 2026. No request to misoenergy.org.

| Host | robots.txt (address, what it says, time) | Page asked | Answer | What was read |
|---|---|---|---|---|
| www.pjm.com | https://www.pjm.com/robots.txt, 11:29:00, HTTP 200, 352 bytes, the same bytes as read 1700 of 13 November. `User-agent: *` only, 12 Disallow lines (`/xsl/`, `/temp/`, `/sitecore`, `/Sitecore`, `/App_Data/`, `/App_config/`, `/App_Browsers/`, `/sitecore_files/`, `/Calendar Events/`, `/Calendar-Events/`, `/sitecore modules/`, `/PJMWebToolsAdmin/`). No agent named; no page asked is covered | https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.ashx, 11:29:29 | HTTP 200, application/pdf, 104,439 bytes, the same file as reads 15 and 1702 (sha256 `46f98056...6f45`) | The Data Miner 2 terms. Section 1, the sentence, on the page. Section 2: six requests a minute for non-members. Section 5 names "Member or Associate Member status". No contact is named |
| www.pjm.com | as above | https://www.pjm.com/about-pjm/legal (the address of read 1701), 11:29:32 | HTTP 200 after a redirect to https://www.pjm.com/not-found, 25,829 bytes | "Page Not Found". The address of 13 November no longer holds the legal page |
| www.pjm.com | as above | https://www.pjm.com/about-pjm/legal.aspx (the address the site's footer and the Data Miner 2 terms give), 11:30:31 | HTTP 200 after a redirect to https://www.pjm.com/m/About-PJM/Legal, 74,776 bytes | "Access to this website does not confer any license or ownership interest in either the form or content of the website"; "Any and all inquiries regarding this disclaimer should be addressed to: General Counsel, PJM Interconnection, 2750 Monroe Blvd., Audubon, PA 19403" |
| www.pjm.com | as above | https://www.pjm.com/m/About-PJM/Communications/Contact-Us, 11:30:34 | HTTP 200, 91,992 bytes | The contact directory: "Email Member Services or call (610) 666-8980 or (866) 400-8980" (the link is custsvc@pjm.com); the entry "Membership", membershipforms@pjm.com, "to ask questions specific to the PJM membership process or about becoming a PJM member". No entry for permission, licensing or republishing |
| www.iso-ne.com | https://www.iso-ne.com/robots.txt, 11:29:03, HTTP 404 (the site's "Page Not Found" page, 62,748 bytes): no robots file, as on 13 November (read 1657). By the rule of `scripts/license_confirm.py`, no robots file refuses nobody | https://www.iso-ne.com/legal-privacy, 11:29:35 | HTTP 200, 68,268 bytes | Both parts of the sentence, on the page. "To request permission to use a graph, chart, or other image on this website, please email info@iso-ne.com" (printed with a non-breaking hyphen; the link is `mailto:info@iso-ne.com`). The throttling policy: "e-mail Participant Support & Solutions or call (413) 540-4220" |
| www.iso-ne.com | as above | https://www.iso-ne.com/about/contact, 11:30:37 | HTTP 200, 64,748 bytes | "Questions? Contact Participant Support and Solutions at (413) 540-4220 or AskISO@iso-ne.com." No entry for permission or data licensing |
| www.nyiso.com | https://www.nyiso.com/robots.txt, 11:29:06, HTTP 200, 179 bytes, the same bytes as read 1655 of 13 November. `User-agent: *` only: `Disallow: */search`, `/o/`, `/group/`, `/content-not-found/`, `/public/`, `/viewassets`. No agent named; no page asked is covered | https://www.nyiso.com/legal-notice, 11:29:42 | HTTP 200, 149,471 bytes | The sentence, on the page; the next sentence on images and video; the trademark paragraph. No contact is named |
| www.nyiso.com | as above | https://www.nyiso.com/contact-us, 11:29:44 | HTTP 200, 153,368 bytes | "10 Krey Boulevard, Rensselaer, NY 12144", "Main Switchboard 518.356.6000", "Media Inquiries" and "Community/Government Affairs Inquiries" (both links are media_relations@nyiso.com). No entry for permission or data licensing |
| www.nyiso.com | as above | https://www.nyiso.com/support, 11:30:39 | HTTP 200, 150,605 bytes | "Customer Support. We're here to help. Email or call 518.356.6060" ("Email" links to stakeholder_services@nyiso.com); the page's description: "The Stakeholder Services department is available to provide customer service 24 hours a day, 7 days a week, 365 days a year". Registration: customer_registration@nyiso.com. No entry for permission or data licensing |

Requests by publisher: PJM, its robots file and 4 pages; ISO-NE, its robots address and 2 pages; NYISO, its robots file and 3 pages. Each under the ceiling of six.

The saved copies are outside the repository, in this session's scratch folder (it can be cleared): `C:\Users\lossa\AppData\Local\Temp\claude\64132d7109af1013\f1316542-f994-4fc4-bdc5-5cb431ad6d4d\scratchpad\pages`. The sha256 of each, so that a later read can be compared:

| File | Bytes | sha256 |
|---|---:|---|
| PJM, Data Miner 2 terms (pdf) | 104,439 | `46f980562d4132c3c83d539194ab289a1ec0e38a602f71c88c22903ae1286f45` |
| PJM, legal page | 74,776 | `99a9e2c273e3f4547e33c20bc2c4bed35328fe56b783791ddacd103d0f30fa3b` |
| PJM, contact directory | 91,992 | `eaf3a2dd0d8a46a4b9e75871a1eeb9392143cf86096ba519db0d167d34237150` |
| PJM, robots file | 352 | `d98ce1fc00f67f551a522458085d92e9412375eb75a24c2f786e69ed793af39e` |
| ISO-NE, legal and privacy page | 68,268 | `cfc171476c61845b33ebe48a44c75c34e562deaf8293486a7de699851bc44a70` |
| ISO-NE, contact page | 64,748 | `7e57f860bcd8fe30c48406ee760abb1b307b0b7301f3c74d096d9688e07ffccc` |
| NYISO, legal notice | 149,471 | `98eb8f51a2c728bcd239d10b2e84dd3af0d3ff0bf4222999e79780639778403b` |
| NYISO, contact page | 153,368 | `82238c6f3938954d51efc8709d74b064206dbd55a2fd496093f9c0da71f4de7e` |
| NYISO, support page | 150,605 | `3aaae2971a730f8060fb9118057f8b799dc0986168d0587dec7f7dba45573c79` |
| NYISO, robots file | 179 | `7ccbcc61b5f9d66186fb21a3b4bb7edc7d3dd53793641c81ffb8b80681a4d0bb` |

The sentence of each verdict (`warehouse/metadata/license_verdicts.csv`, the `sentence` cell, cut at "[...]") was looked for in today's page text with white space collapsed: PJM 1 part of 1 on the page, ISO-NE 2 of 2, NYISO 1 of 1.

## The three contacts

| Publisher | Does its page name a contact for permission? | The contact in the draft | The page that names it (read 14 December 2026) | The register's `contact` cell |
|---|---|---|---|---|
| PJM | No: the page names no contact for permission | The nearest general contact: General Counsel, PJM Interconnection, 2750 Monroe Blvd., Audubon, PA 19403, named for "inquiries regarding this disclaimer" (the disclaimer holds the no-license sentence). By post: no e-mail address is printed for that office. For the membership question only: membershipforms@pjm.com | https://www.pjm.com/m/About-PJM/Legal; https://www.pjm.com/m/About-PJM/Communications/Contact-Us | "none named on the page" |
| ISO-NE | Yes, for "a graph, chart, or other image on this website"; none for data as such | info@iso-ne.com. The general one: Participant Support and Solutions, (413) 540-4220, AskISO@iso-ne.com | https://www.iso-ne.com/legal-privacy; https://www.iso-ne.com/about/contact | "info@iso-ne.com (the page names it for permission to use a graph, chart or image); Participant Support, (413) 540-4220" |
| NYISO | No: the page names no contact for permission | The nearest general contact: Customer Support (the Stakeholder Services department), stakeholder_services@nyiso.com, 518.356.6060. By post: NYISO, 10 Krey Boulevard, Rensselaer, NY 12144; main switchboard 518.356.6000 | https://www.nyiso.com/support; https://www.nyiso.com/contact-us | "none named on the page" |

The `price` cells: PJM "not stated on the page (membership of PJM; the page names "Member or Associate Member status")"; ISO-NE and NYISO empty ("none stated" in `docs/licenses.md`). No price was read today: PJM's membership page was outside the pages this chain allowed. The record of 13 November stands (`docs/licenses_costs.md`, read 1707: associate member USD 2,500 a year, voting member USD 5,000 a year).

## What the ERW holds: the counts and their script

The script: `runs/c910/license_holdings.py`, standard library only, no request. Run by name from the repository root:

    .venv\Scripts\python.exe runs\c910\license_holdings.py

Its output is kept in `docs/state/c910/license_holdings.txt` (exit 0). It reads the registers as committed: `coverage.csv` (commit `864637d5c`, 11 December 2026, 718 tables), `license_status.csv` and `license_tables.csv` (commit `7b8ccede9`, 5 December 2026), `license_verdicts.csv` (commit `6535c7842`, 27 November, UTC), `license_confirmations.csv` (13 November). "Rows" is a whole table's `n_rows` in `coverage.csv`: the registers do not split a shared table by publisher.

| Publisher | Held as "license needed" (`license_status.csv`) | Its own tables among them | Internal tables that name it (`license_tables.csv`) | Permission recorded |
|---|---|---|---|---|
| PJM | 0 | none | 2: `pjm_rpm_capacity_prices` 234 rows; `iso_all_capacity_prices` 692 rows (four grids) | none |
| ISO-NE | 30, from 2026-10-21; 2,049,665 rows in the whole tables | 4, 119,741 rows: `isone_dam_zone_prices` 22,905; `isone_rtm_zone_prices` 74,340; `isone_rtm_zone_prices_hourly` 20,745; `isone_interconnection_queue` 1,751 | 7: `isone_zone_prices_history` 1,086,544; `isone_zone_load_hourly` 144,495; `isone_as_prices` 55,964; `isone_dam_cleared_energy` 2,112; `isone_ddg_undelivered_monthly` 840; `iso_all_capacity_prices` 692; `news_stories` 34,801 | 0 of 30 rows |
| NYISO | 35, from 2026-10-21; 4,813,677 rows in the whole tables | 7, 1,202,476 rows: `nyiso_zone_load_hourly` 762,388; `nyiso_as_prices` 293,376; `nyiso_rtm_zone_prices` 105,644; `nyiso_dam_zone_prices` 28,259; `nyiso_dam_cleared_energy` 10,921; `nyiso_interconnection_queue` 1,814; `nyiso_load_queue` 74 | 5: `iso_all_capacity_prices` 692; `large_load_waits` 2,745; `large_load_document_verdicts` 427; `large_load_wait_summary` 138; `news_stories` 34,801 | 0 of 35 rows |

The 30 tables held for ISO-NE: `ai_power_regions`, `clean_energy_hourly`, `clean_energy_summary`, `company_aliases`, `company_directory`, `company_links`, `cost_of_power_carbon`, `cost_of_power_hourly_profile`, `cost_of_power_monthly`, `datacenter_facilities`, `datacenter_queue_positions`, `energy_projects`, `event_study_estimates`, `event_window_daily`, `grid_stress_days`, `hub_price_comparison`, `iso_hub_prices_history`, `iso_queue_statistics`, `iso_rt_top_intervals`, `iso_trader_daily`, `isone_dam_zone_prices`, `isone_interconnection_queue`, `isone_rtm_zone_prices`, `isone_rtm_zone_prices_hourly`, `merchant_revenue_monthly`, `news_index`, `price_board_latest`, `price_board_peak_offpeak`, `price_board_spreads`, `scarcity_hours_by_grid`.

The 35 tables held for NYISO: `ai_power_regions`, `battery_stack_review_monthly`, `clean_energy_hourly`, `clean_energy_summary`, `company_aliases`, `company_directory`, `company_links`, `cost_of_power_carbon`, `cost_of_power_hourly_profile`, `cost_of_power_monthly`, `datacenter_facilities`, `datacenter_queue_positions`, `energy_projects`, `event_study_estimates`, `event_window_daily`, `grid_stress_days`, `hub_price_comparison`, `iso_hub_prices_history`, `iso_queue_statistics`, `iso_rt_top_intervals`, `iso_trader_daily`, `iso_zone_prices_history`, `merchant_revenue_monthly`, `news_index`, `nyiso_as_prices`, `nyiso_dam_cleared_energy`, `nyiso_dam_zone_prices`, `nyiso_interconnection_queue`, `nyiso_load_queue`, `nyiso_rtm_zone_prices`, `nyiso_zone_load_hourly`, `price_board_latest`, `price_board_peak_offpeak`, `price_board_spreads`, `scarcity_hours_by_grid`. NYISO is the only publisher that asks on 9 of them: its own 7, `iso_zone_prices_history` (1,677,533 rows) and `battery_stack_review_monthly` (3,744 rows).

## What the repository records about earlier sending

No file records a letter to PJM, ISO-NE or NYISO as sent, and none records an answer. What the files say:

- Each draft says of itself "Nothing here was sent": `docs/reviews/pjm-permission-email.md`, `isone-permission-email.md` and `nyiso-permission-email.md` (line 3 of each), and the later letters `docs/reviews/licenses/pjm-permission-letter.md` and `nyiso-permission-letter.md` (line 3 of each).
- `git log`: the PJM and NYISO files were written once, by session 205 (`8d791cdcc`, 12 October 2026); the ISO-NE file by session 205 and brought up to date by session 4173 (`f0d54e361`, 13 November 2026, "nothing sent"). The letters under `docs/reviews/licenses/`: session 378 (`9b10389e3`, 20 October) and session 4104 (`9f5d601fe`, 13 November).
- `docs/state/morning_2026-10-21_day.md`, lines 22 and 56: "four permission letters drafted, not sent"; the owner is asked "send, change or hold".
- `docs/reviews/rulings-2026-10-21-draft.md`, line 65: a recommended ruling, "send NYISO's, PJM's and MISO's with the commercial line struck". No file read records that ruling as given.
- `docs/state/note_2026-11-13_desktop_window3.md`, lines 34 and 83, and `note_2026-11-13_desktop_window3_c245.md`, lines 7 and 21: "nothing sent"; "send or not. Default: not sent".
- `docs/reviews/rulings-defaults-2026-11-17.md`, line 390: the question still open, "Are the permission letters sent (NYISO, SPP, PJM, MISO, and ISO-NE's draft)"; the letters "wait for" the owner's name, role and address.
- `docs/reviews/data-model-audit-2026-11-26.md`, line 83: "whether one was sent is not in the files".
- `docs/reviews/weekend-2026-11-21.md`, line 382, and `weekend-2026-11-28.md`, line 711: the form line "Licenses: send the letters to ___", left blank.
- `warehouse/metadata/license_status.csv`: the `permission` and `permission_ref` cells are empty in all 50 rows.

## Found on the way, for the owner's ruling

- **Two sets of letters exist.** This chain was told to append to `docs/reviews/*-permission-email.md` (session 205). Later letters for PJM and NYISO stand in `docs/reviews/licenses/` (sessions 378 and 4104), and `docs/licenses.md` points to those. Which file the owner sends from is his choice; none was changed but the three named above.
- **PJM: the daily run requests one PJM file.** `warehouse/run_daily.sh` runs `capacity_prices`, which asks www.pjm.com for the RPM clearing price workbook (`pjm_rpm_capacity_prices`, last run 2026-12-11T15:00:19Z). The draft of 12 October says "we ... request nothing until you answer". Today's draft states the daily read. Whether the step runs while the question is open is a person's ruling; nothing was changed.
- **ISO-NE and NYISO: the last line of each letter speaks of the ERW's pages only.** `docs/reviews/held-public-2026-11-30.md` found the held tables readable in the live set with the public key on 30 November (not checked today) and the two grids' hourly prices in page files of the public repository, emptied the same day (commit `c87c954b6`; earlier versions are in the repository's history). The Roundups of weeks 39 to 45 printed their figures and were e-mailed (`docs/reviews/rulings-defaults-2026-11-17.md`, line 432). The ERW also still reads both publishers' reports, in the daily run and in the 15-minute workflow, and each letter says so.
- **The register's contact cells.** `license_verdicts.csv` says "none named on the page" for PJM and NYISO. Today's reads give each a nearest general contact from the publisher's own page (the table above). The register feeds `docs/licenses.md` (`scripts/licenses.py write`) and was not edited.
- **PJM's legal page moved.** The address of read 1701 (https://www.pjm.com/about-pjm/legal) answers "Page Not Found" today; the page is at https://www.pjm.com/m/About-PJM/Legal. A next confirmation of that page needs the new address.
- **The repository's address is left in brackets in the three letters** ("[repository address]"), because it carries a person's name; the earlier drafts print it.
- **The ERW's description in the letters is the README's:** "the live, citable record of the US energy system" and "The ERW is built as a Stanford independent study" (`README.md`, lines 3 and 75), with "an open research project that sells nothing" from `docs/licenses.md`. The README does not say "an open research record of the US energy system built at Stanford as a research project", so those words were not used.
