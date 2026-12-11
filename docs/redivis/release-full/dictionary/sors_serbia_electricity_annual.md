# `sors_serbia_electricity_annual`

One item of Serbia's balance of electricity in 2024 (production, trade, transformation, own use, losses, final consumption by sector), from the statistics office's Energy Balances table 1.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2024-01-01T00:00:00Z; freq P1Y. |
| Span | 2024-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 36 in the staged file; 36 in coverage.csv; 36 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T19:20:48Z to 2026-10-24T19:20:48Z (each row's retrieved_at); header: Retrieved: 20261024T192418Z (UTC) by warehouse/connectors/sors_serbia_electricity.py; the bulletin retrieved 2026-10-24T19:20:48Z; last modified 2026-02-26T07:42:33Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved publication; vintage is the PDF's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistical Office of the Republic of Serbia (SORS) |
| Source | Statistical Office of the Republic of Serbia (SORS), Energy Balances, 2024 (final data), table 1: Balance of Electricity in 2024, https://publikacije.stat.gov.rs/G2026/pdf/G20265730.pdf |
| License | public. SORS's copyright page: files and statistical data may be downloaded, reproduced, distributed, shared and used for commercial and non-commercial purposes, with any change indicated and SORS cited as the source of the original data. The figures here are SORS's, scaled from GWh to MWh. Cite: Statistical Office of the Republic of Serbia (SORS), Energy Balances, 2024 (final data), table 1, Balance of Electricity in 2024. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/sors_serbia_electricity_annual.md |

## Cite

Statistical Office of the Republic of Serbia (SORS). Energy Balances, 2024 (final data), table 1: Balance of Electricity in 2024. Via the Energy Research Warehouse (ERW), table `sors_serbia_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: sors:rs:<item>: total, a plant type, an energy-sector branch, a final sector or a renewable source. Type: text. values: sors:rs:agriculture, sors:rs:autoproducers, sors:rs:chp, sors:rs:coal_mines, sors:rs:coal_processing, sors:rs:construction, sors:rs:district_heating, sors:rs:households, sors:rs:hydro, sors:rs:industry, sors:rs:oil_gas_extraction, sors:rs:other, sors:rs:other_consumers, sors:rs:pumped_storage, sors:rs:refineries, sors:rs:solar, sors:rs:thermal, sors:rs:total, sors:rs:transport, sors:rs:wind (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 18460.0, highest 37488627.0; 31 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: RS on every row. Type: text. values: RS (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: SORS's label in Serbian, not a pricing node. Type: text. for example Ветроелектране, Грађевинарство, Губици; 31 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: sors:energy_balances_2024 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://publikacije.stat.gov.rs/G2026/pdf/G20265730.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T19:20:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The PDF's Last-Modified (UTC). Type: utc time. values: 2026-02-26T07:42:33Z (read 2026-11-20). |
| `x_label` | The row's label in Serbian, as SORS prints it (the same as node) | none | Type: text. for example Ветроелектране, Грађевинарство, Губици; 31 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `available_final` | Energy available for final consumption | MWh | 1 |
| `exports` | Exports | MWh | 1 |
| `final_consumption` | Final consumption, by sector | MWh | 7 |
| `gross_available` | Gross available energy | MWh | 1 |
| `gross_production` | Gross electricity production, total or by plant type | MWh | 7 |
| `imports` | Imports | MWh | 1 |
| `losses` | Losses | MWh | 1 |
| `own_use` | Own use of the energy sector, by branch | MWh | 12 |
| `primary_production` | Primary production of electricity (hydro, wind, solar) | MWh | 3 |
| `transformation_input` | Electricity used in transformation (pumped storage, production of other energy) | MWh | 2 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/sors_serbia_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
