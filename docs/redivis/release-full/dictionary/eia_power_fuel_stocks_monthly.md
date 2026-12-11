# `eia_power_fuel_stocks_monthly`

One location's month-end stocks of coal, petroleum liquids or petroleum coke at power plants, in the electric power sector or all sectors (Form EIA-923).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); a month-end stock. |
| Span | 2008-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 48,702 in the staged file; 48,702 in coverage.csv; 48,702 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T10:05:29Z to 2026-10-23T10:05:29Z (each row's retrieved_at); header: Retrieved: 20261023T100529Z (UTC) by warehouse/connectors/eia_power_fuel_stocks.py; 0 requests of 14 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl; short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Electric power operational data: fuel stocks (Form EIA-923, API v2), https://www.eia.gov/electricity/data/browser/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-923"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_power_fuel_stocks_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Electric power operational data: fuel stocks (Form EIA-923, API v2). Via the Energy Research Warehouse (ERW), table `eia_power_fuel_stocks_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_power_stocks:<location>:<sector 98 electric power or 99 all sectors>:<fuel COL, PEL or PC>. Type: text. for example eia_power_stocks:AK:98:COL, eia_power_stocks:AK:98:PEL, eia_power_stocks:AK:99:COL; 320 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2008-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 223 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 206828446.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl, short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation; empty for a census region. Type: text. for example US, US-AK, US-AL; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's names (location, sector, fuel). Type: text. for example Alabama, All Sectors, coal, excluding waste coal, Alabama, All Sectors, petroleum coke, Alabama, All Sectors, petroleum liquids; 320 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/electric-power-operational-data:stocks (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=stocks&start=2008-01&facets%5Bfueltypeid%5D%5B%5D=COL&facets%5Bfueltypeid%5D%5B%5D=PEL&facets%5Bfueltypeid%5D%5B%5D=PC&facets%5Bsectorid%5D%5B%5D=98&facets%5Bsectorid%5D%5B%5D=99 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T10:05:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `stocks` | Fuel stocks at power plants at the month's end: short tons for coal (excluding waste coal) and petroleum coke (EIA's thousand short tons times 1,000), thousand barrels for petroleum liquids; the unit column says which | kbbl | 26,154 |
| `stocks` | Fuel stocks at power plants at the month's end: short tons for coal (excluding waste coal) and petroleum coke (EIA's thousand short tons times 1,000), thousand barrels for petroleum liquids; the unit column says which | short_ton | 22,548 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_power_fuel_stocks_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
