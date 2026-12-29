# Emissions and carbon intensity: method

Tables: `carbon_intensity_hourly`, `carbon_intensity_daily`, `carbon_intensity_monthly` (session 2312; `eia930_all_emissions` has a note of its own on chain 105's branch)

Built in session 32 for the site's `/emissions`; extended in session 34 (the other six CO2 columns, intensity from 2018, the monthly table). Four tables:

| Table | Tier | What |
|---|---|---|
| `eia930_all_emissions` | source | EIA's hourly CO2 estimates for EIA-930, per balancing authority |
| `carbon_intensity_hourly` | derived | CO2 per MWh, hourly |
| `carbon_intensity_daily` | derived | CO2 per MWh, daily |
| `carbon_intensity_monthly` | derived | CO2 per MWh, monthly (session 34) |

## Where EIA publishes the estimates

Not in the EIA API v2, and not in the six-month bulk files (both checked in session 31). EIA publishes them only in the Hourly Electric Grid Monitor's per-balancing-authority workbooks, one per BA:

- `https://www.eia.gov/electricity/gridmonitor/knownissues/xls/<BA>.xlsx`: CISO, ERCO, ISNE, MISO, NYIS, PJM, SWPP;
- `https://www.eia.gov/electricity/gridmonitor/knownissues/xls/Region_US48.xlsx`: the Lower 48.
- Once a week, on Sundays (`eia930_emissions.py --more --days 14`, the data machine's step `dm_emissions_more`; session 11808, chain 790; session 11200's step, `eia930_emissions.py --more --days 10` into `eia930_all_emissions`, was taken out before it had run): the same workbooks of 17 more authorities (AECI, AZPS, BPAT, CPLE, DUK, FPC, FPL, LDWP, LGEE, NEVP, PACE, PSCO, SC, SCEG, SOCO, SRP, TVA) and of EIA's 13 regions (`Region_CAL` to `Region_TEX`; `ba` is `r_` and the region's code). They go into a table of their own, `eia930_more_emissions` (`docs/methods/eia930_more_emissions.md`), with the two core variables (generated and consumed), for the regions files of the All grids section only: `carbon_intensity.py` reads the seven and the Lower 48 only (the connector's `FILE`), the authority panel's carbon line reads the seven, and the live set keeps those eight (`live_set.yaml`). The whole history was read on 30 November 2026. A step that only ran weekly from its start would build the history from its first Sunday forward; with the history held it does not, and a place's last 12 months of carbon intensity is printed only when 80 percent of the period's hours are held.

These are the Grid Monitor's "download data by balancing authority" files. The app builds the path as `electricity/gridmonitor/knownissues/xls/` plus the code plus `.xlsx`, with `Region_` before a region's code.

**The workbooks' sheets:**

- **`Published Hourly Data`:** one row per hour from 2015-07-01. The first column is `BA` (`Region` in the US48 workbook); `UTC time` is the hour's end.
- **The same sheet's CO2 columns,** from 2018-07-01:
  - emission factors: `CO2 Factor: COL / NG / OIL`, in lbs/kWh;
  - `CO2 Emissions: COL / NG / OIL / Other`;
  - `CO2 Emissions Generated`, `Imported`, `Exported` and `Consumed`, in metric tons;
  - EIA's own intensities: `CO2 Emissions Intensity for Generated / Consumed Electricity`, in lbs/kWh.
- **Other sheets:** daily data, charts, known data issues, thresholds, and a `Notes` sheet that defines every column.

**EIA's method,** from the workbooks' `Notes` and "About the EIA-930 data" (`https://www.eia.gov/electricity/gridmonitor/about`):

- **Generated CO2** is the positive generation by fuel (coal, natural gas, petroleum, other) times an emission factor per fuel and BA, in lbs/kWh. The factor selection is described in EIA's FAQ: `https://www.eia.gov/tools/faqs/faq.php?id=74&t=11`.
- **Factors.** A BA with too little history gets a US factor; a region's factors are a weighted average of its BAs'.
- **Negative generation** gets no emissions.
- **Consumed CO2** is generated plus imported minus exported.
- EIA calls the data preliminary, "as-is".

## eia930_all_emissions (source)

`warehouse/connectors/eia930_emissions.py`, partition column `ba` (ciso, erco, isne, miso, nyis, pjm, swpp, us48), unit `tCO2` (metric tons of CO2, as EIA states them). Eight variables:

| Variable | EIA column | Since |
|---|---|---|
| `co2_emissions_generated` | `CO2 Emissions Generated`: all sources in the BA | session 32 |
| `co2_emissions_consumed` | `CO2 Emissions Consumed`: generated plus imported minus exported | session 32 |
| `co2_emissions_coal` | `CO2 Emissions: COL` | session 34 |
| `co2_emissions_natural_gas` | `CO2 Emissions: NG` | session 34 |
| `co2_emissions_oil` | `CO2 Emissions: OIL` | session 34 |
| `co2_emissions_other` | `CO2 Emissions: Other` | session 34 |
| `co2_emissions_imported` | `CO2 Emissions Imported` | session 34 |
| `co2_emissions_exported` | `CO2 Emissions Exported` | session 34 |

**Session 32 wrote two, session 34 the other six.** Session 32's ceiling (1.2 million new rows) held two. Session 34 added the six from the same saved workbooks, with no new download (`--from-raw`), under a ceiling of 4 million.

- **A column EIA leaves empty for a BA is not a variable of it,** as in `eia930.py`. ERCOT's oil column is empty in every hour, so ERCOT has no `co2_emissions_oil`. MISO's has values in 24 hours only, never a whole day that could be written.
- Net imported CO2 is `co2_emissions_imported` minus `co2_emissions_exported`, which equals consumed minus generated.

**Rules:**

- **Time:** `ts_utc` is EIA's UTC time minus one hour, the hour's start, as in every EIA-930 table.
- **Values:** EIA's floats, not rounded.
- **Completeness:** per UTC day, the rule of EIA-930 generation (session 6 ruling a, per day since sessions 13 and 16).
  - **Each variable on its own (session 12212):** each of the eight is written for a day only when it has all 24 hours itself, whatever the other seven hold that day. Otherwise it is left out for that day alone, as a per-fuel generation series is.
  - **Until session 12212** the core pair (generated, consumed) had to have all 24 hours together for a day to be written at all, and each of the six others was written only on such days. A hostile read of 4 December 2026 (row D-A4 of `docs/state/landing_request_window1.md`) found SPP's 1 and 2 November 2026 with no hour in `carbon_intensity_hourly`: EIA's SWPP workbook (the extract of 30 November 2026) has CO2 generated, coal, natural gas, oil and other in all 48 hours, and CO2 consumed, imported and exported in only 5 and 18 of them, so the old rule left out the generated hours with the consumed. Under the new rule those days keep their generated and by-fuel rows, and with them `intensity_generation` in `carbon_intensity_hourly` and `carbon_intensity_daily`; consumed, imported and exported stay out for both days, and so does `intensity_demand`.
  - Every variable-day left out is recorded as a gap in `warehouse/metadata/run_status.csv`, its market `<ba> <day> <variable>` (`swpp 2026-11-01 consumed`); `warehouse/metadata/build_status.py` re-checks such a row as that variable alone. Gap rows written before session 12212 for the pair name `generated+consumed` and are re-checked as the pair. Nothing is filled.
  - Session 34 chose this over requiring all six together. Together, 15% of CAISO's days and every ERCOT and MISO day would have been lost, because EIA leaves the coal or oil column blank on them.
- **Raw and resume.**
  - Every workbook is saved under `warehouse/raw/eia930_emissions/<run_id>/` with its URL, Last-Modified and sha256.
  - Before downloading, the connector asks for the Last-Modified and reuses a saved copy with the same date, so an interrupted pull resumes and no file is downloaded twice.
  - The workbooks are read one at a time in openpyxl's streaming mode; the table is merged and written as a stream.
- **One pass (session 34).** Each workbook is read once. The columns the ERW uses are written to an extract beside the raw files, `warehouse/raw/eia930_emissions/<run_id>/<ba>_hours.csv`: the hour's start, EIA's Demand and Net generation, and the eight CO2 columns, as EIA wrote them, every hour from 2018-07-01.
  - The table's rows are built from the extract.
  - `carbon_intensity.py` takes its denominators from it.
  - `--from-extract` rebuilds rows from the newest extracts without opening a workbook.
- **Daily refresh.** The daily run reads the newest workbooks and merges their last 3 days on (entity, variable, ts_utc), all eight variables.

## carbon_intensity_hourly, carbon_intensity_daily and carbon_intensity_monthly (derived)

`warehouse/derived/carbon_intensity.py`, partition column `ba`, unit `kgCO2/MWh`.

| Variable | Formula |
|---|---|
| `intensity_generation` | `co2_emissions_generated x 1000 / Net generation` (the same workbook row): the CO2 of the power made in the BA, per MWh made |
| `intensity_demand` | `co2_emissions_consumed x 1000 / Demand` (the same workbook row): the CO2 of the power used in the BA, per MWh of demand |

- **The numerators** are `eia930_all_emissions`, the warehouse table.
- **The denominators, since session 34,** are the Demand and Net generation columns of the same EIA workbooks (sheet `Published Hourly Data`), from the emissions connector's extracts (the newest per BA). Session 32 used `eia930_all_generation` and `eia930_all_demand`, which keep about 30 days.
- **Which hours:** an hour is written when its CO2 value and a denominator above zero are both present. The two intensities are judged apart, hour by hour and day by day: an hour or day of `intensity_generation` does not wait for `intensity_demand`, and since session 12212 the numerators are written the same way (each CO2 variable's day on its own, above), so a day with every generated hour and some consumed hours missing keeps its `intensity_generation`.
- **Daily values** are energy-weighted, the day's CO2 over the day's MWh, over UTC days with all 24 hours.
- **Monthly values** (session 34) are the same over UTC calendar months whose every day is complete. A month with a missing day is left out, so SPP, whose file often leaves one CO2 column empty, has 45 months, and US48 has 97. (Session 2312, as held on 24 October 2026: SPP 46, US48 98, of 1,275 monthly rows, to September 2026; 1,127,945 hourly and 46,980 daily rows, from 2018-07-02 to 2026-10-20.)
- **All three tables are rewritten whole each run.** If a BA has no extract, the run fails and writes nothing.

**What the hourly intensity is and is not (session 10205, the Grid audit's finding 4, `docs/reviews/grid-model-audit-2026-11-26.md`).** Measured from the warehouse's own tables and EIA's workbook extracts; no figure here moves.

- *An average, not a marginal figure.* Both intensities divide all the CO2 of the hour by all the energy of the hour. The CO2 an added MWh of load would cause is a different number. A simple estimate of it, the hour-to-hour change in EIA's CO2 over the change in net generation (October 2025 to September 2026, consecutive hours, least squares), against the year's average: ERCOT 143 against 305 kg/MWh (0.47 of it), SPP 581 against 413 (1.41), PJM 395 against 336 (1.17), MISO 428 against 433, the Lower 48 338 against 336. The estimate is rough (the hours follow one another, and the sun and the load move together), but its spread is the point: a load that reads the average as its own effect is off by about half in either direction.
- *One factor per fuel, so the hour is the mix.* EIA's generated CO2 is each fuel's generation times an emission factor per fuel and balancing authority. Over 336 hours (20 October to 2 November 2026) EIA's natural gas CO2 over EIA-930's natural gas generation held between 417.1 and 420.3 kg/MWh in ERCOT (5th to 95th percentile) and between 410.3 and 412.0 in the Lower 48; coal between 1,113.8 and 1,127.3 in ERCOT. An hour when peaking units run reads as clean, per MWh of gas, as an hour of combined cycles.
- *Imports at EIA's own estimate.* EIA's consumed CO2 adds an imported CO2 the warehouse cannot trace to a neighbour's figure, and how EIA values an import is not among the workbook columns the warehouse keeps. EIA's imported CO2 over the energy imported (each grid's own tie reports, 13 September to 2 October 2026): NYISO 318 kg/MWh against its own generation's 253; ISO-NE 310 against 209; the Lower 48's imports from Canada and Mexico 484 against its own 357. Over October 2025 to September 2026 imports are 25.0 percent of NYISO's consumed CO2 (66.5 of its 266.6 kg/MWh of demand) and 9.1 percent of ISO-NE's; were every import free of CO2, NYISO's "of demand" figure would fall by at most that 66.5.

**Why the two differ: trade.** Demand is net generation minus net interchange. A BA that imports power made with more CO2 per MWh than its own has a higher demand intensity than generation intensity; one that exports its higher-CO2 power has the reverse. Without trade the two would be the same.

**Reach.** From 2018-07-02, like the emissions (session 34; before it, about 30 days). Session 34's rebuild: 1,119,244 hourly rows, 46,624 daily and 1,264 monthly.

**In the site's database (the live set).** The daily and the monthly table are there as `warehouse/supabase/live_set.yaml` says (the last 100 days; every month). The hourly table is there for the last 430 days, hour by hour, both variables, all eight balancing authorities (session 245, the owner's ruling of 12 October 2026: at least 13 months; it was 35 days). 430 days hold 13 whole calendar months and the month under way, whatever the day and EIA's lag of a few days. With 430 days there, a read of the whole table since a date, in the key's order, was answered from the primary key and took about a second a page, and a cold database cancelled it at the three seconds the site's key is allowed (the emissions page drew "no data" in two blocks, and three landings' route checks failed on it on 13 October 2026). Migration 032 (session 250) gives that read an index of its own, `series_carbon_hourly_since`: 22 ms. A page that reads this table since a date for one balancing authority was never slow (6 ms). The whole history from 2018 is in the CSV, the archive and the Redivis draft.

**The check against session 32's version.** Each run also computes the intensity with the warehouse's `eia930_all_generation` and `eia930_all_demand` as denominators, over the hours those tables hold. It writes the difference in the tables' header and the run log, not as rows. Session 34's run covered 2026-08-26 to 2026-09-27:

- **Identical** for CAISO, MISO, PJM and SPP, both variables.
- **ERCOT and NYISO, generation:** one day differs, 2026-09-03 05:00 to 2026-09-04 04:00 UTC (24 hours), by up to 22.7 and 38.2 kgCO2/MWh. EIA revised net generation for that day after the warehouse's rolling pull took it; the workbooks, downloaded 2026-09-29, carry the revision.
- **ISO-NE:** one hour.
- **US48:** most hours, by a mean of 0.33 kgCO2/MWh (generation) and 0.26 (demand), at most 2.3 and 6.2.
- **Over all BAs:** mean absolute difference 0.157 kgCO2/MWh for generation and 0.034 for demand.

**Against EIA's own intensities.** EIA's workbooks divide by positive generation and by "consumed electricity" (generation by source plus imports minus exports), in lbs/kWh. These divide by the reported net generation and demand, in kg/MWh (1 lb/kWh = 453.59237 kg/MWh), so the two can differ slightly. EIA's intensity columns are not in the warehouse.

**California's rate of demand, the ERW's way and EIA's (chain 1010, 29 December 2026).** ERW divides by EIA's demand, which in California counts the power batteries draw to charge. EIA divides by electricity consumed. Beside California's rate of demand the Grid tool says so, and by how much EIA's own rate stands apart in the newest year: about 5 percent more in 2026. The figure is read from a small file and is not typed. A script writes the file from two things: the ERW's table `carbon_intensity_hourly` (California's `intensity_demand`, which fixes the hours), and the saved copy of EIA's workbook for California that the emissions connector downloaded on 22 December 2026 (`https://www.eia.gov/electricity/gridmonitor/knownissues/xls/CISO.xlsx`; no request was made for this).

- **The measure.** Over the 7,656 hours of 2026 the table holds, to 29 November: EIA's CO2 consumed over EIA's adjusted demand is 128.4 kg per MWh, and over EIA's `Consumed Electricity` 134.6, which is 4.8 percent more. The CO2 is the same on both sides and the hours are weighted by their energy.
- **The check that the ERW divides by EIA's demand.** The table's own hourly value equals the workbook's CO2 over the workbook's demand to 0.001 kg per MWh on average.
- **It moves within the year.** By the month EIA's rate stands from 1.4 percent above the ERW's (October and November) to 7.3 percent above (May). Over every hour of 2026 the workbook holds, to 21 December, it is 4.4 percent; in December's 485 hours EIA's rate stands 1.9 percent below. Over 2025 it stood 4.8 percent below.
- **Not claimed: that battery charging is the whole of the gap.** In the workbook consumed electricity is positive generation less total interchange (7,379 of 8,395 hours of 2026 to the MWh). EIA's sources for California have read below CAISO's own supply since the join ([the note on California's break](eia930_caiso_break.md)), which lowers consumed electricity as well, and the gap changes sign within the year. The page states the two denominators and the size of the difference, and no cause beyond the owner's sentence.

## On /emissions

Three blocks, and nothing is computed on the page:

- the latest hour of `carbon_intensity_hourly` per ISO, ranked;
- the last 24 hours per ISO, as one chart;
- since session 34, the monthly intensity of generation since 2018 per ISO (`carbon_intensity_monthly`), as one chart, with each ISO's first and latest complete month in figures.
