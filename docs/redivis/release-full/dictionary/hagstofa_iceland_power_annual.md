# `hagstofa_iceland_power_annual`

Iceland's installed capacity or generation in public power plants in one year, from Statistics Iceland's table IDN02101.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 1976 to 2019; capacity at the year's end. |
| Span | 1976-01-01T00:00:00Z to 2019-01-01T00:00:00Z (P1Y) |
| Rows | 88 in the staged file; 88 in coverage.csv; 88 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T10:14:30Z to 2026-10-24T10:14:30Z (each row's retrieved_at); header: Retrieved: 20261024T102127Z (UTC) by warehouse/connectors/hagstofa_iceland_electricity.py; IDN02101 2026-10-24T10:14:30Z (updated 2015-12-10T10:41:00Z; source: Energy Authority: Documents OS-2018-T006-01; OS-2019-T006-01 from online data repository) |
| Revisions | Rewritten whole as one snapshot by each run from one JSON-stat query; vintage is the answer's updated time. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | Statistics Iceland (Hagstofa Islands) |
| Source | Statistics Iceland (Hagstofa Islands), Table IDN02101: installed capacity and generation in public power plants, https://px.hagstofa.is/pxen/pxweb/en/Umhverfi/Umhverfi__4_orkumal__2_framleidslaognotkun/ |
| License | CC BY 4.0 (Statistics Iceland's terms of use, https://statice.is/publications/open-data-access/); credit: Statistics Iceland. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/hagstofa_iceland_power_annual.md |

## Cite

Statistics Iceland (Hagstofa Islands). Table IDN02101: installed capacity and generation in public power plants. Via the Energy Research Warehouse (ERW), table `hagstofa_iceland_power_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: hagstofa:is on every row. Type: text. values: hagstofa:is (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1976-01-01T00:00:00Z, latest 2019-01-01T00:00:00Z; 44 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 502.7, highest 19828868.0; 87 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: IS on every row. Type: text. values: IS (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The measure as Statistics Iceland names it, not a pricing node. Type: text. values: Annual generation of energy, GWh, Installed capacity at end of period, MW (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: hagstofa:IDN02101 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://px.hagstofa.is/pxen/api/v1/en/Umhverfi/4_orkumal/2_framleidslaognotkun/IDN02101.px (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T10:14:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The JSON-stat answer's updated time (UTC). Type: utc time. values: 2015-12-10T10:41:00Z (read 2026-11-20). |
| `x_table` | Statistics Iceland's table code (IDN02101) | none | Type: text. values: IDN02101 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Installed capacity of public power plants at the year's end | MW | 44 |
| `generation` | Annual generation of public power plants (the table's GWh times 1,000) | MWh | 44 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/hagstofa_iceland_power_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
