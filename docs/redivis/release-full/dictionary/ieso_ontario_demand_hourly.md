# `ieso_ontario_demand_hourly`

Ontario's demand or market demand in one hour, from the IESO's Hourly Demand Report.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC (the IESO's hour ending in Eastern Standard Time all year); freq PT1H. |
| Span | 2025-01-01T05:00:00Z to 2026-10-23T05:00:00Z (PT1H) |
| Rows | 31,680 in the staged file; 31,680 in coverage.csv; 31,680 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T20:04:42Z to 2026-10-23T20:04:42Z (each row's retrieved_at); header: Retrieved: 20261023T200639Z (UTC) by warehouse/connectors/ieso_demand.py; the files created PUB_Demand_2025.csv 2026-01-31T12:30:13Z, PUB_Demand_2026.csv 2026-10-23T12:30:09Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's hours replace the same hours and older ones are kept; vintage is the file's creation time. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Independent Electricity System Operator (IESO), Ontario |
| Source | Independent Electricity System Operator (IESO), Ontario, Hourly Demand Report (PUB_Demand), https://reports-public.ieso.ca/public/Demand/ |
| License | the IESO's Terms of Use, a licence to use and reproduce with its notice: Copyright © 2004-2022 Independent Electricity System Operator, all rights reserved. This information is subject to the Terms of Use set out in the IESO's website (www.ieso.ca). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ieso_ontario_demand_hourly.md |

## Cite

Independent Electricity System Operator (IESO), Ontario. Hourly Demand Report (PUB_Demand). Via the Energy Research Warehouse (ERW), table `ieso_ontario_demand_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ieso:ontario on every row. Type: text. values: ieso:ontario (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-01-01T05:00:00Z, latest 2026-10-23T05:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 11536.0, highest 27678.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA-ON on every row. Type: text. values: CA-ON (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Ontario on every row, not a pricing node. Type: text. values: Ontario (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ieso:demand (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://reports-public.ieso.ca/public/Demand/PUB_Demand_2025.csv, https://reports-public.ieso.ca/public/Demand/PUB_Demand_2026.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T20:04:42Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The year's file's creation time (UTC). Type: utc time. values: 2026-01-31T12:30:13Z, 2026-10-23T12:30:09Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `market_demand` | Market demand: Ontario demand plus exports | MW | 15,840 |
| `ontario_demand` | Ontario demand: the demand of Ontario's consumers | MW | 15,840 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ieso_ontario_demand_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
