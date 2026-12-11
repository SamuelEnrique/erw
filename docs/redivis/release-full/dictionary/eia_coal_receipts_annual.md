# `eia_coal_receipts_annual`

One year's coal received at one power plant from one mine, by supplier, coal rank, contract type and transport mode, with its price and quality (Form EIA-923).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2008-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 270,547 in the staged file; 270,547 in coverage.csv; 270,547 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:39:59Z to 2026-10-23T03:39:59Z (each row's retrieved_at); header: Retrieved: 20261023T033959Z (UTC) by warehouse/connectors/eia_coal_receipts.py; 0 requests of 15 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | Btu/lb; USD/short_ton; pct; short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Coal receipts at power plants (Form EIA-923, API v2), https://www.eia.gov/coal/data/browser/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-923"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_coal_receipts_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Coal receipts at power plants (Form EIA-923, API v2). Via the Energy Research Warehouse (ERW), table `eia_coal_receipts_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_coal_receipt:<mineMSHAId>:<plantId>:<supplier>:<coalRankId>:<contractType>:<transportationMode>; rank TOT is EIA's sum of the ranks beside it. Type: text. for example eia_coal_receipt:100114:10675:ALPHA_COAL:BIT:Contract_Purchase:Tidewater_Piers, eia_coal_receipt:100114:10675:ALPHA_COAL:TOT:Contract_Purchase:Tidewater_Piers, eia_coal_receipt:100114:4143:TWENTY_MILE:BIT:Spot_Market_Purchase:Rail; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.07, highest 10141666.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: Btu/lb, USD/short_ton, pct, short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AL, US-AR; 47 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <mine> to <plant>. Type: text. for example # 1 (SIDNEY) to Indian River Generating Station, #1 (ALLIANCE COAL) to Cross, #1 (ALLIANCE COAL) to Harllee Branch; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:coal/shipments/receipts (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/coal/shipments/receipts/data/?api_key=REDACTED&frequency=annual&data%5B%5D=quantity&data%5B%5D=price&data%5B%5D=heat-content&data%5B%5D=sulfur-content&data%5B%5D=ash-content&start=2008 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:39:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_msha_id` | The mine's identifier at the Mine Safety and Health Administration (MSHA) | none | Type: integer. lowest 100114, highest 5000030; 1129 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_mine_state` | The mine's state, EIA's code | none | Type: text. for example AK, AL, AR; 28 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: mineStateId. |
| `x_mine_county` | The mine's county as EIA writes it | none | Type: text. for example Allegany, Anderson, Atascosa; 114 distinct values (read 2026-11-20). An empty cell: EIA gives no county. The source's name: mineCountyName. |
| `x_mine_basin` | The mine's coal basin as EIA writes it (Powder River Basin, Illinois Basin and the others) | none | Type: text. values: Appalachia Central, Appalachia Northern, Appalachia Southern, Illinois Basin, Other Interior, Other Western, Powder River Basin, Uinta Basin (read 2026-11-20). An empty cell: never empty. The source's name: mineBasinDescription. |
| `x_mine_type` | The mine type (surface or underground) | none | Type: text. values: Surface, Underground (read 2026-11-20). An empty cell: never empty. The source's name: mineTypeDescription. |
| `x_plant_id` | EIA's plant code of the receiving power plant, as in eia860_plants_annual | none | Type: integer. lowest 3, highest 56848; 471 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_plant_state` | The receiving plant's state | none | Type: text. for example AK, AL, AR; 47 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_supplier` | The coal supplier as EIA writes it | none | Type: text. for example 101 COAL,INC., 1081 MINE, 1202215; 1205 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_rank` | The coal rank as EIA writes it (All is EIA's sum of the ranks; leave it out of a sum over ranks) | none | Type: text. values: All, Anthracite, Bituminous, Lignite, Subbituminous, Waste Coal (read 2026-11-20). An empty cell: never empty. The source's name: coalRankDescription. |
| `x_contract_type` | The purchase type (contract, new contract, spot-market purchase) | none | Type: text. values: Contract Purchase, New Contract, Spot-Market Purchase (read 2026-11-20). An empty cell: EIA gives no contract type. |
| `x_transport_mode` | The mode the coal was carried in (rail, river, truck and the others) | none | Type: text. values: Great Lakes, Pipeline, Rail, River, Tidewater Piers, Tramway/Conveyor, Truck, Water (read 2026-11-20). An empty cell: EIA gives no transport mode. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ash_content` | Ash content of the coal, percent by weight | pct | 56,858 |
| `heat_content` | Heat content of the coal, Btu per pound | Btu/lb | 56,858 |
| `price` | Price of the coal received, USD per short ton | USD/short_ton | 43,115 |
| `quantity` | Coal received, short tons | short_ton | 56,858 |
| `sulfur_content` | Sulfur content of the coal, percent by weight | pct | 56,858 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_coal_receipts_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
