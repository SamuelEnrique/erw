# `noaa_climdiv_state_monthly`

The statewide (or contiguous U.S.) average temperature or precipitation of one month, from NOAA NCEI's nClimDiv, with NCEI's 1901-2000 mean of that calendar month.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z. |
| Span | 2000-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 31,458 in the staged file; 31,458 in coverage.csv; 31,458 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:51:26Z to 2026-10-23T18:51:28Z (each row's retrieved_at); header: Retrieved: 20261023T185222Z (UTC) by warehouse/connectors/noaa_climdiv_states.py; the files: climdiv-norm-pcpnst-v1.0.0-20261006, climdiv-norm-tmpcst-v1.0.0-20261006, climdiv-pcpnst-v1.0.0-20261006, climdiv-tmpcst-v1.0.0-20261006 |
| Revisions | Merged by (entity, variable, ts_utc); a later run replaces a month NCEI restates and keeps the months it no longer reads. vintage is the processing date of NCEI's files. |
| Staged from | this machine's warehouse/output |
| Units | degF; in |
| Publishers | NOAA NCEI |
| Source | NOAA National Centers for Environmental Information (NCEI), nClimDiv statewide monthly temperature and precipitation, with the 1901-2000 means, https://www.ncei.noaa.gov/pub/data/cirs/climdiv/ |
| License | NOAA's data, a U.S. Government work in the public domain. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_climdiv_state_monthly.md |

## Cite

NOAA National Centers for Environmental Information (NCEI). nClimDiv statewide monthly temperature and precipitation, with the 1901-2000 means. Via the Energy Research Warehouse (ERW), table `noaa_climdiv_state_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: noaa_climdiv:<NCEI state code>: 001 Alabama to 048 Wyoming, 110 the contiguous U.S.. Type: text. for example noaa_climdiv:001, noaa_climdiv:002, noaa_climdiv:003; 49 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2000-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 321 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2.7, highest 89.2; 2036 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF, in (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US, US-AL, US-AR; 49 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state's name (or the contiguous U.S.), not a pricing node. Type: text. for example Alabama, Arizona, Arkansas; 49 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:climdiv (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ncei.noaa.gov/pub/data/cirs/climdiv/climdiv-pcpnst-v1.0.0-20261006, https://www.ncei.noaa.gov/pub/data/cirs/climdiv/climdiv-tmpcst-v1.0.0-20261006 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:51:26Z, 2026-10-23T18:51:28Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The date NCEI processed the four files read, at 00:00:00Z (from the files' names). Type: utc time. values: 2026-10-06T00:00:00Z (read 2026-11-20). |
| `x_mean_1901_2000` | NCEI's own 1901 to 2000 mean of the state, element and calendar month, from the normals file's period 0031 (not computed here) | the row's unit (degF or in) | Unit: the row's unit (degF or in). Type: number. lowest 0.18, highest 82.3; 743 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `precip` | The month's statewide precipitation, inches, as NCEI publishes it | in | 15,729 |
| `temp_avg` | The month's statewide average temperature, degrees F, as NCEI publishes it | degF | 15,729 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_climdiv_state_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
