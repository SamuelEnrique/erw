# `statcan_generation_class_annual`

One area's electricity generation of one type by one class of producer in one year, from Statistics Canada table 25-10-0020-01.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2005-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 5,937 in the staged file; 5,937 in coverage.csv; 5,937 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T11:38:34Z to 2026-10-24T11:38:34Z (each row's retrieved_at); header: Retrieved: 20261024T114034Z (UTC) by warehouse/connectors/statcan_generation_class.py; the file retrieved 2026-10-24T11:38:34Z |
| Revisions | Every run that is not offline asks again and writes the whole table again; vintage is the zip's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0020-01, Electric power, annual generation by class of producer, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510002001 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Table 25-10-0020-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_generation_class_annual.md |

## Cite

Statistics Canada. Table 25-10-0020-01, Electric power, annual generation by class of producer. Via the Energy Research Warehouse (ERW), table `statcan_generation_class_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_gc:<area>:<class>, the class all, utilities or industries. Type: text. for example statcan_gc:ab:all, statcan_gc:ab:industries, statcan_gc:ab:utilities; 42 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -12018.0, highest 649482181.0; 3966 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA for Canada, CA-<province> for a province or territory. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-NU, CA-ON, CA-PE, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>: <class>: <type> as StatCan names them, not a pricing node. Type: text. for example Alberta: Electricity producer, electric utilities: Combustion turbine, Alberta: Electricity producer, electric utilities: Conventional steam turbine, Alberta: Electricity producer, electric utilities: Geothermal; 407 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0020-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100020-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T11:38:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of StatCan's zip. Type: utc time. values: 2026-10-16T12:30:33Z (read 2026-11-20). |
| `x_class` | The class of electricity producer, StatCan's name (electric utilities, industries, or the total of all classes) | none | Type: text. values: Electricity producer, electric utilities, Electricity producer, industries, Total all classes of electricity producer (read 2026-11-20). An empty cell: never empty. The source's name: Class of electricity producer. |
| `x_type` | The type of electricity generation, StatCan's name | none | Type: text. values: Combustion turbine, Conventional steam turbine, Geothermal, Hydraulic turbine, Internal combustion turbine, Nuclear steam turbine, Other types of electricity generation, Solar, Tidal power turbine, Total all types of electricity generation, Total electricity production from combustible fuels, Total hydro, tidal, wind, solar and other generation, Total thermal generation, Wind power turbine (read 2026-11-20). An empty cell: never empty. The source's name: Type of electricity generation. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v1014073249, v1014073250, v1014073251; 407 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_revised` | r where StatCan marks the figure revised | none | Type: text. values: r (read 2026-11-20). An empty cell: StatCan gives no revision mark. The source's name: SYMBOL. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `combustion_turbine` | Generation by combustion turbines, MWh | MWh | 255 |
| `conventional_steam_turbine` | Generation by conventional steam turbines, MWh | MWh | 279 |
| `geothermal` | Geothermal generation, MWh | MWh | 24 |
| `hydraulic_turbine` | Generation by hydraulic turbines, MWh | MWh | 652 |
| `internal_combustion_turbine` | Generation by internal combustion engines, MWh | MWh | 296 |
| `nuclear_steam_turbine` | Generation by nuclear steam turbines, MWh | MWh | 162 |
| `other_types_of_electricity_generation` | Other types of electricity generation, MWh | MWh | 272 |
| `solar` | Solar generation, MWh | MWh | 376 |
| `tidal_power_turbine` | Generation by tidal power turbines, MWh | MWh | 84 |
| `total_all_types_of_electricity_generation` | Total generation of all types in the year, MWh | MWh | 836 |
| `total_electricity_production_from_combustible_fuels` | Total generation from combustible fuels, MWh | MWh | 480 |
| `total_hydro_tidal_wind_solar_and_other_generation` | Total hydro, tidal, wind, solar and other generation, MWh | MWh | 761 |
| `total_thermal_generation` | Total thermal generation, MWh | MWh | 831 |
| `wind_power_turbine` | Generation by wind power turbines, MWh | MWh | 629 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_generation_class_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
