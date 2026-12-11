# `eia_coal_distribution_quarterly`

One quarter's domestic coal shipments of 2024 along one flow (origin, destination state, consuming sector, transport mode), from EIA's Annual Coal Distribution Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the quarter at 00:00:00Z (freq P3M). |
| Span | 2024-01-01T00:00:00Z to 2024-10-01T00:00:00Z (P3M) |
| Rows | 1,207 in the staged file; 1,207 in coverage.csv; 1,207 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:47:50Z to 2026-10-23T12:47:50Z (each row's retrieved_at); header: Retrieved: 20261023T125114Z (UTC) by warehouse/connectors/eia_coal_distribution.py; the workbooks retrieved 2026-10-23T12:47:50Z, last modified 2025-10-30T13:23:20Z |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Annual Coal Distribution Report (domestic distribution by origin and destination state), https://www.eia.gov/coal/distribution/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Coal Distribution Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_coal_distribution_quarterly.md |

## Cite

U.S. Energy Information Administration (EIA). Annual Coal Distribution Report (domestic distribution by origin and destination state). Via the Energy Research Warehouse (ERW), table `eia_coal_distribution_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_coal_flow:<origin>:<destination>:<consumer type>:<mode>. Type: text. for example eia_coal_flow:alabama:alabama:coke_plant:truck, eia_coal_flow:alabama:alabama:electric_power_sector:railroad, eia_coal_flow:alabama:alabama:industrial_plants_excluding_coke:railroad; 351 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2024-01-01T00:00:00Z, 2024-04-01T00:00:00Z, 2024-07-01T00:00:00Z, 2024-10-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 70447035.0; 1185 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<destination state>, US for EIA's U.S. rows. Type: text. for example US, US-AK, US-AL; 42 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <origin> to <destination>, consumer type, mode, in EIA's words. Type: text. for example Alabama to Alabama, Coke Plant, Truck, Alabama to Alabama, Electric Power Sector, Railroad, Alabama to Alabama, Industrial Plants Excluding Coke, Railroad; 351 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:coal_distribution (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/coal/distribution/annual/xls/o_24state.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:47:50Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2025-10-30T13:23:20Z (read 2026-11-20). |
| `x_origin` | The coal-origin state or region as EIA writes it (U.S. (All States) is EIA's total level) | none | Type: text. values: Alabama, Alaska, Colorado, Illinois, Indiana, Kentucky (East), Kentucky (West), Louisiana, Maryland, Mississippi, Missouri, Montana, New Mexico, North Dakota, Ohio, Pennsylvania (Anthracite), Pennsylvania (Bituminous), Texas, U.S. (All States), Utah, Virginia, West Virginia (Northern), West Virginia (Southern), Wyoming (read 2026-11-20). An empty cell: never empty. The source's name: Origin State. |
| `x_destination` | The destination state as EIA writes it | none | Type: text. for example Alabama, Alaska, Arizona; 42 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_consumer_type` | The consuming sector as EIA writes it (electric power, industrial plants excluding coke, coke plant, commercial and institutional) | none | Type: text. values: Coke Plant, Commercial/Institutional, Electric Power Sector, Industrial Plants Excluding Coke (read 2026-11-20). An empty cell: never empty. The source's name: Consumer Type. |
| `x_mode` | The transport mode as EIA writes it (railroad, river, truck and the others) | none | Type: text. values: Railroad, River, Tidewater Piers, Tramway and Conveyor, Truck (read 2026-11-20). An empty cell: never empty. The source's name: Transportation Mode. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `shipments` | Coal shipped along the flow in the quarter, short tons | short_ton | 1,207 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_coal_distribution_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
