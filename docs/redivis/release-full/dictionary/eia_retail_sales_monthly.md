# `eia_retail_sales_monthly`

One state's (or census division's, or the nation's) monthly retail sales of electricity, or number of customers, in one sector (Form EIA-861M).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2001-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 229,691 in the staged file; 229,691 in coverage.csv; 229,691 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T01:02:35Z to 2026-11-28T14:56:12Z (each row's retrieved_at); header: Retrieved: 20261128T145031Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| Units | MWh; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Electric Power Monthly: retail sales of electricity and number of customers by state and sector (Form EIA-861M), https://www.eia.gov/electricity/data/eia861m/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_retail_sales_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Electric Power Monthly: retail sales of electricity and number of customers by state and sector (Form EIA-861M). Via the Energy Research Warehouse (ERW), table `eia_retail_sales_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:retail_sales:<stateid>:<sectorid> or eia:customers:<stateid>:<sectorid>; sectors RES, COM, IND, TRA, OTH (EIA's older series), ALL. Type: text. for example eia:customers:AK:ALL, eia:customers:AK:COM, eia:customers:AK:IND; 744 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 308 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 415228509.23; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation; empty for an EIA census division. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's names (state, sector) are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/retail-sales (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://api.eia.gov/v2/electricity/retail-sales/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=customers&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=stateid&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=sectorid&sort%5B2%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/electricity/retail-sales/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=customers&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=stateid&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=sectorid&sort%5B2%5D%5Bdirection%5D=asc&offset=10000&length=5000, https://api.eia.gov/v2/electricity/retail-sales/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=customers&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=stateid&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=sectorid&sort%5B2%5D%5Bdirection%5D=asc&offset=100000&length=5000; 46 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-29T01:02:35Z, latest 2026-10-23T14:42:03Z; 52 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `customers` | Number of retail electricity customers in the sector, EIA's count as published (0 before January 2008) | count | 114,765 |
| `retail_sales` | Electricity sold to retail customers in the sector in the month, MWh (EIA's million kWh times 1,000) | MWh | 114,926 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_retail_sales_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
