# `egrid_power_plants`

One US power plant of eGRID2023 (data year 2023): its capacity, generation, emissions and emission rates, as EPA publishes them.

| | |
|---|---|
| Shape | entities (other_sources family; tier source) |
| Keys | entity_id |
| Time | No time column; data_year 2023 and vintage eGRID2023 name the edition; the table is a snapshot as read on its retrieved_at. |
| Span | 2026-10-21T16:59:48Z to 2026-10-21T16:59:48Z (snapshot) |
| Rows | 12,612 in the staged file; 12,612 in coverage.csv; 12,612 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:59:48Z to 2026-10-21T16:59:48Z (each row's retrieved_at); header: Retrieved: 20261021T183052Z (UTC) by warehouse/connectors/egrid.py |
| Revisions | Rewritten whole as one snapshot: a later run replaces the whole table when EPA publishes a new eGRID. |
| Staged from | this machine's warehouse/output |
| Units | Btu/kWh; MMBtu; MW; MWh; count; degree; lb; lb/MWh; ratio; short ton |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), Emissions & Generation Resource Integrated Database (eGRID), https://www.epa.gov/egrid/download-data |
| License | public (a work of the U.S. government; cite "U.S. EPA, eGRID2023"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/egrid_power_plants.md |

## Cite

U.S. Environmental Protection Agency (EPA). Emissions & Generation Resource Integrated Database (eGRID). Via the Energy Research Warehouse (ERW), table `egrid_power_plants`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: egrid:<ORISPL>, the DOE/EIA plant code. Type: text. for example egrid:1, egrid:10, egrid:100; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example (3K) 59 Hetcheltown Rd, 0 Hammond St CSG, 1 Commercial; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 17.947115, highest 71.292; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -171.712439, highest -65.27956; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: eGRID's plant nameplate capacity (NAMEPCAP). Unit: MW. Type: number. lowest 0.3, highest 6809.0; 2193 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: eGRID gives no status. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: Not filled: eGRID gives no status. Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The utility's name (eGRID's UTLSRVNM). Type: text. for example 0HAM WHAM8 Solar, LLC, 1001 Ebenezer Church Solar, LLC, 1008 Matthews Solar, LLC; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:egrid (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/documents/2025-06/egrid2023_data_rev2.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:59:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: eGRID2023, the edition's name (not a date). Type: text. values: eGRID2023 (read 2026-11-20). |
| `data_year` | eGRID's data year | none | Type: integer. values: 2023 (read 2026-11-20). An empty cell: never empty. The source's name: YEAR. |
| `plant_id` | The DOE/EIA ORIS plant or facility code | none | Type: integer. lowest 1, highest 70454; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: ORISPL. |
| `state` | The plant's state, postal code | none | Type: text. for example AK, AL, AR; 52 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: PSTATABB. |
| `county` | The plant's county name | none | Type: text. for example Abbeville, Acadia, Accomack; 1456 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: CNTYNAME. |
| `fips_state` | The plant's FIPS state code, zero-padded to 2 digits | none | Type: integer. lowest 1, highest 72; 52 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FIPSST. |
| `fips_county` | The plant's FIPS county code, zero-padded to 3 digits | none | Type: integer. lowest 1, highest 810; 243 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: FIPSCNTY. |
| `transmission_owner` | The name of the plant's transmission or distribution system owner | none | Type: text. for example 4 Rivers Electric Cooperative, Inc., 4-County Electric Power Assn, A & N Electric Coop; 1067 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: OPRNAME. |
| `utility_id` | The utility's ID | none | Type: integer. lowest 7, highest 66470; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: UTLSRVID. |
| `sector` | eGRID's plant-level sector (Electric Utility, IPP, Industrial or Commercial, CHP or not) | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP CHP, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: never empty. The source's name: SECTOR. |
| `balancing_authority` | The balancing authority's code | none | Type: text. for example AECI, AVA, AVRN; 69 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: BACODE. |
| `balancing_authority_name` | The balancing authority's name | none | Type: text. for example Alcoa Power Generating, Inc. - Yadkin Division, Arizona Public Service Company, Arlington Valley, LLC - AVBA; 70 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: BANAME. |
| `nerc_region` | The NERC region's acronym | none | Type: text. values: AK, HI, MRO, NPCC, PR, RFC, SERC, TRE, WECC (read 2026-11-20). An empty cell: never empty. The source's name: NERC. |
| `egrid_subregion` | The eGRID subregion's acronym | none | Type: text. for example AKGD, AKMS, AZNM; 27 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: SUBRGN. |
| `iso_rto` | The ISO or RTO territory the plant is associated with | none | Type: text. values: CAISO, ERCOT, ISONE, MISO, NYISO, PJM, SPP (read 2026-11-20). An empty cell: eGRID leaves the cell blank (no ISO or RTO named). The source's name: ISORTO. |
| `units` | The plant's number of units | count | Unit: count. Type: integer. lowest 1, highest 73; 35 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: NUMUNT. |
| `generators` | The plant's number of generators | count | Unit: count. Type: integer. lowest 1, highest 73; 35 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: NUMGEN. |
| `primary_fuel` | The plant's primary fuel, eGRID's code | none | Type: text. for example AB, BFG, BIT; 36 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: PLPRMFL. |
| `primary_fuel_category` | The plant's primary fuel category (COAL, GAS, OIL, NUCLEAR, HYDRO, WIND, SOLAR, BIOMASS, GEOTHERMAL, OFSL, OTHF) | none | Type: text. values: BIOMASS, COAL, GAS, GEOTHERMAL, HYDRO, NUCLEAR, OFSL, OIL, OTHF, SOLAR, WIND (read 2026-11-20). An empty cell: never empty. The source's name: PLFUELCT. |
| `coal_flag` | Yes when the plant burned or generated any amount of coal | none | Type: text. values: Yes (read 2026-11-20). An empty cell: eGRID leaves the cell blank (only Yes is printed). The source's name: COALFLAG. |
| `chp_flag` | Yes when eGRID applies its combined heat and power (CHP) plant adjustment | none | Type: text. values: Yes (read 2026-11-20). An empty cell: eGRID leaves the cell blank (only Yes is printed). The source's name: CHPFLAG. |
| `capacity_factor` | The plant's capacity factor | ratio | Unit: ratio. Type: number. lowest 0.0, highest 1.37976; more than 5000 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: CAPFAC. |
| `heat_input_mmbtu` | The plant's annual heat input from combustion | MMBtu | Unit: MMBtu. Type: number. lowest 0.0, highest 172665705.425; 3232 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLHTIAN. |
| `net_generation_mwh` | The plant's annual net generation | MWh | Unit: MWh. Type: number. lowest -1034280.0, highest 31522590.0; more than 5000 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLNGENAN. |
| `nox_tons` | The plant's annual NOx emissions | short ton | Unit: short ton. Type: number. lowest 0.0, highest 12604.704; 2848 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLNOXAN. |
| `so2_tons` | The plant's annual SO2 emissions | short ton | Unit: short ton. Type: number. lowest 0.0, highest 39245.681; 2142 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLSO2AN. |
| `co2_tons` | The plant's annual CO2 emissions | short ton | Unit: short ton. Type: number. lowest 0.0, highest 18109178.3; 2851 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLCO2AN. |
| `ch4_lbs` | The plant's annual CH4 (methane) emissions | lb | Unit: lb. Type: number. lowest 0.0, highest 4148743.931; 2957 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLCH4AN. |
| `n2o_lbs` | The plant's annual N2O (nitrous oxide) emissions | lb | Unit: lb. Type: number. lowest 0.0, highest 603513.812; 2913 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLN2OAN. |
| `co2e_tons` | The plant's annual CO2 equivalent emissions | short ton | Unit: short ton. Type: number. lowest 0.0, highest 18240458.877; 3056 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLCO2EQA. |
| `hg_lbs` | The plant's annual mercury (Hg) emissions | lb | Unit: lb. Type: empty. no cell holds a value (read 2026-11-20). An empty cell: eGRID leaves every cell blank in this edition (no cell holds a value). The source's name: PLHGAN. |
| `nox_rate_lb_mwh` | The plant's annual NOx emission rate per MWh of total output | lb/MWh | Unit: lb/MWh. Type: number. lowest 0.0, highest 8500.0; 2301 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLNOXRTA. |
| `so2_rate_lb_mwh` | The plant's annual SO2 emission rate per MWh of total output | lb/MWh | Unit: lb/MWh. Type: number. lowest 0.0, highest 752.0; 1182 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLSO2RTA. |
| `co2_rate_lb_mwh` | The plant's annual CO2 emission rate per MWh of total output | lb/MWh | Unit: lb/MWh. Type: number. lowest 0.0, highest 423504.0; 2770 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLCO2RTA. |
| `co2e_rate_lb_mwh` | The plant's annual CO2 equivalent emission rate per MWh of total output | lb/MWh | Unit: lb/MWh. Type: number. lowest 0.0, highest 424893.132; 2941 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLC2ERTA. |
| `heat_rate_btu_kwh` | The plant's nominal heat rate (fuel heat per kWh generated) | Btu/kWh | Unit: Btu/kWh. Type: number. lowest -3332000.0, highest 2593000.0; 3244 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLHTRT. |
| `gen_coal_mwh` | The plant's annual net generation from coal | MWh | Unit: MWh. Type: number. lowest -7625.153, highest 15767071.0; 268 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENACL. |
| `gen_oil_mwh` | The plant's annual net generation from oil | MWh | Unit: MWh. Type: number. lowest -4977.0, highest 2550227.0; 1194 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENAOL. |
| `gen_gas_mwh` | The plant's annual net generation from gas | MWh | Unit: MWh. Type: number. lowest -27603.0, highest 19937352.0; 2218 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENAGS. |
| `gen_nuclear_mwh` | The plant's annual net generation from nuclear | MWh | Unit: MWh. Type: integer. lowest 0, highest 31522590; 55 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENANC. |
| `gen_hydro_mwh` | The plant's annual net generation from hydro | MWh | Unit: MWh. Type: number. lowest -1034280.0, highest 15749890.0; 1366 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENAHY. |
| `gen_biomass_mwh` | The plant's annual net generation from biomass | MWh | Unit: MWh. Type: number. lowest -7400.806, highest 506058.1; 615 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENABM. |
| `gen_wind_mwh` | The plant's annual net generation from wind | MWh | Unit: MWh. Type: number. lowest -10328.0, highest 3887512.0; 1297 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENAWI. |
| `gen_solar_mwh` | The plant's annual net generation from solar | MWh | Unit: MWh. Type: number. lowest -3151.0, highest 1036774.0; 4514 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENASO. |
| `gen_geothermal_mwh` | The plant's annual net generation from geothermal | MWh | Unit: MWh. Type: integer. lowest 0, highest 4499612; 64 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENAGT. |
| `gen_other_fossil_mwh` | The plant's annual net generation from other fossil fuels | MWh | Unit: MWh. Type: number. lowest -9045.315, highest 1376971.9; 151 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENAOF. |
| `gen_other_purchased_mwh` | The plant's annual net generation from other, unknown or purchased fuel | MWh | Unit: MWh. Type: number. lowest -107414.0, highest 481609.0; 344 distinct values (read 2026-11-20). An empty cell: eGRID leaves the cell blank. The source's name: PLGENAOP. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/egrid_power_plants.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
