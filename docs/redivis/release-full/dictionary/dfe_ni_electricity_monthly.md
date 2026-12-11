# `dfe_ni_electricity_monthly`

One month's value of Northern Ireland's renewable or non-renewable generation (by type or fuel) or its electricity trade, from the Department for the Economy's report figures 6 to 9.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2018-01. |
| Span | 2018-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M) |
| Rows | 1,326 in the staged file; 1,326 in coverage.csv; 1,326 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T21:58:24Z to 2026-10-24T21:58:24Z (each row's retrieved_at); header: Retrieved: 20261024T215950Z (UTC) by warehouse/connectors/dfe_ni_electricity.py; the page retrieved 2026-10-24T21:58:24Z; last modified 2026-09-03T08:30:10Z |
| Revisions | Rewritten whole as one snapshot by each run from the report's CSV figures; vintage is the files' Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Department for the Economy (Northern Ireland) |
| Source | Department for the Economy (Northern Ireland), Electricity Consumption and Renewable Generation in Northern Ireland, April 2025 to March 2026, figures 6 to 9, https://datavis.nisra.gov.uk/Economy/electricity-consumption-and-renewable-generation-report.html |
| License | public. Contains public sector information from the Department for the Economy (Northern Ireland), re-used under the Open Government Licence (DfE's Crown copyright page); the figures are DfE's, scaled from GWh to MWh, with exports written positive. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/dfe_ni_electricity_monthly.md |

## Cite

Department for the Economy (Northern Ireland). Electricity Consumption and Renewable Generation in Northern Ireland, April 2025 to March 2026, figures 6 to 9. Via the Energy Research Warehouse (ERW), table `dfe_ni_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: dfe_ni:gb-nir:<item>: a type or fuel, or total. Type: text. values: dfe_ni:gb-nir:bioenergy, dfe_ni:gb-nir:coal, dfe_ni:gb-nir:distillate_other, dfe_ni:gb-nir:gas, dfe_ni:gb-nir:hydro_tidal, dfe_ni:gb-nir:landfill_gas, dfe_ni:gb-nir:solar, dfe_ni:gb-nir:total, dfe_ni:gb-nir:wind (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 102 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -136000.0, highest 576000.0; 440 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB-NIR on every row. Type: text. values: GB-NIR (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: DfE's column header, not a pricing node. Type: text. values: Bioenergy(GWh), Coal (GWh), Distillate and Other (GWh), Export (Gwh), Gas (GWh), Hydro/Tidal (GWh), Import (GWh), Landfill gas (GWh), Net imports (Gwh), Non-renewable generation (GWh), Renewable generation (GWh), Solar PV(GWh), Wind (GWh) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: dfe_ni:electricity_consumption_renewable_generation_2026 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://datavis.nisra.gov.uk/Economy/electricity-consumption-and-renewable-generation-report.html (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T21:58:24Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The CSV files' Last-Modified (UTC). Type: utc time. values: 2026-09-03T08:30:10Z (read 2026-11-20). |
| `x_figure` | The report figure's link text the row is read from (Figure 6 to Figure 9) | none | Type: text. values: Figure 6.CSV (5kB), Figure 7.CSV (4kB), Figure 8.CSV (4kB), Figure 9.CSV (5kB) (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Electricity exported in the month, written positive | MWh | 102 |
| `imports` | Electricity imported in the month | MWh | 102 |
| `net_imports` | Net imports in the month | MWh | 102 |
| `non_renewable_generation` | Non-renewable generation in the month, total or by fuel (gas, coal, distillate and other) | MWh | 408 |
| `renewable_generation` | Renewable generation in the month, total or by type (wind, solar, bioenergy, landfill gas, hydro and tidal) | MWh | 612 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/dfe_ni_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
