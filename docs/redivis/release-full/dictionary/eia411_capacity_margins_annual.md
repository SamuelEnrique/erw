# `eia411_capacity_margins_annual`

One NERC assessment area's value of one supply and demand measure (peak load, net internal demand, capacity resources, capacity margin) for one summer or winter season, actual or projected.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the peak period's first day: summer 1 June; winter 1 October of the season's first year (EIA's winter runs October to May); freq P1Y. |
| Span | 1990-06-01T00:00:00Z to 2027-10-01T00:00:00Z (P1Y) |
| Rows | 2,924 in the staged file; 2,924 in coverage.csv; 2,924 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T06:13:11Z to 2026-10-23T06:13:11Z (each row's retrieved_at); header: Retrieved: 20261023T071256Z (UTC) by warehouse/connectors/eia411.py |
| Revisions | Rewritten whole as one snapshot of the program's last release (November 2016: actual to 2016, projected to 2027); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; pct |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-411, Coordinated Bulk Power Supply and Demand Program Report, https://www.eia.gov/electricity/data/eia411/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-411"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia411.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-411, Coordinated Bulk Power Supply and Demand Program Report. Via the Energy Research Warehouse (ERW), table `eia411_capacity_margins_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia411:<assessment area as EIA names it>. Type: text. values: eia411:balance_of_eastern_region, eia411:contiguous_u_s, eia411:ecar, eia411:frcc, eia411:maac, eia411:main, eia411:mapp, eia411:miso, eia411:mro, eia411:npcc, eia411:pjm, eia411:rfc, eia411:serc, eia411:spp, eia411:tre, eia411:wecc (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-06-01T00:00:00Z, latest 2027-10-01T00:00:00Z; 76 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.670876063958871, highest 1051249.1665787257; 2639 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, whatever the area. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The assessment area as EIA names it, with its interconnection, not a pricing node. Type: text. values: Balance of Eastern Region (Eastern Interconnection), Contiguous U.S. (All Grids), Contiguous U.S. (All Interconnections), ECAR (Eastern Interconnection), FRCC (Eastern Interconnection), MAAC (Eastern Interconnection), MAIN (Eastern Interconnection), MAPP (Eastern Interconnection), MISO (Eastern Interconnection), MRO (Eastern Interconnection), NPCC (Eastern Interconnection), PJM (Eastern Interconnection), RFC (Eastern Interconnection), SERC (Eastern Interconnection), SPP (Eastern Interconnection), TRE (ERCOT), WECC (Western Interconnection) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia411 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia411/xls/peak_load_2016.xls, https://www.eia.gov/electricity/data/eia411/xls/summer_capacity_2016.xls, https://www.eia.gov/electricity/data/eia411/xls/winter_capacity_2016.xls (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T06:13:11Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_projected` | actual, or projected (EIA's E years) | none | Type: text. values: actual, projected (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `summer_capacity_margin` | Summer capacity margin, percent of capacity resources (EIA's rough calculation before 2015, NERC's from 2015) | pct | 415 |
| `summer_capacity_resources` | Summer capacity resources | MW | 415 |
| `summer_net_internal_demand` | Summer net internal demand | MW | 415 |
| `summer_peak_load` | Summer peak load | MW | 415 |
| `winter_capacity_margin` | Winter capacity margin, percent of capacity resources (EIA's rough calculation before 2015, NERC's from 2015) | pct | 283 |
| `winter_capacity_resources` | Winter capacity resources | MW | 283 |
| `winter_net_internal_demand` | Winter net internal demand | MW | 283 |
| `winter_peak_load` | Winter peak load | MW | 415 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia411_capacity_margins_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
