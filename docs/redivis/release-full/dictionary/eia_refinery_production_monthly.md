# `eia_refinery_production_monthly`

One month's refinery and blender net production of one product in the U.S., a PADD or a refining district, in the month or per day.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2005-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 326,819 in the staged file; 326,819 in coverage.csv; 326,819 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T06:49:09Z to 2026-10-22T06:49:09Z (each row's retrieved_at); header: Retrieved: 20261022T064909Z (UTC) by warehouse/connectors/eia_refinery_production.py; 0 requests of 37 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl; kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, refinery and blender net production (API v2), https://www.eia.gov/dnav/pet/pet_pnp_refp_dc_nus_mbbl_m.htm |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_refinery_production_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, refinery and blender net production (API v2). Via the Energy Research Warehouse (ERW), table `eia_refinery_production_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_refinery_production:<EIA series id>. Type: text. for example eia_refinery_production:MAPRP2A1, eia_refinery_production:MAPRP2A2, eia_refinery_production:MAPRP2B1; 1488 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2005-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 259 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -37521.0, highest 670493.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl, kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the PADDs and districts included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name (the product and area). Type: text. for example East Coast (PADD 1) Refinery and Blender Net Production of Asphalt and Road Oil (Thousand Barrels per Day), East Coast (PADD 1) Refinery and Blender Net Production of Asphalt and Road Oil (Thousand Barrels), East Coast (PADD 1) Refinery and Blender Net Production of Aviation Gasoline (Thousand Barrels per Day); 1488 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pnp/refp (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pnp/refp/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=YPR&start=2005-01&end=2014-12, https://api.eia.gov/v2/petroleum/pnp/refp/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=YPR&start=2015-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T06:49:09Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_production` | Refinery and blender net production of the product in the month, thousand barrels | kbbl | 163,451 |
| `net_production_per_day` | Refinery and blender net production of the product, thousand barrels a day | kbbl/d | 163,368 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_refinery_production_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
