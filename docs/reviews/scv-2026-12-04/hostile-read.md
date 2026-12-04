# A hostile read of what an SCV reviewer sees (4 December 2026)

- Desktop window 3, Samuel's word of 4 December 12:00 PST, until the weekly limit at 14:00 PST.
- Read as a venture investor looking for reasons to say no. Nothing built, landed, locked or edited on a page; no
  model API called.
- Each figure recomputed from its warehouse table (CSV on the data machine, or the live set read only).
- Each fault found by one agent and kept only if a second agent could not refute it.
- Pushes: this file and the two request files only, each straight to main (as Samuel's word asked). A push to
  main deploys; these change no page, and no snapshot was taken (window 3 builds nothing). Rule 8 asks for one:
  for Samuel's ruling whether a docs-only push needs it.
- Owners: window 1 is chain 800 (Grid, Datacenters, `/start`, the reviewer link and its gate, `/privacy`'s
  drafts, every warehouse table); window 2 is chains 805 and 810 (Thesis, Ask, About, Data and methods, Terms,
  Research).
- Each confirmed fault is also a row in its owner's file: window 1 in `docs/state/landing_request_window1.md`,
  window 2 in `docs/state/landing_request_window2.md` (section "Faults to mend from the hostile read").

## The ten worst

- Totals: 122 confirmed faults. Thesis 16, Ask 15, Research 10, About and Start 16, Datacenters 15, Grid 15;
  beyond the six: Terms, Privacy and entry 12, Data and methods 12, Research's library 11. Window 1 has 54 rows
  in its file, window 2 has 80 (a fault owned by both is a row in each; R1's remainder after row 19 is its own row).
- Of about 600 figures recomputed, almost all match their tables. The faults are words that claim more than the
  figure, sources a VC will not accept, held figures and batteries still reachable, and an unsaid record.

1. **M1 and M2, Data and methods (window 1's `NEVER`, window 2's list): held PJM, NYISO and ISO-NE figures open
   to a reviewer.** `/data/methods/pjm_rpm_capacity_prices` shows the row "2026/27, 329.17"; `nyiso_dam_zone_prices`
   the row "N.Y.C., 45.21, 17.1, 119.6"; 21 held-grid notes in all, linked from `/data`'s list; and "NYISO ... July
   2026: USD 77.45 per MWh" in `datacenter_pays_algorithm`. Breaks the rule "no held figure on any page a reviewer
   reaches". Fix: block the four grids under `/data/methods`; drop them from the list.
2. **G1, Grid (window 1): a "Batteries" section on the Mix tab** of ERCOT, CAISO and SPP, shown to a reviewer
   ("Battery units in SPP's footprint", CAISO's "Batteries at the evening peak"). Battery prose too (G2, G3, G5).
   Breaks Samuel's ruling, said twice. Fix: hide when `useReviewer`, as `Network.tsx` does.
3. **R1, Research (window 2): four battery cards on `/research` today** ("BATTERIES ATE THEIR OWN LUNCH? FIVE
   GRIDS") and battery tables in its picker. Row 19 hides them, but has not landed, and hides them only in the
   browser. Row 19 landed at 20:20 UTC (`dd57d24c6`): the cards are hidden, but their titles are still in the page
   source, and `/research/<week>` draws a battery chart (L1). Fix: filter on the server; block `/research/<week>`.
4. **T1, Thesis R3 (window 2): "a 150 USD million Series C for SolarEdge in 2025".** SolarEdge is public
   (the same report lists it as SEDG). One such line makes a VC distrust every report. Fix: drop the row, or take
   R3 off the showcase.
5. **T2, Thesis R1 (window 2): 2016 forecasts drawn as data.** EIA-411 rows 2017 to 2027 are projections; the text
   says the series "rises to 822,751 MW in 2027" and the hover calls them "the latest values". Fix: drop or dash
   `x_projected` rows.
6. **P1 and P2, Privacy (window 1 drafts, Samuel's yes): a reviewer cookie and a per-link record `/privacy` denies.**
   "Two cookies exist ... not used to count or follow anyone"; but `/r/<token>` sets `erw_reviewer` until 20
   December, and each visit is stored as "reviewer-N: <tool>", the daily totals kept 730 days. An investor who
   reads the policy and then the source code finds the site recording him by link. Fix: chain 800's draft line,
   with the two years, before the switch goes on.
7. **D1, Datacenters (window 1): "What a datacenter pays ... USD 29.85 million in all".** It is wholesale energy
   only; the page's own delivery line adds 8.81 per MWh and TXU's industrial revenue is 73.57. Fix: "wholesale
   energy only, before delivery and fees" in the sentence. D2 ("Checked against: 8 published figures", 5 of which
   do not agree or are not figures) makes it worse.
8. **S1, S2 and M3, Start, About and Data (both windows): two counts for one warehouse,** 114 tables on `/start`
   and `/data`, 107 on `/about`; and both call "license needed" tables public (`/about`: 25 of 107; `/data`: 32
   of 114, with 4 unsettled). The warehouse itself has 601 public tables. Fix: one shared count, held tables out.
9. **T3 and T4, Thesis R2 (window 2): a market size from a report mill and a PitchBook source.** "valued at 148
   million USD in 2025 ... 1.02 billion USD by 2034" (marketintelo.com); "66 million USD USD" cited to
   pitchbook.com, which the project's own fetcher refuses. Fix: blocked domains in the search; re-run or drop R2.
10. **Battery and seller tools named where a reviewer can reach them (both windows):** the method notes (A2
    `/data/methods/ask`, M6 `packages`, `datacenter_cost`, `ask_ercot`, M7 the seller's whole method, M10 its
    downloads open to anyone), a week page with a battery chart and a model's cost (L1, `/research/2026-W45`), the Decisions fold (D3), the HTML before scripts run (D4, R1-menu: "Home battery
    game", "The EV game") and the in-review page's headings (P6: "What a battery earns"). Fix: decide reviewer
    status on the server; block `generator` and `cost_of_power` notes; gate `site/public/seller/`; one generic
    in-review heading.

Close behind: A1 and A3 (two Ask prices for one hub and week; a "complete month" that is partial for every grid);
T8 (a reviewer's own Thesis run has no warehouse table, unsaid); P3 (`/terms` labels MISO, NYISO, ISO-NE rows
"public"); M8, D7 and G11 (session numbers, file paths and "the data machine" in method notes, hovers and
Decisions blocks); G8 ("Live now" over a 38-hour-old hour).

## 1. Thesis Builder: the five showcase reports

- Read 20:00 to 20:18 UTC from the stored runs (`public.thesis_runs`, read only) and the renderer on origin/main.
  R1 datacenter grid access (`02cf36`), R2 interconnection software (`0b17c1`), R3 solar monitoring (`e22561`), R4
  nuclear life extension (`fdd20e`), R5 gas turbine supply (`9ff98f`).
- Figures: all 476 drawn chart values equal their warehouse tables; every card figure (minutes, USD, drawn,
  sources) equals the stored run. The faults are in the text around the charts and in the web sources.
- Battery or storage: no tool, game or film. Prose and three external links name batteries or storage (R1 S63
  "Can a $17M Battery Really Replace 5 Years in the Queue?", R3 S59 "BESS SCADA Integration...", R5 S35): for
  Samuel's ruling. No em dash.
- Refuter: of 25, 19 confirmed, 5 partly, 1 unchecked (from memory); none refuted. Owner of every row: window 2
  (chain 805). A re-run costs about USD 0.30 a report; dropping a report from `showcase.ts` costs nothing.

| # | Report, tab | The exact words | What is wrong | The fix |
|---|---|---|---|---|
| T1 | R3, Capital | "a 150 USD million Series C for SolarEdge in 2025" | SolarEdge is public (the same report's Incumbents: "public", SEDG; the SEC file: Nasdaq). Source S43 is verifiedmarketreports.com. A VC stops reading here | Drop the row; refuse a "Series" round for a company the report marks public; or take R3 off the showcase |
| T2 | R1, Trends 1 | "rises to 822,751 MW in 2027" (title "Five-year peak load forecast rises") | `eia411_capacity_margins_annual` rows 2017 to 2027 are EIA-411 projections made in November 2016 (`x_projected`); 11 of 30 points drawn as one plain line, and the hover calls them "the latest 30 values the publisher gives" | Drop `x_projected` rows in `series.py`, or draw them dashed as "a 2016 projection" |
| T3 | R2, Timing | "valued at 148 million USD in 2025 ... 1.02 billion USD by 2034" | The only market size in the five, from marketintelo.com, a report mill; others cited: bestantiviruspro.org, enkiai.com, market.us, dataintelo.com | Block report-mill hosts in the search; never state a market size from one |
| T4 | R2, Capital | "66 million USD USD" (Nira Energy), source S61 `pitchbook.com/profiles/company/512447-32` | PitchBook cited as a public source; the project's own fetcher refuses pitchbook.com, but `build.py`'s web search has no blocked domains (Caplight, CB Insights, Tracxn too). A license matter | Pass the refused hosts as `blocked_domains`; re-run R2 or take it off the showcase |
| T5 | R1, R2, R3, R4, R5, Incumbents | "HY", "GE" (R2); GE Vernova "not applicable" (R4); Talen "not disclosed" (R1); Tigo "private" (R3) | The SEC tickers file on this machine: HY is Hyster-Yale, GE Vernova is GEV, Talen TLN, Tigo TYGO. SCHN and MITSY (R2, R5) are in no SEC file | Take tickers and listing status from the SEC file the warehouse holds, else blank |
| T6 | R4, Trends 4 | "the fleet averaged a 91.2% capacity factor in 2025" | `eia_capacity_factors_annual` nuclear 2025 is 0.911: the same slip window 2 says sank the first run, still in the third | State the table's 91.1% |
| T7 | R2, R5, R4, trend titles | "The 2025 median build took 61 months"; "Gas capacity additions and orders rise"; "Data center behind-the-meter gas and queue growth"; "Power uprates across the fleet" | The charts show 65.3 months; the simple-cycle stock (+8.9% in ten years, no orders); grid queue requests (behind-the-meter gas is not in a queue); total nuclear capacity falling 1.7% | Title each chart by what it measures |
| T8 | `/thesis`, header and cards | "in about 3 to 5 minutes"; "Run on 4 December 2026 in 2.3 minutes for USD 0.32" | The five ran on the data machine with the warehouse's tables; a reviewer's run goes to GitHub, which holds none, so its trends come from the EIA alone. The page never says so | One line on the cards: "run on the warehouse machine; a run from this page draws EIA series only" |
| T9 | R1, R2, R5, Trends | "26.9 months in 1999"; "255 MW in 1995"; "688%" | Endpoints of one project (1999) or twelve (2000): a growth rate from an empty base | Compare five-year medians with their counts |
| T10 | R2, Trends 1 and 2; card "2 of 5" | "5.4 years"; "65 months" | One Berkeley Lab measure drawn twice (5.44 years is 65.3 months), counted as two charts | Refuse a second trend on the same measure |
| T11 | all five, tags | "(not confirmed: 55.9, 2024, 135, 1.2)"; "CVE-2022-29303 (not confirmed: 29303)" | 35 such tags; whole trends rest on unconfirmed figures; the check tags order and CVE numbers, which reads as broken | Drop a fact whose figures are all unconfirmed; keep identifiers out of the check |
| T12 | R1, R2, R5, chart source lines | "Source: ERW table interconnection_durations_summary ..." | Berkeley Lab's CC BY 4.0 data (five charts) never names Berkeley Lab or GridTracker, which its license requires | Put the publisher in the source line |
| T13 | R1, Capital | "an estimated 4 billion USD in Meta nuclear partnerships" | The same S55 gives "combined 4 GW" in Incumbents: probably a unit slip | Drop the row unless the source states dollars |
| T14 | R2, Incumbents | "Adding more features to grid-control platforms to help utilities manage increasingly complex interconnection challenges" (four rows, word for word); "10 million USD USD"; "not disclosed USD" | Generated filler and broken cells | Dedupe repeated text; render a missing amount as blank |
| T15 | R1, Timing | "61 months"; "2,061 GW" | The warehouse's own tables beside it say 65.3 months and 1,865 GW active | State the ERW figure where a table measures the claim |
| T16 | all five, Policy | the Read column | Empty in all 39 rows | Fill it or drop the column |

## 2. Ask: the eight starters and their answers

- Read 20:00 to 20:14 UTC. The page stores no answer: a click asks the model live, so chain 805's test runs
  (`erw-w2/runs/c805/ask_final8*.json`, `ask_fresh.json`) are a sample, not what a reviewer gets on Sunday.
- Figures: 14 of 16 checked equal their live-set table (Houston 27.1115 Central and 26.8335 UTC over 672
  intervals; SP15 41.9754; CAISO peak 32,785 MW at 21:00 UTC 19 Nov; ERCOT wind 2,955,880.56 MWh; curtailment
  192,591.96 and 108,660.24 MWh; queue solar 136,701.04 MW, 545; datacenter 32.513 over 691 of 721 hours; SPP
  391.1468). Two mismatches are page words: "35 days" (CAISO and PJM demand hold 31) and "up to a minute" (90.6 s).
- No starter names a battery, storage, game or film, or touches a held grid. No em dash.
- Refuter: 10 confirmed, 7 partly (restated below), 0 refuted. Owner of every row: window 2 (chain 805).

| # | Page | The exact words | What is wrong | The fix |
|---|---|---|---|---|
| A1 | `/ask`, starters 1 and 8 | "over the last 7 days" (both) | Starter 1 is answered on Central days (Houston 27.11), starter 8 on UTC days (Houston 26.83): one hub, one week, two prices a reviewer can click side by side | In the prompt, a price's "last N days" means complete local operating days; test 1 and 8 together |
| A2 | `/data/methods/ask` (the page's "Method note" link, open to a reviewer) | "the battery page `battery_stack_monthly`"; "the storage buildout" | `reviewerMay` opens everything under `/data/methods`; the note names the battery page and is a 329-line log of session numbers | Add `/data/methods/ask` to the reviewer's never list, or write a short public note |
| A3 | `/ask`, starter 6 | "at ERCOT's hub average last month" | Chosen as a complete month, but every grid's November in `cost_of_power_monthly` is partial (ERCOT 691 of 721 h, SP15 664): `cost_of_power.py` line 139 keeps only hours with EIA demand, whose extract ends 30 Nov 00:00 UTC. Full-month hub mean from `iso_rtm_hub_prices` is 32.20, not 32.51 | Let `rt_simple_mean` use every price hour (demand only for the weighted figure), or refresh the demand input before Sunday |
| A4 | `/ask`, starter 7 | "in the latest complete month" | SPP's November has no hours on 1 and 2 Nov in `carbon_intensity_hourly`: EIA gives CO2 generated for all 48 hours, but the connector drops a day missing CO2 consumed; so the answer falls back to October | Judge each CO2 measure's day on its own and rebuild 1 and 2 Nov (window 1 owns the table: a row there too) |
| A5 | `/ask`, answer table | the Source cell, e.g. "caiso:PRC_INTVL_LMP;...;miso:rt_lmp_final;..." | Raw report codes for the whole table, naming MISO (a paused publisher) under an ERCOT answer | Show the publisher names of the rows read (`tools.ts` already builds them) |
| A6 | `/ask`, intro and tip | "Every figure is shown beside the table it came from."; "a number that cannot be traced to one is not shown" | The check passes a number that matches any number in the turn, even one the question supplied (`docs/methods/ask.md` line 9): it is not proof the figure is right | "Every figure is checked against the query results it came from" |
| A7 | `/ask`, starters 1, 3, 8 | "over the last 7 days"; "last month" | Relative windows: no figure chain 805 checked will be the one a committee member gets; Sunday's window was never asked | Fixed dates or a closed month in the question, or re-ask all eight on Sunday morning |
| A8 | `/ask`, starter 6 answer | "last run on 29 November" (stored f6) | The model gave a table stamp as the cause of the partial month; the cause is A3. On Sunday it may write "last run 4 December" beside 691 of 721 hours | As A3; derive the Read date from the rows read |
| A9 | `/ask`, intro | "A question about US power and gas" | Prices only for ERCOT, CAISO and SPP; gas is three daily spot series | "About ERCOT, CAISO and SPP prices, US demand and generation, and fuel spot prices" |
| A10 | `/ask`, while busy | "this can take up to a minute" | Starter 6 took 90.6 s; the route allows 120 | "up to two minutes" |
| A11 | `/ask`, tip | "At most 10 questions an hour." | A review link also caps 20 a day, shared by every browser on the link | Add "and 20 a day for this link" |
| A12 | `/ask`, starter 6 | "What did power cost a datacenter" | Answered with a wholesale hub energy price, no delivery, capacity or tariff: a VC who runs a datacenter will say that is not what it pays | "What was the average real-time energy price at ERCOT's hub average last month?" |
| A13 | `/ask`, the model's rules | `forms.ts` lines 133 to 136; spec rule 9 "the battery page" | Ask is taught to read battery and storage tables and nothing filters them for a reviewer (from the code; no model call made) | For a reviewer, refuse battery and storage tables |
| A14 | `/ask`, answer g1 | "see /board for those" | `/board` is in review and not on the reviewer list (plain text, not a link) | Drop the pointer in `spec.json`, or name `/grid` |
| A15 | `/ask`, tip | "35 days" | CAISO and PJM demand hold 31 days | "about a month" |

## 3. Research: the fourteen findings

- Read 20:00 to 20:20 UTC. Row 19 (`wip/c810-research`, now at `867cef54b`, not the `85a02f188` the row names)
  has not landed: main still serves the old `/research` (screenshot `walk_main_1280/research_1280.png`).
- Figures: all fourteen findings' two figures recompute from their tables (e.g. 49.737 and 1.797 USD billion;
  14.022 and 0.105 percent; 78.711 and 28.082 TWh; 362.13 and 604.46 kg; 1,371.12 and 9,717.93). All nine p values
  recompute. The faults are in definitions, words and the approval document.
- Refuter: 6 confirmed, 8 partly, 4 refuted. Owner of every row: window 2 (chain 810).

| # | Page | The exact words | What is wrong | The fix |
|---|---|---|---|---|
| R1 | `/research` on main, as a reviewer | "BATTERIES ATE THEIR OWN LUNCH? FIVE GRIDS"; "WHERE A BATTERY'S DAY SWINGS MOST"; table picker `battery_stack_monthly`, `caiso_battery_storage` | Four battery cards and three battery tables visible today: `reviewer.ts` blocks only `/research/card/batteries_*` addresses, not cards drawn on `/research`. Row 19 hides them, but in the browser: the page source still carries the titles (10 and 3 times) | Land row 19 before Sunday; filter battery cards and tables on the server, not in `InternalOnly` |
| R2 | `research-queue.md` (what Samuel approves) | "40.8 percent" (finding 6); "84 TWh ... 1,493 TWh" (finding 13) | The page's `findings.json` says 40.9 and 87 of 1,503, which recompute (40.926; 86.62, rank 4, 1,503.31): Samuel would approve sentences that are not the ones shown | Regenerate the doc from `findings.json` before he rules |
| R3 | `/research` after row 19 | "No finding has been approved yet." | All 14 are `approved: false`: if row 19 lands before Samuel's yes, the headline slot is empty | Get the yes first, or land without the daily section |
| R4 | finding 8 | "CO2 emitted per MWh of U.S. electricity" (362 kg in 2022) | Power-sector CO2 (`eia_co2:US:EC:TO`) over all-sector generation (sector 99): two scopes; the sector's own figure is about 3 to 4 percent higher (an estimate from AEO2026) | Name both scopes in the sentence, or pull sector-98 generation |
| R5 | finding 1 | "U.S. private datacenter construction, USD billion, 2014-2025" | A 27-fold rise in nominal dollars; "nominal" is only in the source line, which shows after the animation ends | Add "nominal" to the sentence |
| R6 | finding 5 | "the fleet ran at 97.4 percent" | An unweighted mean over reactors, counting units listed at 0 (TMI-1 2020, Indian Point 2 for 271 days of 2021, ...): 97.8 and 79.2 without them | "the average reported reactor"; title "power level" |
| R7 | finding 4, title | "Midday power price in four ERCOT load zones" | The chart is a percent of the all-hours mean, not a price | "Midday real-time price as a percent of the all-hours mean" |
| R8 | `research-queue.md` and main's `/research` lead | "p under 0.01, the rise or fall is unlikely by chance"; "734 of 734 figures agree" | The sign-flip test assumes independent yearly changes, which these series are not; "734 of 734" recomputes the same rows twice and passed R4 | "arithmetic checked two ways"; drop "unlikely by chance" |
| R9 | every finding, Facts | "Read 4 December 2026" | The date the ERW read its own table; the publisher's data were taken from 2 October (LBNL) on | Add "taken from the publisher on <retrieved>" |
| R10 | finding 10 | "Grid connection wait before operation, 2014-2025" | 2014 is a one-year spike; the source line does not name the cohort | Say 2014 was a high year, or use five-year medians |

## 4. About and Start

- Read 20:00 to 20:20 UTC from the code (origin/main), the live catalogue (197 rows, read only), STATUS.md and
  the license records. `runs/c800/prod_about.html` and `prod_start.html` are the in-review page, not these pages.
- Figures: every count recomputes exactly by its page's own rule. `/start`: 114 tables, 20,487,683 rows, 191
  publishers, newest 2026-12-04 18:48:39 UTC. `/about`: 107, 20,462,739, 207 publishers, 586 reports. `/data`:
  114. The three hub prices on `/about` (35.26, 42.3227, -0.9207) equal `iso_rtm_hub_prices`.
- The warehouse itself: 718 tables, 601 public, 176,074,206 public rows (STATUS.md). Both pages count the live
  catalogue, about a sixth of it.
- The `/start` sentence is word for word. No battery, storage, game or film named or linked ("Play" is the
  replay control). No em dash.
- Refuter: 8 confirmed, 11 partly, 1 unverifiable (needs a model call), 3 refuted.

| # | Page | The exact words | What is wrong | The fix | Owner |
|---|---|---|---|---|---|
| S1 | `/start`, `/about`, `/data` | "Tables 114" (`/start`, `/data`) against "107" (`/about`); rows 20,487,683 against 20,462,739; publishers 191 against 207 | Three pages, two sets of counts for one warehouse: the first thing a VC cross-checks | One shared `counts()` for all three pages | window 1 (`/start`) and window 2 (`/about`, `/data`) |
| S2 | `/about`, visible and hover | "A table is public only when every one of its sources allows republication."; "Public tables are those every source allows the ERW to republish" | The 107 include 25 tables marked "license needed" (1,428,357 rows); 8 are wholly NYISO, ISO-NE or MISO (242,107 rows: `isone_dam_zone_prices`, `nyiso_rtm_zone_prices`, ...) | Drop a table whose every row is a held grid's; say "tables with public rows" | window 2 |
| S3 | `/about`, license hover | "takes the most restrictive license among them" | `deal_counterparties` is counted public though its own CSV header says "License: as energy_deals (license needed since 2026-10-21)" | Hold `deal_counterparties` (a license matter: for Samuel's yes) | window 1 (catalogue), for Samuel |
| S4 | `/about` "Publishers 207", `/start` "Publishers 191" | "publishers whose own reports the tables are read from" | Counted from the whole source registry, not the counted tables: 476 of 586 reports name none; "ERW" and three catch-alls counted; CAISO spelled three ways, EIA two; the counted tables trace to about 25 outside publishers | Count deduped outside publishers of the counted tables' sources | window 2 (`/about`), window 1 (`/start`) |
| S5 | `/start`, hover | "Public tables in the warehouse" | They are the live catalogue's 114, not the warehouse's 601 | "Tables on the site's live catalogue" | window 1 |
| S6 | `/about`, the map | "And one context layer, the same tables for every tool, is what each tool draws on." | The map shows two tools (`/grid` 10 tables, `/cost-of-power` 3); Ask, Research and Thesis are absent | Give Ask and Research real table lists in `pages.ts`, or "the tools below" | window 2 |
| S7 | `/about`, step 1 | "keeps it exactly as received" | Of the 107: 60 source, 37 derived, 10 read by a model (e.g. `utility_large_load_rules`); no step says so | One line on derived and model-read tables and their checks | window 2 |
| S8 | `/about` | "consolidated into one shape" against "one of three shapes" | Both visible on one page | "one standard" in the first line (owner's wording: for Samuel) | window 2 |
| S9 | `/about`, glossary | "most ERW tables come from it" (EIA) | 179 of 718 | "more ERW tables come from it than from any other publisher" | window 2 |
| S10 | `/about` | "built at Stanford's GSE, Doerr, and Engineering schools"; "Samuel Enrique Camacho, with Ben Domingue and Khalid Osman." | Mandated words, but nothing on the page backs Doerr or Engineering, and no roles: the first thing an investor asks | For Samuel: a program or advisor for each school, one role each | window 2, for Samuel |
| S11 | `/start`, Research door | "Open the newest finding." | Nothing on `/research` is called that; and "each card downloads its data, its Stata do-file and its Python file" fails (14 csv, 12 py, 11 do) | "Open This week's chart" | window 1 (door), window 2 (Research) |
| S12 | `/start`, Datacenters door | "sort by a column" | Sort by acts only after Show is pressed (`AllGridsForm.tsx` 91 to 99) | "choose Sort by and press Show" | window 1 |
| S13 | `/about`, the map | "Cost of power" | The menu calls it "Datacenters" | Use the menu label | window 2 |
| S14 | `/about`, the map | `/grid`'s tables | Omits `carbon_intensity_daily`, `eia930_daily_interchange`, `eia930_event_hourly_interchange`, which `/grid` names | Add the three to `/grid`'s `tables` in `pages.ts` | window 2 |
| S15 | `/start`, hover | "The latest time any table was refreshed ... prices refresh every 15 minutes" | The 15-minute table is not in the count; the catalogue's price tables last ran 15:22 | "the latest time a table on the site was loaded" | window 1 |
| S16 | `/start`, About door | "Open Data and methods." | The link on `/about` reads "Every table and source" | "Open Every table and source" | window 1 |

## 5. Datacenters and its All grids view

- Read 20:00 to 20:25 UTC from the code (origin/main), the warehouse CSVs, the live set (read only), and the
  text of a local reviewer build already running for chain 800 (port 3863, `75514f686`, styling apart the same
  as main). Production was not opened.
- Figures: the default case recomputes exactly from `ercot_zone_prices_history` (LZ_NORTH real time, Nov 2025 to
  Oct 2026): 34.07, USD 29.85 million, 876,000 MWh, bad month 37.88 (Aug 2026), USD 0.0678 per GPU-hour. So do
  transmission 7.83 and 8.62, the 4 hours at USD 1,000 and up (USD 446,175), carbon 301.82 kg, the large-load
  status (8,927, 3,900, 3,675 MW) and every All grids day-ahead row for ERCOT, CAISO and SPP North.
- Mismatches, small: SPP South day-ahead 28.97 (table 28.95); hub real-time rows short by a day (HB_NORTH 32.79
  over 8,736 hours, USD 28.65 million, where the full 8,760 hours give 32.7796, USD 28.71 million).
- No held figure leaks. Storage appears in the headroom hover (allowed: mix).
- Refuter: 7 confirmed, 17 partly, 1 refuted in part (the Texas delivery licence: the owner ruled it shown).
  Owner of every row: window 1 (chain 800).

| # | Page | The exact words | What is wrong | The fix |
|---|---|---|---|---|
| D1 | `/cost-of-power`, headline | "What a datacenter pays"; "paid USD 34.07 per MWh over the last twelve months, USD 29.85 million in all: USD 0.0678 per GPU-hour for power alone." | The heading and sentence never say wholesale energy only. The page's own figures: Oncor delivery adds 8.81 per MWh; TXU's industrial revenue is 73.57. A VC who has built a datacenter calls this half the bill. The tip "What the figure leaves out" sits below | Add "wholesale energy only, before delivery and fees" to the sentence |
| D2 | `/cost-of-power`, foot | "Checked against: 8 published figures (EIA, Lazard, the Annual Technology Baseline)." | 3 of 8 agree within USD 1 (ICE traded prices); 3 are retail prices with gaps of -40.11, -211.63, -30.65; 2 are assumptions, not figures | "Compared with 8 published figures: 3 agree within USD 1, 3 are retail prices that add delivery" |
| D3 | `/cost-of-power`, Decisions fold | "One page in the battery page's layout"; "the mirror of the battery page's 10th percentile month" | Battery named in prose; closed by default but one click opens it (`site/lib/decisions.ts` 20, 30) | Delete the two battery clauses |
| D4 | every reviewer page, HTML before scripts run | "What a battery earns", "Home battery game", "The EV game", "Batteries by place" | The server renders the visitor's menu and tabs; the reviewer's view appears only once scripts run (known gap, `progress_c800.md` line 70) | Decide reviewer status on the server (same row as R1-menu) |
| D5 | All grids, "Time to connect" | "100.00" (CAISO), "45.80" (ERCOT), "84.60" (SPP) | A generator's queue months under a datacenter heading, two decimals of false precision; a stray "moload:" token | Head it "Generator queue, median months"; whole months |
| D6 | `/cost-of-power` | "No wait is estimated: ERCOT publishes none." | Printed whatever the data (`LoadAnswers.tsx` 305); the table below lists ERCOT's "13 to 16 weeks, expected", "approximately 220 days, measured" and the commission's 60 days | "ERCOT's monthly report gives no wait; filings below state 13 to 16 weeks of study and 60 days" |
| D7 | All grids, hovers; Decisions fold | "the data machine found" (108 times); "(session 681)"; "queue/done/050-night-23-october-code-allgrids.md"; "(lib/datacenter.ts, DEFAULTS.mw)"; "not read (document budget)" | Process words a reviewer reads as a log, not a product | Strip session, file and process words from public hovers |
| D8 | `/cost-of-power`, headline cards and chart | "USD 34.07", "USD 37.88", "USD 0.0678" | No source beside them; the only attribution is the table list at the foot | A source line under the cards and the chart |
| D9 | All grids | "Every hub and load zone ... 48 rows" | 19 rows are priced (ERCOT 14, CAISO 3, SPP 2), never said | "19 priced rows in 3 of 7 grids" up front |
| D10 | All grids, header | "All-in" (44.32 at LZ_NORTH) | Its own hover says it is not the whole bill | "Energy + transmission + capacity" |
| D11 | All grids | "capacity 97% above peak" (ERCOT) | Nameplate, solar and wind at full rating, against peak; ERCOT's reserve margin in the same cell is 11.43% (the hover says "Not a reserve margin") | Rename the column; lead with the reserve margin |
| D12 | `/cost-of-power` | "Will the power be there?" | Answered with a count of price spikes, not whether 100 MW can connect or be served | "How often was power scarce?" |
| D13 | `/cost-of-power`, scenarios | "50,277 GPUs at 1.28 kW" | 1.28 kW gives 50,080; the headline uses 1.275 | Print 1.275 kW |
| D14 | `/cost-of-power`, hub row | "a flat load 32.79 / USD 28.65 million / the load zone is 1.28 per MWh above its hub" | Hub file one day short (8,736 h); full year 32.7796, USD 28.71 million, gap 1.29 | Rebuild the hub price files from the table |
| D15 | `/cost-of-power` | "One month in ten of the 36 ... cost this or more" | 4 of 36 | "4 of the 36 months" |

## 6. The Grid tool

- Read 20:00 to 20:25 UTC from the code (origin/main), the live set (read only), the warehouse CSVs and the
  reviewer walk on main (`erw/runs/c800/walk_main_1280`).
- Figures: about 40 checked; they match their tables. Examples: Lower 48 demand and every fuel share; SPP North
  day-ahead 30.86, real-time 10.68, peak 35.28, off-peak 22.03, 30-day 28.58; CAISO net import 3,954 MW over 11
  ties; ERCOT demand 50,556 and the 38-hour lag; SPP storage 1,609.5 MWh. CAISO's 192.01 kg recomputes (4,329.17 t
  over CAISO's own supply), but its cite names a different denominator (G6).
- Nothing on `/grid` asks whether the reader is a reviewer except the Network view's three switches. No open
  `wip/c800-*` branch removes any of the battery content below.
- Allowed, flagged only: battery and storage as fuels in every mix, capacity list and SPP's queue; "Play" and
  "Play the year" are animation controls. PJM, MISO, NYISO and ISO-NE rows carry EIA-930 figures, which are
  public (refuted as a fault). Whether to hide them for a reviewer, as the picker does, is for Samuel.
- Refuter: 8 confirmed, 13 partly, 3 refuted. Owner of every row: window 1 (chain 800).

| # | Page | The exact words | What is wrong | The fix |
|---|---|---|---|---|
| G1 | `/grid?grid=spp`, ERCOT and CAISO, Mix tab | section "Batteries": "Discharged 376 MWh / Charged 0 MWh"; "Battery units in SPP's footprint"; "MW is how fast a battery can deliver power"; CAISO "Batteries at the evening peak" | A whole battery section a reviewer sees (`YourGrid.tsx` 434, `Reliability.tsx` 41 and 122): Samuel's ruling, said twice. SPP's block also shows "Charged 0 MWh" every day and a stale 2026-11-30 | Hide the section and the column when `useReviewer` (as `Network.tsx` does) |
| G2 | `/grid?grid=caiso` and `?grid=ercot`, About blocks | "This evening ramp is why California has built so many batteries ... you can see that daily cycle in the battery block on this page" (`docs/grids/caiso.md` 17); "adding large amounts of solar and batteries" (`ercot.md` 17) | Battery prose, pointing at G1's block | Cut the battery clauses from the reviewer's text |
| G3 | `/grid?grid=caiso`, Ask examples | "What was a 4-hour battery's capture rate at CAISO's SP15 hub in March 2025?" (answer "216.5 pct") | A stored battery question and figure on every CAISO tab (`grid_ask_examples.json`, `caiso.examples[3]`) | Drop it, or replace it with a non-battery example |
| G4 | `/grid`, every grid, license line under the title | "caiso_battery_storage public; ... storage_capacity public; storage_daily_cycle public" | Battery table names on every view, even the Lower 48 | Fold under "Tables and licenses" at the foot; drop tables not drawn for that grid |
| G5 | `/grid?view=network`, story notes | "Batteries reported for this period"; "Demand and batteries are not held by day" | Not hidden for a reviewer (`Network.tsx` 407, 443) | Hide the battery clauses when `useReviewer` |
| G6 | `/grid?grid=caiso&view=clean`, cite | "EIA's hourly CO2 estimates over EIA's net generation and demand" | That denominator gives 202.42 kg; the page shows 192.01, which is EIA's CO2 over CAISO's own supply | Cite "over CAISO's own supply, imports excluded" |
| G7 | `/grid` (Lower 48), now | "In the hour starting 2026-12-03 23:00 UTC, the latest EIA has published" | About 20 hours old at the walk; the live set held a newer Lower 48 mix hour (03:00 UTC on 4 Dec) | "the newest hour the daily table holds", or read the newer hour |
| G8 | `/grid?view=network` | "Watch: Live now"; "Showing: The live week." | The newest hour shown was 38 hours old (the age is stated below the chart) | "Latest week held (about 1.5 days behind)" |
| G9 | `/grid` (Lower 48) | "more than the 458,650 MW of the same hour a week earlier" | The hour a week earlier is 6 pm ET on Thanksgiving Day (SPP's is Black Friday); nothing says so | Name the holiday, or compare with the same hour two weeks earlier |
| G10 | `/grid?view=network` | "The 70 balancing authorities that report to EIA-930" | 8 of the 70 are Canadian or Mexican neighbours that file nothing; 62 report | "62 balancing authorities and 8 neighbours abroad" |
| G11 | every grid | "Decisions on this page (the owner's rulings of 18 October 2026, session 299)"; "(ruling 4b)"; "check key" | Internal notes drawn for everyone | Hide the block for a reviewer |
| G12 | `/grid?grid=spp`, Mix | "The mix in that hour" | The paragraph spans four hours, 65 apart; the mix is 17 hours older than the demand hour | "The mix in the hour starting <hour>"; read `eia930_generation_latest` |
| G13 | every grid, links shown as plain text | "the curtailment tracker on this site shows it" (`docs/grids/spp.md` 17); "The Energy Digest"; "All datacenters" | For a reviewer, links to closed pages become text that points at nothing | Cut the sentences for a reviewer, or point to an open page |
| G14 | `/grid` (Lower 48), mix table | fuel rows against "502,978 MW generated" | The rows add to 505,022 (SPP: 33,734 against 33,709) | Say the rows are by fuel and need not add, or reconcile |
| G15 | `/grid?view=clean`, lead | "How much CO2 the power carries, now and since 2018" | "now" is an hour about 68 hours old | "in the latest hour EIA has estimated, and since 2018" |

## 7. Terms, Privacy and the reviewer's entry (beyond the six)

- Read 20:27 to 20:40 UTC from the code (origin/main), the source registry and the live set (read only). These
  pages are on Samuel's reviewer list; the six items above did not cover them.
- Figures: "586 data sources" and 80 news outlets match the table shown (the registry holds 694; 108 held).
  The reviewer cookie's end (2026-12-20 23:59:59 UTC), the 730-day keeping of daily counts and Ask's 20 a day are
  stated on no page a reviewer reads.
- Supabase holds no reviewer visit rows yet (the link is switched off).
- Refuter: 9 confirmed, 6 partly, 0 refuted.
- Owners: `/terms` is window 2's. `/privacy`'s words are Samuel's (window 1 drafts them). The in-review page and
  `/r/` are window 1's.

| # | Page | The exact words | What is wrong | The fix | Owner |
|---|---|---|---|---|---|
| P1 | `/privacy`, `/terms` | "Two cookies exist, erw_internal and erw_view ... They last 90 days ... not used to count or follow anyone"; "The two cookies the site can set are for people reviewing it, after they open the internal view." | `/r/<token>` sets a third, `erw_reviewer` (`proxy.ts` 73), until 20 December; it labels visit counts and counts the caps. It also contradicts "Never recorded: ... any identifier kept in your browser" | Name the cookie, its end and its use on both pages (chain 800's draft line, `scv-2026-12-04.md` line 57, plus the keeping period) | window 1 drafts, Samuel's yes (`/privacy`); window 2 (`/terms`) |
| P2 | `/privacy` | "keeps no profile of anyone"; "nobody can be followed from day to day" | Once the switch is on, each visit is stored as "reviewer-N: <tool>" with path and event, and the daily totals are kept 730 days (migration 028, 173 to 179), shown "By reviewer link" on `/internal/usage`. Samuel knows which label is whom | Say so before the switch goes on, with the two years | window 1 drafts, Samuel's yes |
| P3 | `/terms`, source table | "public" beside 4 MISO, 5 NYISO and 5 ISO-NE rows (one MISO row noting "terms forbid automated access") | `license_verdicts.csv` says "needs written permission" for all three; the site shows these grids as "license needed" and closes them to reviewers | Take the label from the verdict, not the `sources.csv` licence column | window 2 |
| P4 | `/privacy` | "This page says exactly what is recorded" | Omits Thesis runs (niche, stage, geography stored: 35 rows since 6 October; the niche goes to Claude and GitHub) and the Research form's question and email | Add both, each with how long and who receives it | window 1 drafts, Samuel's yes |
| P5 | `/privacy` | "/storage"; "the battery game" (four sections, prose) | Battery named on a reviewer page (waits on Samuel's question 5) | Generic examples ("a page in review") | Samuel's yes |
| P6 | in-review page at a closed address | headings "What a battery earns", "Home battery game", "Storage", "Batteries in every authority and state", "The shoulder hours", then "This tool is in review and will open when it is approved." | A reviewer who types or follows a closed address learns the battery tools exist and are coming | One generic heading for every closed address | window 1 |
| P7 | in-review page | heading echoes the address: `/r/<token>` with the switch off prints the token | The token, or any made-up hyphenated path, becomes a heading on the site's domain | As P6 | window 1 |
| P8 | `/terms`, footer | the repository link | The repository is public: one click reaches the battery tools, the games and the review notes (these files included) | For Samuel: drop the link for a reviewer, or accept it | window 2, Samuel's yes |
| P9 | `/terms`, `/privacy`, "Other parties" | the list of parties | Omits Resend (subscriber addresses), GitHub (runs Thesis jobs) and Anthropic for Thesis | Add them | window 1 drafts (`/privacy`); window 2 (`/terms`) |
| P10 | no page | (the reviewer's limits) | No page a reviewer reads states the 20 December end or Ask's 20 a day; with the switch off or after the end, the reviewer sees "in review", the wrong reason | One line on `/start` with the end date and the caps | window 1 |
| P11 | `/terms` | "The data are shown as their sources publish them" | Derived tables and model-written text (Ask, Thesis) are not; Thesis is not named on `/terms` | "Source tables as published; derived tables and model-written answers are marked and can be wrong" | window 2 |
| P12 | `/terms` | (missing) | No contact address, no date, no liability or governing-law line, no retention for most stored items | For Samuel: a contact and a date at least | window 2, Samuel's yes |

## 8. Data and methods, and the method pages a reviewer can open (beyond the six)

- Read 20:27 to 20:50 UTC from the code (origin/main `c6fdcb46b`), `docs/methods/`, the live catalogue (read
  only) and the license record.
- `reviewerMay` opens everything under `/data/methods` that `NEVER` does not block. That is 594 of 624 notes.
  `NEVER` has no term for `generator`, `cost_of_power`, `pjm`, `miso`, `nyiso` or `isone` under `/data/methods`:
  its held-grid branch matches only paths under `/grid/`. A note renders its markdown tables as written.
- Figures: 207 publishers, 114 tables and 593 notes match their sources. The Rows column matches coverage for 112
  of 114 (`ercot_all_hub_prices_history` 3,131,856 against 3,135,456 in the CSV; `eia930_daily_total_interchange`
  217,898 against 218,262: the catalogue lags).
- Refuter: 19 confirmed (5 narrowed), 1 partly. It found one more fault (M10). Owners: `/data` and the notes'
  words are window 2's; `reviewer.ts`, `proxy.ts` and the gate are window 1's.

| # | Page | The exact words | What is wrong | The fix | Owner |
|---|---|---|---|---|---|
| M1 | `/data/methods/pjm_rpm_capacity_prices`, `nyiso_dam_zone_prices`, `isone_rtm_zone_prices` and 18 more held-grid notes, all linked from `/data`'s list | the row "2026/27, 329.17"; the row "N.Y.C., 45.21, 17.1, 119.6" | Held PJM, NYISO and ISO-NE figures open to a reviewer (PJM "needs a paid license"; NYISO, ISO-NE, MISO "needs written permission") | Add the four grids' names to `NEVER` under `/data/methods` and to the list's filter | window 1 (`NEVER`), window 2 (the list) |
| M2 | `/data/methods/datacenter_pays_algorithm` (under Cost of power), `events` | "NYISO, the New York City zone, day-ahead, July 2026: USD 77.45 per MWh" (line 550); NYISO, MISO, ISO-NE prices in `events.md` 129, 138 | Held prices inside open notes | Cut the held lines, or shut the notes to reviewers | window 2 (words), window 1 (`NEVER`) |
| M3 | `/data`, lead and box | "Every public table"; "114 public tables" | By the license record 78 are public, 32 need a license, 4 are unsettled (the 32 rows do say "Held") | "114 tables: 78 public, 36 held or unsettled" | window 2 |
| M4 | `/data`, four large-load rows | "public" (License column) and "Not public (unsettled)" (tools column) | One row says both, and links to Redivis though release v1 leaves them out | One status from the license record; no Redivis link | window 2 |
| M5 | `/data`, Sources by publisher | NYISO "public" (5 tables, all held); Amazon, Google, Microsoft, Equinix "public" | Held publishers called public | Label from `license_verdicts.csv` | window 2 |
| M6 | `/data/methods/packages` (linked from `/data`), `datacenter_cost`, `datacenter_pays_algorithm`, `grid_network`, `ask_ercot` | `/cost-of-power/battery` (packages 210, 211); "beside "What a generator earns" and "What a battery earns""; "the battery page" (6 lines); "[What a generator earns](/cost-of-power/seller)" | The battery and seller tools named and linked on notes a reviewer opens; about ten more call the battery page "live" (`ercot_as_prices_rollup.md` 11, `policy_monitor.md` 302) | Shut `generator`, `cost_of_power` and battery-naming notes to reviewers, or cut the clauses | window 1 (`NEVER`), window 2 (words) |
| M7 | `/data/methods/generator_earns_algorithm`, `cost_of_power` | the seller tool's whole method; 49 battery lines | Open by address | Add to `NEVER` | window 1 |
| M8 | every open note | "Version 14, session 7203 ... (chain 302) ... `queue/done/302-day-16-november-oldlaptop-...md`" (`siting.md` 3) | 593 of 594 cite session numbers, 552 chain numbers, 250 the data machine, the owner or Samuel; `grid_network` is 19,401 words with 172 paths: a reviewer reads a work log | Shut the list to reviewers, or a short public summary per tool | window 2 |
| M9 | `/data` | "Every method note (593), one for each table and tool" | `window2.md` says this list "goes"; it is still drawn (`page.tsx` 100 to 110) and exposes M1, M6 | Remove it for a reviewer as planned | window 2 |
| M10 | `/seller/erw_2026_generator_hourly.csv`, `.do`, `.py` (`site/public/seller/`) | (files) | Any path with a file extension is exempt from the gate, so the seller tool's downloads are open to anyone, not only reviewers; the note draws them as live links | Gate `site/public/seller/` (and every closed tool's public files) | window 1 |
| M11 | `/data`, rows | 36 rows "Redivis" | Link only to a Redivis dataset the page calls closed; its status line is 69 days old | Drop the link until released | window 2 |
| M12 | `/data`, methods index | 22 of 27 tool groups | Tools a reviewer cannot open | Show only open tools' groups | window 2 |

## 9. Research's library cards, Today's chart and This week's chart (beyond the six)

- Read 20:50 to 21:05 UTC. Row 19 landed at 20:20 UTC (`dd57d24c6`, gate `f92ea0c0a`), so R1 is now half
  mended: the battery cards are hidden for a reviewer, but only in the browser (their titles are still in the page
  source). Today's chart and This week's chart sit inside `InternalOnly`, so the same holds for them.
- A reviewer sees eight library cards: gas_sets_price, queue_divorce, peak_hour_grids, who_rescues_whom,
  negative_prices_west, impact_study, siting_flexible, siting_gigawatt. The six cards built from the warehouse
  have their csv, .py and .do in `site/public/findings`, and each csv matches its card. The two siting cards say
  "not held".
- Figures: almost all recompute (gas_sets_price ERCOT 38.756, 40.890, 35.331, 52.842; queue 3,590.66 GW over
  22,348 requests; impact_study's five means and the 2,019.68 difference; siting energy 33.21 and 34.59). One
  mismatch: L4.
- Refuter: 8 confirmed, 7 partly. It found one fault worse than any on the list (L1). Owner of every row: window 2
  (chain 810), except the gate in L1 (window 1).

| # | Page | The exact words | What is wrong | The fix | Owner |
|---|---|---|---|---|---|
| L1 | `/research/2026-W45` (any `/research/<week>`) | "Batteries discharging, Lower 48"; "Note: model claude-sonnet-5-5, ... USD 0.0090" | Reviewers may open any address under `/research`, and `research/[week]/page.tsx` has no battery or internal check: a battery chart, a model name and a cost, by typing the address | Block `/research/<week>` for reviewers (`NEVER`); draw internal parts on the server only | window 1 (`NEVER`), window 2 (the page) |
| L2 | siting_gigawatt | "paid least ... at ERCOT HB_WEST: USD 41.83" | An ERCOT load pays its load-zone price, not a hub's. Among load zones LZ_SOUTH is cheapest (34.86 day-ahead, 43.49 all-in) and LZ_WEST is 5th of 8 (37.20). The card mixes a hub (cheapest) with a load zone (dearest). The title reads national; every row is ERCOT | Rank load zones only; title it "in ERCOT" | window 2 |
| L3 | gas_sets_price, CAISO and SPP 2026 bars | 14.2% (CAISO), 38.1% (SPP); "a year a grid's history does not cover is not held" | From 1,681 and 720 autumn hours, while `iso_hub_prices_history` holds both hubs from July 2023. Full 2026 to date: CAISO 44.64%, SPP 52.60% | Recompute from the history table, or drop the bars | window 2 |
| L4 | impact_study | "no difference beyond the error" (Uri, ERCOT) | The control, SPP South, was hit by the same storm (day-ahead daily means 2,382 to 3,489 USD/MWh, 15 to 19 Feb 2021); a real-time series is set against a day-ahead control | Choose a control the storm missed, or drop the conclusion | window 2 |
| L5 | peak_hour_grids | "A grid with 10 percent of Texas's counted solar moved the same way"; "FIVE GRIDS" | That grid is NYISO, whose result rests on licence-held prices; two of the five grids read "license needed". Also "the batteries that now work the evening" (battery prose), and CAISO's evening share fell from 48.1 to 34.2% against the title "THE PEAK HOUR MOVED" | Drop NYISO's sentence and the battery clause; "THREE GRIDS" | window 2 |
| L6 | queue_divorce | "Solar and battery best" | 36.3% of its MW is still pending. Among requests that ended, 85.9% withdrew, worse than gas (82.4), wind (84.0) and coal (84.4): "best" reverses. "Battery" named in the chart and a callout (the filter reads only id, title and topics) | Compare ended requests only; drop the battery label for a reviewer | window 2 |
| L7 | queue_divorce, subtitle | "walks away 1.9 times as often as the altar does" | A share of MW withdrawn over one year's divorce-to-marriage ratio, which the card itself says is not a divorce share | Cut the comparison | window 2 |
| L8 | siting_flexible | (the saving from giving up hours) | Every hour given up falls in the 25 to 26 January 2026 storm, none at a summer peak, yet the four-peak charge (8.62 of the 10.67 saved) is credited; the load is assumed to know the peaks in advance, unsaid | Name summer 2025, state the foresight, say the hours are one storm | window 2 |
| L9 | negative_prices_west | "MARCH WEST"; "wind or solar paid to run behind a line that cannot carry it east" | West's count peaked in 2022; North and South grew faster (4.5x and 4.4x from 2019, West 2.1x); the cause is stated with no generation or congestion data | Retitle; cut the cause | window 2 |
| L10 | gas_sets_price | the source line naming NYISO and ISO-NE tables; a callout "license needed" twice | Held grids named on a card that leaves them out | Drop them from the source line and the callout | window 2 |
| L11 | every card | "26 claims were tested and 14 passed" (`FindingCard.tsx` 78 to 88) | Printed even on cards that test nothing | Print it only where the card ran tests | window 2 |
