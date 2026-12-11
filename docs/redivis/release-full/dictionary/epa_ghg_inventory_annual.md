# `epa_ghg_inventory_annual`

One line of EPA's national greenhouse gas Inventory (1990 to 2022 edition) for one economic sector, or the nation, in one year, from Chapter 2 Table 2-10, 2-11 or 2-12. Its tCO2e are weighted by the 100-year global warming potentials of the IPCC's Fifth Assessment Report (AR5) across the whole series, 1990 to 2022 (CO2 1, CH4 28, N2O 265, HFCs up to 12,400, PFCs up to 11,100, SF6 23,500, NF3 16,100), as the edition's Executive Summary, Table ES-1, states (www.epa.gov, robots read first; read 27 November 2026); the GHGRP tables use AR4's weights, so the two are not on one scale.

| | |
|---|---|
| Shape | series (epa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year (UTC), naming the calendar year; freq P1Y. |
| Span | 1990-01-01T00:00:00Z to 2022-01-01T00:00:00Z (P1Y) |
| Rows | 5,016 in the staged file; 5,016 in coverage.csv; 5,016 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:21:15Z to 2026-10-23T23:21:15Z (each row's retrieved_at); header: Retrieved: 20261023T233011Z (UTC) by warehouse/connectors/epa_ghg_inventory.py; the zip retrieved 2026-10-23T23:21:15Z |
| Revisions | Rewritten whole by each run (a snapshot of one edition); vintage is the zip's Last-Modified time. No job runs the connector. |
| Staged from | this machine's warehouse/output |
| Units | tCO2e |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), Inventory of U.S. Greenhouse Gas Emissions and Sinks: 1990-2022, https://www.epa.gov/ghgemissions/inventory-us-greenhouse-gas-emissions-and-sinks-1990-2022 |
| License | public (a work of the U.S. Environmental Protection Agency; EPA's verdict). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epa_ghg_inventory_annual.md |

## Cite

U.S. Environmental Protection Agency (EPA). Inventory of U.S. Greenhouse Gas Emissions and Sinks: 1990-2022. Via the Energy Research Warehouse (ERW), table `epa_ghg_inventory_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: epa_ghgi:<sector> for the seven sectors of Table 2-10 (electric_power_industry, industry, transportation and the others), or epa_ghgi:us for the three national lines. Type: text. values: epa_ghgi:agriculture, epa_ghgi:commercial, epa_ghgi:electric_power_industry, epa_ghgi:industry, epa_ghgi:residential, epa_ghgi:transportation, epa_ghgi:u_s_territories, epa_ghgi:us (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2022-01-01T00:00:00Z; 33 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -1011200000, highest 7529900000; 1855 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: tCO2e (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:ghg_inventory_1990_2022 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/other-files/2024-04/trends-in-greenhouse-gas-emissions-and-removals.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:21:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The zip's Last-Modified time (2024-08-26). Type: utc time. values: 2024-08-26T14:52:48Z (read 2026-11-20). |
| `x_table` | The Inventory's Chapter 2 table the row comes from: 2-10 (by economic sector), 2-11 (electric power by gas) or 2-12 (sectors with electricity distributed) | none | Type: text. values: 2-10, 2-11, 2-12 (read 2026-11-20). An empty cell: never empty. |
| `x_sector` | The economic sector as EPA's table names it | none | Type: text. values: Agriculture, Commercial, Electric Power Industry, Industry, Residential, Transportation, U.S. Territories (read 2026-11-20). An empty cell: Empty on the three national lines (epa_ghgi:us). |
| `x_group` | The gas (Table 2-11) or the basis, Direct Emissions or Electricity-Related (Table 2-12), the line sits under | none | Type: text. values: CF4, CH4, CO2, Direct Emissions, Electricity-Related, N2O, SF6 (read 2026-11-20). An empty cell: Empty in Table 2-10 and on the total lines of Tables 2-11 and 2-12. |
| `x_line` | The line's name as EPA prints it (a footnote letter sometimes kept, as Stationary Sourcesa) | none | Type: text. for example Abandoned Oil and Gas Wells, Abandoned Underground Coal Mines, Adipic Acid Production; 75 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `direct:abandoned_oil_and_gas_wells` | The sector's direct emissions from abandoned oil and gas wells (Table 2-10) | tCO2e | 33 |
| `direct:abandoned_underground_coal_mines` | The sector's direct emissions from abandoned underground coal mines (Table 2-10) | tCO2e | 33 |
| `direct:adipic_acid_production` | The sector's direct emissions from adipic acid production (Table 2-10) | tCO2e | 33 |
| `direct:aluminum_production` | The sector's direct emissions from aluminum production (Table 2-10) | tCO2e | 33 |
| `direct:ammonia_production` | The sector's direct emissions from ammonia production (Table 2-10) | tCO2e | 33 |
| `direct:anaerobic_digestion_at_biogas_facilities` | The sector's direct emissions from anaerobic digestion at biogas facilities (Table 2-10) | tCO2e | 33 |
| `direct:caprolactam_glyoxal_and_glyoxylic_acid_production` | The sector's direct emissions from caprolactam, glyoxal and glyoxylic acid production (Table 2-10) | tCO2e | 33 |
| `direct:carbide_production_and_consumption` | The sector's direct emissions from carbide production and consumption (Table 2-10) | tCO2e | 33 |
| `direct:carbon_dioxide_consumption` | The sector's direct emissions from carbon dioxide consumption (Table 2-10) | tCO2e | 33 |
| `direct:cement_production` | The sector's direct emissions from cement production (Table 2-10) | tCO2e | 33 |
| `direct:co2_from_fossil_fuel_combustion` | The sector's CO2 from fossil fuel combustion (Table 2-10) | tCO2e | 231 |
| `direct:coal_mining` | The sector's direct emissions from coal mining (Table 2-10) | tCO2e | 33 |
| `direct:composting` | The sector's direct emissions from composting (Table 2-10) | tCO2e | 33 |
| `direct:electrical_equipment` | The sector's direct emissions from electrical equipment (Table 2-10) | tCO2e | 33 |
| `direct:electronics_industry` | The sector's direct emissions from the electronics industry (Table 2-10) | tCO2e | 33 |
| `direct:enteric_fermentation` | The sector's direct emissions from enteric fermentation (Table 2-10) | tCO2e | 33 |
| `direct:ferroalloy_production` | The sector's direct emissions from ferroalloy production (Table 2-10) | tCO2e | 33 |
| `direct:field_burning_of_agricultural_residues` | The sector's direct emissions from field burning of agricultural residues (Table 2-10) | tCO2e | 33 |
| `direct:fluorochemical_production` | The sector's direct emissions from fluorochemical production (Table 2-10) | tCO2e | 33 |
| `direct:glass_production` | The sector's direct emissions from glass production (Table 2-10) | tCO2e | 33 |
| `direct:incineration_of_waste` | The sector's direct emissions from incineration of waste (Table 2-10) | tCO2e | 33 |
| `direct:iron_and_steel_production` | The sector's direct emissions from iron and steel production (Table 2-10) | tCO2e | 33 |
| `direct:landfills_industrial` | The sector's direct emissions from industrial landfills (Table 2-10) | tCO2e | 33 |
| `direct:landfills_municipal` | The sector's direct emissions from municipal landfills (Table 2-10) | tCO2e | 33 |
| `direct:lead_production` | The sector's direct emissions from lead production (Table 2-10) | tCO2e | 33 |
| `direct:lime_production` | The sector's direct emissions from lime production (Table 2-10) | tCO2e | 33 |
| `direct:liming` | The sector's direct emissions from liming (Table 2-10) | tCO2e | 33 |
| `direct:magnesium_production_and_processing` | The sector's direct emissions from magnesium production and processing (Table 2-10) | tCO2e | 33 |
| `direct:manure_management` | The sector's direct emissions from manure management (Table 2-10) | tCO2e | 33 |
| `direct:mobile_combustion` | The sector's direct emissions from mobile combustion (Table 2-10) | tCO2e | 99 |
| `direct:n2o_from_agricultural_soil_management` | The sector's N2O from agricultural soil management (Table 2-10) | tCO2e | 33 |
| `direct:n2o_from_product_uses` | The sector's N2O from product uses (Table 2-10) | tCO2e | 33 |
| `direct:natural_gas_systems` | The sector's direct emissions from natural gas systems (Table 2-10) | tCO2e | 33 |
| `direct:nitric_acid_production` | The sector's direct emissions from nitric acid production (Table 2-10) | tCO2e | 33 |
| `direct:non_energy_use_of_fuels` | The sector's direct emissions from non-energy use of fuels (Table 2-10) | tCO2e | 99 |
| `direct:other_process_uses_of_carbonates` | The sector's direct emissions from other process uses of carbonates (Table 2-10) | tCO2e | 66 |
| `direct:petrochemical_production` | The sector's direct emissions from petrochemical production (Table 2-10) | tCO2e | 33 |
| `direct:petroleum_systems` | The sector's direct emissions from petroleum systems (Table 2-10) | tCO2e | 33 |
| `direct:phosphoric_acid_production` | The sector's direct emissions from phosphoric acid production (Table 2-10) | tCO2e | 33 |
| `direct:rice_cultivation` | The sector's direct emissions from rice cultivation (Table 2-10) | tCO2e | 33 |
| `direct:sf6_and_pfcs_from_other_product_use` | The sector's SF6 and PFCs from other product use (Table 2-10) | tCO2e | 33 |
| `direct:soda_ash_production` | The sector's direct emissions from soda ash production (Table 2-10) | tCO2e | 33 |
| `direct:stationary_combustion` | The sector's direct emissions from stationary combustion (Table 2-10) | tCO2e | 198 |
| `direct:substitution_of_ozone_depleting_substances` | The sector's direct emissions from substitution of ozone depleting substances (Table 2-10) | tCO2e | 132 |
| `direct:titanium_dioxide_production` | The sector's direct emissions from titanium dioxide production (Table 2-10) | tCO2e | 33 |
| `direct:total` | The sector's total direct emissions (Table 2-10) | tCO2e | 231 |
| `direct:urea_consumption_for_non_agricultural_purposes` | The sector's direct emissions from urea consumption for non-agricultural purposes (Table 2-10) | tCO2e | 33 |
| `direct:urea_fertilization` | The sector's direct emissions from urea fertilization (Table 2-10) | tCO2e | 33 |
| `direct:wastewater_treatment` | The sector's direct emissions from wastewater treatment (Table 2-10) | tCO2e | 66 |
| `direct:zinc_production` | The sector's direct emissions from zinc production (Table 2-10) | tCO2e | 33 |
| `distributed:direct` | The end-use sector's direct emissions (Table 2-12) | tCO2e | 165 |
| `distributed:direct:ch4` | The end-use sector's direct CH4 (Table 2-12) | tCO2e | 165 |
| `distributed:direct:co2` | The end-use sector's direct CO2 (Table 2-12) | tCO2e | 165 |
| `distributed:direct:hfcs` | The end-use sector's direct HFCs (Table 2-12) | tCO2e | 66 |
| `distributed:direct:hfcs_pfcs_sf6_and_nf3` | The end-use sector's direct HFCs, PFCs, SF6 and NF3 (Table 2-12) | tCO2e | 33 |
| `distributed:direct:n2o` | The end-use sector's direct N2O (Table 2-12) | tCO2e | 165 |
| `distributed:direct:sf6` | The end-use sector's direct line labelled SF6 (Table 2-12); on Residential it equals the substitution of ozone depleting substances, as EPA labels it | tCO2e | 33 |
| `distributed:electricity_related` | The end-use sector's share of the electric power industry's emissions (Table 2-12) | tCO2e | 165 |
| `distributed:electricity_related:ch4` | The end-use sector's electricity-related CH4 (Table 2-12) | tCO2e | 165 |
| `distributed:electricity_related:co2` | The end-use sector's electricity-related CO2 (Table 2-12) | tCO2e | 165 |
| `distributed:electricity_related:n2o` | The end-use sector's electricity-related N2O (Table 2-12) | tCO2e | 165 |
| `distributed:electricity_related:sf6` | The end-use sector's electricity-related SF6 (Table 2-12) | tCO2e | 165 |
| `distributed:total` | The end-use sector's total emissions with electricity-related emissions distributed to it (Table 2-12) | tCO2e | 165 |
| `lulucf_sector_net_total` | The net total of land use, land-use change and forestry (LULUCF), negative as a net sink (Table 2-10) | tCO2e | 33 |
| `net_emissions_sources_and_sinks` | The nation's net emissions, sources less sinks (Table 2-10) | tCO2e | 33 |
| `power:cf4` | The electric power industry's CF4 (Table 2-11) | tCO2e | 33 |
| `power:cf4:electrical_equipment` | The electric power industry's CF4 from electrical equipment (Table 2-11) | tCO2e | 33 |
| `power:ch4` | The electric power industry's CH4 (methane) (Table 2-11) | tCO2e | 33 |
| `power:ch4:incineration_of_waste` | The electric power industry's CH4 from incineration of waste (Table 2-11) | tCO2e | 33 |
| `power:ch4:stationary_sourcesa` | The electric power industry's CH4 from stationary sources, only stationary combustion for electricity generation (EPA's footnote a; the letter kept in the name) | tCO2e | 33 |
| `power:co2` | The electric power industry's CO2 (Table 2-11) | tCO2e | 33 |
| `power:co2:coal` | The electric power industry's CO2 from coal (Table 2-11) | tCO2e | 33 |
| `power:co2:fossil_fuel_combustion` | The electric power industry's CO2 from fossil fuel combustion, a subtotal of the coal, natural gas, petroleum and geothermal lines (Table 2-11) | tCO2e | 33 |
| `power:co2:geothermal` | The electric power industry's CO2 from geothermal (Table 2-11) | tCO2e | 33 |
| `power:co2:incineration_of_waste` | The electric power industry's CO2 from incineration of waste (Table 2-11) | tCO2e | 33 |
| `power:co2:natural_gas` | The electric power industry's CO2 from natural gas (Table 2-11) | tCO2e | 33 |
| `power:co2:other_process_uses_of_carbonates` | The electric power industry's CO2 from other process uses of carbonates (Table 2-11) | tCO2e | 33 |
| `power:co2:petroleum` | The electric power industry's CO2 from petroleum (Table 2-11) | tCO2e | 33 |
| `power:n2o` | The electric power industry's N2O (nitrous oxide) (Table 2-11) | tCO2e | 33 |
| `power:n2o:incineration_of_waste` | The electric power industry's N2O from incineration of waste (Table 2-11) | tCO2e | 33 |
| `power:n2o:stationary_sourcesa` | The electric power industry's N2O from stationary sources, only stationary combustion for electricity generation (EPA's footnote a; the letter kept in the name) | tCO2e | 33 |
| `power:sf6` | The electric power industry's SF6 (Table 2-11) | tCO2e | 33 |
| `power:sf6:electrical_equipment` | The electric power industry's SF6 from electrical equipment (Table 2-11) | tCO2e | 33 |
| `power:total` | The electric power industry's emissions, all gases (Table 2-11; equals its direct:total) | tCO2e | 33 |
| `total_gross_emissions_sources` | The nation's gross emissions from all sources (Table 2-10) | tCO2e | 33 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epa_ghg_inventory_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
