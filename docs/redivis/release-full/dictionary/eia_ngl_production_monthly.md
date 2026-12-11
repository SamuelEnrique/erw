# `eia_ngl_production_monthly`

One month's natural gas plant field production of one natural gas liquid in the U.S., a PADD or a refining district, in the month or per day.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1973-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 110,896 in the staged file; 110,896 in coverage.csv; 110,896 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T06:55:02Z to 2026-10-22T06:55:02Z (each row's retrieved_at); header: Retrieved: 20261022T065502Z (UTC) by warehouse/connectors/eia_ngl_production.py; 0 requests of 18 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl; kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, natural gas plant field production (API v2), https://www.eia.gov/dnav/pet/pet_pnp_gp_dc_nus_mbbl_m.htm |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_ngl_production_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, natural gas plant field production (API v2). Via the Energy Research Warehouse (ERW), table `eia_ngl_production_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_ngl_production:<EIA series id>. Type: text. for example eia_ngl_production:MLPFP2A1, eia_ngl_production:MLPFP2A2, eia_ngl_production:MLPFP2B1; 284 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1973-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 643 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -3528.0, highest 247591.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl, kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the PADDs and districts included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name (the product and area). Type: text. for example East Coast (PADD 1) Field Production of Condensate and Scrubber Oil (Thousand Barrels per Day), East Coast (PADD 1) Field Production of Condensate and Scrubber Oil (Thousand Barrels), East Coast (PADD 1) Field Production of Ethane (Thousand Barrels per Day); 283 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pnp/gp (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pnp/gp/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=FPF&start=1973-01&end=2014-12, https://api.eia.gov/v2/petroleum/pnp/gp/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=FPF&start=2015-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T06:55:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `field_production` | Natural gas plant field production of the liquid in the month, thousand barrels | kbbl | 55,400 |
| `field_production_per_day` | Natural gas plant field production of the liquid, thousand barrels a day | kbbl/d | 55,496 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_ngl_production_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
