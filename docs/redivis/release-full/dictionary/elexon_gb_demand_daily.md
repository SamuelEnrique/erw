# `elexon_gb_demand_daily`

Great Britain's Initial National Demand Outturn summed over one settlement day, from Elexon's BMRS.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the settlement day at 00:00:00Z (Decision 11), the day being Great Britain's own (Europe/London); freq P1D. |
| Span | 2021-04-27T00:00:00Z to 2026-10-23T00:00:00Z (P1D) |
| Rows | 1,932 in the staged file; 1,932 in coverage.csv; 1,932 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:17:29Z to 2026-10-24T00:17:31Z (each row's retrieved_at); header: Retrieved: 20261024T002105Z (UTC) by warehouse/connectors/elexon_demand.py; the windows retrieved 2020-01-01 to 2021-12-31 2026-10-24T00:17:29Z; 2022-01-01 to 2023-12-31 2026-10-24T00:17:30Z; 2024-01-01 to 2025-12-31 2026-10-24T00:17:31Z; 2026-01-01 to 2026-10-23 2026-10-24T00:17:31Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's days replace the same days and older ones are kept; vintage is not filled (x_publish_time holds Elexon's publication time). |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Elexon Limited (BMRS) |
| Source | Elexon Limited (BMRS), Balancing Mechanism Reporting Service, Initial National Demand Outturn per day (INDOD), https://bmrs.elexon.co.uk/ |
| License | public. Contains BMRS data © Elexon Limited copyright and database right 2026. Licence: https://www.elexon.co.uk/bsc/data/balancing-mechanism-reporting-agent/copyright-licence-bmrs-data/ ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/elexon_gb_demand_daily.md |

## Cite

Elexon Limited (BMRS). Balancing Mechanism Reporting Service, Initial National Demand Outturn per day (INDOD). Via the Energy Research Warehouse (ERW), table `elexon_gb_demand_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: elexon:GB on every row. Type: text. values: elexon:GB (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2021-04-27T00:00:00Z, latest 2026-10-23T00:00:00Z; 1932 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 395760.0, highest 909318.0; 1928 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: GB on every row. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Great Britain on every row, not a pricing node. Type: text. values: Great Britain (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: elexon:indod (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://data.elexon.co.uk/bmrs/api/v1/demand/outturn/daily?settlementDateFrom=2020-01-01&settlementDateTo=2021-12-31&format=csv, https://data.elexon.co.uk/bmrs/api/v1/demand/outturn/daily?settlementDateFrom=2022-01-01&settlementDateTo=2023-12-31&format=csv, https://data.elexon.co.uk/bmrs/api/v1/demand/outturn/daily?settlementDateFrom=2024-01-01&settlementDateTo=2025-12-31&format=csv, https://data.elexon.co.uk/bmrs/api/v1/demand/outturn/daily?settlementDateFrom=2026-01-01&settlementDateTo=2026-10-23&format=csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:17:29Z, 2026-10-24T00:17:30Z, 2026-10-24T00:17:31Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_settlement_date` | The settlement day as Elexon gives it | none | Type: date. earliest 2021-04-27, latest 2026-10-23; 1932 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_publish_time` | Elexon's publication time of the day's figure, UTC | none | Type: utc time. earliest 2021-04-27T23:15:00Z, latest 2026-10-23T23:15:00Z; 1932 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: PublishTime. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `indo_daily` | Initial national demand outturn (INDO) summed over the day's half hours, excluding station transformer, pumping and interconnector export demand | MWh | 1,932 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/elexon_gb_demand_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
