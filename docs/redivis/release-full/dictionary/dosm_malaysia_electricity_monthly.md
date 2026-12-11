# `dosm_malaysia_electricity_monthly`

One month's value of Malaysia's electricity supply or consumption by sector, from the Department of Statistics Malaysia.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; the latest six months provisional. |
| Span | 2018-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M) |
| Rows | 1,224 in the staged file; 1,224 in coverage.csv; 1,224 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T06:31:10Z to 2026-10-24T06:31:11Z (each row's retrieved_at); header: Retrieved: 20261024T073924Z (UTC) by warehouse/connectors/dosm_malaysia_electricity.py; the files retrieved supply 2026-10-24T06:31:10Z; consumption 2026-10-24T06:31:11Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's months replace the same months and older ones are kept; vintage is each file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Department of Statistics Malaysia (DOSM) |
| Source | Department of Statistics Malaysia (DOSM), Monthly Electricity Supply and Monthly Electricity Consumption, by sector (data.gov.my catalogue), https://data.gov.my/data-catalogue/electricity_supply |
| License | public, CC BY 4.0 (each dataset's page on data.gov.my). Cite: Department of Statistics Malaysia, data.gov.my. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/dosm_malaysia_electricity_monthly.md |

## Cite

Department of Statistics Malaysia (DOSM). Monthly Electricity Supply and Monthly Electricity Consumption, by sector (data.gov.my catalogue). Via the Energy Research Warehouse (ERW), table `dosm_malaysia_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: dosm:MY on every row. Type: text. values: dosm:MY (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 102 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 17563330.992741447; 970 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: MY on every row. Type: text. values: MY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Malaysia on every row, not a pricing node. Type: text. values: Malaysia (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: dosm:electricity_supply_consumption (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://storage.data.gov.my/energy/electricity_consumption.csv, https://storage.data.gov.my/energy/electricity_supply.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T06:31:10Z, 2026-10-24T06:31:11Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC): the supply file or the consumption file. Type: utc time. values: 2026-10-07T16:10:05Z, 2026-10-07T16:10:06Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption_exports` | Electricity consumption, exports | MWh | 102 |
| `consumption_local` | Electricity consumption, local | MWh | 102 |
| `consumption_local_commercial` | Electricity consumption, local commercial (includes industry and mining) | MWh | 102 |
| `consumption_local_domestic` | Electricity consumption, local domestic (includes public lighting) | MWh | 102 |
| `consumption_losses` | Electricity consumption, losses | MWh | 102 |
| `consumption_total` | Electricity consumption, total | MWh | 102 |
| `supply_distribution` | DOSM's distribution sector of supply (equal to the total every month: never add it to the other sectors) | MWh | 102 |
| `supply_imports` | Electricity supply, imports | MWh | 102 |
| `supply_local` | Electricity supply, local | MWh | 102 |
| `supply_local_private` | Electricity supply, local private | MWh | 102 |
| `supply_local_public` | Electricity supply, local public | MWh | 102 |
| `supply_total` | Electricity supply, total | MWh | 102 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/dosm_malaysia_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
