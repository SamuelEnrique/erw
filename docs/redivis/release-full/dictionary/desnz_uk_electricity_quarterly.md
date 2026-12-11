# `desnz_uk_electricity_quarterly`

The UK's electricity generated or supplied by one kind of generator (major power producers, other generators, all) from one fuel in one quarter, 1998 to 2026 (Energy Trends table 5.1).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the quarter's first day at 00:00:00Z; freq P3M. |
| Span | 1998-01-01T00:00:00Z to 2026-04-01T00:00:00Z (P3M) |
| Rows | 7,862 in the staged file; 7,862 in coverage.csv; 7,862 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:35:36Z to 2026-10-24T00:35:36Z (each row's retrieved_at); header: Retrieved: 20261024T003727Z (UTC) by warehouse/connectors/desnz_energy_trends.py; the workbook retrieved 2026-10-24T00:35:36Z, last modified 2026-09-28T13:38:33Z |
| Revisions | Merged by (entity, variable, ts_utc), a later issue replacing the rows it revises and keeping the rest; vintage is the workbook's last-modified time; a quarter DESNZ marks provisional carries x_provisional yes. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Energy Trends section 5: electricity, table ET 5.1 (fuel used in generation and electricity supplied), https://www.gov.uk/government/statistics/electricity-section-5-energy-trends |
| License | public. Contains public sector information licensed under the Open Government Licence v3.0 (https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_electricity_quarterly.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Energy Trends section 5: electricity, table ET 5.1 (fuel used in generation and electricity supplied). Via the Energy Research Warehouse (ERW), table `desnz_uk_electricity_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_et51:<generator type>:<fuel>. Type: text. for example desnz_et51:all_generating_companies:battery_storage, desnz_et51:all_generating_companies:bioenergy, desnz_et51:all_generating_companies:coal; 43 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1998-01-01T00:00:00Z, latest 2026-04-01T00:00:00Z; 114 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -4853100.0, highest 112158100.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The generator type and fuel in DESNZ's words, not a pricing node. Type: text. for example All generating companies, Battery storage, All generating companies, Bioenergy, All generating companies, Coal; 45 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:energy_trends_5_1 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6aba6dd9a9c3d267bcccefb0/ET_5.1_SEP_26.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:35:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-09-28T13:38:33Z (read 2026-11-20). |
| `x_generator_type` | The kind of generating company: Major power producers, Other generators or All generating companies | none | Type: text. values: All generating companies, Major power producers, Other generators (read 2026-11-20). An empty cell: never empty. |
| `x_fuel` | The fuel or source as DESNZ writes it (Coal, Gas, Nuclear, Offshore wind, Net imports and the others, totals included) | none | Type: text. values: Battery storage, Bioenergy, Coal, Gas, Hydro (natural flow), Net imports, Nuclear, Offshore wind, Oil, Onshore wind, Other fuels, Pumped storage, Pumped storage (net supply), Shoreline wave / tidal, Solar, Total all generating companies, Total major power producers, Total other generators, Total wind (read 2026-11-20). An empty cell: never empty. |
| `x_provisional` | yes for a quarter DESNZ marks provisional (revised in a later issue), else no | none | Type: text. values: no, yes (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generated` | Electricity generated in the quarter (table 5.1b), MWh (DESNZ's TWh times 1,000,000) | MWh | 3,829 |
| `supplied` | Electricity supplied in the quarter (table 5.1c), MWh; pumped storage's is its net supply and net imports appear only here | MWh | 4,033 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_electricity_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
