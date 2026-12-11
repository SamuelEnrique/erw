# `nlr_atb_electricity_costs`

One technology case's value of one cost or performance measure (capital cost, O&M, fuel, capacity factor, LCOE) for one projection year, from the 2025 Electricity Annual Technology Baseline of the National Laboratory of the Rockies (formerly NREL).

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the projection year's 1 January at 00:00:00Z; freq P1Y; 2023 to 2060. |
| Span | 2023-01-01T00:00:00Z to 2060-01-01T00:00:00Z (P1Y) |
| Rows | 95,000 in the staged file; 95,000 in coverage.csv; 95,000 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T17:03:29Z to 2026-10-21T17:03:29Z (each row's retrieved_at); header: Retrieved: 20261021T183100Z (UTC) by warehouse/connectors/nlr_atb_costs.py |
| Revisions | Rewritten whole as one snapshot by each run from the ATB's parquet file; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh; USD/kW; USD/kW-year; ratio |
| Publishers | National Laboratory of the Rockies (NLR, formerly NREL) |
| Source | National Laboratory of the Rockies (NLR, formerly NREL), Electricity Annual Technology Baseline (ATB), flat file, https://atb.nrel.gov/electricity/ |
| License | public with credit (NLR data terms; cite "NLR (formerly NREL), 2025 Electricity Annual Technology Baseline"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nlr_atb_electricity_costs.md |

## Cite

National Laboratory of the Rockies (NLR, formerly NREL). Electricity Annual Technology Baseline (ATB), flat file. Via the Energy Research Warehouse (ERW), table `nlr_atb_electricity_costs`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: nlr_atb_2025:<technology>:<detail>:<scenario>, lower case. Type: text. for example nlr_atb_2025:biopower:dedicated:biopower:utility:advanced, nlr_atb_2025:biopower:dedicated:biopower:utility:conservative, nlr_atb_2025:biopower:dedicated:biopower:utility:moderate; 547 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-01-01T00:00:00Z, latest 2060-01-01T00:00:00Z; 38 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.1169815322192364, highest 24600.93062840958; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, USD/kW, USD/kW-year, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The ATB's display name, not a pricing node. Type: text. for example Biopower - Dedicated, CSP - Class 2, CSP - Class 3; 183 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nlr:atb_electricity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://oedi-data-lake.s3.amazonaws.com/ATB/electricity/parquet/2025/v1.0.0/ATBe.parquet (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T17:03:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The parquet file's Last-Modified (UTC). Type: utc time. values: 2026-09-01T22:22:25Z (read 2026-11-20). |
| `x_technology` | The ATB's technology (UtilityPV, LandbasedWind, NaturalGas_FE, Utility-Scale Battery Storage and others) | none | Type: text. values: Biopower, CSP, Coal_FE, Coal_Retrofits, CommPV, Commercial Battery Storage, DistributedWind, Geothermal, Hydropower, LandbasedWind, NaturalGas_FE, NaturalGas_Retrofits, Nuclear, OffShoreWind, Pumped Storage Hydropower, ResPV, Residential Battery Storage, Utility-Scale Battery Storage, Utility-Scale PV-Plus-Battery, UtilityPV (read 2026-11-20). An empty cell: never empty. The source's name: technology. |
| `x_techdetail` | The ATB's technology detail (a class, a duration, a configuration) | none | Type: text. for example 10Hr Battery Storage, 1Hr Battery Storage, 2Hr Battery Storage; 124 distinct values (read 2026-11-20). An empty cell: The ATB gives no detail. The source's name: techdetail. |
| `x_techdetail2` | The ATB's second technology detail (a carbon capture share, a technology name) | none | Type: text. for example 90%-CCS, 95%-CCS, 99%-CCS; 59 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: techdetail2. |
| `x_resourcedetail` | The ATB's resource detail (a resource class) | none | Type: text. for example Class1, Class10, Class11; 39 distinct values (read 2026-11-20). An empty cell: The ATB gives no resource detail. The source's name: resourcedetail. |
| `x_scale` | The ATB's scale: Utility, Commercial or Residential | none | Type: text. values: Commercial, Residential, Utility (read 2026-11-20). An empty cell: never empty. The source's name: scale. |
| `x_scenario` | The ATB's scenario: Advanced, Moderate or Conservative | none | Type: text. values: Advanced, Conservative, Moderate (read 2026-11-20). An empty cell: never empty. The source's name: scenario. |
| `x_display_name` | The ATB's display name of the technology case | none | Type: text. for example Biopower - Dedicated, CSP - Class 2, CSP - Class 3; 183 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: display_name. |
| `x_default` | The ATB's default field, as published (1 or 0): whether the row's technology is the default technology or a subgroup technology (openEDI's ATB documentation; 1 read as the default, 0 as a subgroup) | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. The source's name: default. |
| `x_maturity` | The ATB's maturity field, as published (Y or N): whether the technology is mature or nascent (openEDI's ATB documentation; Y read as mature, N as nascent) | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: maturity. |
| `x_case` | The ATB's cost case: R&D (no tax credits), the default view | none | Type: text. values: R&D (read 2026-11-20). An empty cell: never empty. |
| `x_crp_years` | The cost recovery period, years (30, the default view) | year | Unit: year. Type: integer. values: 30 (read 2026-11-20). An empty cell: never empty. |
| `x_dollar_year` | The dollar year of the costs (2023) | none | Type: integer. values: 2023 (read 2026-11-20). An empty cell: never empty. |
| `x_atb_version` | The ATB edition and version (2025 v1.0.0) | none | Type: text. values: 2025 v1.0.0 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_factor` | Capacity factor | ratio | 14,496 |
| `capex` | Capital expenditure, USD per kW (2023 dollars) | USD/kW | 19,844 |
| `fixed_om` | Fixed operation and maintenance cost, USD per kW-year | USD/kW-year | 20,528 |
| `fuel` | Fuel cost, USD per MWh | USD/MWh | 393 |
| `lcoe` | Levelized cost of energy, USD per MWh (R&D case, 30-year cost recovery period) | USD/MWh | 14,496 |
| `occ` | Overnight capital cost, USD per kW | USD/kW | 19,844 |
| `variable_om` | Variable operation and maintenance cost, USD per MWh | USD/MWh | 5,399 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nlr_atb_electricity_costs.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
