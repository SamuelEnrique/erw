# `eia_capacity_factors_monthly`

One energy source and technology's monthly capacity factor or time adjusted capacity for U.S. utility-scale generators, from EIA's Electric Power Annual Tables 4.8.A and 4.8.B.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2023-01-01T00:00:00Z to 2025-12-01T00:00:00Z (P1M) |
| Rows | 1,224 in the staged file; 1,224 in coverage.csv; 1,224 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T14:07:24Z to 2026-10-23T14:07:24Z (each row's retrieved_at); header: Retrieved: 20261023T140950Z (UTC) by warehouse/connectors/eia_epa_tables.py; the workbooks retrieved 2026-10-23T14:07:24Z, last modified 2026-10-19T22:48:21Z |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Electric Power Annual (Tables 4.8.A, 4.8.B and 8.1), https://www.eia.gov/electricity/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Electric Power Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_capacity_factors.md |

## Cite

U.S. Energy Information Administration (EIA). Electric Power Annual (Tables 4.8.A, 4.8.B and 8.1). Via the Energy Research Warehouse (ERW), table `eia_capacity_factors_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_epa_cf:<energy source>:<technology>, all where EIA gives no technology. Type: text. values: eia_epa_cf:coal:all, eia_epa_cf:geothermal:all, eia_epa_cf:hydroelectric:all, eia_epa_cf:natural_gas:combined_cycle, eia_epa_cf:natural_gas:gas_turbine, eia_epa_cf:natural_gas:internal_combustion, eia_epa_cf:natural_gas:steam_turbine, eia_epa_cf:nuclear:all, eia_epa_cf:other_biomass:all, eia_epa_cf:other_fossil_gas:all, eia_epa_cf:petroleum:gas_turbine, eia_epa_cf:petroleum:internal_combustion, eia_epa_cf:petroleum:steam_turbine, eia_epa_cf:solar:photovoltaic, eia_epa_cf:solar:thermal, eia_epa_cf:wind:all, eia_epa_cf:wood:all (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-01-01T00:00:00Z, latest 2025-12-01T00:00:00Z; 36 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.009, highest 293802.5; 744 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's row name (source, technology). Type: text. values: Coal, Geothermal, Hydroelectric, Natural Gas, Combined Cycle, Natural Gas, Gas Turbine, Natural Gas, Internal Combustion, Natural Gas, Steam Turbine, Nuclear, Other Biomass, Other Fossil Gas, Petroleum, Gas Turbine, Petroleum, Internal Combustion, Petroleum, Steam Turbine, Solar, Photovoltaic, Solar, Thermal, Wind, Wood (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electric_power_annual (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/annual/xls/epa_04_08_a.xlsx, https://www.eia.gov/electricity/annual/xls/epa_04_08_b.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T14:07:24Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2026-10-19T22:48:17Z, 2026-10-19T22:48:21Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_factor` | Capacity factor in the month: the energy generated over what the capacity could make, a ratio | ratio | 612 |
| `time_adjusted_capacity` | Summer capacity in operation the whole month, MW | MW | 612 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_capacity_factors_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
