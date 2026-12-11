# `subregion_demand_growth`

One EIA-930 sub-region's value of one demand measure (peak, average, energy, hours, growth) for one UTC calendar year.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first hour (UTC); freq P1Y; years are UTC calendar years; x_at is the peak hour's start (UTC). |
| Span | 2019-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 3,918 in the staged file; 3,918 in coverage.csv; 3,918 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-05T22:06:29Z to 2026-11-05T22:06:29Z (each row's retrieved_at); header: Retrieved: 20261105T220629Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rewritten whole as one snapshot by each run of the builder from the EIA-930 sub-region hourly tables; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Every EIA-930 sub-region's peak and average demand by year (docs/methods/subregion_demand_growth.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/subregion_demand_growth.md |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Hourly Electric Grid Monitor"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/subregion_demand_growth.md |

## Cite

Energy Research Warehouse (ERW), derived. Every EIA-930 sub-region's peak and average demand by year (docs/methods/subregion_demand_growth.md). Via the Energy Research Warehouse (ERW), table `subregion_demand_growth`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930_subba:<parent>:<subba>, the source table's. Type: text. for example eia930_subba:BHBA:BASI, eia930_subba:BHBA:SDE, eia930_subba:BHBA:WYE; 90 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -41.0359, highest 178311777.0; 2655 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sub-region's code and name with its parent, from the source table, not a pricing node. Type: text. for example AEPW American Electric Power West (Southwest Power Pool), Allegheny Power zone (PJM Interconnection, LLC), American Electric Power zone (PJM Interconnection, LLC); 90 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:subregion_demand_growth (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/subregion_demand_growth.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-05T22:06:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_at` | The peak hour's start, UTC | none | Type: utc time. earliest 2019-01-03T01:00:00Z, latest 2025-12-30T22:00:00Z; 360 distinct values (read 2026-11-20). An empty cell: Empty on every variable but peak_mw. |
| `x_parent` | The sub-region's parent balancing authority, EIA-930 code | none | Type: text. values: BHBA, CISO, ERCO, ISNE, MISO, NYIS, PJM, PNM, SWPP, SWPW (read 2026-11-20). An empty cell: never empty. |
| `x_subba` | The sub-region's EIA-930 code | none | Type: text. for example 0001, 0004, 0006; 90 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `avg_growth_pct` | Growth of avg_mw from the year before, percent | pct | 466 |
| `avg_mw` | The mean demand over the hours used | MW | 552 |
| `energy_mwh` | The demand summed over the hours used | MWh | 552 |
| `hours_in_year` | Hours in the year | count | 665 |
| `hours_used` | Hours used (held and passing the screen of impossible hours) | count | 665 |
| `peak_growth_pct` | Growth of peak_mw from the year before, percent | pct | 466 |
| `peak_mw` | The year's highest used hour of demand | MW | 552 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/subregion_demand_growth.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
