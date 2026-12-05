# Landing requests and faults for window 1 (chain 800: the Grid, Datacenters, the start page)

Energy Research Warehouse (ERW). Started by desktop window 3 on 4 December 2026 (Samuel's word of 12:00 PST), which
read every page an SCV reviewer reaches as a hostile venture investor would
(`docs/reviews/scv-2026-12-04/hostile-read.md`). Window 3 builds nothing and lands nothing. Each row below is a fault
on a page window 1 owns, confirmed by a second agent that tried to refute it. Window 1 mends it on its own branch and
marks the row with the commit.

## Faults to mend from the hostile read

| # | Page | The exact words | What is wrong | The fix | State |
|---:|---|---|---|---|---|
| D-A3 | `cost_of_power_monthly` (read by `/cost-of-power` and Ask's starter 6) | November "691 of 721 hours" for every grid | `cost_of_power.py` line 139 inner-joins EIA demand, whose extract ends 30 Nov 00:00 UTC: every November is partial (SP15 664 h); `iso_rtm_hub_prices` holds the whole month (HB_HUBAVG 32.20 against 32.51) | `rt_simple_mean` from every price hour (demand only for the weighted figure), or refresh the demand extract before Sunday | code landed 2c783c872 (batch 4, 5 Dec 00:08 UTC); the table rebuild waits for the data lock (note) |
| D-A4 | `carbon_intensity_hourly` (Ask's starter 7, the Grid's clean view) | SPP 1 and 2 November: 0 hours | EIA's SWPP workbook has CO2 generated for all 48 hours; the connector drops a day missing CO2 consumed in some hours | Judge each CO2 measure's day on its own; rebuild 1 and 2 Nov | code landed 2c783c872 (batch 4, 5 Dec 00:08 UTC); the table rebuild waits for the data lock (note) |
| S1 | `/start` | "Tables 114", rows 20,487,683, publishers 191 | `/about` shows 107, 20,462,739, 207 | One shared `counts()` with window 2's `/about` | landed 38e490ec1 (window 2's row 23, batch 3, 4 Dec 23:39 UTC) |
| S3 | the catalogue (`/about`, `/start` counts) | `deal_counterparties` public | Its own CSV header: "License: as energy_deals (license needed since 2026-10-21)" | Hold it (a license matter: Samuel's yes first) | for Samuel: review page question 9 |
| S4 | `/start` | "Publishers 191" | Counts "ERW" and three ERW catch-alls; whole registry, not the counted tables | Deduped outside publishers of the counted tables | landed 38e490ec1 (window 2's row 23, batch 3, 4 Dec 23:39 UTC) |
| S5 | `/start`, hover | "Public tables in the warehouse" | Live catalogue's 114, not the warehouse's 601 | "Tables on the site's live catalogue" | landed 38e490ec1 (window 2's row 23, batch 3, 4 Dec 23:39 UTC) |
| S11 | `/start`, Research door | "Open the newest finding." | Nothing on `/research` has that name | "Open This week's chart" (or the name after row 19 lands) | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| S12 | `/start`, Datacenters door | "sort by a column" | Sort acts only after Show | "choose Sort by and press Show" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| S15 | `/start`, hover | "prices refresh every 15 minutes" | That table is not in the count; price tables last ran 15:22 | "the latest time a table on the site was loaded" | landed 38e490ec1 (window 2's row 23, batch 3, 4 Dec 23:39 UTC) |
| S16 | `/start`, About door | "Open Data and methods." | The link reads "Every table and source" | "Open Every table and source" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| R1-menu | every reviewer page (the site menu) | "Batteries", "Storage", "Home battery game" | The static HTML a reviewer is sent carries them as "in review" items; `Nav.tsx` swaps in the reviewer's menu only once scripts run (view-source shows them) | Build the reviewer's menu on the server from the cookie (`proxy.ts`, `reviewer.ts`) | landed 1fc5f2447 with item 10 (the server draws REVIEWER_MENUS; 'Home battery game' in 29 snapshot pages before, 0 in c800-L18-after) |
| G1 | `/grid` ERCOT, CAISO, SPP, Mix tab | section "Batteries"; "Battery units in SPP's footprint"; CAISO "Batteries at the evening peak" | A battery section and column a reviewer sees (`YourGrid.tsx` 434, `Reliability.tsx` 41, 122) | Hide when `useReviewer`, as `Network.tsx` does | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G2 | `/grid` CAISO and ERCOT, About blocks | "This evening ramp is why California has built so many batteries ..."; "adding large amounts of solar and batteries" | Battery prose (`docs/grids/caiso.md` 17, `ercot.md` 17) | Cut the clauses for a reviewer | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G3 | `/grid` CAISO, Ask examples | "What was a 4-hour battery's capture rate at CAISO's SP15 hub in March 2025?" | Battery question and figure on every CAISO tab | Replace the example | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G4 | `/grid`, license line | "caiso_battery_storage public; ... storage_daily_cycle public" | Battery table names on every view | Fold to the foot; only tables drawn | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G5 | `/grid?view=network`, story notes | "Batteries reported for this period" | Not hidden for a reviewer (`Network.tsx` 407, 443) | Hide when `useReviewer` | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G6 | `/grid` CAISO Clean, cite | "EIA's hourly CO2 estimates over EIA's net generation and demand" | That gives 202.42; page shows 192.01 (over CAISO's own supply) | Cite the real denominator | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G7 | `/grid` Lower 48 | "the latest EIA has published" | 20 hours old; newer mix hour held | "the newest hour the daily table holds" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G8 | `/grid?view=network` | "Live now"; "The live week." | 38 hours old | "Latest week held (about 1.5 days behind)" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G9 | `/grid` Lower 48 | "the same hour a week earlier" | That hour is Thanksgiving Day | Name it, or two weeks earlier | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G10 | `/grid?view=network` | "The 70 balancing authorities that report to EIA-930" | 62 report; 8 are neighbours abroad | Say so | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G11 | every grid | "Decisions on this page (... session 299)"; "(ruling 4b)" | Internal notes shown to all | Hide for a reviewer | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G12 | `/grid` SPP, Mix | "The mix in that hour" | Four hours, 65 apart | Name the hour; read `eia930_generation_latest` | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G13 | every grid | "the curtailment tracker on this site shows it" | Dead references as plain text for a reviewer | Cut or repoint | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G14 | `/grid` Lower 48 | "502,978 MW generated" | Rows add to 505,022 | Reconcile or say why | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| G15 | `/grid?view=clean` | "now and since 2018" | "now" is 68 hours old | "in the latest hour EIA has estimated" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D1 | `/cost-of-power`, headline | "paid USD 34.07 per MWh over the last twelve months, USD 29.85 million in all" | Never says wholesale energy only; delivery adds 8.81, TXU industrial 73.57 | Add "wholesale energy only, before delivery and fees" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D2 | `/cost-of-power`, foot | "Checked against: 8 published figures" | 3 agree, 3 retail gaps (-40.11, -211.63, -30.65), 2 assumptions | "Compared with 8 published figures: 3 agree within USD 1 ..." | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D3 | `/cost-of-power`, Decisions fold | "One page in the battery page's layout"; "the battery page's 10th percentile month" | Battery prose (`decisions.ts` 20, 30) | Delete the clauses | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D4 | every reviewer page, HTML | "What a battery earns", "Home battery game", "The EV game" | Visitor's menu and tabs in the HTML before scripts run | Reviewer status on the server (with R1-menu) | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D5 | All grids | "Time to connect" "100.00" | Generator queue months, false precision, stray "moload:" | "Generator queue, median months"; whole months | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D6 | `/cost-of-power` | "No wait is estimated: ERCOT publishes none." | Contradicted by the table below (13 to 16 weeks; 220 days) | Reword from the filings | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D7 | All grids hovers, Decisions | "the data machine found" (108); "(session 681)"; "document budget" | Process words | Strip them | landed in part 1fc5f2447: document budget and the Decisions fold's session line wait for a ruling |
| D8 | `/cost-of-power`, cards and chart | "USD 34.07", "USD 37.88" | No source beside them | Source line under them | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D9 | All grids | "48 rows" | 19 priced | Say so | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D10 | All grids | "All-in" | Not all-in | "Energy + transmission + capacity" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D11 | All grids | "capacity 97% above peak" | Nameplate against peak; reserve margin 11.43% | Rename; lead with reserve margin | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D12 | `/cost-of-power` | "Will the power be there?" | Price spikes, not service | "How often was power scarce?" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D13 | `/cost-of-power` | "50,277 GPUs at 1.28 kW" | 1.28 gives 50,080 | Print 1.275 | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| D14 | `/cost-of-power`, hub row | "32.79 / USD 28.65 million" | One day short; 32.7796, 28.71 | Rebuild hub files | landed: code f62c29a4a, page files rebuilt and landed 039087d20 (5 Dec 08:05 UTC) |
| D15 | `/cost-of-power` | "One month in ten of the 36" | 4 of 36 | "4 of the 36 months" | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| P1 | `/privacy` | "Two cookies exist, erw_internal and erw_view ... not used to count or follow anyone" | `erw_reviewer` (`proxy.ts` 73, until 20 Dec) counts visits and caps, unnamed | Add chain 800's draft line with the cookie, its end and use: for Samuel's yes before the switch | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| P2 | `/privacy` | "nobody can be followed from day to day" | Visits stored per reviewer label, daily totals kept 730 days | Say so, with the two years: for Samuel's yes | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| P4 | `/privacy` | "This page says exactly what is recorded" | Omits Thesis runs and the Research form's email | Draft both lines for Samuel | drafted for Samuel: review page question 8 |
| P6 | in-review page | "What a battery earns", "Home battery game" as headings | Closed battery tools named to a reviewer | One generic heading | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| P7 | in-review page | heading echoes any path, a token too | Made-up text as a heading on the domain | As P6 | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| P9 | `/privacy`, Other parties | the list | Resend, GitHub, Anthropic for Thesis missing | Draft for Samuel | drafted for Samuel: review page question 8 |
| P10 | `/start` | (missing) | End date and Ask cap told nowhere | One line with the end date and caps | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| M1 | `reviewer.ts` `NEVER` | `/data/methods/pjm_rpm_capacity_prices` the row "2026/27, 329.17", nyiso, isone, miso notes | Held figures open to a reviewer: `NEVER`'s held-grid branch matches only `/grid/` | Block pjm, miso, nyiso, isone under `/data/methods` | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| M2 | `reviewer.ts` `NEVER` | `datacenter_pays_algorithm` "USD 77.45" (NYISO), `events` | Held prices in open notes | Block, unless window 2 cuts the lines first | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| M6 | `reviewer.ts` `NEVER` | `packages` `/cost-of-power/battery`; `datacenter_cost`; `ask_ercot` seller link | Battery and seller tools named on open notes | Block the notes or agree cuts with window 2 | landed 38e490ec1 (window 2's row 23, batch 3, 4 Dec 23:39 UTC) |
| M7 | `reviewer.ts` `NEVER` | `generator_earns_algorithm`, `cost_of_power` | Seller method open | Add `generator` and `cost_of_power` | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| M10 | `proxy.ts` gate | `/seller/erw_2026_generator_hourly.csv`, `.do`, `.py` | File-extension paths exempt: closed tool's files open to anyone | Gate `site/public/seller/` and other closed tools' files | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
| L1 | `reviewer.ts` `NEVER` | `/research/2026-W45`: "Batteries discharging, Lower 48"; "model claude-sonnet-5-5, ... USD 0.0090" | Any `/research/<week>` is open to a reviewer and has no battery or internal check | Block `/research/<week>` for reviewers | landed 1fc5f2447 (batch 2, 4 Dec 22:58 UTC) |
