# `eia_nuclear_outages_generator_daily`

One nuclear reactor's day of capacity, capacity on outage, or share on outage, EIA's estimate from the NRC's daily power reactor status reports.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day at 00:00:00Z (freq P1D), a date. |
| Span | 2007-01-01T00:00:00Z to 2026-12-11T00:00:00Z (P1D) |
| Rows | 2,155,656 in the staged file; 2,153,661 in coverage.csv; 2,155,656 in the Redivis draft |
| Checked | draft = file; file 2,155,656 rows against coverage 2,153,661 (coverage's run 2026-12-05T18:52:23Z, to 2026-12-04T00:00:00Z; the file's run 2026-12-11T18:26:12Z, to 2026-12-11T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-21T22:33:55Z to 2026-12-11T18:26:12Z (each row's retrieved_at); header: Retrieved: 20261211T182612Z (UTC) by warehouse/connectors/eia_nuclear_outages_generator.py; 1 requests of 98 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Status of U.S. Nuclear Outages, by reactor (API v2, daily), https://www.eia.gov/nuclear/outages/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Status of U.S. Nuclear Outages"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_nuclear_outages.md |

## Cite

U.S. Energy Information Administration (EIA). Status of U.S. Nuclear Outages, by reactor (API v2, daily). Via the Energy Research Warehouse (ERW), table `eia_nuclear_outages_generator_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_nuclear_outages_gen:<facility>:<generator>, EIA's plant and reactor ids. Type: text. for example eia_nuclear_outages_gen:1060:1, eia_nuclear_outages_gen:1590:1, eia_nuclear_outages_gen:1715:1; 107 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2007-01-01T00:00:00Z, latest 2026-11-19T00:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1463.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The plant's name and the reactor. Type: text. for example Arkansas Nuclear One, reactor 1, Arkansas Nuclear One, reactor 2, Beaver Valley, reactor 1; 107 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:nuclear-outages/generator-nuclear-outages (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2007-01-01&end=2014-12-31, https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2015-01-01, https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2026-10-22, https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2026-11-13, https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2026-11-14, https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2026-11-17, https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2026-11-18, https://api.eia.gov/v2/nuclear-outages/generator-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2026-11-19 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T22:33:55Z, 2026-11-12T16:41:37Z, 2026-11-13T18:16:36Z, 2026-11-16T18:52:20Z, 2026-11-17T17:43:12Z, 2026-11-18T17:50:44Z, 2026-11-19T17:51:46Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | The reactor's generating capacity, MW | MW | 718,552 |
| `outage` | The reactor's capacity on outage that day, MW | MW | 718,552 |
| `outage_share` | Share of the reactor's capacity on outage, a ratio (EIA's percent divided by 100) | ratio | 718,552 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_nuclear_outages_generator_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
