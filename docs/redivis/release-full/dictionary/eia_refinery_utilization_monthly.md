# `eia_refinery_utilization_monthly`

One month's refinery gross input, capacity (operable, operating, idle) or utilization in the U.S., a PADD or a refining district.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1985-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 36,672 in the staged file; 36,672 in coverage.csv; 36,672 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T07:33:40Z to 2026-10-24T07:34:07Z (each row's retrieved_at); header: Retrieved: 20261024T074655Z (UTC) by warehouse/connectors/eia_refinery_utilization.py; 0 requests of 12 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl/d; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, refinery utilization and capacity (API v2), https://api.eia.gov/v2/petroleum/pnp/unc/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_refinery_utilization_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, refinery utilization and capacity (API v2). Via the Energy Research Warehouse (ERW), table `eia_refinery_utilization_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_refinery_utilization:<EIA series id>. Type: text. for example eia_refinery_utilization:MGIRI2A2, eia_refinery_utilization:MGIRI2B2, eia_refinery_utilization:MGIRI2C2; 80 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1985-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 499 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 18976.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl/d, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the PADDs and districts included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description. Type: text. for example Appalachian No. 1 Refinery District Gross Inputs to Refineries (Thousand Barrels Per Day), Appalachian No. 1 Refining District Idle Crude Oil Distillation Capacity (Thousand Barrels per Day), Appalachian No. 1 Refining District Operable Crude Oil Distillation Capacity (Thousand Barrels per Calendar Day); 80 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pnp/unc (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pnp/unc/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=YIY&facets%5Bprocess%5D%5B%5D=YRL&facets%5Bprocess%5D%5B%5D=YRO&facets%5Bprocess%5D%5B%5D=YRI&facets%5Bprocess%5D%5B%5D=YUP&start=1985-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T07:33:40Z, 2026-10-24T07:33:44Z, 2026-10-24T07:33:48Z, 2026-10-24T07:33:52Z, 2026-10-24T07:33:56Z, 2026-10-24T07:34:00Z, 2026-10-24T07:34:04Z, 2026-10-24T07:34:07Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gross_input` | Gross input to refineries, thousand barrels a day | kbbl/d | 7,984 |
| `idle_capacity` | Idle crude distillation capacity, thousand barrels a day (no row where operable equals operating capacity: nil, not unknown) | kbbl/d | 4,736 |
| `operable_capacity` | Operable crude distillation capacity, thousand barrels a day | kbbl/d | 7,984 |
| `operating_capacity` | Operating crude distillation capacity, thousand barrels a day | kbbl/d | 7,984 |
| `utilization` | Utilization of operable capacity, a ratio (EIA's percent divided by 100; above 1 where gross input exceeds operable capacity) | ratio | 7,984 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_refinery_utilization_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
