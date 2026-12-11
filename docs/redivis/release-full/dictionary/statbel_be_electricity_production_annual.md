# `statbel_be_electricity_production_annual`

Belgium's gross electricity production from one energy product (or in total) in one year, from Statbel's beSTAT.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 2018 to 2025. |
| Span | 2018-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 200 in the staged file; 200 in coverage.csv; 200 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T00:03:53Z to 2026-10-26T00:03:53Z (each row's retrieved_at); header: Retrieved: 20261026T000615Z (UTC) by warehouse/connectors/statbel_electricity_production.py; the export retrieved 2026-10-26T00:03:53Z |
| Revisions | Rewritten whole as one snapshot by each run from beSTAT's CSV; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Belgium (Statbel) |
| Source | Statistics Belgium (Statbel), beSTAT: Evolution Gross electricity production 2025, by energy product, https://statbel.fgov.be/en/themes/energy/electricity-production |
| License | CC BY 4.0 (https://statbel.fgov.be/en/cc-40). Credit: Source: Statbel; changed by the ERW (GWh written as MWh, reshaped). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statbel_be_electricity_production_annual.md |

## Cite

Statistics Belgium (Statbel). beSTAT: Evolution Gross electricity production 2025, by energy product. Via the Energy Research Warehouse (ERW), table `statbel_be_electricity_production_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statbel_gep:be:total or statbel_gep:be:<product group>:<product>. Type: text. values: statbel_gep:be:manufactered_gases:blast_furnace_gas, statbel_gep:be:manufactered_gases:coke_oven_gas, statbel_gep:be:manufactered_gases:other_recovered_gases, statbel_gep:be:natural_gas:natural_gas, statbel_gep:be:non_renewable_waste:non_renewable_industrial_waste, statbel_gep:be:non_renewable_waste:non_renewable_municipal_waste, statbel_gep:be:nuclear_energy:nuclear_energy, statbel_gep:be:oil_and_petroleum_products:gasoil_diesel, statbel_gep:be:oil_and_petroleum_products:heavy_fuel_oil, statbel_gep:be:oil_and_petroleum_products:lpg, statbel_gep:be:oil_and_petroleum_products:other_kerosene, statbel_gep:be:oil_and_petroleum_products:refinery_gas, statbel_gep:be:other_sources:other_sources, statbel_gep:be:other_sources:pumped_hydro, statbel_gep:be:other_sources:recovered_heat, statbel_gep:be:renewables_and_biofuels:biodiesel, statbel_gep:be:renewables_and_biofuels:biogas, statbel_gep:be:renewables_and_biofuels:natural_hydro, statbel_gep:be:renewables_and_biofuels:other_liquid_biofuels, statbel_gep:be:renewables_and_biofuels:renewable_municipal_waste, statbel_gep:be:renewables_and_biofuels:solar_photovoltaic, statbel_gep:be:renewables_and_biofuels:solid_biofuels, statbel_gep:be:renewables_and_biofuels:wind, statbel_gep:be:solid_fossil_fuels:other_bituminous_coal, statbel_gep:be:total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 300.0, highest 100481800.0; 188 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: BE on every row. Type: text. values: BE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The product levels as Statbel writes them, not a pricing node. Type: text. values: All products, Manufactered gases: Blast furnace gas, Manufactered gases: Coke oven gas, Manufactered gases: Other recovered gases, Natural gas: Natural gas, Non-renewable waste: Non-renewable industrial waste, Non-renewable waste: Non-renewable municipal waste, Nuclear energy: Nuclear energy, Oil and petroleum products: Gasoil/diesel, Oil and petroleum products: Heavy fuel oil, Oil and petroleum products: LPG, Oil and petroleum products: Other kerosene, Oil and petroleum products: Refinery gas, Other sources: Other sources, Other sources: Pumped hydro, Other sources: Recovered heat, Renewables and biofuels: Biodiesel, Renewables and biofuels: Biogas, Renewables and biofuels: Natural hydro, Renewables and biofuels: Other liquid biofuels, Renewables and biofuels: Renewable municipal waste, Renewables and biofuels: Solar photovoltaic, Renewables and biofuels: Solid biofuels, Renewables and biofuels: Wind, Solid fossil fuels: Other bituminous coal (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statbel:bestat_gross_electricity_production (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://bestat.statbel.fgov.be/bestat/api/views/cd9605c7-3f71-4527-9404-40bfb81c8523/result/CSV (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T00:03:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gross_electricity_production` | Gross electricity production from the energy product in the year (Statbel's GWh times 1,000) | MWh | 200 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statbel_be_electricity_production_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
