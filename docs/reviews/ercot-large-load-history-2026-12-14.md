# ERCOT's large loads approved to energize, May 2023 to November 2026 (chain 900, part E, for your read)

Lab-desktop window 1, session 21014, 14 December 2026. Internal: Texas's large-load figures stay in the warehouse and
the internal view. The public table `ercot_large_load_status` is not touched; the new rows are in an internal table on
the data machine, `warehouse/output/analysis_internal/ercot_large_load_overview.csv` (outside coverage, the live set and
every release, read by no page). No request-level list exists for Texas: ERCOT publishes totals only
(`docs/methods/large_load_waits.md`, "ERCOT (Texas): aggregates only"), so what dated copies give is totals over time.

**This document holds all of Part E, not only ERCOT.** In order below:

| Section | Jurisdiction | What it gives | Waits measured? |
|---|---|---|---|
| The figures | ERCOT (Texas) | approved to energize, May 2023 to November 2026, totals | no: totals only |
| Oncor's LC&I queue | Oncor (inside ERCOT) | requests and GW by quarter, March 2024 to September 2026 | no: stocks |
| Ontario | IESO (Canada) | 248 load proposals followed in 15 copies | yes: ranges by stage |
| Leads not read | PNNL, Georgia, BC Hydro, Dominion, Southern, Entergy, Xcel, AEP, Berkeley Lab, PSE, CAISO, ISO-NE, Québec, WAPA, other Canadian utilities, Duke, SPP | why each gives no wait | no |
| PG&E | PG&E (California) | data-center pipeline by stage, February 2025 to September 2026 | no: stocks |
| Brought current | NYISO, Grant County PUD, Bonneville, Alberta | today's copies; 32 more waits measured | yes |
| By size class | Alberta, Bonneville, New York | request to energized by size | yes |
| Alberta's data-centre load | Alberta (Canada) | Data Load MW by copy, November 2024 to December 2026 | no: stocks |
| Data centres by name | Alberta, Bonneville, New York | request to energized, named data centres against the rest | yes |
| Alberta's megawatts | Alberta (Canada) | reductions against additions; phases summed | yes |

## What was read

- ercot.com's robots file first (12:07 UTC): `/files/docs/` is not disallowed; no AI agent is named; no crawl delay.
- 13 documents, one request each, five seconds apart, every one HTTP 200 and a PDF (bytes kept by sha256 in
  `runs/c900/raw_ercot/` on the data machine, with `manifest.csv`):
  - ERCOT's Monthly Operational Overviews of June to October 2026 (posted 16 July to 17 November 2026), which since
    July state the status update's sentences (chain 875's finding, row C875-2 of `docs/state/landing_request_window2.md`).
  - ERCOT's "LLI Queue Status Update" decks of 26 September 2022 to 6 September 2024 under `/files/docs/`, which the
    connector never reaches: it reads this year's and last year's meeting pages only.
- Each figure taken by the connector's own functions (`pages_of`, `report_date`, `figures`), so only from a sentence in
  ERCOT's words ("Of the N MW that have received Approval to Energize"). One addition of this script, said so in the
  row: the deck of 6 September 2024 dates its first page "Sep 6, 2024", a short month the connector's reader does not
  take; the script reads it.
- **Not written:** the two decks of 2022 (26 September and 24 October) state no figure in words: their figures are in
  charts, and the ERW does not read a number off a picture. The deck of 6 September 2024 states its two peaks with no
  month, so the connector's reader takes neither; only its approved figure is written.

Scripts: `runs/c900/ercot_overviews.py` (the pull, run under the data lock; `--from-raw` rebuilds from the saved bytes
with no request) and `runs/c900/ercot_history.py` (the figures below, from the public and the internal table together).
Outputs: `runs/c900/ercot_overviews.out`, `ercot_overviews_2.out`, `ercot_history.out`.

## The figures

Approved to energize, MW, 23 dated documents (10 new, 13 already in the public table):

| Document date | MW | Table | Change from the document before |
|---|---|---|---|
| 2023-05-31 | 2,620 | internal (new) | |
| 2023-09-06 | 3,055 | internal (new) | +435 over 98 days |
| 2023-10-23 | 3,077 | internal (new) | +22 over 47 days |
| 2023-12-11 | 3,188 | internal (new) | +111 over 49 days |
| 2024-05-06 | 4,479 | internal (new) | +1,291 over 147 days |
| 2024-09-06 | 5,496 | internal (new) | +1,017 over 123 days |
| 2025-05-28 | 6,874 | public | +1,378 over 264 days |
| 2026-06-19 | 8,927 | public | (eleven documents between, in the output) |
| 2026-07-16 | 8,926 | internal (new) | -1 over 27 days |
| 2026-08-17 | 9,456 | internal (new) | +530 over 32 days |
| 2026-09-16 | 9,456 | internal (new) | 0 |
| 2026-10-16 | 9,456 | internal (new) | 0 |
| 2026-11-17 | 9,456 | internal (new) | 0 |

- From the first to the last: +6,836 MW over 1,266 days, **1,972 MW a year** (Part A used 1,938 a year from the public
  table's span alone).
- **Unchanged at 9,456 MW in the four overviews from 17 August to 17 November 2026.** The waits note records ERCOT's
  pause of approvals to energize from 3 August 2026 (its Batch Zero update to TAC of 26 August 2026, slide 2); the
  overviews show no approved MW added in the three months after it.
- Observed non-simultaneous monthly peak of the approved loads, as each overview names the month: 3,966 MW (June 2026),
  4,370 (July), 4,316 (August), 4,132 (September), 5,115 (October).

## ERCOT's Batch Zero, utility by utility, as their SEC filings state it (session 21036, 15 December)

Batch Zero is ERCOT's one-time transitional process for large loads, approved by the PUCT on 18 June 2026; AEP's
10-Q: it "applies primarily to large electric loads of 75 MW or greater and serves as the precursor to ERCOT's future
recurring batch interconnection framework". Four of the Texas wires utilities file with the SEC. Their 10-Qs since
July were read once each (19 requests through the SEC connector's client, `runs/c900/sec_pipe/periodic.py`; CenterPoint's
twelve since 2024), and Oncor's two releases from the files already saved for its queue. Each figure in its own words
(`runs/c900/sec_pipe/*_batchzero.out`, `cnp_batchzero.out`, Oncor's from `runs/c900/raw_oncor/`).

| Utility (filing, filed) | What it states |
|---|---|
| Oncor (release, 6 Aug 2026) | "approximately 44 gigawatts of large-load requests are expected to be eligible as base or studied load", about 27 GW base and 17 GW studied, which "also include approximately 8 gigawatts of existing interconnected large load that is ramping up"; about USD 2 billion of collateral for Batch Zero projects |
| Oncor (release, 5 Nov 2026) | ERCOT's "conditional classification": "approximately 24 GW of large load has been classified as base load including 10 GW of already energized load, and 21 GW has been classified as studied load", pending an ERCOT audit "expected in December 2026"; a final transmission plan "not expected until fall of 2027" |
| AEP Texas (AEP's 10-Q, 30 Jul 2026) | Letters of Agreement for about 45 GW of incremental load by 2030, about 40 GW of it seeking Batch Zero; about USD 2 billion of financial security received in July; "ERCOT expects to provide load ramp information to eligible Batch Zero projects in April 2027" |
| AEP Texas (AEP's 10-Q, 28 Oct 2026) | Letters of Agreement for about 49 GW by 2031; the security is for "the 45 gigawatts of prospective load seeking consideration for participation in the Batch Zero process through 2032"; after the Governor's direction of August 2026, "ERCOT has currently paused Batch Zero classification and study activity and stated it will not authorize large loads to energize until verification is complete" |
| CenterPoint Houston Electric (10-Q, 28 Jul 2026) | "approximately 14 gigawatts of its potential large-load customers are eligible to be considered part of ERCOT's Batch Zero process"; about USD 900 million of contributions or security |
| CenterPoint Houston Electric (10-Q, 27 Oct 2026) | "originally submitted approximately 14 gigawatts"; "10 gigawatts of its previously submitted base load demand and approximately two gigawatts of its previously submitted studied load demand remain" |
| TNMP (TXNM's 10-Qs, 31 Jul and 30 Oct 2026) | no gigawatts: "an increase in transmission interconnection requests"; Batch Zero deposits of USD 29.5 million (30 June), then 51.8 and 52.7 million (30 September) |

- **ERCOT's own count, beside them** (its Batch Zero Eligibility Verification and Audit Report, 10 December 2026, read
  from the copy the waits table already saved, `warehouse/raw/large_load_statements/S870/`; no request). On 3 September
  ERCOT conditionally included 362 loads of 194.3 GW (204 as base load, 66.4 GW; 158 studied, 127.9 GW) and excluded
  373 of 302.2 GW (Table 2, PDF page 13). On 10 December, 344 qualified with 180,072 MW (208 base loads, 72,776 MW;
  136 studied, 107,296 MW) and 18 were disqualified with 11,237 MW (Table 1, PDF page 7). The report's own sentence in
  section 4.1 (PDF page 17) says "234 Large Loads ... are qualified" where both copies of its table total 344; the
  waits table takes the table's 344. Against these: 9,456 MW approved to energize in three years.
- **Not added together:** each counts a different stage (Oncor: ERCOT's classification; AEP Texas: load seeking
  consideration under its letters; CenterPoint: what remains after its submission). At the three, it is on the order of
  45, 45 and 12 GW: several times the 9,456 MW ERCOT has approved to energize in three years.
- **The next dates the filings give:** ERCOT's audit (Oncor, December 2026), load ramp information to eligible
  projects (AEP, April 2027, written before the pause), a transmission plan (Oncor, fall 2027). A load in Batch Zero
  that was not already energized waits at least for these; that is the filings' timetable, not a measured wait.
- **The two accounts of the pause differ in time, not in fact:** AEP's 10-Q of 28 October says classification is
  paused; Oncor's release of 5 November says it has received a conditional classification. Both stand as written.

## For the method note (after 20 December: row AF10 of `docs/state/after_freeze.md`)

> ERCOT's approved-to-energize figure is also held from 13 dated documents the connector does not reach: its Monthly
> Operational Overviews of June to October 2026, which state the status update's sentences since July 2026, and its
> "LLI Queue Status Update" decks of 2023 and 2024 under /files/docs/. They are read with the connector's own functions
> and kept in an internal table beside the public one. The two decks of 2022 state no figure in words. With them the
> figure runs from 2,620 MW on 31 May 2023 to 9,456 MW on 17 November 2026, unchanged in the four overviews after
> ERCOT's pause of 3 August 2026. These are totals: no Texas wait is followed request by request.

## Oncor's LC&I interconnection queue, quarter by quarter (session 21015)

Oncor Electric Delivery, a transmission and distribution utility in ERCOT (a TSP, as the held row says), states its large commercial and industrial (LC&I)
interconnection queue in the earnings release it files each quarter with the SEC (Form 8-K, Item 2.02, Exhibit 99.1).
The warehouse held one copy of it (30 September 2026, `utility_large_load_queue_totals`); the releases since 2022 give
the series. Internal, as Texas's figures are: `warehouse/output/analysis_internal/oncor_lci_queue.csv` on the data
machine, 27 rows.

- **Read:** www.sec.gov's robots file first (12:12 UTC: `/Archives/edgar/data` allowed; no AI agent named; no crawl
  delay); then Oncor's submissions list, and for each of its 20 earnings 8-Ks of 2022 to 2026 the filing index and
  Exhibit 99.1, and its 20 Forms 10-Q and 10-K: 62 requests through the SEC connector's own client (its contact string,
  a quarter of a second apart). Every answer 200. The 10-Q and 10-K never use the word "queue"; the figures are in the
  releases only. The releases of 2022 and 2023 state no LC&I queue figure.
- **Rule:** a figure is taken only from a sentence that names the LC&I queue (or the sentence right after it that
  begins "Those requests"), dated by the day the sentence states ("As of June 30, 2025", "at the end of the third quarter
  of 2026"), or, when it states none, by the sentence before it in the same release (marked in `x_date_note`). Words
  such as "over" and "approximately" are kept in `x_qualifier`. Script `runs/c900/oncor_queue.py`, output
  `runs/c900/oncor_read.out` (every sentence and every row).

| As of | LC&I requests in queue | GW from data centers | GW from other industry |
|---|---|---|---|
| 2024-03-31 | 299 | | |
| 2024-06-30 | 341 | | |
| 2024-12-31 | (the queue "exceeded 137 gigawatts") | | |
| 2025-03-31 | 506 | 156 | over 22 |
| 2025-06-30 | 552 | approximately 186 | over 19 |
| 2025-09-30 | over 600 | approximately 210 | over 16 |
| 2025-12-31 | 650 | approximately 255 | over 18 |
| 2026-03-31 | 697 | approximately 271 | over 18 |
| 2026-06-30 | 737 | approximately 282 | over 16 |
| 2026-09-30 | 795 | approximately 293 | approximately 19 |

Generation and LC&I requests together, as 2024's releases count them: 781 (31 March), 814 (30 June), 884 (30 September).

**What it is not:** a stock of requests at each quarter's end. No release says how many requests left the queue, were
connected, or how long any waited, so no wait is measured from it: it bounds nothing about one request's time. It says
how fast the queue grew: from 299 requests (31 March 2024) to 795 (30 September 2026), and data-center gigawatts from
156 (31 March 2025) to about 293 (30 September 2026). (For the method note, row AF10: the same rule as ERCOT's
documents, in the same section.)

## Ontario (Canada): load proposals followed through the IESO's Application Status list (session 21016)

**Canada, not the United States**, as Alberta's section of the waits note is. Internal:
`warehouse/output/analysis_internal/ieso_load_waits.csv` on the data machine, 364 rows (one a proposal and stage).
Script `runs/c900/ieso_waits.py` (its docstring is the method in full), output `runs/c900/ieso_read.out`.

- **The list.** The IESO's Application Status page, in its words: "This list provides the status of all connection
  proposals (transmission, load, generation and ancillary services) that have submitted a connection application
  package and executed the required agreement." The table is drawn from one file,
  `https://www.ieso.ca/-/media/files/IESO/files/applicationstatusdata.json`: 2,100 proposals on 14 December 2026, each
  with the IESO's identifier (`CaaId`), the year it prints before the number (`CaaIdAndDate`, "2026-930"), a type, a
  size, a proposed in-service quarter, a status (`SiaStatus`) and a Committed flag.
- **Read first.** ieso.ca's robots file (12:19 UTC: nothing under `/-/media/` or the page disallowed; no agent named);
  the IESO's terms are on the license record (read 1880: "may be public", each reproduction carrying the IESO's
  copyright notice; the table's header carries it). web.archive.org's robots file answers 404; the Archive's terms were
  saved by session 155. Requests: 3 to the IESO (robots, the page, the file); 19 to the Archive (its robots file,
  2 listings, a header read of one capture, 15 copies, one of which answered 302 (21 February 2024) and was left).
- **The copies.** 15: 20 February 2019 to 14 December 2026, one a year to 2023, then two to five a year. Every copy has
  the same twelve fields.
- **The one rule that differs from the waits note.** The note dates a copy by its publisher. This file carries no date
  (no Last-Modified, today or in the Archive's saved headers), and the page's "Last Updated" line has no capture beside
  the copies of 2019 to 2023. So a copy is dated by its capture, and what is measured is **the time until the list
  showed a stage**: a stage first shown by a copy and not by the one before was published after the earlier copy's last
  capture and by the later copy's first capture. The start is the year the IESO prints, 1 January to 31 December (no
  later than the first copy holding the proposal). Ranges, never midpoints; labels as the note's.
- **Load proposals.** Type, in every copy, one of "Load", "Additional Load", "New load facility", "Increase load"
  ("Load Transfer", 5 proposals, not taken). 258 seen; 248 followed; 8 in one copy only; 2 whose type changed between
  copies.

| Stage (the list's words) | Proposals | Range, median of each side |
|---|---|---|
| Assessment "Complete", measured | 92 | at least 0.47 years, at most 2.15 years |
| "Complete" already in the first copy holding it | 79 | (an upper bound each) |
| Still "Active" or "On-Hold" on 14 December 2026 | 53 | waited at least 0.16 to 7.95 years |
| "Committed" = Yes, measured | 69 | at least 1.17 years, at most 2.67 years |
| The Committed flag cleared after a Yes, measured | 36 | at least 2.63 years, at most 4.12 years |
| "Withdrawn", measured | 24 | at least 1.64 years, at most 2.79 years |

- **What it is not.** The ranges are wide: the start is a year, and the early copies are a year apart. The cleared
  Committed flag is a change in the list, not a reading of what it means: the page today does not say. The status
  words are kept as written ("Part 1 SIA Comp", "Unspecified", "Cancelled", and one "Actice" in August 2026). No
  proposal left the list in any copy.
- **Load proposals whose name says data center** (`python -I runs/c900/ieso_waits.py names`; the name's own words, so a
  data center not named so is not counted): none in any copy from 2019 to 20 January 2024; 1 (342 MW) on 6 June 2024;
  3 on 26 February 2025 (1,062 MW stated, one with no MW); 7 (1,576 MW) on 4 September 2025; 13 (2,524.8 MW) on
  14 December 2026, of which 11 "Active", 1 "On-Hold", 1 "Complete".
- **For the method note** (after the freeze, row AF11): a section "Ontario (Canada)" with these lines and the rule that
  differs.

## Energized within two years of asking, by the year a load asked (session 21036, 15 December)

`python -I runs/c900/waits_by_year.py` (output `runs/c900/waits_by_year.out`), from `large_load_waits` as this machine holds it
(2,819 rows, retrieved 14 December 13:23 UTC). A cohort count, so that the requests still waiting are not dropped and the
withdrawn are not over-counted: a request enters only when it asked (the later bound of its request date) at least the
horizon before its publisher's newest copy, so every counted year has had the whole horizon. Each counted request is yes
(its request-to-energized range lies wholly inside the horizon), possible (the range straddles it, or Bonneville's
"BPA COMPLETED" with no energized row, a word the connector does not class), or no: withdrawn, energized after the
horizon, or still waiting past it. Alberta's 36 reductions of contracted demand (megawatts below zero) are set apart; 11
requests with no request date are left out. Shares only where five or more are counted. No request is named.

| Within 24 months, every year to 2024 together (Alberta, Bonneville, New York ISO) | Counted | Yes | Possible | Withdrawn | Energized later | Still waiting |
|---|---:|---:|---:|---:|---:|---:|
| 300 MW and over | 60 | 0 | 1 | 20 | 4 | 35 |
| 100 to under 300 MW | 51 | 0 | 2 | 27 | 2 | 20 |

- **No load of 100 MW or more was certainly energized within two years of asking,** at any of the three, in any year;
  at most three of 111 possibly. Of the twelve certain within 24 months, eleven are Bonneville's under 20 MW (its rows
  are line and load connections, not every one a large load) and one Alberta's of 20 to under 100 MW.
- **Bonneville's 2023 requests are the one year with a share of note:** 9 of 40 certain and 5 possible (22.5 to 35.0
  percent), all of the nine under 20 MW. Its 2024 requests: none certain, 7 possible of 41.
- **At 36 months the picture holds** (the requests to 2023): Bonneville's 300 MW and over, none certain of 34.
- **What it is not:** energized is the publishers' own word as the lists print it (Alberta "Recently Energized",
  Bonneville "ENERGIZED", NYISO "In Service Commercial"), not a meter reading; megawatts as last written, which
  can change; a request that left the lists with no withdrawal row is still waiting at its last copy. A wait in Texas,
  PJM or the Southeast is not here: no public list of requests there is held.
- **For the method note** (after the freeze, with row AF10): this table, and the rule that a share is read only on
  years that have had the whole horizon.

## Leads not read, and why (session 21016)

- **PNNL-38441** (a 2026 review of large-load interconnection practice): www.pnnl.gov redirects the PDF to
  pnnldoc.pnnl.gov, whose robots file answered 403; nothing of that host was asked again.
- **Georgia Power's quarterly large-load reports** (Georgia PSC Docket 55378; one is held in
  `utility_large_load_queue_totals`): the Georgia PSC's terms are on the license record as "needs written permission"
  (read 1775). No further filing was read.
- **BC Hydro's transmission load statistics** ("Interconnections Statistics ... Transmission Load", quarterly PDFs on
  app.bchydro.com): BC Hydro's terms are on the license record as needing express permission to copy (read 1398), and
  app.bchydro.com did not answer its robots request. Not fetched.
- **Dominion Energy (Virginia), session 21019:** its 12 earnings exhibits filed with the SEC from February 2024 to
  October 2026 (`d-ex99.htm`, 25 requests, `runs/c900/sec_slides.py`) mention data centers only in the risk factors;
  no contracted or requested capacity is stated in them (`runs/c900/dominion_read.out`). Its slides are not filed with
  the SEC, and the Virginia commission's site is paused.
- **Southern Company, Entergy, Xcel, AEP (session 21020):** each one's earnings exhibits filed with the SEC from 2024
  (`runs/c900/sec_slides.py`, 12 a company, about 25 requests each; Xcel's carry no exhibit the script's pattern
  finds) were searched for a pipeline, queue or large load stated in GW. Southern's and Entergy's: none. AEP's two
  releases state system-wide figures (all its states, Texas among them): on 29 October 2025, "28 gigawatts (GW) of load
  additions by 2030 ... backed by Electric Service Agreements or Letters of Agreement and ... supported by an additional
  190 GW of load requests at various stages of development"; on 12 February 2026, "signed agreements for an additional
  28 gigawatts (GW) of load since last October, bringing the incremental demand to 56 GW of new load by 2030"
  (`runs/c900/aep_read.out`). Two dated statements, not a series; nothing written to a table.
  AEP's 10-Qs of July and October 2026 (saved for Batch Zero, read again with no request, `runs/c900/sec_pipe/aep_*_read.out`)
  add one load named with its dates, in Ohio: "In August 2026, OHTCo, OPCo and an unaffiliated customer executed definitive
  agreements related to the construction of three 765 kV transmission lines by OHTCo to support the development of a
  proposed 10.4 GW data center campus in Piketon, Ohio"; each line "approximately 3.2 GWs of incremental transmission
  capacity", with "targeted in-service date goals of December 31, 2028, 2029 and 2030"; "The initial 800 MWs of load is
  expected to be served utilizing existing transmission capacity" (10-Q of 28 October 2026). A target, not a wait.
- **Berkeley Lab's large-load reviews (session 21022):** three of them read on eta-publications.lbl.gov (robots read
  first; `/sites/default/files/` is allowed): `wip_lbnl_lllreview_oct_update_2025.pdf` (Last-Modified 7 November
  2025, 66 pages), `lbnl_lllreview_september_2026.pdf` (27 August 2026, 62 pages) and `lbnl_lllreview_112026_vs2.pdf`
  (28 October 2026, 69 pages), by `runs/c900/lbnl_lll.py`. They summarise other reports and list no utility's requests,
  so no wait comes from them. The files and their text stay on the data machine.
- **Puget Sound Energy's interconnection queue page** (robots: nothing disallowed): the address a search gave
  (`/pages/transmission/transmission-services/interconnection-queue`) now redirects to PSE's 404 page. Not followed
  further.
- **CAISO's informational report on large loads and co-located loads** (FERC Docket EL26-71, 20 July 2026, 19 pages;
  CAISO's robots disallow only `/resources/*`): it describes CAISO's generator interconnection process and its load
  forecast. It holds no list of load requests.
- **FERC's order on ISO New England (Docket EL26-72-000, 195 FERC ¶ 61,215, 115 pages, from iso-ne.com):** its
  footnote 22 cites ISO-NE's Final Draft 2026 Large Load Forecast (27 March 2026) as "noting that there are a couple
  hundred MW of large loads in the formal study phase". That is FERC's account of ISO-NE's words. ISO-NE's own
  presentation was not fetched: ISO-NE's terms are on the license record as "needs written permission". The waits
  note already records that ISO-NE's posted queue lists no load.
- **Québec (Canada), session 21024:** a load of 5 MW or more (50 kW for cryptocurrency mining) needs the minister's
  authorization before Hydro-Québec connects it. The ministry's page on that authorization (quebec.ca; robots read
  first, the page's path not disallowed) lists the companies granted a block as of 30 September 2026: 38 blocks, about
  1,700 MW in all, cancelled projects included. Each is listed by year of authorization (2023 to 2026), place, sector
  and project, and one is a data center (2023). The page gives no megawatts per project and no request or decision
  date, so no wait comes from it. The ministry's access-to-information answer of 7 October 2026 (5 pages) holds its
  list as pictures of pages only, and was not read. **Terms:** quebec.ca's conditions of use make the site available
  "exclusivement pour usage personnel et non commercial", and reproduction needs the government's authorization
  (its copyright page). No license verdict is on the record. Nothing of it goes to a table or a page, and its archived
  copies were not asked for. 6 requests (robots files of www.quebec.ca and cdn-contenu.quebec.ca, the page, the PDF,
  the conditions of use and the copyright page).
- **Western Area Power Administration (session 21024):** a third-party tracker lists WAPA Sierra Nevada queue entries
  with "L" codes, which may be load requests. www.wapa.gov's robots file (read 14 December 2026) disallows `/` for
  every agent, so nothing of wapa.gov was asked for. Its license record (public domain, read 54) does not change that.
- **Other Canadian utilities (session 21025, one search, no fetch):** for Manitoba Hydro, SaskPower, NB Power, Nova
  Scotia Power and Hydro One, no published list of load connection requests was found. BC Hydro publishes a business
  practice for its load interconnection queue, but not the queue (and its terms need permission, above). Alberta's
  operator's dated "Data Centre Update" decks state the data-centre MW on its project list. That project list is the
  one already followed, so they were not fetched.
- **Duke Energy:** already read by the research pass of 13 November (`docs/research/large_load/utilities_2026-11-13.csv`,
  rows duke-01 to duke-05: "not published"; its semiannual large-load reports to the North Carolina commission were
  searched then). Today's search found nothing newer.
- **SPP's High Impact Large Load process**: no request-level list found published; SPP's own figures are aggregates.
- **Douglas County PUD (Washington), session 21036 (15 December):** robots read first (everything allowed, no agent named), then its sitemap index, its page sitemap, the integrated resource planning page and the service policies and rates page (5 requests, `runs/c900/probe_e/`). No page is named for large loads, a queue or data centres, and the two pages name no request and no megawatts; they link only the August 2026 rate schedules and service policies and a 2024 draft resource plan. The sitemap lists no terms page. No list of load requests, so no wait. Its rate schedules are a lead for the large-load rules research, which holds Chelan's (13 November) and not Douglas's; not read here.
- **Chelan County PUD (Washington), session 21036 (15 December):** robots read first (only `/ScriptResource.axd` disallowed,
  no agent named), then two pages a search named: its 2026 state legislative priorities page and the commission's "Large Load
  Power Supply Framework" deck of 4 June 2025 (3 requests, `runs/c900/probe_f/`, bodies kept on the data machine). Neither lists
  load requests. The priorities page gives one figure: "Our current average annual load is about 228 average megawatts, while
  our interconnection queue includes requests totaling an additional 1,428 megawatts" (no date on the figure beyond the page's
  2026 priorities). The deck defines a large load as generally more than 5 average megawatts a year and sets out the supply
  options put to the board for Microsoft's contract. One statement, not a series, no request date: no wait comes from it, and
  nothing goes to a table. No license verdict for Chelan PUD is on the record.
- **PPL (Pennsylvania and Kentucky), session 21036:** its earnings releases (8-K exhibit 99.1, all 12 filed from 16 February
  2024 to 6 November 2026, 25 requests, `runs/c900/sec_pipe/`) state a pipeline only in the last two. Pennsylvania (PPL
  Electric Utilities): "31.8 gigawatts (GW) in advanced stages of planning in the second quarter, with over 11 GW under
  signed electric service agreements and more than 6.5 GW under construction" (7 August 2026); "approximately 35.3 GW in
  advanced stages of planning, including 11.4 GW under signed electric service agreements and 8.5 GW under construction"
  (6 November 2026). Kentucky (LG&E and KU): an economic development pipeline of 13.7 GW (11.6 GW data centers, 1.3 GW under
  signed agreements) in the second quarter and about 14.7 GW through 2032 (12.8 GW data centers, about 2.3 GW under signed
  reimbursement agreements) in the third. The slides shown on its calls are not filed with the SEC. Two dated statements
  for each state, no request named or dated: no wait, no table. Ameren's and Evergy's newest releases (Q3 2026) state no
  pipeline; Evergy's names about 250 MW of incremental load from three amended service agreements.

- **Pinnacle West (APS, Arizona), session 21036:** its quarterly slides (8-K, 11 decks from February 2024, 24 requests)
  state committed load from November 2025: "4.5GW Committed Load ~20GW Uncommitted Load Opportunity" beside an 8.6 GW 2025
  system peak (four decks, November 2025 to August 2026), then "Our committed load has increased to 5.8 GW" (about 0.9 GW
  served, about 4.9 GW not yet; ">90% in different phases of construction"; November 2026), beside a 9.2 GW 2026 peak.
  Earlier decks state none. Aggregates, no request dated: no wait.
- **TXNM Energy (TNMP in ERCOT, PNM in New Mexico), DTE, CMS, WEC, NiSource, Alliant (session 21036):** each one's newest
  earnings exhibit read once (9 requests with FirstEnergy's and Pinnacle West's). TXNM's release states no load pipeline;
  DTE's, CMS's and WEC's none; NiSource names its data-center investments and its GenCo pipeline in dollars, not load;
  Alliant's says its two utilities (IPL and WPL) "have 3.4 gigawatts of contracted demand from data centers" (30 October
  2026). Not followed further.
- **Duke, NextEra, Xcel, Southern (session 21036):** the newest earnings release of each read once (12 requests with the
  exhibit lists). None states a load-request pipeline. Duke's names a generation build of 16 GW by 2031; Xcel's names one
  data-center service agreement (Google, Minnesota) and leaves "investments to serve future large load customers" out of
  its plan; Southern's has no such figure; NextEra's large-load figures are its own generation projects for large loads
  ("three federal hub projects ... totaling approximately 16.5 GW"), not requests to a wires utility.
## PG&E (California): the data-center pipeline by stage, quarter by quarter (session 21018)

PG&E's earnings slides, filed each quarter with the SEC in the same Form 8-K as its release (an HTML exhibit,
"...earningspresentation..."), print its data-center pipeline ("applications for new data center load requesting
20 MW or more", the held row's words) by stage, for the quarter and the one before. Internal table
`warehouse/output/analysis_internal/pge_data_center_pipeline.csv` (56 rows); script `runs/c900/pge_slides.py`
(output `runs/c900/pge_table.out`). Requests: 23 to www.sec.gov through the SEC connector's client (robots read at
12:12 UTC). Not Texas, so not held by the Texas line; internal because it is new and unreviewed.

| As of (the deck's words) | Total MW | Application (or intake) and preliminary engineering | Final engineering | Construction agreement | Construction |
|---|---|---|---|---|---|
| 4 February 2025 | 5,500 | 4,050 | 1,400 (a) | | 50 |
| March 2025 | 8,700 | 7,250 | 1,400 | | 50 |
| June 2025 | 10,000 | 8,450 | 1,500 | | 50 |
| September 2025 | 9,600 | 7,950 | 1,600 | | 50 |
| December 2025 | 7,250 | 3,600 | 3,550 | | 100 |
| March 2026, as first printed (April deck) | 5,390 | 650 | 3,550 | | 140 |
| March 2026, as restated (July deck) | 5,090 | 1,700 | 3,110 | 140 | 140 |
| June 2026 | 12,710 | 8,200 | 3,880 | 490 | 140 |
| September 2026 | 12,870 | 8,350 | 3,880 | 400 | 240 |

(a) In the February 2025 deck's text the value stands apart from its label; it is taken because the total less the
other two stages equals it. Where two decks print the same quarter alike, one row is shown here; the table keeps both.

- **What the decks say beside it** (their words): December 2025: "Energized first 40 MW data center under historic
  San Jose Implementation Agreement"; March 2026: "Evaluating 10+ GWs of pre-application interest", a "2026 Cluster
  Study" with "Q3: Capacity availability and timelines provided to customers".
- **What it is not:** stocks by stage, not requests followed. No wait is measured from it. The fall of the first stage
  from 3,600 MW (December 2025) to 650 MW (March 2026), then the rise to 8,200 MW (June 2026), comes beside the
  decks' "2026 Cluster Study" words; the decks do not say how many MW left and how many came.
- **CenterPoint (Houston):** its releases of 2023 to 2026 name no queue figure (`runs/c900/centerpoint.out`); its
  slides were not read. Its twelve 10-Qs and 10-Ks of 2024 to 2026 (saved for Batch Zero, read again on 15 December
  with no request, `runs/c900/sec_pipe/cnp_queue_read.out`, `cnp_peak_read.out`) state no load queue or peak-load figure
  either; their only queue is MISO's, for a solar project in Indiana. Batch Zero's figures (above) are its only ones.

## The queues already followed, brought current (session 21023)

`large_load_waits` was last built on 16 November. On 14 December, robots files read first (NYISO, Grant County PUD
and Bonneville answered 200 and no rule touches the paths asked; Alberta's operator answered 404, no file; none names
an AI agent), the connector asked the publishers for their current copies only (`--list --pull --publishers
nyiso,grantpud,bpa,aeso`; the Archive's listings were not asked again). It made 6 requests: NYISO's workbook, Grant
County PUD's transmission page and its queue (now at a new address under `/images/2026/Transmission-Queue/`),
Bonneville's workbook, Alberta's reporting page and its December list. That makes 490 of the connector's 1,500
requests across every session, and 95.9 MB of 3 GB. The table was rebuilt under the data lock
(`runs/c900/waits_compare.py`, output `runs/c900/waits_compare.out`):

| Publisher | Requests, 16 Nov | Requests, 14 Dec | Rows measured | Rows a lower bound | Last copy read |
|---|---|---|---|---|---|
| Alberta Electric System Operator (Canada) | 217 | 232 | 364 to 367 | 214 to 218 | 2026-12-01 |
| Bonneville Power Administration | 453 | 458 | 651 to 672 | 583 to 653 | 2026-12-14 |
| Grant County Public Utility District | 1 | 1 | 0 to 0 | 4 to 4 | 2026-12-02 |
| New York ISO | 74 | 77 | 176 to 178 | 272 to 278 | 2026-12-09 |

32 rows are measured now that were not on 16 November: 26 Bonneville's, 4 Alberta's and 2 New York's. The summary
without names (`large_load_wait_summary`, internal, not loaded) was rebuilt from it: 150 rows, 53 of them changed. One
change is large. Alberta's request to energized now has 45 requests measured, one more than before. Its median moved
from 8.66 to 10.66 months to 5.55 to 8.77 months. The cause: among the 44 measured before, the middle two ranges began
at 5.55 and 11.76 months, and the one added wait is short (53 to 78 days). Bonneville's request to energized: 78
measured, 67.20 to 127.56 months (was 77, 67.52 to 128.53). New York's request to energized: still no request
measured; 56 lower bounds.

The method note `docs/methods/large_load_waits.md` is open to a reviewer: this bringing current goes there after
20 December (row AF13).

## Request to energized, by size class (session 21025)

From `large_load_waits` as rebuilt today, by the summary's rules: the median of the shorter ends and the median of the
longer ends of the measured ranges, in months of 30.4375 days, only where five or more are measured; lower bounds
(still waiting, or seen in two copies only) counted apart. Size class is the table's own, from megawatts as last
written. Script `runs/c900/waits_by_size.py`, output `runs/c900/waits_by_size.out`. No request is named.

| Publisher | Size class | Requests | Measured | Lower bounds | Median, months |
|---|---|---|---|---|---|
| Alberta (Canada) | under 20 MW | 73 | 17 | 38 | 37.82 to 38.90 |
| Alberta (Canada) | 20 to under 100 MW | 55 | 7 | 38 | 42.58 to 42.84 |
| Alberta (Canada) | 100 to under 300 MW | 6 | 0 | 4 | (none) |
| Alberta (Canada) | 300 MW and over | 26 | 0 | 26 | (none) |
| Alberta (Canada) | megawatts not a number | 34 | 21 | 3 | 2.37 to 4.86 |
| Bonneville | under 20 MW | 84 | 28 | 48 | 77.08 to 135.06 |
| Bonneville | 20 to under 100 MW | 51 | 10 | 41 | 70.36 to 123.56 |
| Bonneville | 100 to under 300 MW | 30 | 2 | 28 | (fewer than five) |
| Bonneville | 300 MW and over | 46 | 5 | 40 | 93.27 to 103.82 |
| Bonneville | megawatts not a number | 38 | 33 | 3 | 46.03 to 152.02 |
| New York ISO | 100 to under 300 MW | 26 | 1 | 22 | (fewer than five) |
| New York ISO | 300 MW and over | 16 | 0 | 16 | (none) |

- **Of 88 requests of 300 MW and over at the three publishers, 5 are measured to energized, all Bonneville's.**
  Alberta's 26 and New York's 16 have all yet to show energized in any copy read.
- **Alberta's overall median (5.55 to 8.77 months, above) comes mostly from reductions of contracted demand:** the
  class the connector labels "megawatts not a number" holds, for Alberta, only requests whose megawatts are a number
  below zero (corrected at 14:29; first written here as requests without a number). 21 of its 45 measured, at 2.37 to
  4.86 months. Requests of zero megawatts or more: 160, of which 24 measured, at 40.20 to 40.87 months
  (`runs/c900/aeso_reductions.py`, output `.out`). The overall figure and the by-class figures describe different
  requests.
- New York's classes under 100 MW and Grant County PUD's one request: fewer than five measured, no median.

## Alberta (Canada): data-centre load on the operator's project list, copy by copy (session 21026)

From the copies of the Alberta Electric System Operator's connection project list already saved by `large_load_waits`
(no request), read with the connector's own functions: the rows whose MW Type is "Data Load", not filed as Recently
Energized or Recently Cancelled. Totals only. Script `runs/c900/aeso_data_load.py`, output
`runs/c900/aeso_data_load.out` (every copy).

| Copy date | Data Load projects in the stages | MW as written, summed |
|---|---|---|
| 2024-10-02 and before | 0 | 0 |
| 2024-11-12 | 12 | 6,455.0 |
| 2025-03-04 | 18 | 10,775.0 |
| 2025-07-25 | 28 | 14,990.0 |
| 2025-12-05 | 38 | 18,710.7 |
| 2026-02-02 | 42 | 19,560.5 |
| 2026-06-10 | 40 | 15,310.1 |
| 2026-10-09 | 44 | 18,693.0 |
| 2026-12-01 | 55 | 19,363.8 |

- **The MW Type "Data Load" first stands in the copy of 12 November 2024.** Before it, a data centre carried another
  load type, so this series cannot run earlier.
- **Rows the series leaves out:** a generator listed with a load ("Gas + Data Load") is not taken by the connector's
  reader, so these totals are a floor of the data-centre load the list holds.
- **Against the operator's own decks** (its large-load page and two "Data Centre Update" decks, fetched 14 December
  2026; aeso.ca has no robots file; 3 requests; kept on the data machine in `runs/c900/raw_aeso_dc/`):
  - March 2025 (Last-Modified 20 March 2025), data centres by region: Calgary 8 projects 3,533 MW, Edmonton 6 and
    3,161, Central 4 and 2,440, Northwest 2 and 2,200, South 2 and 500. That is 22 projects and 11,834 MW, against 18
    and 10,775.0 MW in this series on 4 March 2025.
  - September 2025 (Last-Modified 26 September 2025): "over 20,000 MW of data centre load now on the AESO project
    list", against 15,080.9 MW in this series on 2 September 2025.
  - **The gap explained (session 21029):** both decks are reproduced from the list itself when every row whose MW
    Type names a data load ("Data Load" and "Gas + Data Load") is counted and its three demand columns (EN1, EN2 and
    EN3 DTS MW, the first, second and third energization) are summed. 4 March 2025: 22 projects, 11,834.0 MW, the
    deck's own figures exactly. 2 September 2025: 33 projects, 20,125.9 MW, against the deck's "over 20,000 MW". On
    1 December 2026 the same count gives 65 projects and 27,804.8 MW. Scripts `runs/c900/aeso_data_load_all.py` (every
    copy, the first energization) and `runs/c900/aeso_data_load_en.py` (three copies, three ways), outputs `.out`.
  - **So EN2 and EN3 are additions, not totals**, and the table above (the connector's reader: MW Type exactly "Data
    Load", the first energization only) is a floor in two ways. The same reading sets the megawatts, and so the size
    class, of every Alberta request in `large_load_waits`: a request energized in phases is classed by its first
    phase. For your read; the connector is not changed.
  - Source: © Alberta Electric System Operator. Its terms (license record, read 46) allow use "for non-commercial,
    personal or educational purposes" with copyright notices kept. The figures are quoted here and written to no table.
- Copies of March to May 2026 are not used: their own dates are not near the month they are named for (the connector's
  rule). Every Data Load row in every copy carries a number.
- Stocks, not waits. Canada, internal, as Alberta's waits are.
- **What became of them (session 21027, `runs/c900/aeso_data_load_waits.py`, output `.out`):** of 67 projects
  ever listed as Data Load across the 100 copies read, none was ever filed Recently Energized, 10 were filed Recently
  Cancelled, 2 left the list with no end filed, and 55 stand in the stages on 1 December 2026 (Stage 1: 29, Stage 2:
  24, Stage 3: 2). For those 55, the days from the applied-on date the list prints to 1 December 2026: minimum 29,
  quartiles 124, 559 and 712, maximum 967 (median 18.37 months). Lower bounds on a wait, since none has ended; a
  project applied before November 2024 stood under another MW Type until then.

## Request to energized, data centres by name against the rest (session 21028)

From `large_load_waits` as rewritten at 13:20 today, request to energized, split by whether any name the request
carried says "data center", "data centre", "data load", "crypto", "bitcoin" or "hyperscale". A name is the publisher's
words: a request with no such word may still be a data centre. Script `runs/c900/waits_by_name.py`, output `.out`.

| Publisher | Name | Requests | Measured | Lower bounds | Median months, measured | Median months, lower bounds |
|---|---|---|---|---|---|---|
| Alberta (Canada) | says data centre | 34 | 0 | 25 | none (fewer than five) | 18.37 |
| Alberta (Canada) | no such word | 160 | 45 | 84 | 5.55 to 8.77 | 23.39 |
| Bonneville | says data centre | 17 | 3 | 14 | none (fewer than five) | 20.63 |
| Bonneville | no such word | 232 | 75 | 146 | 67.71 to 131.06 | 37.44 |
| New York ISO | says data centre | 12 | 0 | 12 | none (fewer than five) | 18.56 |
| New York ISO | no such word | 48 | 2 | 41 | none (fewer than five) | 19.25 |

- **No publisher has five measured data-centre waits**, so no median is given for them. Across the three, 3 requests
  named as data centres are measured, against 63 lower bounds still open.
- The lower bounds' medians are the time already waited by requests not yet energized, not their waits.
- Grant County PUD: one request, no such word.

## Alberta's megawatts: reductions, and phases (session 21030)

- **Reductions.** Of Alberta's 194 requests in `large_load_waits` with a request-to-energized row, 34 have megawatts
  below zero as last written: a load lowering its contracted demand. The connector's size classes start at zero, so it
  labels them "megawatts not a number". They are 21 of Alberta's 45 measured waits, at 2.37 to 4.86 months, and they
  set its overall median (5.55 to 8.77 months). Without them: 160 requests, 24 measured, 40.20 to 40.87 months.
  For your read: which of the two the summary and Ask should give for Alberta, and whether the class needs its own
  name. Nothing changed.
  The other publishers have no request below zero: Bonneville's 38 in that class have no figure at all, and New
  York's 60 and Grant County's one all have a figure of zero or more.
- **Phases.** Of 232 Alberta request numbers in the table, 165 appear in a saved copy with the three energization
  columns. Summing them (as the operator's decks do) instead of taking the first moves 2 of the 165 to another size
  class (one from 20 to under 100 MW into 300 MW and over, one from under 20 MW into 20 to under 100 MW). The table's
  class equals the first-figure class for all 165. All 36 of them classed "megawatts not a number" carry a figure
  below zero. Script `runs/c900/aeso_size_sum.py`, output `.out`.

## Two more leads, no list (session 21031)

- **ESIG, "Large Loads Interconnection Process" (June 2026),**
  `https://www.esig.energy/wp-content/uploads/2026/06/ESIG-Large-Loads-Interconnection-Process-report-2026a.pdf`,
  read 14 December 2026 (robots allows every path but filtered listings; 2 requests; kept on the data machine in
  `runs/c900/raw_esig/`). It calls for "queue transparency" and names no utility that posts a dated list of load
  requests. Its figures are others' (ERCOT's "over 410 GW" as of March 2026, MISO's "more than 13 GW"), not used here.
- **El Paso Electric:** the report cites its process for loads over 20 MW. A search shows its posted queue files
  (`epe-interconnection-queue_active.pdf` and similar names under `epelectric.com/el-paso-electric/uploads/`) as
  generator queues; no list of load requests was found. Not fetched.

## Exelon (PJM): the large-load pipeline as each quarter's slides state it (session 21036, 15 December)

Exelon's earnings slides are filed with the SEC each quarter (Form 8-K Item 2.02, exhibit 99.2). All 12 decks filed from
21 February 2024 to 30 October 2026 were fetched once each through the SEC connector's client (25 requests,
`runs/c900/sec_slides.py`; robots of www.sec.gov read on 14 December; license record: public), and
`runs/c900/sec_pipe/exelon_pipeline.py` takes each figure only by a pattern that holds its own words
(`runs/c900/sec_pipe/exelon_pipeline.csv`, 35 rows, each with its words). "+" and "~" are the decks' own signs.

| Deck filed (quarter) | Measure, as the deck names it | GW |
|---|---|---:|
| 21 Feb 2024 (Q4 2023) | expected data-center growth in Exelon's territory | 6+ |
| 2 May 2024 (Q1 2024) | no figure (the deck has no GW, data-center or load-growth words) | |
| 1 Aug 2024 (Q2 2024) | expected data-center growth; ComEd: over 30 high-density load projects in its engineering queue | 6+; over 6 |
| 30 Oct 2024 (Q3 2024) | identified potential data-center growth | 11+ |
| 12 Feb 2025 (Q4 2024) | anticipated large-load customer growth ("up from 6+ GW in Q4 2023") | 17+ |
| 1 May 2025 (Q1 2025) | Q4 pipeline 17+; additional load undergoing analysis and design (12 of it ComEd phase 1 in a cluster study) | 17+; ~16 |
| 31 Jul 2025 (Q2 2025) | Q4 pipeline 17+; additional load undergoing analysis and design (11 of it ComEd phase 1) | 17+; ~16 |
| 4 Nov 2025 (Q3 2025) | large-load pipeline | 19+ |
| 12 Feb 2026 (Q4 2025) | committed large-load pipeline, ~45 percent secured with Transmission Security Agreements | ~19 |
| 6 May 2026 (Q1 2026) | committed data-center pipeline as of Q4 2025 (excludes 1 GW of other large loads) | ~18 |
| 30 Jul 2026 (Q2 2026) | high probability load (ComEd ~9, ~40 percent with TSAs; Mid-Atlantic ~2); future pipeline (ComEd ~17, Mid-Atlantic ~8) | ~11; ~25 |
| 30 Oct 2026 (Q3 2026) | high probability load (ComEd ~9, ~45 percent with TSAs, ~USD 1.2 billion collateral; Mid-Atlantic ~2); future pipeline (ComEd ~14, Mid-Atlantic ~9) | ~11; ~23 |

- **The measure is named five ways in eleven quarters** (expected data-center growth, identified potential data-center
  growth, anticipated large load or the large-load pipeline, committed, then high probability load beside a future
  pipeline), so the figures are not one series: 6+ GW of expected
  data-center growth (Q4 2023) is not the same count as ~19 GW committed (Q4 2025) or ~11 GW of high probability
  load (Q2 2026). The last deck says Exelon's 2027 PJM load submission "reflects enhanced commitment criteria and
  aligns with ~11 GW of high probability load". Only the two 2026 decks share one measure: high probability load
  held at ~11 GW, and the future pipeline went from ~25 to ~23 GW (ComEd ~17 to ~14, Mid-Atlantic ~8 to ~9).
- **What it is not:** a list of requests. No request is named or dated, so no wait comes from it; it stands beside
  Oncor's and PG&E's queue stocks. Nothing is written to a table read by a page; the CSV stays under `runs/`.

## FirstEnergy (PJM): contracted and pipeline data-center demand, deck by deck (session 21036, 15 December)

FirstEnergy's quarterly "Strategic & Financial Highlights" deck (8-K exhibit 99.2): the 10 filed from 8 February 2024
to 27 October 2026 (the 8-Ks of 29 October 2024 and 26 February 2025 carry none), 23 requests through the SEC
connector's client. `runs/c900/sec_pipe/fe_pipeline.py` reads the deck's state table "Cumulative Data Center Demand
(MW)" (OH, PA, MD, WV, NJ and FirstEnergy as a whole; contracted, pipeline and total at three horizon years) and the
figures it states in words, each with its words (`runs/c900/sec_pipe/fe_pipeline.csv`, 236 rows). Every total equals
contracted plus pipeline except two cells of the April 2026 deck (Ohio and Maryland at 2035F, each 5 MW off). The deck's
words: "Contracted represents a contract to construct facilities and/or an electric service agreement"; the pipeline
"includes reputable customers with reasonable level of confidence of construction based on key factors such as
control of property, permitting, development plans, public disclosure of project" (February 2026).

| Deck filed (quarter) | Contracted by 2026F | Contracted by 2031F | Pipeline by 2031F | Contracted, last year | Pipeline, last year | Load studies over 500 MW, not in the pipeline |
|---|---:|---:|---:|---:|---:|---:|
| 17 Feb 2026 (Q4 2025) | 2,130 | 4,085 | 6,540 | 4,085 (2035F) | 12,900 | 65 GW (2025) |
| 28 Apr 2026 (Q1 2026) | 2,205 | 4,255 | 7,430 | 4,255 (2035F) | 14,865 | 95 GW |
| 28 Jul 2026 (Q2 2026) | 2,115 | 4,775 | 7,510 | 6,360 (2035F) | 18,425 | 101 GW (trailing 12 months) |
| 27 Oct 2026 (Q3 2026) | 2,190 | 6,730 | 6,390 | 7,880 (2036F) | 19,070 | 117 GW (trailing 12 months) |

MW, cumulative, FirstEnergy as a whole. By state in the last deck (2036F, contracted plus pipeline): Ohio 2,570 + 6,790,
Pennsylvania 2,010 + 3,400, Maryland 3,045 + 1,585, West Virginia 175 + 5,870, New Jersey 80 + 1,425.

- **Contracts are signed for later years, not for this one.** In four decks the demand contracted to arrive by 2026
  stays at 2,115 to 2,205 MW, while contracted demand by 2031 rises from 4,085 to 6,730 MW and by the last year from
  4,085 to 7,880. That is the deck's own split; it says nothing of any one customer's wait.
- **Before the table, the same measures in words:** 2.6 GW of "active or contracted demand" in the 2025 to 2029 plan,
  and large-load studies "representing 80+ GW at 3/31/25 vs. 70+ GW at 12/31/24" (over 100 studies since January
  2024; April 2025); contracted demand in 2029F of 2,695 MW against 2,190 in February 2025, and pipeline demand beyond
  2029F of 11,130 MW against 6,115 (July 2025); a long-term pipeline of 11.7 GW, contracted 3.8 GW, and 38 GW of
  studies received in 2025 (October 2025). The 2024 decks state no figure.
- **The studies figure changes its window** (since January 2024; calendar 2025; then trailing twelve months), so 65,
  95, 101 and 117 GW are not one series either. A study is a customer's request for one; it is not dated here, so no
  wait comes from it.

## NorthWestern Energy (Montana): three data-center requests followed through twelve quarterly releases (session 21036, 15 December)

NorthWestern Energy Group's earnings releases (8-K exhibit 99.1, all 12 filed from 15 February 2024 to 5 November 2026; 25
SEC requests through `runs/c900/sec_slides.py`, the words in `runs/c900/sec_pipe/nwe_read2.out`; read by code into
`runs/c900/sec_pipe/nwe_requests.csv`, 21 rows, each figure with its whole sentence, by `nwe_requests.py`) and its slides of 5 November
2026 (exhibit 99.2) name each data-center counterparty and the combined requirement, quarter by quarter. Every figure below
is the release's own sentence:

| Release | Counterparties named, and the stage | Combined requirement: first year, then by 2030 |
|---|---|---|
| 13 Feb 2025 | two nonbinding letters of intent, announced December 2024 (not named) | 75 MW "beginning in early 2026", "up to 400 megawatts or more by 2030" |
| 31 Jul 2025 | the two, and Quantica Infrastructure (letter of intent, July 2025: "Phase 1 need of 5 megawatts in 2026 with growth up to 500 megawatts by 2030") | the December two as before |
| 30 Oct 2025 | the three; a development agreement with Sabey | 175 MW "beginning in late 2027, or earlier", up to 1,100 MW or more by 2030 |
| 12 Feb 2026 | Sabey Data Centers and Atlas Power Holdings named as the December two; development agreements with both | 175 MW, late 2027 or earlier, up to 1,100 MW |
| 30 Apr 2026 | a development agreement with Quantica, April 2026 | 150 MW "beginning in late 2027", up to "approximately 1,500 megawatts or more by 2030" |
| 30 Jul 2026 | as before | 150 MW, late 2027, up to about 1,500 MW |
| 5 Nov 2026 | "Our previously disclosed development agreement with Sabey Data Centers has been terminated"; Atlas and Quantica remain | 75 MW, late 2027, up to about 1,250 MW |

- **No electric service agreement is signed** in any release: the last says "We are working with Atlas and Quantica to execute
  electric service agreements." The slides of 5 November give each: Atlas, announced 19 December 2024, study load 75 MW
  ramping to 150 MW, targeted start late 2027; Quantica, announced 30 July 2025, 25 MW ramping to 1,100 MW, early 2029.
- **What can be said of a wait:** the first start date moved from "early 2026" (February 2025) to "late 2027" (October
  2025). Atlas had waited at least 686 days, from its announcement (19 December 2024) to the release of 5 November 2026,
  without an electric service agreement: a lower bound, and not to energization. One of three requests (Sabey) ended
  without service. Three requests are too few for any median.
- **The 2030 figure is a requirement the company states, not a sum of the named loads:** the slides' two ranges reach 150
  and 1,100 MW, the release's combined figure about 1,250 MW.
- **Others read the same morning (12 requests), no list of requests:** Black Hills (Wyoming) names one contracted data
  center (Google, Cheyenne, "contracted to be served through 2.7 GW of resources", agreements signed 30 September 2026) and
  Wyoming Electric's peak of 439 MW on 20 July 2026 against 379 MW on 20 June 2025; Portland General Electric states industrial
  demand 9% up "driven by continued growth from high-tech and data center customers", no figure of requests; IDACORP's and
  OGE's releases name no data-center or large-load figure.
- **Four Western utilities' 10-Qs of July to November 2026 (session 21036, 13 requests, `runs/c900/sec_pipe/<name>_periodic_*.out`):**
  Avista (Washington and Idaho) names one request and then a pause. "In May 2026, we entered into a non-binding memorandum
  of understanding (MOU) with a data center developer ... The developer is seeking an initial load demand of 125 MW starting
  in 2029, with a pathway to expand to 500 MW by 2032." In June 2026 it "paused negotiations" on that MOU after
  community concern, and "In September 2026, we paused the processing of large data center applications. The pause applies
  to projects that require significant new transmission or generation infrastructure. The pause is expected to last at
  least 12 months" (10-Q of 4 November 2026). Avista states no count of the applications held. IDACORP (Idaho Power)
  defines a large contract customer as one "demanding over 20 MW" and names its new generation, no list of requests;
  Puget Sound Energy names data centers among its risks only; Otter Tail's 10-Qs have no such passage; ALLETE filed no
  10-Q or 10-K from July 2026.
- **Tucson Electric Power (6 requests with El Paso Electric's list, which has no filing from July 2026):** one data-center
  agreement, "a data center campus ... requiring potential power demand of approximately 300 MW": reached in 2025, approved
  by the Arizona commission in December 2025, its contingencies met in April 2026, "projected to be operational as early as
  2027, with a ramp schedule through 2029" (10-Q of 3 November 2026). Of other requests it says it "cannot predict the
  quantity or timing". No list.

## Ontario (Canada) by size class (session 21032)

From the internal table `ieso_load_waits.csv` (written at 12:24 today; time until the IESO's list shows each stage,
from the year the list prints), by the size the list prints, in the waits table's classes. Script
`runs/c900/ieso_by_size.py`, output `.out`. Sizes in MVA or MVAR, or blank, are not converted.

| Size class | Proposals to assessment | Measured | Still waiting | Median years, measured |
|---|---|---|---|---|
| under 20 MW | 37 | 20 | 8 | 0.83 to 2.26 |
| 20 to under 100 MW | 72 | 38 | 20 | 0.64 to 2.14 |
| 100 to under 300 MW | 24 | 9 | 15 | 0.43 to 2.11 |
| 300 MW and over | 12 | 2 | 10 | none (fewer than five) |
| not a plain MW figure | 79 | 23 | 0 | 0.19 to 2.38 |

- Of 12 proposals of 300 MW and over, 10 still wait for the assessment to show complete. The ranges are wide because
  the start is only a year.
