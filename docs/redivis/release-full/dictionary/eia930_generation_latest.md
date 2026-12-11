# `eia930_generation_latest`

One balancing authority's (or the Lower 48's) net generation, in total or from one energy source, in one of the last 48 complete hours.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start, UTC (EIA's hourly period is the hour's end; one hour is subtracted). |
| Span | 2026-12-09T14:00:00Z to 2026-12-11T06:00:00Z (PT1H) |
| Rows | 3,241 in the staged file; 3,241 in coverage.csv; 3,241 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-11T14:46:33Z to 2026-12-11T14:46:35Z (each row's retrieved_at); header: Retrieved: 20261211T144612Z (UTC) by warehouse/connectors/eia930.py via the EIA API v2 |
| Revisions | A snapshot, replaced whole by each run; vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-930, Hourly Electric Grid Monitor: hourly demand, day-ahead demand forecast, net generation and interchange by balancing authority, https://www.eia.gov/electricity/gridmonitor/; U.S. Energy Information Administration (EIA), Form EIA-930, Hourly Electric Grid Monitor: hourly net generation by energy source, https://www.eia.gov/electricity/gridmonitor/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-930, Hourly Electric Grid Monitor: hourly demand, day-ahead demand forecast, net generation and interchange by balancing authority; Form EIA-930, Hourly Electric Grid Monitor: hourly net generation by energy source. Via the Energy Research Warehouse (ERW), table `eia930_generation_latest`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<respondent>, the seven ISO authorities and US48. Type: text. values: eia930:CISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:NYIS, eia930:PJM, eia930:SWPP, eia930:US48 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-11-14T14:00:00Z, latest 2026-11-16T06:00:00Z; 41 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -9002, highest 483631; 2049 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The respondent's states, comma-separated; US for US48. Type: text. values: US, US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-AR,US-IL,US-IN,US-IA,US-KY,US-LA,US-MI,US-MN,US-MS,US-MO,US-MT,US-ND,US-SD,US-TX,US-WI, US-CA, US-CT,US-MA,US-ME,US-NH,US-RI,US-VT, US-DE,US-DC,US-IL,US-IN,US-KY,US-MD,US-MI,US-NJ,US-NC,US-OH,US-PA,US-TN,US-VA,US-WV, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/rto/fuel-type-data, eia:electricity/rto/region-data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/rto/fuel-type-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2026-11-14T15&end=2026-11-16T14&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=respondent&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Brespondent%5D%5B%5D=CISO&facets%5Brespondent%5D%5B%5D=ERCO&facets%5Brespondent%5D%5B%5D=ISNE&facets%5Brespondent%5D%5B%5D=MISO&facets%5Brespondent%5D%5B%5D=NYIS&facets%5Brespondent%5D%5B%5D=PJM&facets%5Brespondent%5D%5B%5D=SWPP&facets%5Brespondent%5D%5B%5D=US48, https://api.eia.gov/v2/electricity/rto/region-data/data/?api_key=REDACTED&frequency=hourly&data%5B0%5D=value&start=2026-11-14T15&end=2026-11-16T14&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=respondent&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Brespondent%5D%5B%5D=CISO&facets%5Brespondent%5D%5B%5D=ERCO&facets%5Brespondent%5D%5B%5D=ISNE&facets%5Brespondent%5D%5B%5D=MISO&facets%5Brespondent%5D%5B%5D=NYIS&facets%5Brespondent%5D%5B%5D=PJM&facets%5Brespondent%5D%5B%5D=SWPP&facets%5Brespondent%5D%5B%5D=US48&facets%5Btype%5D%5B%5D=NG (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T14:34:11Z, 2026-11-16T14:34:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_generation_battery_mw` | Net generation from battery storage (EIA fuel type BAT): positive discharging, negative charging | MW | 192 |
| `net_generation_coal_mw` | Net generation from coal (EIA fuel type COL) | MW | 271 |
| `net_generation_geothermal_mw` | Net generation from geothermal (EIA fuel type GEO) | MW | 79 |
| `net_generation_hydro_mw` | Net generation from hydro (EIA fuel type WAT) | MW | 309 |
| `net_generation_mw` | Total net generation of the authority (EIA type NG, region-data route) | MW | 309 |
| `net_generation_natural_gas_mw` | Net generation from natural gas (EIA fuel type NG) | MW | 309 |
| `net_generation_nuclear_mw` | Net generation from nuclear (EIA fuel type NUC) | MW | 309 |
| `net_generation_oil_mw` | Net generation from oil (EIA fuel type OIL) | MW | 232 |
| `net_generation_other_mw` | Net generation from other sources (EIA fuel type OTH) | MW | 309 |
| `net_generation_other_storage_mw` | Net generation from other energy storage (EIA fuel type OES) | MW | 38 |
| `net_generation_pumped_storage_mw` | Net generation from pumped storage (EIA fuel type PS) | MW | 76 |
| `net_generation_solar_mw` | Net generation from solar (EIA fuel type SUN) | MW | 309 |
| `net_generation_solar_with_battery_mw` | Net generation from solar with integrated battery storage (EIA fuel type SNB) | MW | 76 |
| `net_generation_unknown_mw` | Net generation from unknown sources (EIA fuel type UNK) | MW | 38 |
| `net_generation_unknown_storage_mw` | Net generation from unknown energy storage (EIA fuel type UES) | MW | 38 |
| `net_generation_wind_mw` | Net generation from wind (EIA fuel type WND) | MW | 309 |
| `net_generation_wind_with_battery_mw` | Net generation from wind with integrated battery storage (EIA fuel type WNB) | MW | 38 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_generation_latest.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
