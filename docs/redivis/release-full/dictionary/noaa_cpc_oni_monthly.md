# `noaa_cpc_oni_monthly`

The Oceanic Nino Index (ONI) of one three-month season, or the season's mean Nino 3.4 sea surface temperature, from NOAA's Climate Prediction Center.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the three-month season's middle month at 00:00:00Z (DJF is January, NDJ December; CPC's YR is the middle month's year). |
| Span | 1950-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 1,840 in the staged file; 1,840 in coverage.csv; 1,840 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T21:29:32Z to 2026-10-23T21:29:32Z (each row's retrieved_at); header: Retrieved: 20261023T213208Z (UTC) by warehouse/connectors/noaa_cpc_oni.py |
| Revisions | A snapshot written whole by each run, which asks for CPC's file fresh, so CPC's revisions of recent seasons are taken. vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | degC |
| Publishers | NWS |
| Source | NOAA National Weather Service, Climate Prediction Center, Oceanic Nino Index (ONI): Cold and Warm Episodes by Season, https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/ensostuff/ONI_v5.php |
| License | public (National Weather Service: "in the public domain, unless specifically noted otherwise"; cite "NOAA Climate Prediction Center"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_cpc_oni_monthly.md |

## Cite

NOAA National Weather Service, Climate Prediction Center. Oceanic Nino Index (ONI): Cold and Warm Episodes by Season. Via the Energy Research Warehouse (ERW), table `noaa_cpc_oni_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cpc:oni_nino34 in every row. Type: text. values: cpc:oni_nino34 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1950-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 920 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2.04, highest 29.15; 647 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degC (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Nino 3.4 in every row: the ocean region of the index, not a pricing node. Type: text. values: Nino 3.4 (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:cpc_oni (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T21:29:32Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified of CPC's file oni.ascii.txt. Type: utc time. values: 2026-10-03T18:32:01Z (read 2026-11-20). |
| `x_season` | CPC's three letters of the three-month season (DJF, JFM, ... NDJ) | none | Type: text. values: AMJ, ASO, DJF, FMA, JAS, JFM, JJA, MAM, MJJ, NDJ, OND, SON (read 2026-11-20). An empty cell: never empty. The source's name: SEAS. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `nino34_sst` | CPC's TOTAL: the three-month running mean of the Nino 3.4 sea surface temperature, degC | degC | 920 |
| `oni_anomaly` | The Oceanic Nino Index: CPC's ANOM, the anomaly of the three-month running mean of the Nino 3.4 sea surface temperature, degC | degC | 920 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_cpc_oni_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
