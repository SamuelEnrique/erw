# `eia_refinery_weekly`

One week's refinery input of one product, operable capacity or utilization in the U.S. or a PADD, from EIA's Weekly Petroleum Status Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is EIA's week-ending date at 00:00:00Z (freq P1W), as in eia_petroleum_supply_weekly. |
| Span | 2010-01-01T00:00:00Z to 2026-10-16T00:00:00Z (P1W) |
| Rows | 50,753 in the staged file; 50,753 in coverage.csv; 50,753 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T21:48:04Z to 2026-10-21T21:48:04Z (each row's retrieved_at); header: Retrieved: 20261021T214804Z (UTC) by warehouse/connectors/eia_refinery_weekly.py; 0 requests of 19 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl/d; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Weekly Petroleum Status Report, refinery inputs and utilization (API v2), https://www.eia.gov/petroleum/supply/weekly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Weekly Petroleum Status Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_refinery_weekly.md |

## Cite

U.S. Energy Information Administration (EIA). Weekly Petroleum Status Report, refinery inputs and utilization (API v2). Via the Energy Research Warehouse (ERW), table `eia_refinery_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_refinery:<EIA series id>. Type: text. for example eia_refinery:WBCRI_NUS_2, eia_refinery:WBCRI_R10_2, eia_refinery:WBCRI_R20_2; 59 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2026-10-16T00:00:00Z; 877 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2844.0, highest 18976.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl/d, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the PADDs included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example East Coast (PADD 1) Gross Inputs into Refineries (Thousand Barrels per Day), East Coast (PADD 1) Operable Crude Oil Distillation Capacity (Thousand Barrels per Calendar Day), East Coast (PADD 1) Percent Utilization of Refinery Operable Capacity; 59 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pnp/wiup (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pnp/wiup/data/?api_key=REDACTED&frequency=weekly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=YIR&facets%5Bprocess%5D%5B%5D=YIY&facets%5Bprocess%5D%5B%5D=YRL&facets%5Bprocess%5D%5B%5D=YUP&start=2010-01-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T21:48:04Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_input` | Refinery and blender net input of the product (YIR), thousand barrels a day | kbbl/d | 30,802 |
| `operable_capacity` | Operable refinery capacity (YRL), thousand barrels a day | kbbl/d | 5,152 |
| `refinery_net_input` | Refinery net input of the product (YIY), thousand barrels a day | kbbl/d | 10,524 |
| `utilization` | Utilization of operable capacity (YUP), a ratio (EIA's percent divided by 100) | ratio | 4,275 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_refinery_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
