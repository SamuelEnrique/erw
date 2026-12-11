# `eia923_plant_fuel_annual`

One power plant's net generation or fuel consumed for one fuel (or the plant's own total over fuels) in one year, 2001 to 2024, from Form EIA-923 through EIA's API.

| | |
|---|---|
| Shape | series (eia923 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2001-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 872,492 in the staged file; 872,492 in coverage.csv; 872,492 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T21:13:02Z to 2026-10-21T21:13:02Z (each row's retrieved_at); header: Retrieved: 20261021T211302Z (UTC) by warehouse/connectors/eia923_plant_fuel.py; 0 requests of 130 |
| Revisions | Rewritten whole by each run (write_snapshot) with the years it read; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh; TBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-923, facility fuel (API v2, annual), https://www.eia.gov/electricity/data/eia923/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-923"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia923_plant_fuel_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-923, facility fuel (API v2, annual). Via the Energy Research Warehouse (ERW), table `eia923_plant_fuel_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia923:<plantCode>:<fuel2002>:<fuelType>; eia923:<plantCode>:ALL:ALL is the plant's own total, to be left out of a sum over fuels. Type: text. for example eia923:10002:ALL:ALL, eia923:10002:BIT:COL, eia923:10002:NG:NG; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2001-01-01T00:00:00Z, 2002-01-01T00:00:00Z, 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1615830.0, highest 50729292.26; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, TBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US where EIA gives no state. Type: text. for example US, US-AK, US-AL; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <plant name>: <fuel type description>, not a pricing node. Type: text. for example A G Wishon: Hydroelectric Conventional, A G Wishon: Total, DSM Pharmecueticals Inc: Distillate Fuel Oil; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/facility-fuel (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2001&end=2001, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2002&end=2002, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2003&end=2003, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2004&end=2004, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2005&end=2005, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2006&end=2006, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2007&end=2007, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2008&end=2008, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2009&end=2009, https://api.eia.gov/v2/electricity/facility-fuel/data/?api_key=REDACTED&frequency=annual&data%5B%5D=generation&data%5B%5D=total-consumption-btu&facets%5BprimeMover%5D%5B%5D=ALL&start=2010&end= [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T21:13:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `fuel_consumed` | The fuel the plant consumed in the year, TBtu (EIA's total-consumption-btu in MMBtu times 0.000001) | TBtu | 436,246 |
| `net_generation` | The plant's net generation from the fuel in the year, MWh (below zero where the plant used more than it made, as pumped storage) | MWh | 436,246 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia923_plant_fuel_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
