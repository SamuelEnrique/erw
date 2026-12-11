# `eia_padd_rail_barge_movements_monthly`

One month's movement of crude oil or a petroleum product into one PADD from another, by rail or by tanker and barge.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1986-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 120,742 in the staged file; 120,742 in coverage.csv; 120,742 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T03:50:28Z to 2026-10-22T03:50:28Z (each row's retrieved_at); header: Retrieved: 20261022T035028Z (UTC) by warehouse/connectors/eia_padd_movements.py; 0 requests of 20 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, movements by tanker and barge between PADDs (API v2), https://www.eia.gov/petroleum/supply/monthly/; U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, receipts by rail between PADDs (API v2), https://www.eia.gov/petroleum/supply/monthly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_padd_rail_barge_movements_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, movements by tanker and barge between PADDs (API v2); Petroleum Supply Monthly, receipts by rail between PADDs (API v2). Via the Energy Research Warehouse (ERW), table `eia_padd_rail_barge_movements_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_padd_movements:<EIA series id>; EIA's area pair is <receiving>-<origin>. Type: text. for example eia_padd_movements:ESM_EPC0_RAIL_R10-R20_MBBL, eia_padd_movements:ESM_EPC0_RAIL_R10-R30_MBBL, eia_padd_movements:ESM_EPC0_RAIL_R10-R40_MBBL; 689 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1986-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 487 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 36053.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name (receiving area, area of origin, product). Type: text. for example Central Atlantic (PADD 1B) Movements by Tanker and Barge from Gulf Coast (PADD III) of Motor Gasoline Blending Components, RBOB (Thousand Barrels), Central Atlantic (PADD 1B) Movements by Tanker and Barge from Gulf Coast (PADD III) of Motor Gasoline, Finished, Conventional, Ed55 and Lower (Thousand Barrels), Central Atlantic (PADD 1B) Receipts by Tanker and Barge from Gulf Coast (PADD 3) of Asphalt and Road Oil (Thousand Barrels); 689 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/move/rail, eia:petroleum/move/tb (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/move/rail/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&start=2010-01, https://api.eia.gov/v2/petroleum/move/tb/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&start=1986-01&end=2009-12, https://api.eia.gov/v2/petroleum/move/tb/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&start=2010-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T03:50:28Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `rail_receipts` | Receipts by rail in the receiving area from the area of origin, thousand barrels in the month | kbbl | 20,406 |
| `tanker_barge_receipts` | Movements by tanker and barge into the receiving area from the area of origin, thousand barrels in the month | kbbl | 100,336 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_padd_rail_barge_movements_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
