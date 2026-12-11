# `eia_seds_state_energy`

One state's (or the nation's) yearly figure of one SEDS series (consumption by source or sector, an electricity or gas price, or expenditures).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 49,140 in the staged file; 49,140 in coverage.csv; 49,140 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T21:54:13Z to 2026-10-21T21:54:13Z (each row's retrieved_at); header: Retrieved: 20261021T215413Z (UTC) by warehouse/connectors/eia_seds.py; 0 requests of 20 |
| Revisions | Rewritten whole by each run (write_snapshot), so EIA's revisions replace the earlier figures. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | TBtu; USD; USD/MMBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), State Energy Data System (API v2), https://www.eia.gov/state/seds/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, State Energy Data System"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_seds_state_energy.md |

## Cite

U.S. Energy Information Administration (EIA). State Energy Data System (API v2). Via the Energy Research Warehouse (ERW), table `eia_seds_state_energy`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_seds:<seriesId>:<state>; the series id says what the row measures. Type: text. for example eia_seds:CLTCB:AK, eia_seds:CLTCB:AL, eia_seds:CLTCB:AR; 1404 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1.309, highest 1719511200000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu, USD, USD/MMBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series. Type: text. for example All petroleum products total consumption, Coal total consumption, Electricity average price, all sectors; 27 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:seds (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/seds/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BseriesId%5D%5B%5D=TETCB&facets%5BseriesId%5D%5B%5D=ESTCB&facets%5BseriesId%5D%5B%5D=NGTCB&facets%5BseriesId%5D%5B%5D=CLTCB&facets%5BseriesId%5D%5B%5D=PATCB&facets%5BseriesId%5D%5B%5D=RETCB&facets%5BseriesId%5D%5B%5D=NUETB&facets%5BseriesId%5D%5B%5D=ESRCD&facets%5BseriesId%5D%5B%5D=ESCCD&facets%5BseriesId%5D%5B%5D=ESICD&facets%5BseriesId%5D%5B%5D=ESTCD&facets%5BseriesId%5D%5B%5D=ESTCV&facets%5BseriesId%5D%5B%5D=TETCV&facets%5BseriesId%5D%5B%5D=ESRCB&facets%5BseriesId%5D%5B%5D=ESCCB&facets%5BseriesId%5D%5B%5D=ESICB&facets%5BseriesId%5D%5B%5D=ESACB&facets%5BseriesId%5D%5B%5D=NGRCB&facets%5BseriesId%5D%5B%5D=NGCCB&facets%5BseriesId%5D%5B%5D=NGICB&facets%5BseriesId%5D%5B%5D=NGEIB&facets%5BseriesId%5D%5B%5D=NGACB&facets%5BseriesId%5D%5B%5D=NGRCD&facets%5BseriesId%5D%5B%5D=NGCCD&facets%5BseriesId%5D%5B%5D=NGICD&facets%5BseriesId%5D%5B%5D=NGEID&facets%5BseriesId%5D%5B%5D=NGTCD&start=1990&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T21:54:13Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `value` | The SEDS series the entity names (consumption in trillion Btu, a price in USD per million Btu, or expenditures in USD); the unit column says which | TBtu | 29,120 |
| `value` | The SEDS series the entity names (consumption in trillion Btu, a price in USD per million Btu, or expenditures in USD); the unit column says which | USD | 3,640 |
| `value` | The SEDS series the entity names (consumption in trillion Btu, a price in USD per million Btu, or expenditures in USD); the unit column says which | USD/MMBtu | 16,380 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_seds_state_energy.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
