# `eia_basin_production_monthly`

One producing region's monthly crude oil production or marketed natural gas production, as EIA's Short-Term Energy Outlook gives its history.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2015-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 1,692 in the staged file; 1,692 in coverage.csv; 1,692 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T10:44:30Z to 2026-12-05T15:28:35Z (each row's retrieved_at); header: Retrieved: 20261205T152804Z (UTC) by warehouse/connectors/eia_supply.py |
| Revisions | Rewritten whole by each run (the file is deleted and the whole series from 2015 written again), so the Outlook's revisions are taken; months later than three before the run, EIA's estimates and forecast, are not written. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | bcf/d; kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Short-Term Energy Outlook: crude oil and natural gas production by region, https://www.eia.gov/outlooks/steo/ |
| License | public. U.S. government publications are in the public domain (EIA, Copyrights and Reuse). Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_basin_production_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Short-Term Energy Outlook: crude oil and natural gas production by region. Via the Energy Research Warehouse (ERW), table `eia_basin_production_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<Short-Term Energy Outlook series id>. Type: text. values: eia:COPRAP, eia:COPRBK, eia:COPREF, eia:COPRHA, eia:COPRPM, eia:COPRR48, eia:NGMPAP, eia:NGMPBK, eia:NGMPEF, eia:NGMPHA, eia:NGMPPM, eia:NGMPR48 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 140 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.153108, highest 6853.875428; 1680 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: bcf/d, kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the regions included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series (the producing region). Type: text. values: Crude Oil Production: Appalachia, Crude Oil Production: Bakken, Crude Oil Production: Eagle Ford, Crude Oil Production: Haynesville, Crude Oil Production: Permian, Crude Oil Production: Rest of Lower 48 States, Natural Gas Appalachia Marketed Production, Natural Gas Bakken Marketed Production, Natural Gas Eagle Ford Marketed Production, Natural Gas Haynesville Marketed Production, Natural Gas Permian Marketed Production, Natural Gas Rest of U.S. Marketed Production (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:steo:basin_production (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/steo/data/?frequency=monthly&data%5B0%5D=value&facets%5BseriesId%5D%5B%5D=NGMPR48&facets%5BseriesId%5D%5B%5D=NGMPEF&facets%5BseriesId%5D%5B%5D=NGMPHA&facets%5BseriesId%5D%5B%5D=COPRAP&facets%5BseriesId%5D%5B%5D=COPRPM&facets%5BseriesId%5D%5B%5D=NGMPAP&facets%5BseriesId%5D%5B%5D=NGMPBK&facets%5BseriesId%5D%5B%5D=COPRBK&facets%5BseriesId%5D%5B%5D=COPREF&facets%5BseriesId%5D%5B%5D=COPRHA&facets%5BseriesId%5D%5B%5D=NGMPPM&facets%5BseriesId%5D%5B%5D=COPRR48&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=seriesId&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T11:48:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `crude_production` | Crude oil production of the region, thousand barrels a day (the Outlook's million barrels a day times 1,000); the R48 series is the rest of the Lower 48, not a total | kbbl/d | 846 |
| `gas_marketed_production` | Marketed natural gas production of the region, billion cubic feet a day as published; the R48 series is the rest of the U.S., not a total | bcf/d | 846 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_basin_production_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
