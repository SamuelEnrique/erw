# Method: the battery revenue stack

Tables: `battery_stack_monthly`, `battery_stack_review_monthly`, `battery_stack_stress_daily` (session 2389; as held on 24 October 2026, 11,556, 3,744 and 1,890 rows)

Energy Research Warehouse (ERW), session 67. Tables: `battery_stack_monthly` and `battery_stack_stress_daily` (series, derived, public). Code: `warehouse/derived/battery_stack.py`; the page's arithmetic is `site/lib/batterystack.ts`. Page: `/cost-of-power/battery`, "What a battery earns". Tests: `tests/test_session67.py`.

Every number on the page, step by step, with the replication files and the independent check of the optimizer: [battery_earns_algorithm.md](battery_earns_algorithm.md) (session 178). Where that note and this one differ, it lists the difference and the code governs.

**The question.** What does a grid battery of a given size and duration earn, from which streams, and does it cover its debt? The seller tab's battery (`merchant_revenue_monthly`, `docs/methods/cost_of_power.md`) is energy only. A real battery also earns from ancillary services and, in some markets, from capacity. This method adds the ancillary services, co-optimized with energy. It adds no capacity payment (see "Capacity").

## Scope

| Market | Hub (energy) | Ancillary prices | From |
|---|---|---|---|
| ERCOT | `HB_HUBAVG` | `ercot_as_prices`: Regulation Up, Regulation Down, Responsive Reserve, Non-Spin, and ECRS from 2023-06-10 | 2018-01-01 |
| CAISO | `TH_SP15_GEN-APND` (SP15) | `caiso_as_prices`, the expanded system region `caiso:AS_CAISO_EXP`: Regulation Up, Regulation Down, Spinning Reserve, Non-Spinning Reserve | 2024-09-01 |

Durations 2, 4 and 8 hours. Every result is per MW of rated power, per local month. The page scales by the reader's size: every result is linear in MW, which is itself an assumption (see "What the model cannot see").

## Co-optimization, not addition

A battery cannot sell its full power as energy and be paid to hold the same power in reserve in the same hour. Adding an energy-only optimum to an ancillary-only optimum would count the battery twice. Instead, for each local day, one linear program (scipy's HiGHS) splits the battery hour by hour between charging, discharging and each ancillary product.

Variables, for each hour `t` of the day, per MW: charge `c_t`, discharge `d_t` (both measured at the grid), and an award `r_k,t` for each ancillary product `k`, each between 0 and 1.

Maximize

    sum over t of  p_t x (d_t - c_t)  +  sum over k, t of  a_k,t x r_k,t

where `p_t` is the energy price (USD/MWh) and `a_k,t` the product's capacity price (USD per MW held for the hour). Subject to:

- **Power.** `d_t + (upward awards in t) <= 1` and `c_t + (downward regulation in t) <= 1`.
- **Energy.** The state of charge `s_t = s_(t-1) + eta x c_t - d_t / eta` stays between 0 and the duration (in MWh per MW), with `s = 0` at the start of every local day and `eta = sqrt(0.86)`: a round trip of 86 percent, the seller tab's (Lazard LCOS v10.0, utility-scale, low end).
- **One cycle.** The energy taken out of the battery in a day, `sum of d_t / eta`, is at most the duration: at most one full cycle a day, the seller tab's rule.
- **Energy behind the reserves.** For every upward product awarded in hour `t`, the battery holds enough stored energy to deliver it for the product's required duration `h_k`: `sum over upward k of r_k,t x h_k / eta <= min(s_(t-1), s_t)`. The requirements add up across products, and hold at the start and at the end of the hour.
- **Room behind downward regulation.** `r_regdn,t x h x eta <= duration - max(s_(t-1), s_t)`: the battery could absorb the energy if called.

**Reserves are never deployed.** An award pays its capacity price and moves no energy. A real battery that is called sells energy at the real-time price and must recharge; in a stress event that matters a great deal (see "What the model cannot see").

**Charging and discharging in the same hour.** At a negative price the relaxed program would charge and discharge at once, to be paid for burning energy. On a day where its solution does that, the day is solved again as a mixed-integer program with one charge-or-discharge switch for each negative-price hour. This happened on a handful of days (the run log counts them). At a price of zero or more it never pays, and a tie is netted out.

**Each day stands alone.** The battery starts every local day empty, as on the seller tab. So energy bought to back a reserve late in the day is lost at midnight. This understates a real battery a little: it would carry the charge over.

## Two strategies

- **Perfect foresight (`foresight`), optimistic and not an upper bound.** Energy at the hourly mean of the real-time price, ancillary services at day-ahead prices, all known in advance. No operator knows the day's real-time prices in advance. (Chain 1010, item BAT-14: this note called the strategy "the upper bound" until the audit of the model, `docs/reviews/battery-model-audit-2026-11-20.md`, finding 6: the hourly price and the empty start each day leave out revenue a battery that foresaw the prices could take, so the figure is optimistic and is not a bound.)
- **The day-ahead schedule (`dayahead`).** The battery is scheduled against day-ahead energy and ancillary prices and paid those prices, with no real-time trading. It assumes the battery's offers clear at the day-ahead price. Day-ahead prices are known before the day, so this is closer to what a schedule can capture, but it still assumes a perfect schedule against them.

## Required durations, and their sources

The stored energy an upward reserve must have behind it. Each market's published requirement is used where it could be checked against the market operator's own document in session 67. Where it could not, one hour is assumed, and the page and this document say so.

| Market | Product | Required duration | Source |
|---|---|---|---|
| ERCOT | ECRS | 2 hours from 2023-06-10 (when ERCOT began buying it); 1 hour from 2025-12-05 | NPRR 1096, "Require Sustained Two-Hour Capability for ECRS and Four-Hour Capability for Non-Spin", approved 2022-05-12, effective 2022-12-09; NPRR 1282, "Ancillary Service Duration under Real-Time Co-Optimization", approved 2025-07-31, effective 2025-12-05 |
| ERCOT | Non-Spin | 4 hours from 2022-12-09 | NPRR 1096 |
| ERCOT | Non-Spin | 1 hour before 2022-12-09 | **assumed**: not verified |
| ERCOT | Regulation Up, Regulation Down, Responsive Reserve | 30 minutes from 2025-12-05 | NPRR 1282: it "updates duration requirements for Regulation Service and Responsive Reserve (RRS) to thirty minutes; and updates duration requirement for ERCOT Contingency Reserve Service (ECRS) to one hour" |
| ERCOT | Regulation Up, Regulation Down, Responsive Reserve | 1 hour before 2025-12-05 | **assumed**: not verified |
| CAISO | Regulation Up, Regulation Down | 1 hour (day-ahead awards) | CAISO tariff, Section 8 as of 1 May 2026, section 8.4.1.1(g) (session 76; one hour was assumed before) |
| CAISO | Spinning Reserve, Non-Spinning Reserve | 30 minutes | CAISO tariff, Section 8 as of 1 May 2026, section 8.4.3 (session 76; one hour was assumed before) |

ERCOT's pages: `https://www.ercot.com/mktrules/issues/NPRR1096`, `https://www.ercot.com/mktrules/issues/NPRR1282`. The requirement that applies to a local day is the one in force on that day.

## Never filled

A local day is solved only when every hour of its energy price (23, 24 or 25 hours) and of every ancillary product bought on that day is held. Any other day is left out of the stack and counted, in `days_left_out` (with `days_left_out_ancillary` and `days_left_out_energy` for the reason). A month's revenue is the sum over its held days only: it is never scaled up to a full month. A month with no day held has no revenue row at all, never a zero. On the page a month counts toward the averages when at least 90 percent of its days are held (the seller tab's rule).

Session 67's run: ERCOT, no day left out under either strategy (3,195 days with perfect foresight to 2026-09-30, 3,197 on the day-ahead schedule to 2026-10-02). CAISO, five days left out under each strategy: 2025-04-06, 04-07 and 04-08 (OASIS returns no ancillary prices for them, `docs/methods/capacity_and_ancillary.md`), and 2024-11-03 and 2025-11-02 (the 25-hour days of the autumn clock change, which the hub price history does not hold).

## The tables

**`battery_stack_monthly`**: entity `<market>:<hub>`, `freq` P1M, `ts_utc` the first day of the market's local month at 00:00:00Z, partition column `market`. `variable` is `<strategy>_<N>h_<metric>`, repeated in `x_strategy`, `x_duration_hours` and `x_metric`:

| Metric | Unit | Meaning |
|---|---|---|
| `revenue_energy_usd_per_mw` | USD/MW | discharge sales less charging purchases, the month's held days |
| `revenue_<product>_usd_per_mw` | USD/MW | each ancillary product: `regup`, `regdn`, and `rrs`, `ecrs`, `nspin` (ERCOT) or `spin`, `nonspin` (CAISO) |
| `revenue_ancillary_usd_per_mw` | USD/MW | the products' sum |
| `revenue_total_usd_per_mw` | USD/MW | energy plus ancillary |
| `discharged_mwh_per_mw` | MWh/MW | energy delivered to the grid |
| `days_held`, `days_left_out`, `days_left_out_ancillary`, `days_left_out_energy`, `days_in_month` | count | the days behind the month |

**`battery_stack_stress_daily`**: the same per local day (`freq` P1D), revenue by stream only, for the days inside the windows of ERCOT's three stress events (`event_window.py`): Winter Storm Uri (2021-02-07 to 2021-02-24), Winter Storm Elliott (2022-12-19 to 2022-12-29), the summer 2023 heat (2023-08-01 to 2023-09-10). The `event` column names the event and is part of the key (Decision 32). Since session 246 the table also holds CAISO's stress days, at the SP15 hub: see "CAISO's stress days" below.

The split between energy and ancillary revenue on a day is one optimum of the program. Where two schedules earn the same total, the split between streams is not unique; the total is.

## How it differs from the seller tab's energy-only battery

ERCOT, 4 hours, perfect foresight, USD per kW of rated power, by year:

| Year | Seller tab, energy only | Energy only, this program | This model: energy | This model: ancillary | This model: total |
|---|---|---|---|---|---|
| 2018 | 39.4 (from July) | 68.2 | 45.2 | 198.5 | 243.7 |
| 2019 | 140.7 | 141.7 | 110.7 | 291.4 | 402.2 |
| 2020 | 49.4 | 50.1 | 34.1 | 153.4 | 187.5 |
| 2021 | 134.9 | 137.9 | 23.0 | 3,407.5 | 3,430.6 |
| 2022 | 150.6 | 153.9 | 126.1 | 267.0 | 393.1 |
| 2023 | 201.0 | 205.3 | 152.0 | 378.1 | 530.1 |
| 2024 | 73.4 | 75.1 | 62.7 | 85.0 | 147.7 |
| 2025 | 62.0 | 63.2 | 57.4 | 30.1 | 87.4 |
| 2026 (to September) | 43.6 | 44.7 | 40.8 | 19.4 | 60.2 |

Three things differ, in this order of size:

1. **Ancillary services are in.** The total is higher in every year, and the energy stream alone is lower than the energy-only figure, because the battery gives up some energy sales to hold reserves that pay more. That is co-optimization working: the streams are not added.
2. **Partial power.** The seller tab's battery moves at full power or not at all in an hour. This program may charge or discharge at part power, which earns 1 to 2 percent more on energy alone (the second column against the first).
3. **Days.** The seller tab's table starts in July 2018 (where its solar and wind shapes start) and leaves out the two clock-change days of each year; this table starts in January 2018 and holds them.

Both are hourly. The session's prompt expected the seller tab's figure to rest on finer real-time intervals; it does not (`merchant_revenue.py` uses the hourly mean of the 15-minute real-time prices), so resolution is not a cause of the difference. With ancillary prices at zero this program reproduces the energy-only optimum at the same resolution (tested).

## Capacity

No capacity payment is in the model, and no value from `iso_all_capacity_prices` (internal) is read by the builder, the tables or the page.

- **ERCOT** is an energy-only market: there is no capacity payment to add.
- **CAISO**: resource adequacy is bought bilaterally. California's resource adequacy prices are contract statistics published by the CPUC; they are not in the warehouse, so the stream is "not held", never an estimate. For a California battery this is an omission the reader should weigh: its resource adequacy contract is revenue this page does not show.
- The page's optional contract (computed in the browser, never sent) lets a reader put their own contracted revenue beside the market's.

## What the model cannot see

- **One battery does not move prices.** The battery is a price taker. Ancillary markets are small next to the energy market, so a large battery or a fleet pushes those prices down. Large sizes are overstated, ancillary income most of all.
- **Reserves are never called**, so no energy is sold or bought on deployment and no state of charge is lost to it.
- **The hub, not the node.** A battery is paid its own node's price.
- **No degradation, outages or station power** beyond the round-trip efficiency and the one-cycle limit.
- **Foresight.** Perfect foresight is optimistic and not an upper bound: no operator knows the prices in advance, and hourly prices with an empty start each day leave out some of what one who did could earn. The day-ahead schedule assumes every offer clears at the day-ahead price.
- **Hourly.** A battery trading 5- and 15-minute real-time prices can earn more from energy than an hourly model shows.
- **ERCOT after 2025-12-05.** Real-time co-optimization began; real-time ancillary prices are not held, so ancillary revenue is day-ahead in both strategies.

## Results that look implausible, and why they are what the prices say

- **ERCOT 2021: USD 3,431 per kW.** Almost all of it is February (Winter Storm Uri): Responsive Reserve and regulation cleared in the thousands and tens of thousands of dollars per MW for days. A price-taking battery paid for holding reserves it is never asked to deliver collects all of it. In such a storm a real battery holding reserves is called on and runs down. The figure is what the published prices offered, not what a battery could have kept; the page breaks the chart's scale for that year and writes its value, says under the chart that the figures are an upper bound, and gives the average of every year held both with and without February 2021 (see "How the page reads the tables").
- **ERCOT 2018 to 2023: most of the revenue is ancillary** (Responsive Reserve before 2022, ECRS in 2023). From 2024 the ancillary stream falls sharply in the same prices.
- **CAISO: Regulation Down is the largest ancillary stream**, because the battery sits near empty for most of the day with room to absorb energy, and is paid for that room in nearly every hour. This is where the price-taker assumption carries the most weight.

## How the page reads the tables (session 71)

The page leads with the last twelve months, because the earlier years rest on an assumption that matters most in them (see "Results that look implausible"). Session 71 changed the page's wording, order and layout only: no table and no number changed, and every figure is still computed by `site/lib/batterystack.ts` from `battery_stack_monthly` and carries a check key.

- **The summary sentence:** over the last twelve months, the battery's total revenue per kW, the ancillary services' share of it, and its debt coverage. The last twelve months are the newest held month and the eleven before it, all held.
- **The three headline numbers:** the last twelve months (USD per kW, with the US dollars for the reader's size beneath); a bad month, the 10th percentile by total revenue (nearest rank) of the held months among the 36 calendar months ending with the last twelve months' last month (CAISO holds 25 of them, and the page says so); and debt coverage over the last twelve months.
- **The income table's columns**, each by stream and labeled with its span: the last twelve months; the average of the last three full calendar years (the newest year with all twelve months held and the two before it, each also complete: their months' sum over three; where three such years are not held the column says "not held" with the reason, as for CAISO, which holds one, 2025); the average of every year held (the mean of each calendar month's held months, summed over the twelve calendar months); and, where one held month is more than a quarter of everything the held months earned, the same average without that month. In ERCOT that month is February 2021 (Winter Storm Uri): 57 percent of everything a 4-hour battery earned with perfect foresight, which makes the every-year average USD 614.58 per kW with it and USD 269.68 without it (the last twelve months to September 2026: USD 81.40). The month is left out of that one column only: it stays in the data, on the chart (whose scale breaks for 2021, with the value written) and in the average of every year held. A last row gives each column's total per kW.
- **One sentence directly under the chart, not folded:** the figures are optimistic and not an upper bound: before 2024 they are mostly payment for holding reserves, to a battery longer than any Texas then had, and 2021 is one week of February; recent years are the ones to read (session 102, from `docs/methods/battery_early_years.md`: the warehouse holds no measure of what real batteries earned, so the page no longer says the early years show more than they earned). For CAISO, held from September 2024, the sentence says every year shown is a recent one.
- **The contract:** "market income on the uncontracted share" and "from the market after the contract ends" use the last twelve months; the average of every year held is shown beside each, labeled. Debt coverage uses the last twelve months, as before.

Session 67's page led with the average of every year held and named February 2021 in a box under the summary sentence; session 71 removed the box, because the table and the sentence under the chart now say the same thing.

## The fleet-limited estimate (session 74, for review)

Not on the page, and no live strategy changed. `warehouse/analysis/battery_fleet_limited.py` solves the same program with one more limit: in each hour, one battery's award of a product, per MW of its power, is at most the MW ERCOT procures that hour divided by the operating battery MW in ERCOT that month, and never above 1 (`solve_day(..., caps=...)`; no cap, or a cap of 1, is the page's program exactly, and a test checks it). That assumes batteries share each product in proportion to their power and between them take all of it: still generous, before batteries were the main providers.

- **Quantities:** `ercot_as_quantities`, ERCOT's DAM Ancillary Service Plan (NP4-33-CD), the plan published the day before each delivery day. ERCOT's public reports site keeps about a month of it. No keyless public source of 2018 to 2026 was found: the archive API needs a subscription key, and the yearly methodology documents give rules and adjustment tables, not the quantities. So the estimate covers 2026-09-03 to 2026-10-02 only.
- **The fleet:** `storage_buildout_monthly`, `iso:ercot`, `battery_operating_mw` of the day's month; September and October 2026 are not yet published by EIA, so August's 18,204.5 MW is used and named in the output.
- **Result, those 30 days:** with caps averaging 2.6 percent of a battery's power for regulation, 9 percent for ECRS and 13 percent for Responsive Reserve and Non-Spin, the fleet-limited battery earns 69 to 82 percent of the price-taker, the ancillary stream falling about four fifths and part of the freed power going to energy (4 hours, perfect foresight: USD 4.52 per kW against 5.92).
- **What it cannot do:** lower the years before 2024 much. ERCOT's operating battery fleet was 87 MW at the end of 2018, 107 in 2019, 218 in 2020, 821 in 2021 and 2,130 in 2022. ERCOT's 2024 methodology states that at least 2,300 MW of Responsive Reserve is procured in every hour (the 2024 quantities; earlier years' are not held). With quantities of that order, the cap is 1 for Responsive Reserve, the stream that carried 2018 to 2021, until the fleet passed them in 2023. The implausible early years come from assuming a battery is paid for reserves it is never asked to deliver, not from the fleet being too large for the market.

## Reserves that are called (session 79, for review)

Not on the page, and no live strategy changed. `warehouse/analysis/battery_called.py` adds a strategy, `called`, beside the two above: perfect foresight, and when ERCOT released a reserve the battery delivers its award as energy, is paid the real-time price for it, and spends state of charge.

- **When a reserve is called:** no table held carries ERCOT's deployments. The calls are ERCOT's own lists of events, transcribed from one document: ERCOT, "ERCOT Ancillary Services Study", Final White Paper, September 2024, Appendix 2, `https://www.ercot.com/files/docs/2024/10/07/ERCOT-Ancillary-Services-Study-Final-White-Paper.pdf`. It lists every event in which Responsive Reserve was released (184) and off-line Non-Spin deployed (93) from 2018-01-01 to 2024-07-31, and every event in which ECRS was released (53) from 2023-06-10. The share of an hour a product is called is the part of the hour inside its events.
- **Assumed, plainly:** during an event the battery's whole award is called (the list gives the most MW released, not a share of what was procured); the times are Central; regulation is never called (ERCOT deploys it every four seconds, and the document gives no figure, so none is invented); Non-Spin follows the off-line events, though a battery's on-line Non-Spin is released behind a USD 75 offer floor and so is called more often; the calls are known in advance, like the real-time prices.
- **The program:** the page's, with the state of charge falling by the energy delivered on call, that energy paid the real-time price, the stored energy behind an award covering the longer of its required duration and the call, one cycle a day counting the calls, and no charging in the called part of an hour. With no call it is the page's program, row for row.
- **Result, ERCOT, the same 2,404 days under each strategy (2018-01-01 to 2024-07-31), USD per kW at 4 hours:** `called` is within 0.1 percent of the price-taker in 2018, 2019 and 2020 (243.7, 402.6 and 187.5 against 243.7, 402.2 and 187.5), 0.9 percent below it in 2021 (3,400.8 against 3,430.6), and above it from 2022 (401.8 against 393.1; 562.3 against 530.1 in 2023), because energy delivered on call is paid a scarcity price on top of the capacity payment.
- **What it shows:** being called is rare (Responsive Reserve was released for 1.5 to 4 hours a year outside 2021), so it is not why the early years are high. And in February 2021 the battery moves from the called product to regulation, which this model never calls: for regulation `called` is still the price-taker.

## California's rules, verified (session 74)

CAISO's tariff, Section 8 as of 1 May 2026 (https://www.caiso.com/documents/section-8-ancillary-services-as-of-may-1-2026.pdf):

- **Regulation Up and Down, section 8.4.1.1(g):** "Regulation capacity offered must be dispatchable on a continuous basis for at least sixty (60) minutes in the Day-Ahead Market and at least thirty (30) minutes in the Real-Time Market". The model's awards are day-ahead, so the one hour it assumed is the tariff's. Section 8.4.1.2 (Regulation Energy Management) lets a storage resource bid up to four times the energy it can deliver in fifteen minutes; the model does not use it.
- **Spinning and Non-Spinning Reserve, section 8.4.3:** "must be capable of maintaining that output or scheduled Interchange for at least thirty (30) minutes": half an hour, not the hour assumed.

Run both ways on the same days (`warehouse/analysis/battery_caiso_rules.py`), the verified rules move CAISO's yearly totals by at most USD 0.2 per kW (4 hours, perfect foresight, 2025: 91.6 assumed, 91.7 verified). Session 76 applied them (Samuel's ruling): `battery_stack.py` and the page's requirement rows cite the two sections, `battery_stack_monthly` was rebuilt, and ERCOT's rows did not change (`archive/sessions/SESSION_76_REPORT.md` has every headline number before and after).

## The grids in review: NYISO and SPP (session 86)

**NYISO is in the table and not in the page's file since 30 November 2026** (the owner's yes of 30 November 2026, item 2 of `docs/reviews/for-samuel-2026-11-30.md`): its figures are computed from
prices held for a license, so `review_snapshot` writes SPP alone and the page opens NYISO to nobody ("held, not shown: license needed").

The model is extended to each grid whose energy and reserve prices are both public. After session 85 that is two more: **NYISO** and **SPP**. They are built and **in review**: written to a table of their own, `battery_stack_review_monthly`, so that `battery_stack_monthly` and every number on the live page stay exactly as they were. On the live page a visitor sees the two grids greyed, as before; with the internal cookie they open, read from `site/data/battery_stack_review.json` (the table's rows, written by the builder; a test checks the file is the table). The table is public and is held out of the live set (`live_set.yaml`, `catalogue_hold`) until a person releases it.

    python warehouse/derived/battery_stack.py --review-only --snapshot

| Grid | Energy price | Reserve prices | Products modeled | Left out |
|---|---|---|---|---|
| NYISO | the N.Y.C. zone (`nyiso_rtm_zone_prices`, `nyiso_dam_zone_prices`, `iso_hub_prices_history`) | `nyiso_as_prices`: the N.Y.C. zone, and NYCA for regulation | Regulation Capacity (`reg`, up and down together); 10-Minute Spinning Reserve (`spin`) | 10-Minute Non-Synchronous Reserve and 30-Minute Operating Reserve: a battery that can hold spinning reserve is paid at least as much for it. Checked in every hour held: priced above spinning reserve in 0 of 18,336 hours, each |
| SPP | SPPNORTH_HUB (`iso_rtm_hub_prices`, `iso_dam_hub_prices`, `iso_hub_prices_history`) | `spp_as_prices`: the row named SPP | Regulation Up (`regup`), Regulation Down (`regdn`), Spinning Reserve (`spin`), Supplemental Reserve (`supp`) | The ramp capability and uncertainty products (RampUP, RampDN, UncUP): what a battery must hold behind them was not read, and adding a paid product on an assumption would only raise the result |

**A two-way product.** New York buys regulation as one capacity product: an award must be able to move up and down. In the daily program such an award counts against the battery's power on both sides (discharge plus upward awards within rated power, and charge plus downward awards within rated power) and needs both stored energy and room behind it. ERCOT's, California's and SPP's products are one-way, and their programs are unchanged.

**Required durations: assumed, not cited.** The rule of session 67 holds: a requirement that could not be checked against the market operator's own document is one hour and is labeled assumed.

| Grid | Products | Hours | Why assumed |
|---|---|---|---|
| NYISO | Regulation Capacity, 10-Minute Spinning Reserve | 1 | NYISO's Ancillary Services Manual (Manual 2, issued September 2026, `https://www.nyiso.com/documents/20142/2923301/ancserv.pdf`) was read in full and states no time a regulation or reserve supplier must sustain its award. The requirement is in NYISO's tariff, which was not read |
| SPP | Regulation Up, Regulation Down, Spinning Reserve, Supplemental Reserve | 1 | SPP's current Integrated Marketplace protocols were not found at an address this machine could read. The copies found (versions 38a and 46a) date from before storage resources had rules of their own |

A shorter requirement would raise the results and a longer one lower them, most of all for the 2-hour battery.

**Superseded in part (session 102; noted here in session 178).** The table above is session 86's. Session 100 read the operators' own documents and session 102 put them in the code: SPP's 60 minutes for all four products is cited (Integrated Marketplace Protocols, Revision 119, section 4.2.2), and NYISO's one hour for 10-Minute Spinning Reserve is cited (Market Administration and Control Area Services Tariff, section 4.4.2.1). Only NYISO's Regulation Capacity is still assumed at one hour: the tariff states no time. The hours did not change, so no number moved. `docs/methods/reserve_quantities_nyiso_spp.md` has the reading.

**Not built: ISO-NE and MISO.** Their reserve prices (`isone_as_prices`, `miso_as_prices`) are internal: the operators' terms forbid republishing. A result built on them would be internal too (Decision 23), so none is built, and the page shows "held, not shown: license needed". PJM's reserve prices are not held.

**What was solved.** NYISO: 764 days with the day-ahead schedule, none left out; 730 days with perfect foresight, 32 left out because an hour of the real-time price is not held. SPP: 762 days each; one day left out of the day-ahead schedule (2026-06-04, no day-ahead energy price held). A month counts on the page when at least 90 percent of its days are held, as for the live grids.

**The same limits, and one more.** Everything under "What the model cannot see" applies. For these two grids the revenue leans on one product: over the last twelve months regulation is more than half of the 4-hour battery's total in both, under either strategy. The first limit applies with more force here: ancillary markets are small next to the energy market, and a fleet of batteries pushes those prices down. Read these numbers as what the posted prices offered one small battery, not as what a fleet would earn.

## CAISO's stress days (session 246)

ERCOT's stress days are three named events. California's are made by a rule, from CAISO's own record, so that no one picks them:

- **A stress day is a local day on which CAISO issued a system-wide notice:** a Flex Alert, Restricted Maintenance Operations, an Energy Emergency Alert watch or level 1 to 3, a Stage 1 to 3 emergency, a Warning, an Alert or a load interruption, as `caiso_grid_emergencies` holds them (CAISO's Grid Emergencies History Report).
- **Not a stress day:** a Transmission Emergency (a line or a fire: local, not a shortage on the system) and a voluntary load reduction.
- **Days at most three days apart are one event,** named for its first day: `caiso_notices_<YYYYMMDD>`.
- **Only days the model solved count.** CAISO's prices are held from 6 July 2023 (session 307: the oldest day OASIS served on 19 October 2026; 14 July 2023 from session 273, 1 September 2024 before), and the model runs from August 2023, its first whole month, so the heat waves of 2020 and 2022 are not in the table, nor CAISO's notices of 20, 25 and 26 July 2023 (July 2023 is not whole, and its reserve prices before 14 July are not held).

The four events inside the held prices, as built on 13 October 2026 (USD per MW of power, the window's days added up). Session 246 built the first two from the notices then held (to 30 April 2025); session 247 read CAISO's report again the same day (its notices now reach 8 October 2026), and the rule wrote the other two without a line of code changing:

| Event | Days | CAISO's notices | 2 hours, day-ahead | 4 hours, day-ahead | 8 hours, day-ahead | 4 hours, perfect foresight | Best day, 4 hours, day-ahead |
|---|---|---|---|---|---|---|---|
| `caiso_notices_20240904` | 4 to 9 September 2024 (6 days) | Restricted Maintenance Operations on 4, 5, 6 and 9 September | 3,670 | 4,101 | 4,464 | 3,938 | 5 September: 1,726 |
| `caiso_notices_20250120` | 20 and 21 January 2025 (2 days) | Restricted Maintenance Operations on both days | 475 | 638 | 854 | 731 | 20 January: 353 |
| `caiso_notices_20260909` | 9 and 10 September 2026 (2 days) | Restricted Maintenance Operations on both days | 957 | 979 | 983 | 915 | 9 September: 646 |
| `caiso_notices_20261005` | 5 to 8 October 2026 (4 days) | Restricted Maintenance Operations on each day | 1,976 | 2,135 | 2,314 | 1,930 | 5 October: 676 |

- **The first is California's dearest stretch in the held prices:** the three dearest day-ahead days at SP15 since September 2024 are 5, 6 and 4 September 2024 (the dearest hour USD 614, 310 and 283 per MWh). The fourth holds the next two dearest (5 and 6 October 2026: USD 229 and 209) and the third the one after (9 September 2026: USD 200).
- **The second is an ordinary pair of days by price.** The rule writes it because CAISO issued the notice; the table does not judge it.
- **CAISO's notices are read every day since session 247** (the data machine's daily run, one document), so a notice makes its event at the next build. They were held to 30 April 2025 until then.
- **These are small beside ERCOT's:** Winter Storm Uri paid the same battery more in a day than any California event in its whole window. That is what the prices and the notices say: every notice in the held prices is a Restricted Maintenance Operations notice; no Flex Alert and no emergency stage is among them.

### Six more, on the history back to August 2023 (session 273)

Session 273 pulled CAISO's prices back to OASIS's edge (14 July 2023), and the same rule, unchanged, wrote six events before September 2024. Built on 14 October 2026, USD per MW of power, the window's days added up:

| Event | Days | CAISO's notices that make the days | 2 hours, day-ahead | 4 hours, day-ahead | 8 hours, day-ahead | 4 hours, perfect foresight | Best day, 4 hours, day-ahead |
|---|---|---|---|---|---|---|---|
| `caiso_notices_20230815` | 15 to 17 August 2023 (3 days) | Restricted Maintenance Operations on each day | 7,205 | 7,696 | 8,242 | 8,225 | 16 August: 4,153 |
| `caiso_notices_20230828` | 28 to 30 August 2023 (3 days) | Restricted Maintenance Operations on each day | 2,111 | 2,787 | 3,324 | 1,227 | 28 August: 1,184 |
| `caiso_notices_20240703` | 3 to 11 July 2024 (9 days) | Restricted Maintenance Operations on each day (Transmission Emergencies too, which make no day) | 4,836 | 5,041 | 5,134 | 4,944 | 11 July: 1,344 |
| `caiso_notices_20240715` | 15 July 2024 (1 day) | Restricted Maintenance Operations | 188 | 200 | 206 | 255 | 15 July: 200 |
| `caiso_notices_20240724` | 24 and 25 July 2024 (2 days) | an Energy Emergency Alert watch and Restricted Maintenance Operations | 916 | 944 | 956 | 1,212 | 25 July: 510 |
| `caiso_notices_20240805` | 5 to 7 August 2024 (3 days) | Restricted Maintenance Operations on each day | 1,779 | 2,010 | 2,144 | 1,736 | 5 August: 965 |

- **15 to 17 August 2023 is now California's dearest stretch in the held prices,** above 4 to 9 September 2024: USD 7,696 per MW for a 4-hour battery day-ahead in three days, 4,153 of it on 16 August.
- **Ten events in all, 630 rows for CAISO** (252 before). The four built before are unchanged to the cent, and so is every month before October 2026 in `battery_stack_monthly` (the month in progress gained its new days).
- **24 and 25 July 2024 is the first event that is not Restricted Maintenance Operations alone:** an Energy Emergency Alert watch.

<a id="caiso-market-monitor"></a>

## CAISO beside its market monitor (session 246)

CAISO's Department of Market Monitoring models a battery much as this model does, and publishes what the real fleet was paid beside it. Its [*2025 Annual Report on Market Issues and Performance*, June 2026](https://www.caiso.com/documents/2025-annual-report-on-market-issues-and-performance.pdf), section 1.3.3 (pages 118 to 121 of the report; Tables 1.7 and 1.8), read on 13 October 2026 after the host's robots file (which allows it): a hypothetical 100 MW, 4-hour battery, round trip 0.85, no variable cost, selling energy and regulation (up and down) day-ahead at each of more than 280 pricing nodes, over 2025. 2025 is the first year both hold whole.

"Ours" is the model at the SP15 hub over the 361 days of 2025 it holds (four are left out, never filled: 6, 7 and 8 April, when CAISO's system returns no reserve prices, and 2 November, the 25-hour day). Two forms: **the page's** (energy and all four reserves, round trip 0.86) and **as theirs** (the same program with Regulation Up and Down only and a round trip of 0.85: the two of their choices the model can take; `warehouse/analysis/battery_caiso_dmm.py`). USD per kW of power. "Gap" is ours less theirs.

| What | Ours | Theirs | Gap | Reason |
|---|---|---|---|---|
| 2025, 4 hours, day-ahead, energy and regulation | 84.72 (as theirs) | 77.3, "CAISO System" (Table 1.8) | +7.4 (10 percent) | Two models of the same battery on the same year's day-ahead prices. Ours prices energy at one hub; theirs at each node, averaged. Theirs lets regulation awards move energy (CAISO's hourly attenuation factors) and charges the battery for it; ours pays an award and moves nothing. Theirs optimizes a month at a time with no limit on cycles; ours each day from empty, at most one full cycle, which by itself would hold ours below theirs. Which of these makes the gap was not separated |
| the same, first quarter | 29.23 | 28.8 | +0.4 | The quarters agree in shape: both fall through the year, ours by 53 percent from the first quarter to the fourth, theirs by 60 |
| second quarter | 24.30 | 22.8 | +1.5 | |
| third quarter | 17.45 | 14.2 | +3.3 | The largest gap. Not explained here: the hub against the nodes in the summer is the first place to look |
| fourth quarter | 13.75 | 11.5 | +2.3 | |
| 2025, the split: energy; regulation | 41.89; 42.83 | 39; 39 ("simulated revenues across all pricing nodes were $39/kW-yr for energy and $39/kW-year for regulation") | +2.9; +3.8 | Both models earn about half from each. Theirs says of its own regulation figure what section "What the model cannot see" says of ours: "DMM's model likely overstates potential revenue from ancillary services for an actual battery resource ... there is a large amount of battery capacity competing to provide a relatively low amount of required regulation" |
| 2025, 4 hours, day-ahead, the page's model (energy, regulation, and Spinning and Non-Spinning Reserve) | 85.34 (energy 42.31, regulation 42.25, the two reserves 0.77) | 77.3 | +8.0 | The page's battery also sells the two reserves, which add USD 0.77; its round trip is 0.86 |
| 2025, 4 hours, perfect foresight, the page's model | 91.74 | 77.3 | +14.4 | Ours trades energy at the real-time price with foresight; theirs is a day-ahead figure. An upper bound against a schedule |
| 2025, the real fleet: energy; regulation | 42.31; 42.25 (the page's model, day-ahead) | "nearly $35/kW-yr in market revenues for energy and $9/kW-yr for regulation", batteries in CAISO's area with a full year of operation | +7.3; +33.3 | **The whole gap is regulation.** On energy the model is about a fifth above what real batteries were paid. On regulation it takes almost five times as much: it sells as if the market had no size, and the real fleet shares a small one. The page should say this where it shows California's ancillary income, as it does for ERCOT's awards |
| 2025, against the areas in the south: LA Basin; Big Creek/Ventura; San Diego/Imperial Valley | 84.72 (as theirs) | 62.6; 64.2; 66.3 | +22.1; +20.5; +18.4 | Their southern local areas are well below their own system figure (77.3) and the northern ones above it (Greater Fresno 111.7). Our hub figure sits near their system figure, not near the southern areas. Not explained here: SP15 is a trading hub of generator nodes, their areas are local capacity areas, and how their nodes map to it was not checked |
| **2024** (session 273: a whole year held now), 4 hours, day-ahead: energy; regulation; the reserves; total | the page's model: 60.75; 47.79; 0.89; 109.43 (as theirs: 59.96; 48.91; 0; 108.87) | the real fleet: 53 in all, "nearly 82 percent" from energy (about 43), [*2024 Special Report on Battery Storage*](https://www.caiso.com/documents/2024-special-report-on-battery-storage-may-29-2025.pdf), section 2.9.1 | +56 | The same shape as 2025, larger: energy about two fifths above the fleet's (a fifth in 2025), regulation about five times. The model sells regulation as if the market had no size, in both years. `python warehouse/analysis/battery_caiso_years.py` |
| 2023, 2022 | 2023 from August only (not a whole year) | the fleet's net market revenue in 2024, 2023 and 2022: 53, 78 and 103 per kW-year ([*2024 Special Report on Battery Storage*, 29 May 2025](https://www.caiso.com/documents/2024-special-report-on-battery-storage-may-29-2025.pdf), section 2.9.1) | none to compute | The row of `docs/methods/battery_earns_algorithm.md`, "Cross-checks", stands: no year is held by both |

- **What this shows.** Run the market monitor's way, the model lands within 10 percent of the market monitor's own model for the year and tracks it quarter by quarter. The published figure it cannot reach is the real fleet's regulation income, and the market monitor's model cannot reach it either, for the reason both give.
- **What it does not show.** Nothing here checks a single day or a single node, the reserves' prices themselves, or any year but 2025.
- The published figures are typed in `warehouse/analysis/battery_caiso_dmm.py` with their table and page; the two PDFs and their text by page are in `runs/session246/dmm/` on the data machine.

### The southern areas, with CAISO's node list (session 273)

Session 246 left one gap unexplained: the model at the SP15 hub, run the market monitor's way, gives USD 84.72 per kW for 2025, near the monitor's "CAISO System" figure (77.3) and far above its southern local capacity areas (LA Basin 62.6, Big Creek/Ventura 64.2, San Diego/Imperial Valley 66.3). Session 273 asked CAISO's list of aggregated pricing nodes (OASIS `ATL_APNODE`, one request: 2,560 nodes on 1 June 2025) for the load aggregation points that stand for those areas, pulled their day-ahead prices for 2025 (87,600 rows, 365 requests, `warehouse/analysis/caiso_southern_nodes.py --pull`), and ran the same model on each, beside the hub. USD per kW, 2025, 4 hours, energy and regulation day-ahead, round trip 0.85:

| Node | Stands for (the ERW's reading of the areas' names) | Energy | Regulation | Total | The market monitor's area |
|---|---|---|---|---|---|
| `TH_SP15_GEN-APND` | the SP15 hub, the page's | 41.89 | 42.83 | 84.72 | CAISO System 77.3 |
| `DLAP_SCE-APND` | SCE, all of it | 41.16 | 42.98 | 84.14 | |
| `SLAP_SCEC-APND` | SCE Core | 36.84 | 44.23 | 81.08 | LA Basin 62.6 |
| `SLAP_SCEW-APND` | SCE West | 36.70 | 44.39 | 81.09 | LA Basin 62.6 |
| `SLAP_SCNW-APND` | SCE Northwest | 38.27 | 43.84 | 82.12 | Big Creek/Ventura 64.2 |
| `SLAP_SCEN-APND` | SCE North | 37.61 | 44.01 | 81.62 | Big Creek/Ventura 64.2 |
| `SLAP_SCHD-APND` | SCE High Desert | 39.51 | 43.80 | 83.32 | |
| `SLAP_SCLD-APND` | SCE Low Desert | 37.94 | 44.03 | 81.96 | |
| `DLAP_SDGE-APND` | SDG&E, all of it | 41.43 | 43.60 | 85.03 | San Diego/Imperial Valley 66.3 |
| `SLAP_PGF1-APND` | PG&E Fresno | 54.40 | 40.37 | 94.77 | Greater Fresno 111.7 |
| `DLAP_PGAE-APND` | PG&E, all of it | 25.45 | 48.67 | 74.12 | |

- **The hub is not the gap.** The SP15 hub stands where SCE's and SDG&E's own load aggregation points stand (84.72 against 84.14 and 85.03). At the LA Basin's two sub-LAPs the model gives 81.1, 3.6 below the hub, against the monitor's 62.6: the node explains about a sixth of the 22.1.
- **The direction agrees and the spread does not.** The monitor's areas run from 62.6 to 111.7, a spread of 49; the model's, on the same areas' load prices, from 81.1 to 94.8, a spread of 14. Both put the south low and Fresno high.
- **Where the rest lies, not separated:** the two models' regulation. Ours is paid for an award and moves no energy, so its regulation income barely moves from node to node (40.4 to 44.4: one system price); the monitor's awards deploy energy at the node's own price through CAISO's attenuation factors, which makes regulation worth less where the node's midday price is low and more where it is high. And the monitor's areas average the generation nodes inside them, where the model reads the area's load aggregate.
- **What it shows:** the 84.72 is the hub's honest figure, and a battery's place inside California moves its energy income by about USD 30 per kW a year (25.45 to 54.40) in the model alone. **What it does not:** which node a real battery sits at, or a year but 2025.
- Internal, for review: `warehouse/output/analysis_internal/caiso_southern_nodes_2025.csv` and the prices beside it. Not a warehouse table.

## For the page: what CAISO still lacks beside ERCOT (session 246)

The page was not edited. `site/lib/batterystack.ts` lists CAISO as ready (`ready: true`) at commit `1ca3bd34`; no line of the page's code marks it "in review". What the page shows for ERCOT and not for CAISO, and what each needs:

| On the page for ERCOT | For CAISO today | What makes it equal | Where |
|---|---|---|---|
| The stress days: events, their revenue, the best day, and the table's download | Nothing: `EVENTS` holds ERCOT's three ids, so `stress()` passes over CAISO's rows, and the sentence with the download is drawn only when `x.grid === "ercot"` | The data is in the table now (252 rows, entity `caiso:TH_SP15_GEN-APND`, four events: `caiso_notices_20240904`, `caiso_notices_20250120`, `caiso_notices_20260909` and `caiso_notices_20261005`; more will come as CAISO issues notices). The page needs: the events read from the rows of the grid shown (an id that begins `caiso_notices_` is a CAISO event; its label is its days, "4 to 9 September 2024"), not from a fixed list; and the sentence for both grids | `site/lib/batterystack.ts` (`EVENTS`, `stress`, the `stress` case of `stat`), `site/app/cost-of-power/battery/page.tsx` (the line that begins `{x.grid === "ercot" ? <> The stress days`), `site/scripts/check-values.mjs` and `check-battery-production.mjs` (they read the stress rows with the grid's filter already) |
| One line beside the model's ancillary income: what ERCOT's storage resources were really awarded (`battery_awards_beside.json`) | Nothing: `awardsBeside` returns null unless the grid is ERCOT | The market monitor's figures above play the same part: the real fleet's USD 35 of energy and 9 of regulation per kW in 2025, against the model's 42.31 and 42.25. They are a published report's, not a table's: the line cites the report, as the note's cross-checks do | `site/lib/batterystack.ts` (`awardsBeside`), the page's "Income by stream" |
| History from 2018: nine years, the scarcity years among them | From September 2024: 25 months. "A bad month" rests on 25 of 36 months and the page says so | Not the page's to fix. CAISO's price history before September 2024 is not held; CAISO's system serves about 39 months back. A pull, for a ruling | `warehouse/connectors` (the hub price history and `caiso_as_prices`) |
| The link to Ask ERCOT | None | Not needed for the battery page | |

- **Session 257 (13 October 2026) did the first two rows.** The page reads the stress table's rows for the grid shown (`site/app/cost-of-power/battery/read.ts`, `stressRowsOf`) and its sentence names the events they hold: ERCOT's three by name, as before, and CAISO's by their days, with the same download. `stress()` reads the events from the rows, so a new CAISO notice needs no line of code. Under "Income by stream" CAISO has one line: the model's 2025 energy and regulation income for a 4-hour battery on the day-ahead schedule, computed from `battery_stack_monthly` with check keys (`year_kw:2025:energy` and `year_kw:2025:regup+regdn`: USD 42.31 and 42.25 per kW as the table stood that day), beside the market monitor's real-fleet figures of the table above (35 and 9), typed in `site/lib/batterystack.ts` (`FLEET_BESIDE`) with the report cited and held to this note by `tests/test_session257.py`. `awardsBeside` stays ERCOT's: it reads ERCOT's awards. The third row still waits for a pull.

## Ancillary income between two bounds (chain 900, for review)

In the internal view only, ERCOT only, under the income table: the battery's ancillary income over the months held,
once at this model's prices and once at what ERCOT's storage fleet was actually awarded, for the reader's MW, strategy
and hours. No figure of the page outside this block changed.

- **Upper bound:** `battery_stack_monthly`, entity `ercot:HB_HUBAVG`, the variables `<strategy>_<N>h_revenue_<service>_usd_per_mw`
  for regulation up and down, Responsive Reserve, ECRS and Non-Spin, and `..._revenue_ancillary_usd_per_mw`, their total.
  The model sells every reserve at the hour's day-ahead clearing price, as far as its MW allow, and every MW it offers
  clears: no battery can be paid more for the same day-ahead awards, so it is an upper bound.
- **Lower bound:** `ercot_storage_dam_awards_monthly`, entity `ercot:esr_fleet`, `revenue_<service>_usd_per_mw`: ERCOT's
  day-ahead awards to every Energy Storage Resource, valued at the day-ahead prices, over the MW of every resource, one
  with no award included, times the reader's MW. Day-ahead awards only: real-time ancillary money is in neither figure,
  and resources that sold energy instead, or offered nothing, count in the MW. So it is a lower bound on what a battery
  of the fleet's average was paid day-ahead for reserves, not on what any one battery earned.
- **The months:** only those both tables hold whole (`days_held` equal to `days_in_month` in each). On 14 December 2026
  that is January to August 2026, 8 months; December 2025 (26 of 31 days of awards) and September 2026 (2 of 30) are
  listed in the CSV with `whole` 0 and summed nowhere. Nothing is scaled to a year.
- **The class:** the same awards for the duration class of the reader's hours (2 hours: resources of 2 to 4 hours; 4 and
  8 hours: 4 hours and over, by each resource's highest state of charge over its highest output seen in real time,
  `ercot_storage_dam_awards.md`), over the whole months in which the class holds MW, with the model and the fleet over the
  same months. The class of 4 hours and over held 9.9 to 750 MW in February to August 2026.
- **The total:** the model's energy income over the same months (`..._revenue_energy_usd_per_mw`) is added to each bound to
  give the income in total. It is the model's in both totals: the block bounds the ancillary stream only.
- **Built** by `warehouse/derived/battery_as_bounds.py` into `site/data/battery_as_bounds.json` and the replication data
  `/battery/erw_2026_battery_as_bounds.csv`; `erw_2026_battery_as_bounds_replication.py` (run) and `.do` (written, not
  run: Stata is not on the machine) print the sums for any case. It writes nothing under `warehouse/output`.

The default case (ERCOT, 4 hours, perfect foresight), January to August 2026, USD per kW, as the replication prints it:

| Service | Upper: the model | Lower: the fleet's awards | Lower over upper |
|---|---|---|---|
| Regulation up | 3.93 | 0.27 | 6.8% |
| Regulation down | 5.92 | 0.14 | 2.4% |
| Responsive Reserve | 3.01 | 0.88 | 29.3% |
| ECRS | 1.44 | 0.59 | 41.1% |
| Non-Spin | 2.80 | 1.11 | 39.6% |
| All ancillary services | 17.10 | 3.00 | 17.5% |

The model's energy income over the same months is 36.21 per kW, so the income in total is 53.32 per kW at the upper
bound and 39.21 at the lower. The class of 4 hours and over, over its 7 whole months, was awarded 0.01 per kW in
ancillary services against the fleet's 1.64 and the model's 10.45. The two bounds agree with the line under the income
table (`battery_awards_beside.json`, built 17 November 2026): 2.1378 and 0.3747 per kW a month over the same 8 months
are 17.10 and 3.00.

## The storm week's reserve prices and the offer cap (chain 1010)

Until chain 1010 the page said of 2021 that reserve prices "stood" close to the cap "for days". They cleared far above it. In the five ERCOT operating days 15 to 19 February 2021 (Central time, 120 hours) the day-ahead clearing price of each reserve service stood above USD 9,000 per MW an hour in this many hours, counted in `ercot_as_prices` (`mcpc_dam`):

| Service | Hours above 9,000, of 120 | Highest price, USD per MW an hour | In the hour starting (UTC) |
|---|---:|---:|---|
| Responsive Reserve | 114 | 25,674.30 | 2021-02-17T13:00 |
| Regulation Up | 84 | 24,992.90 | 2021-02-17T11:00 |
| Regulation Down | 15 | 17,925.10 | 2021-02-17T14:00 |
| Non-Spin | 10 | 12,866.70 | 2021-02-20T01:00 |

USD 9,000 per MWh was ERCOT's system-wide offer cap in February 2021 (EIA, Today in Energy, 7 May 2021, https://www.eia.gov/todayinenergy/detail.php?id=47876). The cap was lowered to USD 5,000 per MWh from 1 January 2022 (Potomac Economics, ERCOT's Independent Market Monitor, *2021 State of the Market Report for the ERCOT Electricity Markets*, page 18, https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf; ERCOT's market notice M-A120721-01 of 7 December 2021 gives the same day). A reserve price is in USD per MW of capacity held for an hour and the cap is in USD per MWh of energy; the page sets them side by side as numbers and names both units.

- **Where the page says it.** In the year chart's tip, where 2021 is off the scale, and beside the stress test's repeats when the peak event is Winter Storm Uri: a repeat is paid at the prices of February 2021 as they cleared, with no cap applied.
- **How the count reaches the page.** `warehouse/derived/battery_storm_reserve.py --in-dir <tables>` counts the hours and writes `site/data/battery_storm_reserve.json`; the page reads that file (`site/lib/battery/storm.ts`) and types no count. `tests/test_c1010_bat04.py` counts the hours again where the table is on the machine. The week is past, so the file changes only if ERCOT's history file does; no daily step runs the script.
- **The same days under the cap of 2022 (the item's second commit).** `warehouse/derived/battery_storm_capped.py --in-dir <tables>` solves each local day of the stress window `uri_2021` (7 to 24 February 2021, 18 days) with the model's own day solver twice: at the prices as they cleared, and with each hour's energy price and each reserve's price the lesser of the price as it cleared and USD 5,000. It writes the two sums for each strategy and duration to `site/data/battery_storm_capped.json`, and the page says them beside the stress test's repeats. For the 4-hour battery with perfect foresight: USD 3,105.51 per kW as cleared, which is the stress table's own figure for the window, and USD 1,274.46 per kW capped. Chain 1003's review gave "at most about 1,274 per kW"; this is that figure, now reproduced. The other five batteries stand between 1,259.66 and 1,279.81 capped. `tests/test_c1010_bat04b.py` sets the as-cleared sums against the stress table's rows and solves one case again where the tables are on the machine.
- **What it does not say.** It does not say whether today's rules hold a reserve price to the offer cap: no document held here was read for that rule, so the capped figure is the model's arithmetic under a flat cap, not ERCOT's settlement of a repeat. It applies no rule that lowers the cap further inside an emergency. The owner's list for chain 1010 asked for a repeat held to USD 936 per kW, under a cap of 5,000 that falls to 2,000 after twelve hours at the cap. No document for that rule was read, and no reading of it tried here gave 936 for the 4-hour battery: 676 (2,000 from the thirteenth hour at the cap to the window's end), 780 (2,000 while twelve of the last 24 hours stood at the cap), 928 (2,000 from the thirteenth hour of an unbroken run at the cap), 959 (2,000 for 24 hours after twelve of the last 24 stood at the cap) and 1,046 (2,000 from the thirteenth hour at the cap of each day). So 936 is not on the page, the 2,000 is not on the page, and the stress test's repeats are not changed: each still pays the prices as they cleared.

## The daily run

`warehouse/run_daily.sh` refreshes `ercot_as_prices` and `caiso_as_prices` (CAISO: the last days, merged into the table restored from the Redivis draft) and then runs the builder, each under `warehouse/health.py`. `iso_capacity_prices.py` runs on the first day of each month. On the GitHub runner the ERCOT price history is not present, so the builder recomputes the months the rolling price tables reach and keeps every earlier month from its own table, restored from the draft: a month is never replaced by one resting on fewer days. A row whose value did not change keeps its `retrieved_at`.

## Checks

`tests/test_session67.py`: the program equals an exhaustive search on toy days; a day worked by hand; one hour's power is never sold twice; with ancillary prices at zero it reproduces the energy-only optimum at the same resolution, and without losses it equals the seller tab's battery; every power, energy and reserve constraint holds in every solved hour; charging and discharging never share an hour; a day with a missing ancillary price or energy hour is left out and counted, and a month with no held day gets no revenue row; the 8-hour battery never earns less than the 4-hour, nor the 4-hour less than the 2-hour. The builder also checks every constraint on every day it solves and fails on a violation. `site/scripts/check-values.mjs` recomputes every number on the page from its own read of the tables.
