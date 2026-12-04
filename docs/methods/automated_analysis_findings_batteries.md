# Automated Analysis findings: the battery cards' method

Energy Research Warehouse (ERW), session 12213 (chain 800, the owner's ruling of 4 December 2026, "batteries are out":
no battery finding is linked or named to a reviewer). The sections below were moved here unchanged from
`docs/methods/automated_analysis_findings.md` (findings 1, 7, 8 and 10, the four cards about batteries), and the rows
of the decisions table of `docs/methods/automated_analysis.md` that belong to the battery cards and to the siting
card about a battery's day. The name of this note shuts it to a reviewer (`site/lib/reviewer.ts`, NEVER) and keeps it
off `/data`'s list (`site/lib/datasources.ts`, NOTE_NOT_LISTED). The cards themselves, their modules and their files
are unchanged; their files under `site/public/findings/` answer 404 without the internal cookie (`site/proxy.ts`,
HELD_FILES). When the battery cards open, the sections can go back where they stood.

## Finding 1: "Batteries ate their own lunch?" (econometric)

- **Data.** ERCOT real-time settlement point prices at the chosen hub (default HB_HUBAVG, the thesis's hub), 15-minute intervals, from the first year (default 2019) to the latest interval: `ercot_all_hub_prices_history` (NP6-785-ER) then `iso_rtm_hub_prices` (NP6-905-CD) for the live window after it, each interval once. Periods are the local (America/Chicago) month and year, as the peak premium method cuts them.
- **Spike measures, per month and per year.** The median and the 99.9th percentile (numpy's linear percentile, no cap or exclusion), their ratio (the worst-interval multiple), hours at or above USD 1,000/MWh and USD 250/MWh (intervals over four), and hours at or above the 99th percentile of every interval in the sample (one fixed threshold, named on the card).
- **The fleet.** `storage_buildout_monthly`, `iso:ercot` `battery_operating_mw` (EIA-860M operating units, by the month of the data). **Load:** `ercot_zone_load_hourly`, the ERCOT total row (else the sum of the zones each hour), monthly mean MW. **Gas:** `eia_fuel_spot_prices`, Henry Hub daily spot, monthly mean.
- **The regression.** OLS of each monthly spike measure on battery GW, mean load in GW, Henry Hub in USD/MMBtu and eleven month-of-year dummies, over the months that hold every regressor (months after the latest fleet figure are left out). HC1 standard errors (Stata's `vce(robust)`), p from Student's t on n minus k degrees of freedom. The do-file runs the same regressions.
- **Causal language.** A before-and-after with controls: the card says "goes with" and "association", and names what the design cannot separate (the 2021 winter storm, the offer cap, solar, the gas price). The subtitle is chosen by the fit: negative and p below 0.05, positive and p below 0.05, or flat, each in its own words.

## Finding 7: "By how much do batteries cut curtailment" (econometric, session 174)

- **Question.** On days when CAISO's batteries charge more, is less curtailed, once solar output and the month are held fixed?
- **Data.** `caiso_curtailment_daily` (CAISO's production and curtailment report: curtailed solar and wind MWh a day), `caiso_battery_storage` (Today's Outlook, batteries MW every five minutes, from 2025-08-24; negative is charging), `caiso_fuel_supply` (Today's Outlook, solar MW by hour). Pacific days; a day needs at least 276 of its 288 battery intervals and 23 solar hours.
- **Method.** Charging MWh a day is the sum of the negative five-minute values times 5/60. Three OLS regressions of daily curtailment (MWh; input: solar and wind, or solar only) on charging (GWh): alone; with solar generation (GWh); with solar and month-of-sample dummies; HC1 standard errors (Stata's `vce(robust)`), p from Student's t. The effect table shows the three; the words state the third as an association. A plain comparison of means at the median charging day stands beside it. The subtitle follows the sign and the p value of the controlled estimate, whichever way it falls.
- **What it does not say.** A cause: the batteries' dispatch and the prices that call for it are not separated. The first computation (10 October 2026) found charging higher on the days with more curtailment, even with solar and month held fixed; the card says so.

### Finding 8: "Batteries ate their own lunch? Five grids" (econometric, `batteries_lunch_grids`)

- **Question.** Did real-time price spikes shrink as each grid's own battery fleet grew?
- **Prices, and where each panel starts.** ERCOT: HB_HUBAVG, 15-minute, from 2019-01 (`ercot_all_hub_prices_history`, `iso_rtm_hub_prices`). NYISO: the N.Y.C. zone, NYISO's own integrated hourly real-time price, from 2019-01 (`iso_zone_prices_history`). CAISO TH_SP15_GEN-APND, ISO-NE .H.INTERNAL_HUB and SPP SPPNORTH_HUB: 15-minute, from 2024-09-01, the first day the warehouse holds (`iso_hub_prices_history`, `iso_rtm_hub_prices`). A panel starts where its prices start; nothing earlier is filled. NYISO's measures are on hourly prices: an hour's mean hides a spike that quarter hours would show, so its level is not comparable with the 15-minute grids, and the card says so. ISO-NE's zone history from 2019 is an internal table and is not used.
- **Spike measures, per grid, local month and local year.** As finding 1: the median, the 99.9th percentile, their ratio (the worst-interval multiple), hours at or above USD 1,000 and USD 250 per MWh (intervals times their length), and hours at or above the 99th percentile of that grid's own sample (one fixed threshold per grid). A year is full when it holds at least 90 percent of its intervals (ISO-NE's 2025 holds 90.7 percent); a grid with one full year is compared with the year to date, labeled so.
- **The fleet.** `storage_buildout_monthly`, `battery_operating_mw` of each grid. A unit is a generator with prime mover BA in EIA-860M's inventory; it is assigned to a grid by its balancing authority code (ERCO, CISO, NYIS, ISNE, SWPP) and counted at nameplate MW from its first operating month until the month it retired ([`storage_buildout.md`](storage_buildout.md)). The inventory held is August 2026: later months carry no fleet figure and are left out of the regression.
- **Controls.** Load: ERCOT as finding 1 (`ercot_zone_load_hourly`); the other grids from `eia930_daily_demand` (the balancing authority's daily MWh over 24, the mean of the month's days, EIA's Eastern day). Gas: Henry Hub daily spot, monthly mean.
- **The regression, per grid.** Finding 1's: OLS of each monthly spike measure on battery GW, mean load in GW, Henry Hub and eleven month-of-year dummies (15 parameters), HC1 standard errors, p from Student's t. ERCOT and NYISO have 92 months; CAISO, ISO-NE and SPP have 24, which leaves 9 degrees of freedom: the card prints those three as descriptions, not tests. Where a fleet never reached 2 GW, "per GW" is an extrapolation and the caveat says so.
- **The chart.** Small multiples: one panel a grid on one month axis from 2019-01. The measure's axis is each grid's own; the fleet's axis (right, shaded) is one shared scale, so the fleets compare at a glance; both are stated on the chart. A control shows one grid large (the old card's chart, that grid's callouts, its three-row regression table, the effect in words and its caveat); the choice is kept in the address (`?lunch_grid=ercot`).
- **The old card.** The ERCOT panel is computed by finding 1's own functions; a test proves every number of the old card equals the new card's ERCOT number, row for row of the CSV.
- **What it does not say.** A cause. Nothing separates a fleet from the years it arrived in, and a grid with one year of prices has no before to compare. The subtitle is chosen by the data.

### Finding 10: "By how much do batteries cut curtailment, hour by hour" (econometric, `batteries_curtailment_hourly`)

- **Question.** Within a day, is less curtailed in the hours CAISO's batteries charge than net load alone would predict?
- **Data.** CAISO by the hour, Pacific time, 2019-01-01 on. Curtailment (solar plus wind, MW over the hour): `caiso_curtailment_intervals`, 5-minute MW to 2025-12-31 and hourly MWh from 2026; an hour not listed on a covered day is zero (CAISO lists only intervals with a curtailment). Charging and net load: `caiso_fuel_supply_history` and `caiso_fuel_supply`; charging is the batteries column below zero; demand is the sum of the thirteen sources, which is the load served other than charging, and net load is demand less solar and wind. CAISO's own load table begins in 2021-09, which is why demand is built from the fuel supply table.
- **Model.** OLS of hourly curtailment (MW) on charging (MW); on charging, net load (GW) and its square; on those with 23 hour-of-day and 93 month-of-sample dummies; and the last without charging, whose fitted value is "what net load alone predicts": its residual is averaged over the charging hours, by year. Standard errors are cluster-robust by Pacific day (Stata's `vce(cluster)` with its small-sample factor), because the hours of one day share its weather and prices. The card reports the Pearson correlation r of hourly curtailment with charging beside each R2.
- **The ceiling.** An hour is at the fleet's ceiling when charging is at or above 90 percent (input: 90 or 95) of (a) the largest charging hour of the 30 days before its day, or (b) the fleet's EIA-860M nameplate MW of its month (`storage_buildout_monthly`). By year: the hours at the ceiling, those with curtailment still on, the MWh curtailed in them and their share of the year's. The two measures differ and both are on the card: no hour of the sample reached 90 percent of nameplate.
- **What the coefficient is and is not.** The association of an hour's charging with that hour's curtailment, with net load, the hour and the month held fixed. It is not the curtailment batteries prevent: charging is chosen when prices are low, which is when solar is turned down. Net load as published is after curtailment; the footnote gives the estimate with curtailed MW added back.
- **The daily card (finding 7)** now reports the correlation coefficient r beside R2, in its numbers, paragraph, footnote, CSV header and do-file (`correlate`). Its other numbers are unchanged: it was rebuilt from its committed rows, not recomputed.

## Decisions of these cards (moved from `docs/methods/automated_analysis.md`)

The same columns as that note's decisions table, word for word with `replication/analysis/assumptions.json`.

| Assumption | Default | Source | How to change it |
|---|---|---|---|
| `batteries_lunch_grids_first_year` | 2019 (year) | site/data/findings/catalogue.json, the card's default input | a person picks another choice in /research's request flow ("Or choose a finding and its inputs"); the data machine runs the card again (the only choice offered is 2019) |
| `batteries_curtailment_curtailed` | solar_and_wind | site/data/findings/catalogue.json, the card's default input (curtailed_mwh is solar and wind) | a person picks another choice in /research's request flow ("Or choose a finding and its inputs"); the data machine runs the card again (solar_only) |
| `batteries_curtailment_first_month` | 2025-08 (month) | site/data/findings/catalogue.json, the card's default input (the first month CAISO's battery charging is held daily) | a person picks another choice in /research's request flow ("Or choose a finding and its inputs"); the data machine runs the card again (2026-01) |
| `batteries_curtailment_hourly_first_year` | 2019 (year) | site/data/findings/catalogue.json, the card's default input | a person picks another choice in /research's request flow ("Or choose a finding and its inputs"); the data machine runs the card again (2021, 2023) |
| `batteries_curtailment_hourly_ceiling_pct` | 90 (percent of the trailing 30-day maximum charging) | site/data/findings/catalogue.json, the card's default input | a person picks another choice in /research's request flow ("Or choose a finding and its inputs"); the data machine runs the card again (95); here, the value in this file and in assumptions.csv |
| `batteries_curtailment_hourly_curtailed_on_mw` | 1.0 (MW) | warehouse/analysis/findings/batteries_curtailment_hourly.py, CURTAILED_ON: curtailment counts as on in an hour from 1 MW | the constant in the card's module; here, this file and assumptions.csv |
| `batteries_curtailment_hourly_trail_days` | 30 (Pacific days) | warehouse/analysis/findings/batteries_curtailment_hourly.py, TRAIL_DAYS: the observed ceiling is the largest charging hour of the 30 days before the hour's day (the CSV's trail_max_charging_mw holds it) | the constant in the card's module; the CSV is then written again |
| `siting_battery_swing_min_days` | 302 (days: a node holding fewer is left out) | site/scripts/siting-card.mjs: 90 percent of the 335 days node_basis_daily holds, rounded up | the card's script, site/scripts/siting-card.mjs, then the card is written again |

## Other lines moved from `docs/methods/automated_analysis_findings.md`

Each line below stood whole in that note; there it now names the battery cards as cards in review.

From "Findings 8 to 10" (session 182):

> Three cards more, to the same standard. Two ask an existing card's question of every grid with public prices (ERCOT, CAISO, NYISO, ISO-NE, SPP); MISO ("paused while terms are reviewed") and PJM ("licensed source needed") are placeholders on both, never data, and neither is requested. The single-grid cards they supersede (findings 1 and 4) stay as cards at their own addresses.

From "The do-files of session 182":

> The CSV downloads begin with four `#` comment lines. The four do-files of this session (findings 8, 9, 10 and the daily card's, corrected) read `import delimited "<csv>", varnames(5) rowrange(6) stringcols(_all) clear`: the names on line 5, the data from line 6. The six older do-files still read `varnames(1)` (session 178's finding); their bytes are pinned and they were not rewritten. Session 267 rewrote them: `batteries_lunch`, `gas_sets_price`, `negative_prices_west`, `peak_hour_moved`, `queue_divorce` and `who_rescues_whom` now read `varnames(5) rowrange(6)` too (the module's `stata()`, its copy in `site/public/findings/` and the do-file, the one line each; `tests/test_session267.py`). No Stata was run.

From "The request flow and the chart forms":

> **Step one, what to analyze.** One list (`site/lib/analysisflow.ts`), eighteen entries: seven findings, the impact study, ten weekly chart templates. The catalogue holds eleven analyses; three of the seven findings have two versions, so the seven entries cover ten catalogue ids: "Batteries ate their own lunch?" (five grids, current; one ERCOT hub, the earlier card), "The peak hour moved" (five grids, current; ERCOT and CAISO by hour, the earlier card), "By how much do batteries cut curtailment" (day by day; hour by hour). The version is a choice among the inputs. The two single-grid cards that a five-grid card supersedes are no longer in the list of findings; each is linked under its five-grid card and stays at its own address (`/analysis/card/batteries_lunch`, `/analysis/card/peak_hour_moved`).

> **What each analysis is offered** (default first). Batteries ate their own lunch, five grids: small multiples, lines. One ERCOT hub: lines, small multiples. Gas sets the price: paired bars, lines, small multiples. Till queue do us part: stacked bars, paired bars, small multiples. The peak hour moved, five grids: small multiples, lines, paired bars. ERCOT and CAISO by hour: lines, paired bars, small multiples. Who rescues whom: paired bars, small multiples. Negative prices march west: lines, paired bars, small multiples. Curtailment day by day: points. Hour by hour: lines, paired bars, small multiples. Impact study: lines, paired bars, small multiples (the days after the event stay shaded in each). Templates: peak premium, paired bars and small multiples; day-ahead minus real-time, paired bars and lines; forecast error and implied heat rate, lines and paired bars; curtailment against midday prices, points; batteries and the evening peak, lines and small multiples (two units); negative-price hours, paired bars, and lines when two months or more are held; deals by month, stacked bars, lines, paired bars; datacenters by state, stacked bars, paired bars, small multiples.

From "Session 361: the statistics a card carries":

> The cards: `batteries_lunch` (3 monthly regressions, 92 months, 3 lags), `batteries_lunch_grids` (15: ERCOT and NYISO 92 months,
> 3 lags; CAISO, ISO-NE and SPP 24 months, 2 lags) and `batteries_curtailment` (4 daily regressions, 405 days, 5
> lags; the days are those with all three series held, in order, so a gap between two days counts as neighbouring).
> `impact_study` was Newey-West already; `batteries_curtailment_hourly` is clustered by day. The HC1 figures are
> recomputed from each card's CSV download and must equal the card's to 1e-9 before anything is written
> (`warehouse/analysis/findings/card_statistics.py`). ERCOT's battery-spike multiple: HC1 2.316 (p 0.00001), Newey-West
> 2.692 (p 0.0001); CAISO's: HC1 1.024 (p 0.34), Newey-West 0.653 (p 0.15).

From "Replication":

> The ten: `batteries_lunch_grids`, `batteries_curtailment`, `batteries_curtailment_hourly`, `impact_study`, `gas_sets_price`, `negative_prices_west`, `peak_hour_grids`, `peak_hour_moved`, `queue_divorce` and `who_rescues_whom`.

> The eleventh card, `batteries_lunch`, is the earlier one-hub card that `batteries_lunch_grids` superseded (`SUPERSEDED` in `site/lib/findings.ts`). Its own do-file rebuilds it; the mirror does not.

From "Sign-off":

> Session 1744 added this block, which the note lacked. The battery's (session 1527), the generator's and the datacenter's notes (session 463) have one, and the Research pack's "Against roadmap item 2" (session 381) lists "Samuel's signature, and a block to sign in". Signing this note accepts, as the tool's rules:

From "Cross-checks", the first row's first cell:

> ERCOT hub average (HB_HUBAVG), 2025, the median real-time price: USD 25.68 per MWh (card `batteries_lunch_grids`, ERCOT's panel)

From "The figures on the page and their keys":

> `finding|<card>|effect|<row>|coef_per_gw|<grid>`: in a card's table of estimates, the column "Per GW of batteries" (or the card's own first column of estimates), the row's coefficient, read by `check-values` from the card's own file `site/data/findings/<card>.json` (`effect_table`), beside its `se`, `p`, `n` and `r2`.
