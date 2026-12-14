# Phase 3, automated research: the facts as read on 14 December 2026

Energy Research Warehouse (ERW), chain 910, session 23004. Gathered for `docs/accelerator/evidence_2026-12-14.md`. Facts only: each line names the file it was read from.

**How the counts were read.** Every count below was printed today by `runs/c910/phase3_counts.py` (standard library; no model call, no request, no file written) into `docs/state/c910/phase3_counts.txt`, last run at 11:32 UTC on 14 December 2026, exit 0. "Counts, section N" below means that file's section N. The checkout was branch `wip/c910-notes` at `fbaca21c6`; `origin/main` as this machine held it was `861a10f0f` (counts, section 0). A figure this machine cannot count again is quoted with its file and the words "as that file records it".

**Not on main.** Anything marked "on a branch, not on main" was read with `git show` from `origin/wip/c905-thesis` (as this machine held it, `a5fa386f7`) or `origin/wip/c875-thesis` (`3eb1896ce`). Neither is an ancestor of `origin/main` (counts, section 5).

**Later the same day.** At 14:12 UTC `origin/main` (`fa96d89a0`) held both of those branches (merged at 13:14 UTC, `de46523a1`) and chain 905's reports of today. Where this file says "on a branch, not on main" of Thesis Builder's year's-events stage or fit check (section 5.3), or counts 23 reports and 46 verdicts (section 5.2 and line 15 of section 7), the later count is `docs/state/c910/phase3_counts_1410.txt`: both stages on main; 33 reports and 66 verdicts, 65 of them "NOT YET", one scoring 7.

## 0. What was said on 11 December, and what differs today

`docs/architecture/three-phases.md`, section 3 (written 11 December 2026) defines phase 3 as "a decision answered in dollars and tons, with the file that reproduces it" (line 5) and lists what exists: the decision record, Research by typed question (37 modules), the general path, the cost-of-power tools, the finding cards, the editor's standard, Thesis Builder (lines 110 to 126). Its section 3.3 lists what is missing: dollars and tons together for any decision; reach (the planner reads only the live set); readers (both pages internal); the two halves joined ("No answer has both yet", line 133).

Recounted today against that section:

| Its statement | Today | Read from |
|---|---|---|
| "Three worked records" (line 112) | 4 records in each of the two files | counts, section 3 |
| "37 question modules" (line 114) | 37 | counts, section 4 |
| Sixty: 57 asked, 10 unanswerable refused, 30 answered, 17 refused (line 121) | the same | counts, section 4 |
| "USD 0.104" a question (line 122) | `usd_mean` 0.1038 over 44 planner questions, as the file records it | `site/data/research/sixty_c840.json`, summary |
| Tools: 31, of them 6 built, 19 partial, 2 not begun, 4 planned (line 18) | yes 6, partial 19, no 2, planned 4 | counts, section 1 |
| Pages open: 4 of 91 addresses (line 20) | 91 entries, 4 live, 87 review | counts, section 2 |

The newest commit on main under `site/data/decisions/`, `site/app/internal/decisions/`, `warehouse/analysis/research/` and `site/data/research/` is of 11 December 2026 or earlier (`git log -1 origin/main -- <path>`: `38c663181` of 11 December for the decisions files; `ecf38a735` of 11 December for the research engine; `d97c1ed09` of 10 December for `site/data/research/`).

## 1. Each decision tool

**The status file is older than these tools.** `docs/platform-tools.md` was last changed on 26 November 2026 (`09eedb97c`). It has no row for the battery tab, the generator tab, the decision record or Research by typed question (a grep for `cost-of-power/battery`, `cost-of-power/seller`, `internal/decisions`, `internal/research` and "decision record" finds 0 lines). The three cost-of-power tabs fall under tool 16, "Cost-of-power model", status word **partial**, with the words "prices, fuels, mix; no plant entities" (line 24). Where that file and a method note differ, the method note is the newer.

**Every tool below is `review` in `site/lib/release.ts` today** (counts, section 2). The only `live` entries are `/demos`, `/demos/battery`, `/demos/network` and `/demos/datacenter` (lines 127 to 130), which `CLAUDE.md` says "show a visitor no link into a tool".

### 1.1 The battery tab

- **Address:** `/cost-of-power/battery`. `release.ts` line 24: `review`. Status word: none of its own; tool 16, partial.
- **Question:** "What does a grid battery of a given size and duration earn, from which streams, and does it cover its debt?" (`docs/methods/battery_stack.md`, line 9).
- **Tables:** `battery_stack_monthly`, `battery_stack_review_monthly`, `battery_stack_stress_daily` (the same note, line 3). The model's inputs are ERCOT's `HB_HUBAVG` with `ercot_as_prices`, and CAISO's SP15 with `caiso_as_prices` (its Scope table). The CO2 rows read `carbon_intensity_hourly` (`intensity_demand`) and `epa_avert_marginal_co2_hourly` (`docs/methods/battery_carbon.md`, sections 1 and 7).
- **The dollars.** The headline is revenue per kW over the last twelve months and debt coverage; "coverage (2.58) and the breakeven toll (4.19) read no tax". The NPV "is after federal income tax" since 29 November 2026, at 21 percent by default (`docs/methods/battery_earns_algorithm.md`, line 13). That line records the default case as USD 80.40 per kW, NPV USD -704.23 per kW before tax and -583.94 after, as that file records it. An after-tax panel "to an operator's depth" is drawn in the internal view only (`docs/methods/battery_after_tax.md`, lines 1 to 6).
- **The tons, internal view only** (`battery_carbon.md`, line 3; `site/app/cost-of-power/battery/Scenarios.tsx`, line 376).
  - Average rate: EIA-930's consumed intensity of the balancing authority in each hour. Default case (ERCOT, 4 hours, perfect foresight, 86 percent, one cycle): 47.2056 t per MW avoided over 359 of 364 days (`site/data/battery_carbon.json`, built 10 December 2026; counts, section 10).
  - Marginal rate: EPA AVERT, 2023 regional data files, the mean of 2023's hours of the same month and local standard hour (`battery_carbon.md`, section 7). Default case: -99.4235 t per MW, that is CO2 added (`site/data/battery_carbon_marginal.json`; counts, section 10).
  - The sign differs between the two rates in all four cases the script printed (ERCOT 2, 4 and 8 hours; CAISO 4 hours).
- **Method notes:** `battery_stack.md`, `battery_earns_algorithm.md`, `battery_carbon.md`, `battery_after_tax.md`, `avert_marginal.md`.
- **Replication:** `site/public/battery/`: `erw_2026_battery_replication.py` and `.do`, `erw_2026_battery_carbon_replication.py` and `.do`, `erw_2026_battery_carbon_marginal_replication.py` and `.do`; `replication/battery/` (counts, section 7).
- **Tests (counts, section 8; test files under `tests/`, `package/tests/` and `site/scripts/test-*.mjs`, `check-*.mjs`):** `cost-of-power/battery` 92 files; `battery_stack|batterystack` 85; `battery_carbon|generator_carbon|epa_avert` 5; `aftertax|after_tax` 6.
- **What it does not do** (`battery_stack.md`, "What the model cannot see", lines 122 to 128): "One battery does not move prices."; "Reserves are never called"; "The hub, not the node."; "No degradation, outages or station power beyond the round-trip efficiency and the one-cycle limit."; "Perfect foresight is an upper bound."; "Hourly."; "It adds no capacity payment" (line 9). `battery_earns_algorithm.md`, section 4.11, is newer on one point: perfect foresight is "optimistic, not a forecast, and since the audit of session 9840 ... not called an upper bound".
- **What the tons are not** (`battery_carbon.md`, section 5): "Not a marginal or consequential estimate (section 1)"; "Not the battery's node: the intensity is the whole balancing authority's, as the dollars are the hub's."; "Not savings, and not a forecast. It is what this dispatch, against this grid's average hours, moved over twelve past months."
- **The audit of the two figures** (`docs/reviews/carbon-audit-2026-12-11.md`, line 1): "the sign holds, the size does not"; "about 9,900 t" is one point in a range for 100 MW, "about 8,500 to 12,000 t a year at the latest published fossil rates" and "as little as 800 to 3,300 t if the hours it charges at a zero or negative price are met by surplus wind and solar"; "NREL's long-run rate puts it near zero".

### 1.2 The generator tab

- **Address:** `/cost-of-power/seller`. `release.ts` line 26: `review`. Status word: none of its own; tool 16, partial.
- **Question:** "what a merchant power plant earns selling at an ISO's main hub, month by month, and whether that covers its debt" (`docs/methods/cost_of_power_seller.md`, line 9).
- **Tables:** `merchant_revenue_monthly` (line 3), read through `site/data/merchant_snapshot.json`; the capture price from `site/data/seller/capture.json` (line 133). The CO2 file names `iso_rtm_hub_prices`, `eia860m_operating_generators`, `eia860m_retired_generators`, EIA-930's emissions workbooks and `carbon_intensity_hourly` (`site/data/seller/carbon.json`, keys `tables` and `intensity`).
- **The dollars.** "The NPV, the IRR and the breakeven PPA price are after" federal income tax, 21 percent by default (`docs/methods/generator_earns_algorithm.md`, line 479); coverage reads no tax.
- **The tons, internal view only, solar and wind only** (`battery_carbon.md`, section 6; `SellerScenarios.tsx`, line 277).
  - Average rate: "The CO2 the grid's average MWh carried in the hours the plant produced. It is not the CO2 the plant displaces".
  - Marginal rate: EPA AVERT, 2023, hour of day and month (section 7).
  - As the files hold them today (counts, section 10), t per MW, average then marginal: ERCOT solar 620.6029 and 1,430.713; ERCOT wind 867.2577 and 1,658.9634; CAISO solar 164.5354 and 836.7161; CAISO wind 291.6333 and 1,000.8452.
  - "The scenarios differ in money ... never in output, so the tons are the same and B less A is 0 t" (section 6).
- **Method notes:** `cost_of_power_seller.md`, `generator_earns_algorithm.md`, `battery_carbon.md` sections 6 and 7.
- **Replication:** `site/public/seller/erw_2026_generator_replication.py` and `.do`; `replication/generator/`.
- **Tests:** `cost-of-power/seller` 67 files; `merchant_revenue|lib/merchant|capture_price` 62.
- **What it does not do** (`cost_of_power_seller.md`, line 139): "**Merchant only.** No power purchase agreement, hedge, capacity payment or ancillary service: the asset sells every MWh at the hub's real-time price. Real projects are rarely fully merchant". PJM is "excluded (internal prices)" (line 23). "a peaker's [CO2 row] would need its fuel burn, not held here" (`battery_carbon.md`, line 93).

### 1.3 The large-load cost page ("Datacenters")

- **Address:** `/cost-of-power`, three views: "Your load" (`view=load`), "All grids" (`view=allgrids`), "Grid by grid" (`view=grids`) (`site/app/cost-of-power/page.tsx`, lines 113 to 116). Site A against site B is the scenarios block of "Your load": the address carries `bsite=<grid>:<region>` (`docs/methods/datacenter_pays_algorithm.md`, line 242). `release.ts` line 61: `review`. Status word: tool 16, partial.
- **Question:** "what the power will cost, whether it will be there, how clean it is, and how soon it can be had" (`docs/methods/datacenter_cost.md`, lines 5 to 7).
- **Tables:** the public hub and zone price tables (`ercot_all_hub_prices_history`, `ercot_zone_prices_history`, `iso_zone_prices_history`, `iso_hub_prices_history`, `iso_dam_hub_prices`, `iso_rtm_hub_prices`), written into `site/data/datacenter/` by `warehouse/derived/datacenter_page.py` (lines 47 to 60); `texas_delivery_charges`, `texas_transmission_matrix`, `large_load_rules` (line 3); `clean_energy_summary`, `clean_energy_hourly`, `interconnection_queue_summary`, `ercot_large_load_status` (lines 388 to 412); `carbon_intensity_monthly` and `carbon_intensity_hourly` (`datacenter_pays_algorithm.md`, line 210).
- **Grids offered:** "ERCOT, CAISO and SPP (since 30 November 2026)". For a grid held for a license or paused the builder "writes no price or demand" (`datacenter_cost.md`, line 36).
- **The dollars.** Wholesale energy: USD per MWh and a year's bill; a present value of the cost over the years counted at a hurdle rate; no tax is in it (`datacenter_pays_algorithm.md`, lines 294 to 301). The page says "Wholesale energy only" before the number (`docs/reviews/value-read-2026-12-10.md`, line 79).
- **The tons.** At the grid's monthly average rate: "the tonnes a year apply that rate to the year's whole energy" (`datacenter_pays_algorithm.md`, line 212). There is no marginal row on main: it "is built and kept on the branch `wip/c840-D1` ... not on main" (`docs/methods/avert_marginal.md`, section 5), and `site/app/cost-of-power/LoadCarbonMarginal.tsx` and `site/data/load_carbon_marginal.json` are not in this checkout (counts, section 11).
- **Method notes:** `datacenter_cost.md`, `datacenter_pays_algorithm.md`, `cost_of_power.md` (the "Grid by grid" view), `siting.md` (the "All grids" view).
- **Replication:** `site/public/datacenter/erw_2026_datacenter_replication.py` and `.do`; `replication/datacenter/`. The do-file "has never been run: Stata is not on this machine" (`datacenter_pays_algorithm.md`, line 403).
- **Tests:** `datacenter_pays|datacenter_cost|lib/datacenter|datacenter_page` 70 files; `allgrids|AllGrids|lib/siting` 77.
- **What it does not do.**
  - "It does not measure what power costs to build: a levelized cost (LCOE) needs capital, fuel and financing inputs the warehouse does not hold yet." Not in the tables: "PJM prices (internal)"; "Node and zone prices other than the main hub"; "Bilateral and hedged contract prices"; "Any build cost (LCOE)" (`cost_of_power.md`, lines 9 and 134 to 139).
  - The levelized figure holds "no delivery, ancillary service or loss charge unless one is typed as other charges" (`datacenter_pays_algorithm.md`, line 296).
  - How clean: "not a claim about the energy the load bought, and it is the average of the hour, not the marginal plant" (`datacenter_cost.md`, lines 400 to 401).
  - How soon: "This is the queue of generators and storage, not of loads" (line 409). The page's large-load figure is ERCOT's report of 19 June 2026, and "the question a developer asks first of any grid, how long until power, has no figure of the ERW's own" (`value-read-2026-12-10.md`, line 77).
  - All grids (`siting.md`, "The limits", lines 252 to 259): "The energy is wholesale: no delivery, distribution, ancillary or retail charge is in it, and no hedge."; "Time to connect is a generator's wait, not a load's".

### 1.4 Other tools that end in a figure

| Tool | Address, status in `release.ts` | Status word | What it gives, and what it does not | Tests (grep, files) |
|---|---|---|---|---|
| ERCOT peak-premium explorer | `/explore/ercot-peak-premium` (and the older `/explorer/ercot-peak-premium`), `review` | tool 5, **yes** | Medians of real-time prices by block, hub and year from `ercot_peak_premium_annual` and `_monthly`. No dollars of a project and no tons. "No cause: the page shows that the evening runs higher and wider than midday, not why."; "The page computes nothing" (`docs/methods/ercot_peak_premium.md`, sections 4 and 5) | `ercot-peak-premium\|ercot_peak_premium`: 42 |
| Curtailment | `/curtailment`, `review` | tool 22, **partial** | MWh curtailed by grid. "The three ISOs' figures do not mean the same thing ... never add them up as if they were one measure." (`docs/methods/curtailment.md`, line 7) | `/curtailment\|iso_curtailment_monthly`: 58 |
| What a battery saves a customer | `/battery/customer`, `review` | not in the tools file | "The tool reads no ERW table." Arithmetic on what the reader types, in the browser (`docs/methods/battery_customer.md`, line 5) | `battery/customer\|customerbattery`: 22 |
| Economic impact | `/impact`, `review` | tool 17, **no** in the tools file; the method note says the tool was built in sessions 345 to 347 (`docs/methods/economic_impact.md`, lines 3 to 5). The note is newer (20 October) than the row's words | Jobs, earnings, output and taxes of a project from `nlr_jedi_multipliers` and `impact_tax_rules`. Its section "What JEDI cannot see" was not read for this file | `/impact\b\|nlr_jedi\|impact_tax_rules`: 54 |
| Large-load waits | `/internal/waits`, internal | not in the tools file | The table `large_load_waits` is "internal: on no page, in no live set, in no public dataset" (`docs/methods/large_load_waits.md`, line 3) | `large_load_waits\|internal/waits`: 20 |

## 2. The Decisions records (`/internal/decisions`)

- **Internal only.** `site/app/internal/decisions/page.tsx`, line 23: `if (!(await internalRequest())) notFound();`. `docs/methods/decision_record.md`, line 3: "The page answers 404 to anyone without the internal cookie, and it has no menu link".
- **How many.** 4 records in `site/data/decisions/worked.json` (built 2026-12-10T13:49:35Z) and 4 in `worked_marginal.json` (built 2026-12-10T19:36:58Z), both by `warehouse/derived/decision_records.py` (counts, section 3).
- **Two files say three.** `decision_record.md`, line 24, is headed "Three worked records" and then lists four; `page.tsx`, line 10, says "Three worked records" in a comment and line 34 draws "The four worked records". The JSON files hold four.
- **What the files hold, and what the page computes.** For records 1 and 3 the files hold the tons (per MW, or in all). For records 2 and 4 the files hold inputs only (hourly intensity summed by month; the plant's figures), and the page computes dollars and tons in `site/lib/decisionworked.ts`. The after-tax NPV of record 1 is also computed by the page. The page's own figures at the average rate were printed today by `site/scripts/c820-decisions-print.mjs` (node exit 0; counts, section 3). No script on main prints the page's marginal figures for records 2 and 4; they are quoted from `battery_carbon.md`, section 7, as that file records them.

| # | Question (as the file holds it) | Options, MW | Dollars A, B, B less A (page, today) | Tons at the average rate A, B, B less A (page, today) | Tons at the marginal rate |
|---|---|---|---|---|---|
| 1 | "Where does a 100 MW, 2-hour battery in Texas earn more after tax, and what does each do to CO2?" | A `HB_WEST`, B `HB_HOUSTON`; 100 MW each | USD -2,675,428.66; -7,196,025.25; -4,520,596.59. After-tax NPV to equity over the life | 2,473.31 t avoided; 791.00 t avoided; -1,682.31 | Files, times 100 MW: A -5,392.5 (added); B -4,994.9 (added); B less A +397.5 |
| 2 | "A 300 MW flat load: Texas or California? The wholesale cost of energy, the wait where it is held, and the CO2." | A ERCOT `LZ_NORTH`, B CAISO SP15; 300 MW each | USD 89,539,548.00; 78,066,879.00; -11,472,669.00. A year's wholesale energy | 759,363.5; 344,358.3; -415,005.2 | Not held as figures in the file. `battery_carbon.md`, section 7: 1,398,897 t and 1,074,772 t; B less A -324,124 t, as that file records it |
| 3 | "A 50 MW flexible load in California: run only in the hours of curtailment, or take the same energy flat?" | A 50 MW in 3,078 hours, B 19.1991 MW flat over 8,016 hours | USD 2,070,725.19; 4,461,255.56; +2,390,530.37. Energy alone | 11,731.6; 19,789.6; +8,058.0 | Files: 65,865.0; 65,990.6; +125.5 |
| 4 | "A 300 MW flat load in Texas: join ERCOT, or build a simple-cycle gas turbine on site? A year's cost of energy and the CO2." | A the grid, B a gas turbine on site; 300 MW each | USD 89,539,548.00; 121,967,512.56; +32,427,964.56, at the fleet heat rate of 10,975 Btu per kWh the page opens at. Capital (USD 617,400,000) is not in B's figure | 790,890.6; 1,509,322.3; +718,431.7 | Not held as figures in the file. `decision_record.md`, line 47: the turbine emits 60,612 t more than the grid at the fleet's rate and 149,524 t less at the new unit's, as that file records it |

- **Signs that turn between the two rates.**
  - Record 1: both options turn from CO2 avoided to CO2 added (24.7331 and 7.91 t per MW against -53.9248 and -49.9495), and B less A turns from -1,682.3 to +397.5 (counts, section 3).
  - Record 3: no turn; +8,058.0 t becomes +125.5 t. "Record 3 keeps its sign and loses 98 percent of its size" (`battery_carbon.md`, line 160).
  - Record 2: no turn, as `battery_carbon.md` records it.
  - Record 4: it depends on the heat rate. At the new unit's 9,447 Btu per kWh B less A turns from +508,296 t to -149,524 t (`battery_carbon.md`, section 7, written 10 December). At the fleet's 10,975, the rate the page opens at since 11 December, it does not turn: +718,431 t and +60,612 t. "The sign at the marginal rate turns between the two: near 10,530 Btu per kWh" (`decision_record.md`, line 47, the newer file).
- **Where a browser-made record is kept.** The battery tab's "Record this comparison" (internal view only; `Scenarios.tsx`, line 453) keeps it "in that browser's `localStorage` under `erw.decisions.v1` and is never sent anywhere" (`decision_record.md`, line 23; `site/lib/decisionrecord.ts`, line 51).
- **What the page counts** (`decision_record.md`, "The count"): the records shown; the MW of option A of every record, a shared project counted once; the tons between the options record by record, "never added across records". Printed today: "4 records, 450 MW (option A of each)" (counts, section 3).
- **What a record is not.** "Every figure is modeled under the record's assumptions."; "A difference is a difference: no record calls it a saving, and none says which option to take." (line 19). "The worked records are a dated snapshot. `worked.json` is not in the daily run." (line 68).
- **Tests:** `internal/decisions|decision_record|decisionworked|decisionrecord` 11 files.

## 3. Research's typed questions (`/internal/research`)

- **Internal only.** `site/app/internal/research/page.tsx`, line 34: `notFound()` unless the internal cookie opens it. "The page is in the internal view only (404 without the internal cookie); the public Research page is unchanged." (`docs/methods/research_typed_questions.md`, line 3).
- **Question modules:** 37 files `q_*.py` in `warehouse/analysis/research/` (counts, section 4, with their names). "A written module answers with no model call" (`three-phases.md`, line 117); the page's words: "no model is called for those" (`site/app/internal/research/page.tsx`, line 46).
- **Stored answers:** `site/data/research/answers.json`, built by `build_page.py`, computed 2026-12-10T11:10:49Z: 12 cards, 10 answers and 2 refusals. For all 10 answers `reproduced.python_all_matched` is true (5 to 8 numbers each, every one matched) and `reproduced.stata` reads "not run here (no Stata on this machine)" (counts, section 4).

| # | Question | Module | Sentence the card holds | Tables |
|---|---|---|---|---|
| 1 | How far has the evening price premium in Texas fallen as batteries were added, year by year? | `q_premium_batteries` | "The Texas evening premium rose from USD 0.52 per MWh in 2019 to USD 13.65 in 2025, while ERCOT's battery power in operation grew from 107 MW to 13,909 MW; its highest year was 2022, at USD 13.68" | `ercot_peak_premium_annual`, `storage_buildout_monthly` |
| 2 | In which hours of the year does a 2 hour battery in Texas earn half of its revenue? | `q_battery_half_revenue` | "In 2025, half of a 2-hour Texas battery's discharge revenue came from 178 of its 730 discharge hours (24.4%), on 108 days" | `ercot_all_hub_prices_history` |
| 3 | Where did curtailment of wind and solar rise fastest in the last two years, among the grids held? | `q_curtailment_rise` | "Of the grids held, curtailment of wind and solar rose fastest in CAISO: 5.63 million MWh in the twelve months to 2026-11, 64% more than the 3.44 million MWh two years before" | `iso_curtailment_monthly` |
| 4 | How much of the large load ERCOT has approved to energize was drawing power at its joint peak? | `q_large_loads_texas` | "In ERCOT's report of 2026-06-19, large loads approved to energize drew 41.2% of their approved 8,927 MW at their highest hour together, against 50.1% in the report of 2025-05-28" | `ercot_large_load_status` |
| 5 | For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year? | `q_flat_load_spread` | "For the same flat load bought day-ahead this year, ERCOT cost USD 34.21 per MWh and SPP USD 31.32, USD 2.89 apart, over the same 8,166 hours" | `ercot_all_hub_prices_history`, `iso_hub_prices_history`, `iso_dam_hub_prices` |
| 6 | How much working gas is in US storage in the latest week, against a year before and the five-year average? | `q_gas_storage` | "Working gas in Lower 48 storage was 3,834 billion cubic feet in the week of 2026-11-27, 2.0% below a year before and 3.4% above the five-year average" | `eia_gas_storage_weekly` |
| 7 | Which state's crude oil production grew most over the last year? | `q_crude_states` | "Between 2025-07 and 2026-07, crude output grew most in New Mexico: 185 thousand barrels a day more, to 2,420" | `eia_crude_production_state_monthly` |
| 8 | How much US nuclear capacity was out of service this year, on average and on the worst day? | `q_nuclear_outages` | "From 1 January to 2026-10-21, US nuclear capacity out of service averaged 8,406 MW (8.5% of the fleet), against 8,877 MW over the same days of 2025; the worst day was 2026-04-20, 22,175 MW" | `eia_nuclear_outages_daily` |
| 9 | How did the price of a California carbon allowance move at auction over the last year? | `q_carb_allowance` | "A current-vintage California allowance settled at USD 32.88 per ton at the 2026-11 auction; it rose 16.1% from USD 28.32 four auctions before" | `carb_auction_allowance_prices` |
| 10 | How fast is US private spending on data center construction growing? | `q_datacenter_construction` | "US private spending on data center construction was USD 63.0 billion in the twelve months to 2026-08, 38% more than the USD 45.5 billion of the twelve months before" | `census_c30_construction_monthly` |

The two stored refusals: "How long did large loads in New York wait to connect, against the time the rules state?" and "What will hydrogen cost in Europe in 2030?".

None of the ten stored answers gives dollars and tons of two options; none is a decision record (the cards' own sentences above).

- **The test sets** (counts, section 4):

| Set | Questions | Asked | Answered | Refused | Other | Read from |
|---|---:|---:|---:|---:|---|---|
| The sixty | 60 (50 expect an answer, 10 a refusal) | 57 | 30 | 27: the 10 unanswerable and 17 answerable | 3 not asked (s11, s12, s14) | `site/data/research/sixty_c840.json` |
| Twenty (a) | 20 | 20 rows | 18, all reproduced | 2 | 0 | `twenty_c840_results.json` |
| Twenty (b) | 20 | 20 rows | 16, all reproduced | 3 | 1 for the planner | `twenty_c840b_results.json` |
| Twenty (c) | 20 | 20 rows | 18, all reproduced | 1 | 1 for the planner | `twenty_c840c_results.json` |
| Twenty (d) | 20 | 20 rows | 17, all reproduced | 3 | 0 | `twenty_c840d_results.json` |
| Twenty (e) | 20 | 20 rows | 13, all reproduced | 1 | 6 for the planner | `twenty_c840e_results.json` |
| Twenty (f) | 20 (16 expect an answer, 4 a refusal) | no results file in this checkout | not recounted | not recounted | | `twenty_c840f.json` |

For set (f) the method note says "sixteen answered, each reproduced ... and four refused" (`research_typed_questions.md`, line 107), as that file records it. The results files of the sets of twenty record `usd` 0.0: written answers, no model.

- **The sixty's summary block, as `site/data/research/sixty_c840.json` holds it** (copied by the script):

```
"summary": {
  "questions": 60,
  "asked": 57,
  "not_asked": [
   "s11",
   "s12",
   "s14"
  ],
  "unanswerable": 10,
  "unanswerable_refused": 10,
  "answerable_asked": 47,
  "answered": 30,
  "answered_right": 27,
  "answered_another_question": 3,
  "answered_wrong_number": 0,
  "refused_answerable": 17,
  "usd": 4.5658,
  "planner_questions": 44,
  "usd_mean": 0.1038,
  "usd_median": 0.0931,
  "usd_max": 0.2654,
  "over_usd_005": 32,
  "seconds_median": 13.9,
  "seconds_max": 36.6,
  "over_60_seconds": 0,
  "by_subject": {
   "gas": {
    "answerable_asked": 4,
    "answered": 3
   },
   "nuclear": {
    "answerable_asked": 4,
    "answered": 3
   },
   "oil": {
    "answerable_asked": 5,
    "answered": 2
   },
   "policy": {
    "answerable_asked": 4,
    "answered": 3
   },
   "power": {
    "answerable_asked": 11,
    "answered": 6
   },
   "prices": {
    "answerable_asked": 8,
    "answered": 5
   },
   "storage": {
    "answerable_asked": 6,
    "answered": 5
   },
   "transmission": {
    "answerable_asked": 5,
    "answered": 3
   }
  }
 }
```

Of the 30 answered, the hand checks file holds 30 verdicts: 27 "right" and 3 "another question" (`warehouse/analysis/research/sixty_c840_checks.json`).

- **The files that reproduce an answer.**
  - What is written: "Each answer writes its CSV, a Python file and a Stata do-file. The Python file reads the CSV and prints each number as `key=value`; the engine runs it and compares each number with the card's" (`research_typed_questions.md`, line 11).
  - Where: the engine writes them to its output directory; "The CSV, Python and Stata files of a live answer are made in the browser from what the card carries" (line 15).
  - Stored copies in the repository: inside `site/data/research/answers.json`, each of the 10 cards carries `csv_text`, `python_file` and `do_file` (counts, section 4). There is no `site/public/research/` folder.
  - Stata: "the files were written and the Python run there, and the Stata state is said, "not run here"" (line 11); "The Stata files are written and not run on the data machine (no Stata there)" (line 103). The page says the same (`page.tsx`, line 61).
- **Held grids.** "A question that names a grid whose data the ERW holds only under a license it does not have (NYISO, ISO-NE, MISO) is refused"; "A held publisher's rows are never read for an answer" (lines 8 and 9). PJM is "named as not held" (line 78). `engine_places.py` names NYISO, ISO-NE and MISO as held and PJM as not held (counts, section 9).
- **Tests:** `internal/research|analysis/research|research_typed` 6 files; `research_general|research-general|general\.py` 2.

## 4. The general path (the planner)

- **What it is.** "A typed question no written answer takes goes to the one planner, the site's Ask loop (`site/lib/chat/ask.ts` `ask()`, imported unchanged by `site/scripts/research-general.mjs`)" (`research_typed_questions.md`, line 91; `warehouse/analysis/research/general.py`, lines 7 to 15). A model chooses the tables and writes each read and one sentence.
- **What it reads.** "The planner reads the live set; a table not loaded there is not read, and the answer says so." (line 103). Each read is then "run again through the Python tools ... the same query, another copy of the table, other code" on the warehouse's own copy (line 95).
- **When an answer is shown.** "only if every number of the planner's sentence is one the warehouse's copy gives again ... and the Python file, run on the CSV, prints every figure of the reads again"; otherwise "a refusal that says the answer could not be reproduced" (line 96).
- **Cost a question, as the files record it.** USD 0.1038 on average over the 44 questions that reached the planner, median 0.0931, dearest 0.2654, 32 of 44 over USD 0.05, USD 4.5658 in all (`site/data/research/sixty_c840.json`, summary; `docs/state/spend_c840.csv` is 45 lines with its header). Median 13.9 s, at most 36.6 s. A model cost cannot be counted again on this machine.
- **Daily cap.** `RESEARCH_GENERAL_DAILY_USD`, default USD 1.00; `RESEARCH_GENERAL=off` turns the path off (`warehouse/analysis/research/engine.py`, lines 253 to 263). The tally file `runs/research_general_spend.csv` is the data machine's and is not in this checkout.
- **What it does not do** (line 103): "A number the planner computed that no read returns (a sum of two figures, a share it worked out) cannot be shown." "Most refusals of answerable questions are tables the planner cannot read because they are held on Redivis and not in the live set" (line 99).

## 5. Thesis Builder

### 5.1 What it is today, on main

- **Two forms.** (a) Version 0, an internal command line, `warehouse/thesis/build.py`, which "maps one niche for an investor and writes one workbook in the Stanford format under `docs/thesis/`" (`docs/methods/thesis_builder.md`, line 3). (b) Since session 135 a page, `/thesis`: "a niche (and a stage and geography)", a run queued in the internal table `thesis_runs`, the report in tabs (`docs/platform-tools.md`, line 35).
- **Status.** Tool 27, **partial** (`platform-tools.md`, line 35). `/thesis` is `review` (`release.ts`, line 99).
- **Modules in `warehouse/thesis/` on main** (counts, section 5): `build.py` (1,346 lines), `pages.py` (790), `providers.py` (89), `run.py` (3,765), `series.py` (912), `store.py` (267), `tie.py` (986); `connectors/` (`pitchbook.py`, `harmonic.py`, `crunchbase.py`); `eval/` (`compare_runs.py`, `prove_accept.py`, `spot_check.py`, `stability.py`); `vendor_pages.csv`; `warehouse_catalog.csv.gz`.
- **Inputs.** "A niche stated precisely ... and optionally a stage and a geography" (`thesis_builder.md`, line 7). The form "refuses a sector ... or a market topic ... before anything is spent" (`docs/methods/thesis.md`, line 11).
- **Passes of a run the page starts** (since 9 October 2026; `thesis_builder.md`, line 484): "one research pass on the small model (`claude-haiku-4-5`, the basic web search tool, 8 searches); two extraction calls on it ...; one classification call that picks a series for each trend ...; the pulls in code (`series.pull`); one writing call on the run's Sonnet-class model ...; one classification call that picks the policy actions." Since 6 December a second reading pass with six searches; "Eight calls to a model, nine when the writing is asked again" (`thesis.md`, lines 48 and 62).
- **Version 0's passes** (`thesis_builder.md`, lines 11 to 14): "three agentic passes" with web search and "the ERW's four read-only warehouse tools", then structure calls.
- **What checks a number.** "A number is written only if it appears in the cited passages of the sources its row names, or in the ERW results it names" (`thesis_builder.md`, line 17). In a market run every number of the writing call is "checked by `build.check_numbers` against the cited passages and the series' own values" (line 484). "A sentence, or a clause after a semicolon, that holds a number no cited passage holds is cut" (`thesis.md`, line 56). Company confidence "is a rule, not the model's opinion" (`thesis_builder.md`, line 43).
- **Companies.** "The ERW does not search for companies." The company tabs are "filled from a data provider (PitchBook or Harmonic) once its answer is pasted" by a person from their own account (`thesis.md`, line 9). `run.COMPANY_SEARCH = False` (`warehouse/thesis/run.py`, line 956).
- **Cost a run, as the files record it** (none can be counted again here):
  - Version 0: "USD 2.41 and 2.40, 21 and 12 minutes" (`platform-tools.md`, line 35); USD 1.3237 after session 34 (`thesis_builder.md`, line 21).
  - Market runs of 9 October 2026: "USD 0.25 and 0.26 and took about two minutes" (`thesis_builder.md`, line 484).
  - The three reports listed in `site/lib/thesis/showcase.ts`: USD 2.26 (four runs together), 0.61 and 0.36.
  - Chain 875: "the writer's runs at about USD 0.85 to 0.90 each"; "USD 12.47 of the USD 15 cap ... the ledger's 152 calls" (`docs/reviews/review-2026-12-11-thesis.md`, lines 70 to 71).
  - Limits in code: `RUN_USD = 1.0`, `DAY_USD = 8.0` (`run.py`, lines 88 and 89); `build.py --max-usd` default 6. `thesis_builder.md`, line 91, says "One run stops at USD 2": the code's comment says session 169 lowered it, so the code is the newer.
- **Runs stored.**
  - `docs/thesis/`: 5 workbooks (`.xlsx`), the newest commit there of 29 September 2026 (counts, section 5). `platform-tools.md` says "Two runs in `docs/thesis/`"; the folder holds five files of two niches.
  - `thesis_runs` is an internal database table; its rows were not counted (no database read was made for this file). `showcase.ts`, line 40, records "28 runs in all" for 6 December, as that file records it.
  - `site/lib/thesis/showcase.ts`: 3 reports listed, all 3 marked `internalOnly`, 0 shown to a reviewer (counts, section 5).
  - `docs/state/c825/reports/`, `c845/reports/`, `c875/reports/`: 23 reports and 46 second readers' verdicts (counts, section 5).

### 5.2 What the second readers decided

- **The bar.** "until two fresh readers each give 7 or more under the unchanged rules of 6 December, or three more failures" (`review-2026-12-11-thesis.md`, lines 12 to 13).
- **The verdicts, counted today** (counts, section 5): of 46 verdict files, 45 open with "NOT YET"; the scores run from 3 to 7 of 10; one verdict scores 7 ("SHOW. Score 7 out of 10", `docs/state/c845/reports/nuc_try6_verdict_b.md`), and its pair scores 6. No report has two verdicts of 7 or more.
- **Chain 875's result** (11 December 2026): "Not cleared: nuclear restarts and uprates best 6 and 6 (try 9), datacenter time to power best 5 and 5 (try 7), each stopped after three failures today" (`review-2026-12-11-thesis.md`, line 1); "neither niche cleared" (`docs/state/progress_c875.md`, last step).
- **The cause it names.** "no series the warehouse holds measures either niche's own question (the months a large load waits for power; the megawatts of uprates and restarts)" (line 1); "That is warehouse work, not the writer's: no rule of the writer can draw a chart the ERW does not hold." (lines 50 to 51).
- **Who the readers are.** "The fresh readers ran as this session's agents and are not in the ledger." (line 71). `showcase.ts`, line 37: "judged by a second agent reading as a skeptical principal at a climate fund".
- **What a reviewer is shown.** "it is kept for the internal view and a reviewer is shown no report" (`showcase.ts`, line 50).

### 5.3 On a branch, not on main

- **The year's events stage,** `warehouse/thesis/events.py` (chains 845 and 875): on `origin/wip/c875-thesis` and `origin/wip/c905-thesis`, not in this checkout (counts, sections 5 and 11). The reports and verdicts it produced are on main under `docs/state/`; the code is not.
- **The fit check,** `warehouse/thesis/fit.py` (chain 905, 14 December 2026): on `origin/wip/c905-thesis` only. As that branch's `docs/state/progress_c905.md` records it: "fourteen niches, each with its own question and the series that answer it"; a run with fewer than two fitting series "is refused by name"; "ten fit ... four refused (datacenter time to power, gas plants beside data centers, large-load waits, nuclear restarts and uprates)"; "No model call; spend USD 0.00 of 20" at that step. The same file: "No niche has cleared".
- That branch's head commit message reads "the ERCOT storage store: 22 events ... USD 0.85". No verdict of chain 905 was found on the branch as this machine held it.

### 5.4 Is it open to a visitor

No. `/thesis` is `review`. The page answers not found unless the request is the internal view or a reviewer's link (`site/app/thesis/page.tsx`, line 286: `if (!viewer) notFound();`). "During the review a reviewer starts no run": the route "answers a reviewer's request with HTTP 403" (`thesis.md`, line 40). "Runs and their results are kept in an internal table ... They are not published, not part of any public dataset, and the page has no download." (`thesis.md`, line 5).

### 5.5 Every limit its own documents state

- "The report is neutral: it describes the market and never argues which company or approach will win." (`thesis.md`, line 9).
- "It finds what is written down."; "The landscape depends on the trends."; "Two runs of the same niche are not identical."; "A source can be wrong. The report repeats what its sources say" (`thesis.md`, "What the report cannot tell you", lines 141 to 144).
- The confidence score "is a measure of the evidence, not of the company's quality" (line 117).
- "The ERW cannot sign in to PitchBook and holds no PitchBook data of its own."; "The ERW does not check them." (lines 121 and 124).
- "No real answer of any provider has passed through"; the Harmonic and Crunchbase formats "are built from documentation and proven on made-up examples" (`thesis_builder.md`, line 415). "Crunchbase answers are not kept until its terms are ruled on" (line 453).
- The command-line connectors "are stubs ... the API call is not [written]; each raises `NotWired`" (`thesis_builder.md`, line 65).
- Migration `025_thesis_providers.sql` is "written, **not applied**" (line 401), as that file records it; not checked against the database today.
- "No download, no checked number": `check-thesis` reads the page and "its report tabs are proven only against its stand-in" (`thesis.md`, lines 152 to 155).
- A market size, "a growth rate to a future year or a forecast of a market's value is cut" (line 56): the report holds no projection.
- Version 0's spot check: "8 of 10 company rows and 7 of 10 capital rows fully supported by their sources" (`platform-tools.md`, line 35), as that file records it.
- Series: FRED is "set aside"; BLS and Census are not used; a trend's series comes "from the ERW's own tables or from the EIA's API, and from nothing else" (`thesis.md`, lines 32 to 38). "A series is not drawn when ... it is a series of PJM, MISO, NYISO, ISO-NE or SPP" (line 54).
- **Tests:** files that hold the word "thesis" in any case: 92 (67 under `tests/`, 1 under `package/tests/`, 24 site scripts). The chain 905 branch records "the 66 test files that name the thesis: 1,059 passed, 11 skipped", as that branch's file records it; the suite was not run for this file.

## 6. The finding cards (Automated Analysis)

- **Status.** Tool 26, **yes** (`platform-tools.md`, line 34). On the site at `/research`, `review` (`release.ts`, line 121).
- **Finding modules:** 11 registered in `warehouse/analysis/findings/run_finding.py` (`FINDINGS`, lines 34 to 36): `batteries_lunch`, `gas_sets_price`, `queue_divorce`, `peak_hour_moved`, `who_rescues_whom`, `negative_prices_west`, `batteries_curtailment`, `batteries_lunch_grids`, `peak_hour_grids`, `batteries_curtailment_hourly`, `impact_study`. The folder holds 24 Python files besides `__init__`; the other 13 are the engine's (the worker, the hunt, the scanner, the card image and others). `deep/` holds 48 more, the deep hunt's (counts, section 6).
- **What each card downloads.** "Each card downloads its data (`study_year_topic_word.csv`), the Python that computed it (the module as run) and a Stata do-file to the owner's rules" (`docs/methods/automated_analysis_findings.md`, line 9). In `site/public/findings/` today: 14 `.csv`, 11 `.do`, 12 `.py`, 28 `.png` (counts, section 6). `site/data/findings/` holds 15 JSON files.
- **Its replication, and two limits the note states** (the "Replication" section, lines 286 to 302): the mirror `erw_2026_research_replication.py` rebuilds "Every figure of the findings library's ten current cards at their default inputs"; "The cards' own `.py` downloads are not the replication" (on 6 November one still stopped with `ModuleNotFoundError`); "The do-files have not been run: Stata is not on the code machine." The record there, as that file records it: "ten cards, 363 figures, 0 different".
- **The deep hunt.** `docs/findings/` holds 550 Markdown files today (counts, section 6); the note records 549 drafts on 19 November. "The five tests guard against one odd year; they are not a test against chance." (line 179).
- **Held grids.** A region of ISO-NE, MISO, NYISO or SPP is left out of the hunt (`hunt.blocked_grids()`, line 177).
- **The editor's standard** (`docs/methods/research_editor.md`, "The standard: six things, all six", lines 13 to 18). The six tests, by name: 1. "A question." 2. "A comparison from the reader's world." 3. "A belief moved, and written down." 4. "A person in it." 5. "One breath." 6. "A reason today." Then the kill step: three fresh readers; "One "no" kills it".
- **What the note says of the kill step.** "The readers are subagents of the session, not people. Their "no" is cheap and their "yes" proves little" (line 86). Two posts that had worked went in as controls and "Both were killed" (line 82). "It is a strict filter ... not a forecast of what will be read" (line 84). First run: "Survived: 2 of 39. Put to new readers again, one held" (`docs/reviews/research-standard-2026-12-10.md`, line 15), as that file records it.
- **Tests:** `analysis/findings|run_finding|findings_common` 31 files; `research_editor|check_post_film` 0 files.

## 7. What must not be said about phase 3

Each line is a claim the repository's own files contradict or do not support, with the file that shows it.

1. **That Research by typed question or Decisions is open to the public.** Both answer not found without the internal cookie (`site/app/internal/research/page.tsx`, line 34; `site/app/internal/decisions/page.tsx`, line 23). "`/internal/research` and `/internal/decisions` open only in the internal view" (`three-phases.md`, line 132).
2. **That any decision tool is open to visitors.** `/cost-of-power`, `/cost-of-power/battery`, `/cost-of-power/seller`, `/research`, `/ask` and `/thesis` are `review`; the four `live` entries are the demo pages (counts, section 2).
3. **That the tons are measured, or are savings.** "Every figure is modeled under the record's assumptions"; "no record calls it a saving" (`decision_record.md`, line 19); "Not savings, and not a forecast" (`battery_carbon.md`, section 5); the JSON's own `what` line: "never savings".
4. **That the marginal rate is observed hour by hour.** It is EPA AVERT's model of the 2023 fossil fleet, used as "the mean of 2023's hours with the same month and local standard hour (288 rates a region ...)" (`battery_carbon.md`, line 118). "Fossil units only."; "2023's fleet."; "Short-run." (`avert_marginal.md`, section 3). EPA's own words there: "not a tool for emissions accounting".
5. **That the battery adds "about 9,900 t" as a settled figure.** "the sign holds, the size does not"; a range of about 8,500 to 12,000 t, as little as 800 to 3,300 t under another reading of zero-price hours, and near zero at NREL's long-run rate (`carbon-audit-2026-12-11.md`, line 1).
6. **That the average and marginal figures agree in direction.** The battery's sign turns in every case printed, and worked record 1 turns (counts, sections 3 and 10).
7. **That every decision tool gives dollars and tons at both rates.** The large-load page has no marginal row on main (`avert_marginal.md`, section 5; counts, section 11). The tons of the battery and generator tabs are drawn in the internal view only.
8. **That a typed question is answered in dollars and tons.** "The decision record gives dollars and tons, and Research gives the files that reproduce an answer. No answer has both yet." (`three-phases.md`, line 133). The four worked records carry no reproduction files of the kind Research writes (its "next three steps", line 137, asks for them).
9. **That the worked records refresh with the warehouse.** "`worked.json` is not in the daily run" (`decision_record.md`, line 68). Both files were built on 10 December 2026.
10. **That there are three worked records,** or any other count than the files': they hold four (counts, section 3).
11. **That the Stata files were run.** "not run here (no Stata on this machine)" in all ten stored answers; the same in `research_typed_questions.md` (lines 11 and 103), `datacenter_pays_algorithm.md` (line 403) and `automated_analysis_findings.md` (line 302).
12. **That the planner reads every table.** "The planner reads the live set; a table not loaded there is not read" (`research_typed_questions.md`, line 103).
13. **That Research answers most questions put to it by the planner.** Of 47 answerable questions asked, 30 were answered and 17 refused; 3 of the 30 answered "another question" by the hand check (the sixty's summary).
14. **That a held grid is answered.** NYISO, ISO-NE and MISO questions are refused and PJM is "named as not held" (`research_typed_questions.md`, lines 8 and 78); all 10 unanswerable questions of the sixty were refused. MISO is also paused (`warehouse/metadata/paused_sources.csv`).
15. **That Thesis Builder has cleared a niche.** "Not cleared" (`review-2026-12-11-thesis.md`, line 1); 45 of 46 verdicts say "NOT YET" and no report has two readers at 7 or more (counts, section 5). On the chain 905 branch: "No niche has cleared".
16. **That Thesis Builder gives investment advice or picks winners.** "The report is neutral: it describes the market and never argues which company or approach will win." (`thesis.md`, line 9). It holds no projection (line 56).
17. **That Thesis Builder's reports were judged by investors.** The readers "ran as this session's agents" (`review-2026-12-11-thesis.md`, line 71).
18. **That Thesis Builder is a product a visitor can use, or that a reviewer sees a report.** In review, not found without the internal view or a reviewer link, no run for a reviewer, 0 reports shown to a reviewer (section 5.4; counts, section 5).
19. **That the ERW finds or ranks companies, or holds PitchBook, Harmonic or Crunchbase data.** "The ERW does not search for companies."; "holds no PitchBook data of its own" (`thesis.md`, lines 9 and 121); "No real answer of any provider has passed through" (`thesis_builder.md`, line 415).
20. **That the year's events stage or the fit check is part of the tool on main.** `events.py` and `fit.py` are on branches (counts, section 11).
21. **That the kill step's readers are people, or that passing it predicts readers.** "The readers are subagents of the session, not people."; "not a forecast of what will be read" (`research_editor.md`, lines 84 and 86).
22. **That the deep hunt's findings are tested against chance.** "they are not a test against chance" (`automated_analysis_findings.md`, line 179).
23. **That the battery tab shows what a battery will earn.** Perfect foresight is "optimistic, not a forecast" (`battery_earns_algorithm.md`, section 4.11); "The hub, not the node"; "Reserves are never called" (`battery_stack.md`, lines 123 to 124).
24. **That the large-load page gives a delivered price, or a load's wait.** "Wholesale energy only"; the queue figure "is the queue of generators and storage, not of loads" (`datacenter_cost.md`, line 409); the large-load report held is of 19 June 2026.
25. **That the general path costs nothing or is uncapped.** USD 0.1038 a planner question on average, as the file records it; a default daily cap of USD 1.00 (`engine.py`, line 263).

## 8. Where two files disagree

| Subject | One file | The other | Newer |
|---|---|---|---|
| Worked records | "Three worked records" (`three-phases.md`, line 112; `decision_record.md`, line 24; `page.tsx`, line 10) | 4 in both JSON files; "The four worked records" (`page.tsx`, line 34) | The JSON and line 34 (11 December) |
| Record 4 at the marginal rate | B less A -149,524 t, a sign that turns (`battery_carbon.md`, section 7, 10 December; the new unit's heat rate) | +60,612 t at the fleet's rate the page opens at; -149,524 t at the new unit's (`decision_record.md`, line 47) | `decision_record.md` (11 December) |
| Is SPP held | Research reads SPP's rows and the stored answer 5 names SPP; `engine_places.py` holds NYISO, ISO-NE, MISO; no row of `license_status.csv` names SPP under "license needed" (counts, section 9); the large-load page offers SPP since 30 November | `thesis.md`, line 54, and the hunt's `blocked_grids()` list SPP with the held grids; the chain 905 branch says "SPP is a held grid" | Not settled by the files read |
| Thesis run's stop | "One run stops at USD 2" (`thesis_builder.md`, line 91) | `RUN_USD = 1.0` (`run.py`, line 88, "session 169: the owner lowered it") | The code |
| Thesis outputs in `docs/thesis/` | "Two runs" (`platform-tools.md`, line 35) | 5 workbooks of two niches | The folder |
| Tool 17 | **no** (`platform-tools.md`, line 25) | `/impact` exists, in review, with its method note of 20 October | The method note |
| Stored answers | "The five stored answers on the page" (`research_typed_questions.md`, line 17) | 10 answers in `answers.json`; the same note adds "Five more questions" | The file |
| Battery's default revenue | USD 81.40 per kW, twelve months to September 2026 (`battery_stack.md`) | USD 80.40, twelve months to October 2026 (`battery_earns_algorithm.md`, lines 11 and 13) | `battery_earns_algorithm.md` |

## 9. What could not be verified on this machine

- The marginal tons of worked records 2 and 4 as the page computes them: the JSON holds inputs, and the print script on main prints the average rate only. They are quoted from the method notes.
- Any model cost (the sixty's USD 4.5658, Thesis Builder's runs, chain 875's USD 12.47): quoted as the files record them.
- The rows of `thesis_runs`, and whether migration 025 is applied: no database read was made.
- The results of the seventh set of twenty: no results file is in the checkout.
- `runs/research_general_spend.csv`: on the data machine, not here.
- That any Stata file runs: no Stata on this machine, as the notes say.
- What the live site shows a visitor: no page was requested; the statuses are `release.ts`'s.
- The newest state of `origin/wip/c905-thesis`: a dry-run fetch at the start of this session (it changed nothing) showed the remote branch had moved past the commit this machine holds (`a5fa386f7`); the newer commit was not fetched and not read.
- Test counts are of files that match a pattern, not of tests that pass: no suite was run.
