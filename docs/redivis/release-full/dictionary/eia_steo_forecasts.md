# `eia_steo_forecasts`

One series' value for one month (or year) as one release of EIA's Short-Term Energy Outlook gives it, forecast or history; each release kept.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc, vintage |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M), or 1 January of the year for the annual series (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2027-12-01T00:00:00Z (P1M;P1Y) |
| Rows | 10,650 in the staged file; 10,650 in coverage.csv; 10,650 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T18:32:44Z to 2026-11-28T05:37:45Z (each row's retrieved_at); header: Retrieved: 20261128T053738Z (UTC) by warehouse/connectors/eia_steo.py; 6 requests of 20 |
| Revisions | Every release kept, the key (entity, variable, ts_utc, vintage) with vintage the release's date; a rerun of the same release replaces its own rows, a new release adds rows beside the old. |
| Staged from | this machine's warehouse/output |
| Units | USD/MMBtu; USD/kWh; index; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Short-Term Energy Outlook (API v2), https://www.eia.gov/outlooks/steo/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Short-Term Energy Outlook, November 2026"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_steo_forecasts.md |

## Cite

U.S. Energy Information Administration (EIA). Short-Term Energy Outlook (API v2). Via the Energy Research Warehouse (ERW), table `eia_steo_forecasts`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_steo:<seriesId>. Type: text. for example eia_steo:CLEPSHR_US, eia_steo:ESCMU_ENC, eia_steo:ESCMU_ESC; 54 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2009-01-01T00:00:00Z, latest 2027-12-01T00:00:00Z; 107 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.007665807, highest 136.08435833; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MMBtu, USD/kWh, index, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M, P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the census division series included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description. Type: text. for example Coal share of U.S. electricity generation, Conventional hydropower share of U.S. electricity generation, GDP Implicit Price Deflator; 54 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:steo (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/steo/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BseriesId%5D%5B%5D=GDPDIUS&start=2009&length=5000, https://api.eia.gov/v2/steo/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5BseriesId%5D%5B%5D=CLEPSHR_US&facets%5BseriesId%5D%5B%5D=ESCMU_ENC&facets%5BseriesId%5D%5B%5D=ESCMU_ESC&facets%5BseriesId%5D%5B%5D=ESCMU_HAK&facets%5BseriesId%5D%5B%5D=ESCMU_MAC&facets%5BseriesId%5D%5B%5D=ESCMU_MTN&facets%5BseriesId%5D%5B%5D=ESCMU_NEC&facets%5BseriesId%5D%5B%5D=ESCMU_PAC&facets%5BseriesId%5D%5B%5D=ESCMU_SAC&facets%5BseriesId%5D%5B%5D=ESCMU_US&facets%5BseriesId%5D%5B%5D=ESCMU_WNC&facets%5BseriesId%5D%5B%5D=ESCMU_WSC&facets%5BseriesId%5D%5B%5D=ESICU_ENC&facets%5BseriesId%5D%5B%5D=ESICU_ESC&facets%5BseriesId%5D%5B%5D=ESICU_HAK&facets%5BseriesId%5D%5B%5D=ESICU_MAC&facets%5BseriesId%5D%5B%5D=ESICU_MTN&facets%5BseriesId%5D%5B%5D=ESICU_NEC&facets%5BseriesId%5D%5B%5D=ESICU_PAC&facets%5BseriesId%5D%5B%5D=ESICU_SAC&facets%5BseriesId%5D%5B%5D=ESICU_US&facets%5BseriesId%5D%5B%5D=ESICU_WNC&facets%5BseriesId%5D%5B%5D=ESICU_WSC&facets%5BseriesId%5D%5B%5D=ESRCU_ENC&facets%5BseriesId%5D%5B%5D=ESRCU_ESC&facets%5BseriesId%5D%5B%5D=ESRCU_HAK&facets%5BseriesId%5D%5B%5D=ESRCU_MAC&facets%5BseriesId%5D%5B%5D=ESRCU_MTN&facets%5BseriesId%5D%5B%5D=ESRCU_NEC&facets%5BseriesId%5D%5B%5D=ESRCU_PAC&facets%5BseriesId%5D%5B%5D=ESRCU_SAC&facets%5BseriesId%5D%5B%5D=ESRCU_US&facets%5BseriesId%5D%5B%5D=ESRCU_WNC&facets%5BseriesId%5D%5B%5D=ESRCU_WSC&facets%5BseriesId%5D%5B%5D=ESTCU_ENC&facets%5BseriesId%5D%5B%5D=ESTCU_ESC&facets%5BseriesId%5D%5B%5D=ESTCU_HAK&facets%5BseriesId%5D%5B%5D=ESTCU_MAC&facets%5BseriesId%5D%5B%5D=ESTCU_MTN&facets%5BseriesId%5D%5B%5D=ESTCU_NEC&facets%5BseriesId%5D%5B%5D=ESTCU_PAC&facets%5BseriesId%5D%5B%5D=ESTCU_SAC&facets%5BseriesId%5D%5B%5D=ESTCU_US&facets%5BseriesId%5D%5B%5D=ESTCU_WNC&facets%5BseriesId%5D%5B%5D=ESTCU_WSC&facets%5BseriesId%5D%5B%5D=HVEPSHR_US&facets%5BseriesId%5D%5B%5D=NGEPSHR_US&facets [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T18:32:44Z, 2026-11-14T10:59:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The release's date at 00:00:00Z, part of the key. Type: utc time. values: 2026-10-06T00:00:00Z, 2026-11-10T00:00:00Z (read 2026-11-20). |
| `x_kind` | forecast for a period from the release's own month (or year) on, history for EIA's figure for an earlier period | none | Type: text. values: forecast, history (read 2026-11-20). An empty cell: never empty. |
| `x_units_published` | EIA's unit as published, before the ERW's conversion (cents per kWh, percentage and the others) | none | Type: text. values: Index, 2017 = 100, cents per kilowatt hour, cents per kilowatthour, dollars per million Btu, percentage (read 2026-11-20). An empty cell: never empty. The source's name: unit. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `value` | The Outlook series the entity names: retail electricity price (USD per kWh, nominal), Henry Hub spot price (USD per MMBtu), a generation share (ratio) or the GDP implicit price deflator (index, 2017 = 100); the unit column says which | USD/MMBtu | 192 |
| `value` | The Outlook series the entity names: retail electricity price (USD per kWh, nominal), Henry Hub spot price (USD per MMBtu), a generation share (ratio) or the GDP implicit price deflator (index, 2017 = 100); the unit column says which | USD/kWh | 8,448 |
| `value` | The Outlook series the entity names: retail electricity price (USD per kWh, nominal), Henry Hub spot price (USD per MMBtu), a generation share (ratio) or the GDP implicit price deflator (index, 2017 = 100); the unit column says which | index | 474 |
| `value` | The Outlook series the entity names: retail electricity price (USD per kWh, nominal), Henry Hub spot price (USD per MMBtu), a generation share (ratio) or the GDP implicit price deflator (index, 2017 = 100); the unit column says which | ratio | 1,536 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_steo_forecasts.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
