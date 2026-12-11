# `cso_ireland_electricity_monthly`

Ireland's gross or net electricity output in one month, from the Central Statistics Office's table MSM01.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 1975-01. |
| Span | 1975-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 644 in the staged file; 644 in coverage.csv; 644 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T06:48:25Z to 2026-10-24T06:48:25Z (each row's retrieved_at); header: Retrieved: 20261024T065859Z (UTC) by warehouse/connectors/cso_ireland_electricity.py; the answer retrieved 2026-10-24T06:48:25Z; updated 2026-10-09T11:00:00.000Z |
| Revisions | Rewritten whole as one snapshot by each run from CSO's JSON-stat answer; vintage is the answer's updated time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Central Statistics Office, Ireland (CSO) |
| Source | Central Statistics Office, Ireland (CSO), PxStat table MSM01: Electricity Output (monthly), https://data.cso.ie/table/MSM01 |
| License | public (CC BY 4.0, https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/). Source: Central Statistics Office, Ireland. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cso_ireland_electricity_monthly.md |

## Cite

Central Statistics Office, Ireland (CSO). PxStat table MSM01: Electricity Output (monthly). Via the Energy Research Warehouse (ERW), table `cso_ireland_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cso:ie on every row. Type: text. values: cso:ie (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1975-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 620 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 503000.0, highest 3004000.0; 543 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: IE on every row. Type: text. values: IE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The statistic as CSO names it, not a pricing node. Type: text. values: Gross Electricity Output, Net Electricity Output (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cso:MSM01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/MSM01/JSON-stat/2.0/en (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T06:48:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The JSON-stat answer's updated time (UTC). Type: utc time. values: 2026-10-09T11:00:00Z (read 2026-11-20). |
| `x_code` | CSO's code of the statistic: MSM01C1 gross output, MSM01C2 net output | none | Type: text. values: MSM01C1, MSM01C2 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gross_electricity_output` | Gross electricity output in the month (to 2008-12, discontinued by CSO) | MWh | 408 |
| `net_electricity_output` | Net electricity output in the month | MWh | 236 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cso_ireland_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
