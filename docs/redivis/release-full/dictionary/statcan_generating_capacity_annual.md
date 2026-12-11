# `statcan_generating_capacity_annual`

One area's installed generating capacity of one type for one class of producer in one year, from Statistics Canada table 25-10-0022-01.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2006-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 5,952 in the staged file; 5,952 in coverage.csv; 5,952 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T11:01:55Z to 2026-10-24T11:01:55Z (each row's retrieved_at); header: Retrieved: 20261024T112258Z (UTC) by warehouse/connectors/statcan_generating_capacity.py; the file retrieved 2026-10-24T11:01:55Z |
| Revisions | A snapshot; each run asks the zip again and writes the whole table; vintage is the zip's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0022-01, Installed plants, annual generating capacity by type of electricity generation, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510002201 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Table 25-10-0022-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_generating_capacity_annual.md |

## Cite

Statistics Canada. Table 25-10-0022-01, Installed plants, annual generating capacity by type of electricity generation. Via the Energy Research Warehouse (ERW), table `statcan_generating_capacity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_cap:<area>:<class>, the class all, public utilities, private utilities or industry. Type: text. for example statcan_cap:ab:all, statcan_cap:ab:industry, statcan_cap:ab:private; 55 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 155906.393; 3211 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA for Canada, CA-<province> for a province or territory. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-NU, CA-ON, CA-PE, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>: <class>: <type> as StatCan names them, not a pricing node. Type: text. for example Alberta: Electricity producer, industries: Combustion turbine, Alberta: Electricity producer, industries: Conventional steam turbine, Alberta: Electricity producer, industries: Internal combustion turbine; 392 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0022-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100022-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T11:01:55Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of StatCan's zip. Type: utc time. values: 2026-10-19T12:30:44Z (read 2026-11-20). |
| `x_class` | The class of electricity producer, StatCan's name (public or private electric utilities, industries, or the total of all classes) | none | Type: text. values: Electricity producer, industries, Electricity producer, private electric utilities, Electricity producer, public electric utilities, Total all classes of electricity producer (read 2026-11-20). An empty cell: never empty. The source's name: Class of electricity producer. |
| `x_type` | The type of electricity generation, StatCan's name | none | Type: text. values: Combustion turbine, Conventional steam turbine, Geothermal, Hydraulic turbine, Internal combustion turbine, Nuclear steam turbine, Other non-combustibles, Solar power, Tidal power turbine, Total installed capacity, Total thermal, Wind power turbine (read 2026-11-20). An empty cell: never empty. The source's name: Type of electricity generation. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v105775408, v105775409, v105775410; 392 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_symbol` | StatCan's symbol of the figure: r revised | none | Type: text. values: r (read 2026-11-20). An empty cell: StatCan gives no symbol. The source's name: SYMBOL. |
| `x_terminated` | StatCan's mark of an ended series (TERMINATED); no row holds one | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Always empty: no series of the table is ended. The source's name: TERMINATED. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_combustion_turbine` | Installed capacity of combustion turbines, MW | MW | 668 |
| `capacity_conventional_steam_turbine` | Installed capacity of conventional steam turbines, MW | MW | 707 |
| `capacity_geothermal` | Installed capacity of geothermal plants, MW | MW | 12 |
| `capacity_hydraulic_turbine` | Installed capacity of hydraulic turbines, MW | MW | 698 |
| `capacity_internal_combustion_turbine` | Installed capacity of internal combustion engines, MW | MW | 707 |
| `capacity_nuclear_steam_turbine` | Installed capacity of nuclear steam turbines, MW | MW | 160 |
| `capacity_other_non_combustibles` | Installed capacity of other non-combustible types, MW | MW | 43 |
| `capacity_solar_power` | Installed capacity of solar power, MW (below 100 kW counted only from 2024) | MW | 319 |
| `capacity_tidal_power_turbine` | Installed capacity of tidal power turbines, MW | MW | 60 |
| `capacity_total` | Total installed capacity, MW (gross, at the generators' terminals) | MW | 988 |
| `capacity_total_thermal` | Total thermal installed capacity, MW (the four turbine types below) | MW | 927 |
| `capacity_wind_power_turbine` | Installed capacity of wind power turbines, MW | MW | 663 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_generating_capacity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
