# `eia_primary_energy_monthly`

One month's U.S. primary energy production, trade, stock change or consumption, in all or of one source, from EIA's Monthly Energy Review (Tables 1.1 to 1.3).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1973-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 15,204 in the staged file; 15,204 in coverage.csv; 15,204 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:28:53Z to 2026-11-25T14:54:44Z (each row's retrieved_at); header: Retrieved: 20261125T145028Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261125T160125Z-github (2026-11-25T16:01:25Z) |
| Units | TBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Monthly Energy Review, tables 1.1 to 1.3 (primary energy: eia_primary_energy_monthly) and 2.3 and 2.4 (commercial and industrial energy consumption: eia_sector_energy_consumption_monthly), https://www.eia.gov/totalenergy/data/monthly/ |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_primary_energy_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Monthly Energy Review, tables 1.1 to 1.3 (primary energy: eia_primary_energy_monthly) and 2.3 and 2.4 (commercial and industrial energy consumption: eia_sector_energy_consumption_monthly). Via the Energy Research Warehouse (ERW), table `eia_primary_energy_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<Monthly Energy Review series id (MSN)>. Type: text. values: eia:BMPRBUS, eia:BMTCBUS, eia:CLPRBUS, eia:CLTCBUS, eia:FFPRBUS, eia:FFTCBUS, eia:GETCBUS, eia:HVTCBUS, eia:NGPRBUS, eia:NLPRBUS, eia:NNTCBUS, eia:NUETBUS, eia:PAPRBUS, eia:PMTCBUS, eia:REPRBUS, eia:RETCBUS, eia:SOTCBUS, eia:TEAJBUS, eia:TEEXBUS, eia:TEIMBUS, eia:TENIBUS, eia:TEPRBUS, eia:TETCBUS, eia:WYTCBUS (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1973-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 643 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1586.161, highest 9521.649; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:total-energy (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/total-energy/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=msn&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bmsn%5D%5B%5D=FFPRBUS&facets%5Bmsn%5D%5B%5D=REPRBUS&facets%5Bmsn%5D%5B%5D=TEPRBUS&facets%5Bmsn%5D%5B%5D=CLPRBUS&facets%5Bmsn%5D%5B%5D=NGPRBUS&facets%5Bmsn%5D%5B%5D=PAPRBUS&facets%5Bmsn%5D%5B%5D=NLPRBUS&facets%5Bmsn%5D%5B%5D=BMPRBUS&facets%5Bmsn%5D%5B%5D=TEIMBUS&facets%5Bmsn%5D%5B%5D=TEEXBUS&facets%5Bmsn%5D%5B%5D=TENIBUS&facets%5Bmsn%5D%5B%5D=TEAJBUS&facets%5Bmsn%5D%5B%5D=FFTCBUS&facets%5Bmsn%5D%5B%5D=RETCBUS&facets%5Bmsn%5D%5B%5D=TETCBUS&facets%5Bmsn%5D%5B%5D=CLTCBUS&facets%5Bmsn%5D%5B%5D=NNTCBUS&facets%5Bmsn%5D%5B%5D=PMTCBUS&facets%5Bmsn%5D%5B%5D=BMTCBUS&facets%5Bmsn%5D%5B%5D=NUETBUS&facets%5Bmsn%5D%5B%5D=HVTCBUS&facets%5Bmsn%5D%5B%5D=GETCBUS&facets%5Bmsn%5D%5B%5D=SOTCBUS&facets%5Bmsn%5D%5B%5D=WYTCBUS, https://api.eia.gov/v2/total-energy/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=msn&sort%5B1%5D%5Bdirection%5D=asc&offset=10000&length=5000&facets%5Bmsn%5D%5B%5D=FFPRBUS&facets%5Bmsn%5D%5B%5D=REPRBUS&facets%5Bmsn%5D%5B%5D=TEPRBUS&facets%5Bmsn%5D%5B%5D=CLPRBUS&facets%5Bmsn%5D%5B%5D=NGPRBUS&facets%5Bmsn%5D%5B%5D=PAPRBUS&facets%5Bmsn%5D%5B%5D=NLPRBUS&facets%5Bmsn%5D%5B%5D=BMPRBUS&facets%5Bmsn%5D%5B%5D=TEIMBUS&facets%5Bmsn%5D%5B%5D=TEEXBUS&facets%5Bmsn%5D%5B%5D=TENIBUS&facets%5Bmsn%5D%5B%5D=TEAJBUS&facets%5Bmsn%5D%5B%5D=FFTCBUS&facets%5Bmsn%5D%5B%5D=RETCBUS&facets%5Bmsn%5D%5B%5D=TETCBUS&facets%5Bmsn%5D%5B%5D=CLTCBUS&facets%5Bmsn%5D%5B%5D=NNTCBUS&facets%5Bmsn%5D%5B%5D=PMTCBUS&facets%5Bmsn%5D%5B%5D=BMTCBUS&facets%5Bmsn%5D%5B%5D=NUETBUS&facets%5Bmsn%5D%5B%5D=HVTCBUS&facets%5Bmsn%5D%5B%5D=GETCBUS&facets%5Bmsn%5D%5B%5D=SOTCBUS&facets%5Bmsn%5D%5B%5D=WYTCBUS, https://api.eia.gov/v2/total-energy/data/?api_key=REDA [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:28:53Z, 2026-10-23T12:28:54Z, 2026-10-23T12:28:55Z, 2026-10-30T14:45:15Z, 2026-10-30T14:45:23Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Primary energy consumption of the source, trillion Btu | TBtu | 4,508 |
| `consumption_production` | Nuclear, hydro, geothermal, solar or wind energy, which EIA gives as one series for both production and consumption, trillion Btu | TBtu | 2,968 |
| `exports` | Primary energy exports (TEEXBUS), trillion Btu | TBtu | 644 |
| `imports` | Primary energy imports (TEIMBUS), trillion Btu | TBtu | 644 |
| `net_imports` | Primary energy net imports (TENIBUS), trillion Btu | TBtu | 644 |
| `production` | Primary energy production of the source, trillion Btu | TBtu | 5,152 |
| `stock_change_and_other` | Primary energy stock change and other (TEAJBUS), trillion Btu | TBtu | 644 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_primary_energy_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
