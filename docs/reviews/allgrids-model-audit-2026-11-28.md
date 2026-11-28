# What a datacenter pays, the All grids tab and its regions section: audited as a hostile expert would

Session 11415, 28 November 2026, chain 770 (part D), the old laptop. Read as an AI lab's siting lead who would shortlist regions from `https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions`. In the form of `docs/reviews/datacenter-model-audit-2026-11-26.md`, which audited the rest of the page and is not repeated here.

- **The head audited:** the desk's gate 3, `origin/wip/c760-g3` at `803a4501f` (chain 760's regions files built 28 November 14:10 UTC, chain 780's section). It had not landed on main at 16:37 UTC; see the foot.
- Nothing changed on main but this file and its folder of evidence (`docs/reviews/allgrids-model-audit-2026-11-28/`). No table written, no lock taken, no default moved, no model called, no build, no browser.
- Each finding's test is on its own branch, `wip/audit-allgrids-<n>`, cut from the gate's head (finding 4 stacked on finding 3). All six merge together cleanly onto the gate's head; their tests with the section's and the builder's own pass there (39 passed).

## In short

- **The arithmetic is right.** Every figure the section prints in its default view (37 places by 10 columns: 207 figures, 114 words, 49 blanks) was restated from the place files, not from `table.json` or the section's code, and agrees to the digit; `table.json` agrees with the place files in all 925 cells, value, reason, period and source. The replication makes 1,732 checks on these files (counted from the files by its own loops), the desk's "1,732 of 1,732"; it cannot run here (no demand table on this machine).
- **A region's order is reproducible from the download.** All 25 columns' sorts, restated from the CSV the section makes (raw figures, a held count empty with its reason, ties in the file's order, blanks last), equal the page's.
- **No value held for a license reaches a file, a chart or the CSV.** NYISO's, ISO-NE's and PJM's prices, MISO's (paused) and every datacenter count are null with their reason in every file; no held cell carries a month or a year. But the section's own guard was half done: a count it blanks for the site's hold was still sorted by and printed in the CSV (finding 2, mended in code; nothing moves on these files). Request 90 (`op-isone.json` says its held price source is "public") still stands on the gate's head, with two more small faults of the same files (finding 5, mended in the builder).
- **The Northwest's peak leaves out about 5 GW (finding 1, a figure).** WACM and WAUW retired on 1 April 2026 and BHBA and SWPW began that day; none reports 90 percent of the two years, so the region's sum drops all four. The same file's 2025 counts them: 64,107 MW against 58,784 MW in its own months of 2025 (+9.1 percent). The opened place lists all 24 as "its authorities".
- **What each hover did not say (finding 3, words).** The price column named no hub: each figure is the place's reference hub, a trading hub (ERCOT Hub Average, CAISO SP15, SPP North), and California's row is SP15 though four of its five authorities are not CAISO's. No clock (UTC days) and no dollars (each hour's own; the five years each year's own, 2021 beside 2025). "Active requests" are Berkeley Lab's generators and storage, not loads.
- **The trends are computed as the note says, and a trend's hover can read a season as a change (finding 4, words).** Each count's own figure agrees with its 12 months in 131 of 131 testable cells; prices equal the hour-weighted mean of their months in 38 of 38. But the hover sets November 2024 beside October 2026: in 61 of 132 trends that gap is at least twice the change over the same month a year before, and in 18 the two run opposite ways (Salt River's peak: +75.2 percent in the hover, +4.4 percent October over October).
- **What a siting lead would weigh first is not here.** In ERCOT every load zone pays more than the Hub Average the table shows, by USD 0.28 to 4.42 per MWh over the same months: a spread larger than ERCOT's gap to SPP (0.30). No delivery or capacity charge, no load interconnection wait, no substation headroom, land, water or gas.
- **Six branches:** words 3 and 4 and code 2 (move no figure, for landing); 5 (chain 760's builder, moves no figure, for the desk); 1 (a figure, for Samuel's ruling); 6 (a date, a data request).

## The ground: each file and what it does

| File | What it does |
|---|---|
| `site/app/cost-of-power/RegionsSection.tsx` | The section: the lead, the choices, the table of every place, a place opened (its file whole), A and B side by side, the CSV; the site's license hold applied to a cell (`siteHolds`) |
| `site/app/cost-of-power/regions.ts` | The pure parts: the files' shapes, the address, a figure's form (whole with commas, else two decimals), a period in words, `readCell`, `rowsShown` (the sort: the column's figures, blanks last, ties in the file's order), `colsDrawn`, `tableCsv` and the readers |
| `site/app/cost-of-power/regionsdata.ts` | Reads `index.json`, `table.json` and a place's file; the contract's example files are not drawn |
| `site/app/cost-of-power/RegionsChoices.tsx`, `RegionsDownload.tsx` | The column and kind choices, the CSV, Python and Stata downloads (made in the browser) |
| `site/app/cost-of-power/AllGridsView.tsx` | The tab; mounts the section under the hub table and one line near the top that leads to it |
| `site/data/siting/regions/` | 37 place files, `index.json`, `table.json`; built 28 November 14:10 UTC |
| `warehouse/derived/siting_regions.py` | Chain 760's builder (a daily step of the data machine) |
| `replication/siting_regions/replicate.py` | The independent replication (places, peaks and growth, imports, prices at every hub, congestion share, the operators' queue, mix and intensity, curtailment, forecast error, datacenters, the peak's years and months) |
| `docs/state/page_files_siting_regions.md`, `docs/methods/siting_regions.md` | The contract (with its dated lines) and the method note with its decisions block |
| `site/data/license_status.json`, `site/lib/license.ts` | The site's holds: `iso_hub_prices_history` for ISO-NE, MISO and NYISO rows; both datacenter tables whole |

## How every number here was computed

- **The section drawn:** `draw_default.mjs` renders `RegionsSection` with the site's own code (`site/scripts/tsx-register.mjs`) in 31 views: the default, six places opened, and each of the 25 columns sorted; it keeps each cell's words, figure, check key, held mark and hovers, and the CSV the download makes.
- **The restatement:** `restate.py`, written from the contract, reads only the place files and sets each drawn cell beside the figure the contract's words give (a price at the index's `ref_hub`, day-ahead or real-time; a section's count by its key); then `table.json` against the place files; every held cell for a figure, month or year; each default column's hover; the trends; each sort restated from the CSV.
- **Closer looks:** `look.py`, `look2.py` (the Northwest's members, held sources), `trend2.py` (hour-weighted means; the hover's two months against the same month a year before), `zones.py` (ERCOT's load zones against the Hub Average from the datacenter page's public files), `count_checks.py` (the replication's checks counted by its own loops).
- Copies of each script and its printout: `docs/reviews/allgrids-model-audit-2026-11-28/` (written to run from `runs/c770/s11415/` of a worktree).

## The arithmetic re-done (the default view)

| What the default view prints | The page | Restated | Gap |
|---|---|---|---|
| The lead | 37 places: 13 regions, 7 market operators, 17 balancing authorities; floor 5,000 MW over 1 Nov 2025 to 31 Oct 2026 | 37: 13, 7, 17; 5000, `2025-11-01..2026-10-31` | 0 |
| Columns as it opens | the first of each of the ten sections | `price.mean_da`, `congestion.share_pct`, `tightness.peak_mw`, `queue.active_mw`, `large_load.rules_n`, `mix_carbon.intensity`, `imports.net_import_share_pct`, `spare.curtailed_wind_mwh`, `forecast.operator_mape_pct`, `datacenters.facilities_n` | 0 |
| Rows | the index's order | the index's order; `table.json`'s too | 0 |
| 370 cells | 207 figures, 114 words, 49 blanks | the same, each figure its place file's value in the page's form | 0 differ |
| California | 30.27, -9.20, 61,700, 228,966, 2, not held, 17.30, 363,010, 7.62, blank | the same | 0 |
| ERCOT | 34.57, not held, 91,075, 408,002, 6, 304.20, 0.10, not held, 2.08, blank | the same | 0 |
| SPP | 34.27, 4.90, 57,964, 151,152, 14, 408.20, -1.20, 13,113,126, 8.26, blank | the same | 0 |
| `table.json` against the place files | 925 cells | value, reason's kind, period and source | 0 differ |
| The replication's count | the desk's 1,732 of 1,732 | 1,732 checks on these files (1 places, 185 peaks and imports, 204 prices, 18 congestion, 21 queue, 128 mix, 10 intensity, 4 curtailment, 74 forecast, 14 datacenters, 185 peak years, 888 peak months) | count equal; not run here |

- The full grid of 37 rows is in `restate.out`.
- **What the replication leaves out:** the queue of the regions and authorities (operators only), the large-load counts, notices, outages, reserves, the median years to operation, and the months and years of every count but the peak. A missing table makes it exit 1 with a traceback, not the 2 its own words promise for an input it cannot read (a small fault, for the desk).

## Holds: what a held source looks like, and whether any held value leaks

| Place | Price section | Price figures in any file | Source in the file | Negative-price hours |
|---|---|---|---|---|
| ISO-NE, New England | license needed (ISO-NE's terms) | none | `iso_prices_isone`: license "public", held null | license needed; source named: curtailment (CAISO; SPP) |
| NYISO, New York | license needed | none | `iso_prices_nyiso`: "public", null | license needed; source: curtailment |
| MISO, Midwest | paused | none | `iso_prices_miso`: "public", null | paused; source: curtailment |
| PJM, Mid-Atlantic | license needed (no hub listed) | none | no price source | license needed; source: curtailment |

- **Datacenters:** every count null with "license needed: the site holds datacenter_facilities ...", every list empty, both sources `internal` (request 584 answered). The column's hover then says no period or source at all (none shown), which is right.
- **No held cell carries a figure, a month or a year** for a license or a pause. Four cells held "too few" (CAISO's ZP26, day-ahead and real-time, in `op-caiso.json` and `region-cal.json`) carry three months of public prices against the contract; the page draws no trend of a held cell (finding 5).
- **The page's own guard:** a count whose table the site holds is drawn blank whatever its file carries; the sort and the CSV read the file (finding 2). On these files no cell is held by the site alone.
- **The table's blanks are what they say:** "A blank cell is a count held for a license" holds for all 49 blanks of the default view (NYISO, ISO-NE, PJM and their regions' prices and congestion; every datacenter cell).

## Trends (request 585)

| Check | Result |
|---|---|
| Cells carrying a trend | 136 (six counts); none of a license-held cell |
| The cell's own figure against its last 12 months (peak: the highest; curtailment: the sum; a mean: inside its months) | 131 agree, 5 not testable (months missing), 0 disagree |
| A price's mean against the hour-weighted mean of its 12 months (every hour held) | 38 of 38 to the file's rounding |
| Carbon intensity likewise | 7 within 0.05 to 0.43 kg CO2/MWh (hours missing within months; weights not in the file) |
| The year 2025 against the months of 2025 | 130 agree, 1 disagrees: the Northwest's peak (finding 1) |
| A small trend said as small | no hover says rising or falling; but its two named months are different months of the year (finding 4). No trend's range is under 5 percent of its mean, so the small chart's full-height scaling overstates none |

## Each claim against the code

| Claim | Where | What the code does | Verdict |
|---|---|---|---|
| "Each count is its publisher's own ... nothing is scored or ranked" | the lead | figures as filed; the order is the column's | **Right** |
| "The order is the column's, not a ranking of places" | above the table | `rowsShown`: the column's figures, blanks last, ties in the file's order | **Right**, reproducible from the CSV (25 of 25) |
| "A blank cell is a count held for a license; a word in a cell is why a count is not shown" | the lead | `Held`: license needed drawn blank, any other kind a word | **Right** |
| "A count's period and source are in its column's hover" | the lead's tip | single-source columns: yes; the price columns: each figure's own hover | **Right**, but no clock, dollars or hub (finding 3) |
| The region's tip: "its counts are its member authorities', summed" | the kind's hover | a region's price is its market's reference hub; carbon is held for 10 of 13 regions | **Partly** (finding 3 adds the price) |
| The operator's tip: "by its own authority and its own published tables" | the kind's hover | its peak is EIA-930's, its queue Berkeley Lab's | Loose, not false; left |
| "its authorities: ..." | a place opened | the index's members whole | **False for the Northwest** (finding 1) |
| "What is waiting to connect: Active requests" | table and panel | Berkeley Lab's generation and storage queue | **Unsaid that these are not loads** (finding 3) |
| A trend's hover | a place opened | first and last month held, lowest and highest, months held, whole years | **Right as figures**; the season unsaid (finding 4) |
| "retrieved ..." in every hover | source words | the coverage row's `last_run` | **False on its face for ERCOT** (finding 6) |
| "Source: 1 outlets" | large-load rules' hover | the coverage row's report field | Still meaningless; request 586 (3), still open |
| "Facilities held", "Large-load rules held", "Hours held" | labels | "held" meaning "in the table", beside "held for a license" | Two meanings of one word; for Samuel's ruling on the words (below) |

## What a siting lead's own shortlist would weigh that this does not

Sized where files on this machine allow.

| Item | Size | From |
|---|---|---|
| The price where the load settles, not the hub | ERCOT, day-ahead, Nov 2025 to Oct 2026: every load zone above the Hub Average (34.59), by 0.28 (South) to 4.42 (Austin Energy, +12.8 percent); Houston +1.32, North +1.11, West +2.62. The spread inside ERCOT, 4.14, is larger than ERCOT's gap to SPP North (0.30) and near its gap to CAISO SP15 (4.30) | `site/data/datacenter/ercot_2025.json`, `ercot_2026.json` (`zones.out`) |
| The clock of the window | ERCOT's Hub Average in standard-time months 34.59 against 34.57 in UTC months: 0.02 | the same |
| Delivery and transmission | Oncor at transmission voltage +8.81 per MWh (+25.9 percent) | the audit of 26 November, finding 1 |
| Capacity | PJM's capacity price is held for its terms; ERCOT has none | `docs/licenses.md` |
| The load's own effect on price | +0.42 per MWh at 1 GW in ERCOT (rough) | the audit of 26 November, finding 3 |
| A large load's own interconnection wait | not held: the queue column is generators' | Berkeley Lab, Queued Up |
| Substation headroom, land, water, gas, fiber, tax abatements | not held in this section (the tab's own headroom column covers ERCOT nodes) | none |
| How noisy "Growth of the peak" is | one hour against one hour: from -10.2 (BPA) to +18.2 percent (LADWP) across 37 places; a single heat wave moves it | the files |

## Findings, largest effect first

| # | Severity | Finding | Effect | Fix | Branch, head |
|---|---|---|---|---|---|
| 1 | Medium | The Northwest's peak, growth and imports leave out WACM, WAUW, BHBA and SWPW; the panel lists them as its authorities | 2025: 64,107 MW against 58,784 in its own months (+5,323 MW, +9.1 percent); the period's own effect needs the table | figure: ruling, data request | `wip/audit-allgrids-1`, `379059578` |
| 2 | Medium | A count blanked for the site's license hold was still sorted by and printed in the CSV | none on these files; the builder's first files carried the datacenter counts so | code, moves nothing | `wip/audit-allgrids-2`, `3e9f6df0f` |
| 3 | Medium | The hovers named no hub, no clock, no dollars; the queue was not said to be generators | ERCOT's zones +0.28 to +4.42 above the hub shown | words | `wip/audit-allgrids-3`, `d87551483` |
| 4 | Low | A trend's hover sets two different months of the year side by side | 61 of 132 trends: the gap twice the same-month change or more; 18 opposite | words (stacked on 3) | `wip/audit-allgrids-4`, `18ae387c7` |
| 5 | Low | Held price sources written "public" (request 90); held negative hours name the curtailment table; "too few" cells carry months | none drawn | chain 760's builder | `wip/audit-allgrids-5`, `20979423d` |
| 6 | Low | ERCOT's prices "retrieved 2026-09-26" for a period to 31 October | none on figures | data request | `wip/audit-allgrids-6`, `faeedc0c1` |

## 1. The Northwest leaves out the authorities that changed on 1 April 2026 (Medium; a figure)

- **Where.** `warehouse/derived/siting_regions.py`, `members_sum` (decision `region-sum`: a member counted when it reports 90 percent of the two years' hours); `site/data/siting/regions/region-nw.json`; the panel's "its authorities" (`RegionsSection.tsx`, `PlacePanel`).
- **Why it is wrong.** WACM and WAUW retired on 1 April 2026; BHBA and SWPW began that day (`site/data/regions/index.json`). Each reports about 17 or 7 of the 24 months, so all four leave the sum of the period and of the 12 months before: the peak (60,319 MW), the prior peak (58,784), the growth (2.6 percent) and the imports are the Northwest without them. Each of the five years is summed on its own, so 2025 counts WACM and WAUW: 64,107 MW, where the highest month of 2025 in the same hover is 58,784. A reader sees a peak that "grew 2.6 percent" and a 2025 above it. No other place has the gap.
- **The test.** `tests/test_audit_allgrids_1.py` on `wip/audit-allgrids-1`: the four members and their dates, the gap of 5,323 MW (9.1 percent), no gap elsewhere, the panel printing every member. Passes on the files. Not for landing.
- **For Samuel's ruling.** Default "left as it is". The other choice: count each member over the hours it reports (or join a retired authority to its successor), and name in the file the members counted. Effect: about +5.3 GW on the Northwest's peak (from 2025's figures); the period's own figures need the demand table (data request below).

## 2. A held count still sorted the table and reached the CSV (Medium; code, nothing moves)

- **Where.** `RegionsSection.tsx`, `TableCell` (blanks a cell `siteHolds` names), and `regions.ts`, `rowsShown` and `tableCsv` (read `readCell`, the file's figure).
- **Why it is wrong.** The section's own comment promises that "no held figure reaches the page through these files". With the builder's first files of 28 November, which carried the datacenter counts as shown (request 584), the cells were blank, yet sorted by "Facilities held" the rows took the held figures' order (on the tests' fixture: Texas, ERCOT, Southern Company, NYISO, against the file's Texas, ERCOT, NYISO, Southern Company), and the CSV printed them.
- **The fix on the branch.** `shownTable()` applies the site's holds to the table before the sort, the CSV and the cells read it. On the files of 28 November every row is as the file writes it: nothing a reader sees moves. `tests/test_audit_allgrids_2.py` with `site/scripts/test-audit-allgrids-2.mjs` (fails before the fix); the section's own test passes (107 checks).

## 3. What each hover did not say (Medium; words)

- **Where.** `RegionsSection.tsx`, `about`, `colAbout`, `TableCell`, `TrendLine`; `regions.ts`, `KIND_TIP`, `tableCsv`.
- **Why it is wrong.** The day-ahead price column read "Day-ahead price, mean, USD/MWh. Period: 1 Nov 2025 to 31 Oct 2026. Sources: CAISO, SPP, ERCOT, one a place". A siting lead cannot tell where the price is read: it is each place's reference hub, a trading hub, and a load settles elsewhere (ERCOT's zones +0.28 to +4.42 above it; California's load pays its utility's load aggregation point, not SP15). The periods are UTC days and the hours UTC, never said. The prices are each hour's own dollars, and a trend's five years set 2021 (145.62 in ERCOT, the winter storm) beside 2025 in each year's own dollars, never said. "Active requests" (408,002 MW in ERCOT) are generators and storage asking to connect; a lab reads them as load ahead of it.
- **The fix on the branch, words only.** The price columns' hover: "Each place's figure is at its reference hub (ERCOT Hub Average, CAISO SP15 trading hub, SPP North Hub; a region takes its market's): a trading hub, not the price where a load settles. Hours in UTC; each hour's own dollars, not adjusted for inflation." A price's own hover: "Day-ahead price, mean, California, at the CAISO SP15 trading hub". Every period of days: ", UTC days". A price's whole years: "each year's own dollars, not adjusted for inflation". The queue: "Berkeley Lab's queue holds generators and storage asking to connect to the grid, not loads: a large load's own wait is not in it." The region's tip names its prices' hub; the CSV's column lines say the same. Drawn to HTML with the site's own code and read once; every figure drawn is its file's own. `tests/test_audit_allgrids_3.py`; the section's test follows the period's words.

## 4. A trend's two months are different months of the year (Low; words)

- **Where.** `RegionsSection.tsx`, `TrendLine`.
- **Why it matters.** The hover names the first month held and the last: November 2024 and October 2026. Salt River Project's peak reads "3,733 in Nov 2024, 6,539 in Oct 2026", +75.2 percent; October over October it is +4.4 percent (6,263 in October 2025, in the same file). Across the files, 61 of 132 trends show a gap of at least 10 percent and twice the same-month change; 18 run opposite ways (the Northwest's peak: -2.3 percent in the hover, +6.6 percent over the same month).
- **The fix on the branch, words only.** The hover adds "Nov 2024 and Oct 2026 are different months of the year, so the gap between them holds the season, not only a change." `tests/test_audit_allgrids_4.py` measures the counts and draws the hover. Stacked on branch 3.
- **For Samuel's ruling.** Default "left as it is" beyond the words: naming the same month a year before beside the last month would put a new figure in every trend's hover.

## 5. Three faults of chain 760's files (Low; the builder)

- **Where.** `warehouse/derived/siting_regions.py`, `build_price`, `build_spare`, `Sources.key`.
- **What.** (a) A held market's price source is written license "public", held null (`op-isone.json` and the NYISO, MISO and regions' files; request 90, still so on the gate's head) while every cell it feeds is held. (b) A held market's hours of negative price name `curtailment` as their source: the panel's hover for ISO-NE read "Source: erw:iso_curtailment_monthly; Publisher: CAISO; SPP". (c) A hub held "too few" carries its months, which the contract's dated line of request 585 forbids.
- **The fix on the branch.** The held source is written `internal` with its reason (PJM's, with no hub listed, is named and held too); the negative hours name the price's source (a place with no price keeps the old key); a held mean's months and years are null. A dated line in the contract. The files change at the builder's next run. `tests/test_audit_allgrids_5.py` (3 of 4 fail before the fix; the builder's own tests pass). For the desk: chain 760's file, fixed only on this branch.

## 6. ERCOT's prices were "retrieved" before their period ends (Low; a data request)

- **Where.** `Sources.key` takes `retrieved` from `warehouse/metadata/coverage.csv`'s `last_run`.
- **What.** ERCOT's figures cover every hour to 31 October 2026; their hover says "retrieved 2026-09-26 00:09 UTC". The coverage row's last hour is 28 November: a later run extends the table without moving `last_run`. `tests/test_audit_allgrids_6.py` shows it. The date, not the figure, is wrong.

## Not covered, or left open

- **The replication was not run**: this machine holds no demand, interchange, fuel, congestion or alert table (`eia930_ba_demand_hourly` and the rest). Its check count was matched; its figures were not recomputed from the warehouse.
- **The tab's other parts** (the hub table, ERCOT nodes, "All-in", the siting card, large-load rules) were read on 26 November and not again; this audit is of the regions section.
- **A place opened, A and B**: drawn for six places and for the default; figures checked against their files by the section's own test (with every place opened, by chain 780's build reads: 10,802 figures, none differing), not restated here one by one.
- **The phone and the keyboard**: chain 780's read covers them; no browser here.

## Landing, rulings and data (returned to the chain's main session)

- **For landing (move no figure):** `wip/audit-allgrids-2` (code), `wip/audit-allgrids-3` and `-4` (words; 4 holds 3). Each after gate 3 lands, merged onto main with it.
- **For the desk (chain 760's builder, moves no figure):** `wip/audit-allgrids-5`.
- **For Samuel's ruling, default "left as it is":** finding 1 (the Northwest without WACM, WAUW, BHBA, SWPW: about +5.3 GW, +9.1 percent, at 2025's peak); finding 4's figure (the same month a year before in every trend's hover); the labels "Facilities held", "Large-load rules held", "Hours held" ("in the table", beside "held for a license").
- **Data requests:** the Northwest's peak, prior peak, growth and imports with members counted over the hours they report (and which members the current rule drops, any other place too); ERCOT's price source's retrieval date (the coverage row's `last_run` against its last hour); `replicate.py` to exit 2, not 1, when a table is missing; request 586 (3) ("1 outlets") still open.
