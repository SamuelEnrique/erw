# `eia_aeo_electricity`

One series of EIA's Annual Energy Outlook 2026 electricity Tables 8 and 9 (capacity, generation or a price), in one case (scenario), for one projected year.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the projected year at 00:00:00Z (freq P1Y). |
| Span | 2025-01-01T00:00:00Z to 2050-01-01T00:00:00Z (P1Y) |
| Rows | 34,034 in the staged file; 34,034 in coverage.csv; 34,034 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T18:31:12Z to 2026-10-21T18:31:12Z (each row's retrieved_at); header: Retrieved: 20261021T183105Z (UTC) by warehouse/connectors/eia_aeo.py; 24 requests of 40 |
| Revisions | Rewritten whole by each run (write_snapshot); the release is in the entity id, vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD/kWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Annual Energy Outlook (API v2, Tables 8 and 9), https://www.eia.gov/outlooks/aeo/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Energy Outlook 2026"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_aeo_electricity.md |

## Cite

U.S. Energy Information Administration (EIA). Annual Energy Outlook (API v2, Tables 8 and 9). Via the Energy Research Warehouse (ERW), table `eia_aeo_electricity`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_aeo_2026:<seriesId>:<case>. Type: text. for example eia_aeo_2026:cap_NA_elep_NA_cuc_NA_usa_gw:altelec, eia_aeo_2026:cap_NA_elep_NA_cuc_NA_usa_gw:alttrnp, eia_aeo_2026:cap_NA_elep_NA_cuc_NA_usa_gw:cb2026; 1309 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-01-01T00:00:00Z, latest 2050-01-01T00:00:00Z; 26 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -43447357.0, highest 6775515137.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD/kWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series. Type: text. for example Electricity : Direct Use, Electricity : Electric Power Sector : Combined Heat and Power : Coal, Electricity : Electric Power Sector : Combined Heat and Power : Natural Gas; 111 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:aeo (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=altelec&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=alttrnp&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=cb2026&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=electrnp&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=highZTC&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=higheldmd&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=highogs&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=hm2026&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=lm2026&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=lowZTC&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=8&facets%5Bscenario%5D%5B%5D=lowogs&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=9&facets%5Bscenario%5D%5B%5D=altelec&length=50 [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T18:31:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the release is in the entity id. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_table` | The AEO table the series is read from (8 or 9) | none | Type: integer. values: 8, 9 (read 2026-11-20). An empty cell: never empty. The source's name: tableId. |
| `x_scenario` | EIA's code of the AEO case (scenario) the projection belongs to | none | Type: text. values: altelec, alttrnp, cb2026, electrnp, highZTC, higheldmd, highogs, hm2026, lm2026, lowZTC, lowogs (read 2026-11-20). An empty cell: never empty. The source's name: scenario. |
| `x_scenario_name` | EIA's name of the case | none | Type: text. values: Alternative Electricity, Alternative Electricity and Transportation, Alternative Transportation, Counterfactual Baseline case, High Economic Growth, High Electricity Demand, High Oil and Gas Supply, High Zero-Carbon Technology Cost, Low Economic Growth, Low Oil and Gas Supply, Low Zero-Carbon Technology Cost (read 2026-11-20). An empty cell: never empty. The source's name: scenarioDescription. |
| `x_history` | EIA's flag saying whether the year is history or projection (every row here is PROJECTION) | none | Type: text. values: PROJECTION (read 2026-11-20). An empty cell: never empty. The source's name: history. |
| `x_region` | EIA's region identifier of the series (0-0, the United States, on every row) | none | Type: text. values: 0-0 (read 2026-11-20). An empty cell: never empty. The source's name: regionId. |
| `x_dollar_year` | The dollars a price is in: 2025 for the AEO's real 2025 dollars, or nominal | none | Type: text. values: 2025, nominal (read 2026-11-20). An empty cell: Not a price (a capacity or a generation row). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `value` | The AEO series the entity names: capacity in MW (EIA's GW times 1,000), generation in MWh (EIA's billion kWh) or a price in USD per kWh (cents times 0.01); the unit column says which | MW | 17,160 |
| `value` | The AEO series the entity names: capacity in MW (EIA's GW times 1,000), generation in MWh (EIA's billion kWh) or a price in USD per kWh (cents times 0.01); the unit column says which | MWh | 12,298 |
| `value` | The AEO series the entity names: capacity in MW (EIA's GW times 1,000), generation in MWh (EIA's billion kWh) or a price in USD per kWh (cents times 0.01); the unit column says which | USD/kWh | 4,576 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_aeo_electricity.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
