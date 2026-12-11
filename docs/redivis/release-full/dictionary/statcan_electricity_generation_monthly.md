# `statcan_electricity_generation_monthly`

One area's (Canada, a province or a territory) electricity generation by one class of producer and one type of generation in one month, from Statistics Canada table 25-10-0015-01.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (a month, not an instant); freq P1M. |
| Span | 2008-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 58,361 in the staged file; 58,361 in coverage.csv; 58,361 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:49:55Z to 2026-10-24T00:49:55Z (each row's retrieved_at); header: Retrieved: 20261024T023256Z (UTC) by warehouse/connectors/statcan_electricity.py; the file retrieved 2026-10-24T00:49:55Z |
| Revisions | Each run writes the whole table again (a snapshot), since StatCan revises the table at the same address; vintage is the zip's Last-Modified time, the same in every row. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0015-01, Electric power generation, monthly generation by type of electricity, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510001501 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Table 25-10-0015-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_electricity_generation_monthly.md |

## Cite

Statistics Canada. Table 25-10-0015-01, Electric power generation, monthly generation by type of electricity. Via the Energy Research Warehouse (ERW), table `statcan_electricity_generation_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_gen:<area>:<class>:<type>, the area ca or the province's or territory's postal code in lower case. Type: text. for example statcan_gen:ab:all:combustion_turbine, statcan_gen:ab:all:conventional_steam_turbine, statcan_gen:ab:all:hydraulic_turbine; 458 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2008-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 223 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -155428.0, highest 66771096.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA for Canada, CA-<province> for a province or territory. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-NU, CA-ON, CA-PE, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The area, class and type as StatCan names them, not a pricing node. Type: text. for example Alberta: Electricity producers, electric utilities: Combustion turbine, Alberta: Electricity producers, electric utilities: Conventional steam turbine, Alberta: Electricity producers, electric utilities: Hydraulic turbine; 458 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0015-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100015-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:49:55Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of StatCan's zip. Type: utc time. values: 2026-09-29T12:30:43Z (read 2026-11-20). |
| `x_class` | The class of electricity producer: all (StatCan's total of all classes), utilities (electric utilities) or industries | none | Type: text. values: all, industries, utilities (read 2026-11-20). An empty cell: never empty. The source's name: Class of electricity producer. |
| `x_type` | The type of electricity generation, StatCan's name as a slug (hydraulic_turbine, solar, total_all_types_of_electricity_generation and the others) | none | Type: text. values: combustion_turbine, conventional_steam_turbine, hydraulic_turbine, internal_combustion_turbine, nuclear_steam_turbine, other_types_of_electricity_generation, solar, tidal_power_turbine, total_all_types_of_electricity_generation, total_electricity_production_from_biomass, total_electricity_production_from_combustible_fuels, total_electricity_production_from_non_renewable_combustible_fuels, wind_power_turbine (read 2026-11-20). An empty cell: never empty. The source's name: Type of electricity generation. |
| `x_total` | yes where the class or the type is one of StatCan's totals, never to be summed with its parts | none | Type: text. values: yes (read 2026-11-20). An empty cell: Neither the class nor the type is a total. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v105899358, v105899359, v1059484806; 458 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_revised` | r where StatCan marks the figure revised | none | Type: text. values: r (read 2026-11-20). An empty cell: StatCan gives no revision mark. The source's name: SYMBOL. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation` | Electricity generated in the month by the class and type of the row, MWh | MWh | 58,361 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_electricity_generation_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
