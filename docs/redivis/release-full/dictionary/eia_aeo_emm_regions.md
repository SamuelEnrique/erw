# `eia_aeo_emm_regions`

One series of EIA's Annual Energy Outlook 2026 Table 54 (electric power projections) for one Electricity Market Module region or the U.S., case cb2026, for one projected year.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the projected year at 00:00:00Z (freq P1Y). |
| Span | 2025-01-01T00:00:00Z to 2050-01-01T00:00:00Z (P1Y) |
| Rows | 75,712 in the staged file; 75,712 in coverage.csv; 75,712 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:17:25Z to 2026-10-23T08:17:25Z (each row's retrieved_at); header: Retrieved: 20261023T081725Z (UTC) by warehouse/connectors/eia_aeo_regions.py; 0 requests of 17 |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; TBtu; USD/MMBtu; USD/kWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Annual Energy Outlook (API v2, Table 54 by EMM region), https://www.eia.gov/outlooks/aeo/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Energy Outlook 2026"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_aeo_emm_regions.md |

## Cite

U.S. Energy Information Administration (EIA). Annual Energy Outlook (API v2, Table 54 by EMM region). Via the Energy Research Warehouse (ERW), table `eia_aeo_emm_regions`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_aeo_2026_emm:<regionId>:<seriesId>; regionId 5-1 to 5-25 an EMM region, 5-0 the United States. Type: text. for example eia_aeo_2026_emm:5-0:cap_NA_elep_NA_NA_NA_NA_gw, eia_aeo_2026_emm:5-0:cap_NA_elep_NA_cl_NA_NA_gw, eia_aeo_2026_emm:5-0:cap_NA_elep_NA_cmc_NA_NA_gw; 2912 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-01-01T00:00:00Z, latest 2050-01-01T00:00:00Z; 26 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -22434444.0, highest 6272780762.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, TBtu, USD/MMBtu, USD/kWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US for 5-0; empty for a region (it spans states). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <region>: <series name>. Type: text. for example Florida Reliability Coordinating Council: Electricity : Electric Power Sector : Capacity : Coal, Florida Reliability Coordinating Council: Electricity : Electric Power Sector : Capacity : Combined Cycle, Florida Reliability Coordinating Council: Electricity : Electric Power Sector : Capacity : Combustion Turbine/Diesel; 2600 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:aeo_regions (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=62&facets%5Bscenario%5D%5B%5D=cb2026 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:17:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_scenario` | EIA's code of the AEO case (cb2026 on every row) | none | Type: text. values: cb2026 (read 2026-11-20). An empty cell: never empty. The source's name: scenario. |
| `x_scenario_name` | EIA's name of the case (Counterfactual Baseline case) | none | Type: text. values: Counterfactual Baseline case (read 2026-11-20). An empty cell: never empty. The source's name: scenarioDescription. |
| `x_history` | EIA's flag saying whether the year is history or projection (every row here is PROJECTION) | none | Type: text. values: PROJECTION (read 2026-11-20). An empty cell: never empty. The source's name: history. |
| `x_region` | EIA's Electricity Market Module region identifier (5-1 to 5-25, or 5-0 for the United States) | none | Type: text. for example 5-0, 5-1, 5-10; 26 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: regionId. |
| `x_region_name` | EIA's name of the region | none | Type: text. for example Florida Reliability Coordinating Council, Midcontinent / Central, Midcontinent / East; 26 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: regionName. |
| `x_dollar_year` | The dollars a price is in: 2025 for the AEO's real 2025 dollars, or nominal | none | Type: text. values: 2025, nominal (read 2026-11-20). An empty cell: Not a price (a quantity row). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `value` | The Table 54 series the entity names: capacity in MW, generation in MWh, energy in TBtu (quads times 1,000), or a price in USD per kWh or USD per MMBtu; the unit column says which. A total and its parts overlap | MW | 35,152 |
| `value` | The Table 54 series the entity names: capacity in MW, generation in MWh, energy in TBtu (quads times 1,000), or a price in USD per kWh or USD per MMBtu; the unit column says which. A total and its parts overlap | MWh | 21,632 |
| `value` | The Table 54 series the entity names: capacity in MW, generation in MWh, energy in TBtu (quads times 1,000), or a price in USD per kWh or USD per MMBtu; the unit column says which. A total and its parts overlap | TBtu | 2,704 |
| `value` | The Table 54 series the entity names: capacity in MW, generation in MWh, energy in TBtu (quads times 1,000), or a price in USD per kWh or USD per MMBtu; the unit column says which. A total and its parts overlap | USD/MMBtu | 5,408 |
| `value` | The Table 54 series the entity names: capacity in MW, generation in MWh, energy in TBtu (quads times 1,000), or a price in USD per kWh or USD per MMBtu; the unit column says which. A total and its parts overlap | USD/kWh | 10,816 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_aeo_emm_regions.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
