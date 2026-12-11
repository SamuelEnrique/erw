# `eia_nuclear_outages_facility_daily`

One nuclear plant's day of capacity, capacity on outage, or share on outage, EIA's estimate from the NRC's daily power reactor status reports.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day at 00:00:00Z (freq P1D), a date. |
| Span | 2007-01-01T00:00:00Z to 2026-10-21T00:00:00Z (P1D) |
| Rows | 1,312,872 in the staged file; 1,312,872 in coverage.csv; 1,312,872 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T20:54:58Z to 2026-10-21T20:54:58Z (each row's retrieved_at); header: Retrieved: 20261021T205458Z (UTC) by warehouse/connectors/eia_nuclear_outages_facility.py; 0 requests of 98 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; ratio |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Status of U.S. Nuclear Outages, by plant (API v2, daily), https://www.eia.gov/nuclear/outages/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Status of U.S. Nuclear Outages"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_nuclear_outages.md |

## Cite

U.S. Energy Information Administration (EIA). Status of U.S. Nuclear Outages, by plant (API v2, daily). Via the Energy Research Warehouse (ERW), table `eia_nuclear_outages_facility_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_nuclear_outages:<facility>, EIA's plant id. Type: text. for example eia_nuclear_outages:1060, eia_nuclear_outages:1590, eia_nuclear_outages:1715; 66 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2007-01-01T00:00:00Z, latest 2026-10-21T00:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 4530.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The plant's name. Type: text. for example Arkansas Nuclear One, Beaver Valley, Braidwood Generation Station; 66 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:nuclear-outages/facility-nuclear-outages (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/nuclear-outages/facility-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2007-01-01&end=2014-12-31, https://api.eia.gov/v2/nuclear-outages/facility-nuclear-outages/data/?api_key=REDACTED&frequency=daily&data%5B%5D=capacity&data%5B%5D=outage&data%5B%5D=percentOutage&start=2015-01-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T20:54:58Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | The plant's nuclear generating capacity, MW | MW | 437,624 |
| `outage` | The plant's capacity on outage that day, MW | MW | 437,624 |
| `outage_share` | Share of the plant's capacity on outage, a ratio (EIA's percent divided by 100) | ratio | 437,624 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_nuclear_outages_facility_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
