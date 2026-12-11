# `afdc_station_counts_annual`

One state's (or the United States') count of alternative fueling stations of one fuel, or of EV charging locations or ports, near the end of December of one year, 2007 to 2025, from AFDC's historical station counts.

| | |
|---|---|
| Shape | series (afdc family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z; the count is as of late December of that year; freq P1Y. |
| Span | 2007-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 13,520 in the staged file; 13,520 in coverage.csv; 13,520 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:06:25Z to 2026-10-24T00:06:25Z (each row's retrieved_at); header: Retrieved: 20261024T001741Z (UTC) by warehouse/connectors/afdc_stations.py; the workbook retrieved 2026-10-24T00:06:25Z |
| Revisions | Rewritten whole by each run (a snapshot); vintage is the workbook's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), Alternative Fuels Data Center: Historical Alternative Fueling Station Counts, https://afdc.energy.gov/stations/states |
| License | public (U.S. Department of Energy; AFDC's pages link DOE's web policies, read 54). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/afdc_station_counts_annual.md |

## Cite

U.S. Department of Energy (DOE). Alternative Fuels Data Center: Historical Alternative Fueling Station Counts. Via the Energy Research Warehouse (ERW), table `afdc_station_counts_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: afdc_st:<state code>, or afdc_st:US for each sheet's own Total row. Type: text. for example afdc_st:AK, afdc_st:AL, afdc_st:AR; 52 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 0, highest 284265; 1845 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US on the Total row. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's column as printed (Electric: Level 2), not a pricing node. Type: text. values: Biodiesel, CNG, E85, Electric, Electric: DC Fast, Electric: Level 1, Electric: Level 2, Electric: charging outlets, Electric: stations, Hydrogen, Hydrogen: non-retail, Hydrogen: retail, Hydrogen: total, LNG, Propane, Propane: primary, Propane: secondary, Propane: total, Renewable Diesel, Total, Totald (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: doe:afdc_station_counts (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://afdc.energy.gov/files/docs/historical-station-counts.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:06:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified time. Type: utc time. values: 2026-06-23T22:12:10Z (read 2026-11-20). |
| `x_layout` | The form of the year's sheet: 2007_2013 (one number a fuel) or 2014_on (levels and designations under Electric, Hydrogen and Propane) | none | Type: text. values: 2007_2013, 2014_on (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ev_locations` | EV charging locations (unique physical places), count (2007 to 2010, and from 2014) | count | 832 |
| `ev_ports` | EV charging ports (outlets), count (2011 to 2013, and from 2014) | count | 780 |
| `ev_ports_dc_fast` | DC fast EV charging ports, count (from 2014) | count | 624 |
| `ev_ports_level1` | Level 1 EV charging ports, count (from 2014) | count | 624 |
| `ev_ports_level2` | Level 2 EV charging ports, count (from 2014) | count | 624 |
| `stations_biodiesel` | Biodiesel stations, count | count | 988 |
| `stations_cng` | Compressed natural gas (CNG) stations, count | count | 988 |
| `stations_e85` | E85 (ethanol blend) stations, count | count | 988 |
| `stations_hydrogen` | Hydrogen stations, total, count | count | 988 |
| `stations_hydrogen_non_retail` | Hydrogen stations under AFDC's non-retail designation (open only to a subset of customers, for example with an access card, PIN or training), count (from 2014) | count | 624 |
| `stations_hydrogen_retail` | Hydrogen stations under AFDC's retail designation (they accept payment at the point of sale), count (from 2014) | count | 624 |
| `stations_lng` | Liquefied natural gas (LNG) stations, count | count | 988 |
| `stations_propane` | Propane stations, total, count | count | 988 |
| `stations_propane_primary` | Propane stations under AFDC's primary designation (stations offering vehicle-specific fueling), count (from 2014) | count | 624 |
| `stations_propane_secondary` | Propane stations under AFDC's secondary designation (fuel available for vehicles but limited vehicle fueling services), count (from 2014) | count | 624 |
| `stations_renewable_diesel` | Renewable diesel stations, count (from 2014) | count | 624 |
| `stations_total` | All stations as AFDC totals them: a station counted once a fuel, electric by ports, count | count | 988 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/afdc_station_counts_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
