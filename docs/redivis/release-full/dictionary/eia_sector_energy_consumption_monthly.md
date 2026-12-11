# `eia_sector_energy_consumption_monthly`

One month's U.S. energy consumption of one source by the industrial or commercial sector, from EIA's Monthly Energy Review (Tables 2.3 and 2.4).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1973-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 9,016 in the staged file; 9,016 in coverage.csv; 9,016 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-27T08:12:18Z to 2026-11-28T14:56:37Z (each row's retrieved_at); header: Retrieved: 20261128T145031Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261128T160737Z-github (2026-11-28T16:07:37Z) |
| Units | TBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Monthly Energy Review, tables 1.1 to 1.3 (primary energy: eia_primary_energy_monthly) and 2.3 and 2.4 (commercial and industrial energy consumption: eia_sector_energy_consumption_monthly), https://www.eia.gov/totalenergy/data/monthly/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_sector_energy_consumption_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Monthly Energy Review, tables 1.1 to 1.3 (primary energy: eia_primary_energy_monthly) and 2.3 and 2.4 (commercial and industrial energy consumption: eia_sector_energy_consumption_monthly). Via the Energy Research Warehouse (ERW), table `eia_sector_energy_consumption_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<Monthly Energy Review series id (MSN)>, for example CLICBUS coal consumed by the industrial sector. Type: text. values: eia:CLICBUS, eia:ESCCBUS, eia:ESICBUS, eia:LOICBUS, eia:NNCCBUS, eia:NNICBUS, eia:PACCBUS, eia:PAICBUS, eia:RECCBUS, eia:REICBUS, eia:TECCBUS, eia:TEICBUS, eia:TNCCBUS, eia:TNICBUS (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1973-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 643 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.515, highest 3019.085; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:total-energy (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/total-energy/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=msn&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bmsn%5D%5B%5D=TEICBUS&facets%5Bmsn%5D%5B%5D=TNICBUS&facets%5Bmsn%5D%5B%5D=ESICBUS&facets%5Bmsn%5D%5B%5D=LOICBUS&facets%5Bmsn%5D%5B%5D=NNICBUS&facets%5Bmsn%5D%5B%5D=PAICBUS&facets%5Bmsn%5D%5B%5D=CLICBUS&facets%5Bmsn%5D%5B%5D=REICBUS&facets%5Bmsn%5D%5B%5D=TECCBUS&facets%5Bmsn%5D%5B%5D=TNCCBUS&facets%5Bmsn%5D%5B%5D=ESCCBUS&facets%5Bmsn%5D%5B%5D=NNCCBUS&facets%5Bmsn%5D%5B%5D=PACCBUS&facets%5Bmsn%5D%5B%5D=RECCBUS, https://api.eia.gov/v2/total-energy/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=msn&sort%5B1%5D%5Bdirection%5D=asc&offset=5000&length=5000&facets%5Bmsn%5D%5B%5D=TEICBUS&facets%5Bmsn%5D%5B%5D=TNICBUS&facets%5Bmsn%5D%5B%5D=ESICBUS&facets%5Bmsn%5D%5B%5D=LOICBUS&facets%5Bmsn%5D%5B%5D=NNICBUS&facets%5Bmsn%5D%5B%5D=PAICBUS&facets%5Bmsn%5D%5B%5D=CLICBUS&facets%5Bmsn%5D%5B%5D=REICBUS&facets%5Bmsn%5D%5B%5D=TECCBUS&facets%5Bmsn%5D%5B%5D=TNCCBUS&facets%5Bmsn%5D%5B%5D=ESCCBUS&facets%5Bmsn%5D%5B%5D=NNCCBUS&facets%5Bmsn%5D%5B%5D=PACCBUS&facets%5Bmsn%5D%5B%5D=RECCBUS (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-27T08:12:18Z, 2026-09-27T08:12:25Z, 2026-09-30T19:27:13Z, 2026-10-30T14:48:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `energy_consumption` | Energy consumed by the sector from the source the series names, trillion Btu as EIA publishes it | TBtu | 9,016 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_sector_energy_consumption_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
