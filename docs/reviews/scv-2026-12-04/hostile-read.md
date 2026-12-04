# A hostile read of what an SCV reviewer sees (4 December 2026)

- Desktop window 3, Samuel's word of 4 December 12:00 PST, until the weekly limit at 14:00 PST.
- Read as a venture investor looking for reasons to say no. Nothing built, landed, locked or edited on a page; no
  model API called.
- Each figure recomputed from its warehouse table (CSV on the data machine, or the live set read only).
- Each fault found by one agent and kept only if a second agent could not refute it.
- Owners: window 1 is chain 800 (Grid, Datacenters, `/start`); window 2 is chains 805 and 810 (Thesis, Ask, About,
  Research).
- Each confirmed fault is also a row in its owner's file: window 1 in `docs/state/landing_request_window1.md`,
  window 2 in `docs/state/landing_request_window2.md` (section "Faults to mend from the hostile read").

## The ten worst

(filled in as the items finish)

## 1. Thesis Builder: the five showcase reports

(in progress)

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

(in progress)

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

(in progress)

## 6. The Grid tool

(in progress)
