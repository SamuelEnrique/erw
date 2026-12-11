# `eia_state_generation_monthly`

One state's (or census region's, or the nation's) monthly net electricity generation from one energy source, all sectors (Form EIA-923).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2001-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 201,776 in the staged file; 201,776 in coverage.csv; 201,776 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T01:05:09Z to 2026-11-28T14:59:47Z (each row's retrieved_at); header: Retrieved: 20261128T145031Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| Units | MWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Electric Power Operational Data: net generation by state, sector and energy source (Form EIA-923, Electric Power Monthly), https://www.eia.gov/electricity/data/browser/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_state_generation_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Electric Power Operational Data: net generation by state, sector and energy source (Form EIA-923, Electric Power Monthly). Via the Energy Research Warehouse (ERW), table `eia_state_generation_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:generation:<location>:<fueltypeid>; ALL is the sum of the sources except DPV (estimated small-scale solar). Type: text. for example eia:generation:AK:ALL, eia:generation:AK:BIO, eia:generation:AK:COW; 759 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 308 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -997855.0, highest 451966701.13; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation; empty for an EIA census region. Type: text. for example US, US-AK, US-AL; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's names (location, source) are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/electric-power-operational-data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=generation&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=location&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=fueltypeid&sort%5B2%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bsectorid%5D%5B%5D=99&facets%5Bfueltypeid%5D%5B%5D=ALL&facets%5Bfueltypeid%5D%5B%5D=COW&facets%5Bfueltypeid%5D%5B%5D=PET&facets%5Bfueltypeid%5D%5B%5D=NG&facets%5Bfueltypeid%5D%5B%5D=OOG&facets%5Bfueltypeid%5D%5B%5D=NUC&facets%5Bfueltypeid%5D%5B%5D=HYC&facets%5Bfueltypeid%5D%5B%5D=HPS&facets%5Bfueltypeid%5D%5B%5D=WND&facets%5Bfueltypeid%5D%5B%5D=SUN&facets%5Bfueltypeid%5D%5B%5D=GEO&facets%5Bfueltypeid%5D%5B%5D=BIO&facets%5Bfueltypeid%5D%5B%5D=OTH&facets%5Bfueltypeid%5D%5B%5D=DPV, https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=generation&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=location&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=fueltypeid&sort%5B2%5D%5Bdirection%5D=asc&offset=10000&length=5000&facets%5Bsectorid%5D%5B%5D=99&facets%5Bfueltypeid%5D%5B%5D=ALL&facets%5Bfueltypeid%5D%5B%5D=COW&facets%5Bfueltypeid%5D%5B%5D=PET&facets%5Bfueltypeid%5D%5B%5D=NG&facets%5Bfueltypeid%5D%5B%5D=OOG&facets%5Bfueltypeid%5D%5B%5D=NUC&facets%5Bfueltypeid%5D%5B%5D=HYC&facets%5Bfueltypeid%5D%5B%5D=HPS&facets%5Bfueltypeid%5D%5B%5D=WND&facets%5Bfueltypeid%5D%5B%5D=SUN&facets%5Bfueltypeid%5D%5B%5D=GEO&facets%5Bfueltypeid%5D%5B%5D=BIO&facets%5Bfueltypeid%5D%5B%5D=OTH&facets%5Bfueltypeid%5D%5B%5D=DPV, https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=generation&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=location&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=fueltypeid&so [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-29T01:05:09Z, latest 2026-10-23T14:44:57Z; 46 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_generation` | Net electricity generation from the source, all sectors, MWh (EIA's thousand MWh times 1,000) | MWh | 201,776 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_state_generation_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
