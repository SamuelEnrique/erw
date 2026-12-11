# `fhwa_motor_fuel_monthly`

The gallons of gasoline or of special fuels one state reports taxed in one month, from FHWA's Monthly Motor Fuel source data.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2020-01. |
| Span | 2020-01-01T00:00:00Z to 2026-05-01T00:00:00Z (P1M) |
| Rows | 7,998 in the staged file; 7,998 in coverage.csv; 7,998 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T19:42:07Z to 2026-10-23T19:42:12Z (each row's retrieved_at); header: Retrieved: 20261023T194440Z (UTC) by warehouse/connectors/fhwa_motor_fuel.py |
| Revisions | Rewritten whole as one snapshot by each run from the two files fetched fresh, so FHWA's revisions are taken; vintage is each file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | gal |
| Publishers | U.S. Department of Transportation, Federal Highway Administration (FHWA) |
| Source | U.S. Department of Transportation, Federal Highway Administration (FHWA), Monthly Motor Fuel: Gasoline Volumes Distributed; Special Fuel Volumes Distributed (DOT DataHub), https://data.transportation.gov/stories/s/nrec-wf7k |
| License | public (each dataset's metadata: "Public Domain"; cite "FHWA, Office of Highway Policy Information"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/fhwa_motor_fuel_monthly.md |

## Cite

U.S. Department of Transportation, Federal Highway Administration (FHWA). Monthly Motor Fuel: Gasoline Volumes Distributed; Special Fuel Volumes Distributed (DOT DataHub). Via the Energy Research Warehouse (ERW), table `fhwa_motor_fuel_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: fhwa_mf:<state postal code>. Type: text. for example fhwa_mf:AK, fhwa_mf:AL, fhwa_mf:AR; 52 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T00:00:00Z, latest 2026-05-01T00:00:00Z; 77 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 663897, highest 1325852618; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: gal (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> (50 states, DC, Puerto Rico). Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The place as FHWA names it, not a pricing node. Type: text. for example Alabama, Alaska, Arizona; 52 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: fhwa:monthly_motor_fuel (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://data.transportation.gov/api/views/5n49-mh85/rows.csv?accessType=DOWNLOAD, https://data.transportation.gov/api/views/5qxh-t94v/rows.csv?accessType=DOWNLOAD (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T19:42:07Z, 2026-10-23T19:42:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC): the gasoline file or the special fuels file. Type: utc time. values: 2026-09-29T21:01:49Z, 2026-09-29T21:04:18Z (read 2026-11-20). |
| `x_data_type` | The dataset's DATA TYPE: Actual, Estimate or Gas Holiday (Georgia's months its gasoline tax was suspended: the volumes still taxed) | none | Type: text. values: Actual, Estimate, Gas Holiday (read 2026-11-20). An empty cell: never empty. The source's name: DATA TYPE. |
| `x_date_modified` | The dataset's DATE MODIFIED as published | none | Type: text. values: 04/15/2026 12:00:00 AM, 08/14/2026 12:00:00 AM, 09/18/2024 12:00:00 AM, 09/28/2026 12:00:00 AM, 12/14/2023 12:00:00 AM (read 2026-11-20). An empty cell: never empty. The source's name: DATE MODIFIED. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gasoline_volume` | Gallons of gasoline the state reports taxed in the month | gal | 3,999 |
| `special_fuel_volume` | Gallons of special fuels the state reports taxed in the month | gal | 3,999 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/fhwa_motor_fuel_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
