# `lbnl_wind_capacity_factors`

One land-based wind plant's capacity factor in calendar year 2025, from Berkeley Lab's Land-Based Wind Energy Technology Data Update, 2026 Edition.

| | |
|---|---|
| Shape | series (lbnl family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2025-01-01 (the calendar year, not an instant); freq P1Y. |
| Span | 2025-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 1,210 in the staged file; 1,210 in coverage.csv; 1,210 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:30:19Z to 2026-10-23T08:30:19Z (each row's retrieved_at); header: Retrieved: 20261023T112431Z (UTC) by warehouse/connectors/lbnl_wind_capacity_factors.py; the data file retrieved 2026-10-23T08:30:19Z |
| Revisions | Rewritten whole by each run from the data file lbnl_ppa_prices.py saves; one edition. vintage is the data file's time (UTC). |
| Staged from | this machine's warehouse/output |
| Units | ratio |
| Publishers | Berkeley Lab |
| Source | Lawrence Berkeley National Laboratory (Berkeley Lab), Land-Based Wind Energy Technology Data Update (Capacity Factor in 2025 by COD), https://eta-publications.lbl.gov/publications/land-based-wind-energy-technology-0 |
| License | CC BY 4.0, as the data file's copyright notice states; cite Berkeley Lab and the report. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast.md |

## Cite

Lawrence Berkeley National Laboratory (Berkeley Lab). Land-Based Wind Energy Technology Data Update (Capacity Factor in 2025 by COD). Via the Energy Research Warehouse (ERW), table `lbnl_wind_capacity_factors`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: lbnl_wind:<EIA plant code>. Type: text. for example lbnl_wind:10823, lbnl_wind:1172, lbnl_wind:1998; 1210 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0374804850277611, highest 0.624374864100891; 1200 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA plant <code>, not a pricing node: LBNL names no project. Type: text. for example EIA plant 10823, EIA plant 1172, EIA plant 1998; 1210 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: lbnl:wind_capacity_factors (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-08/data_file_land-based_wind_energy_technology_update_2026_edition_public_0.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:30:19Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data file's time, UTC. Type: utc time. values: 2026-08-31T00:14:36Z (read 2026-11-20). |
| `x_cod` | LBNL's commercial operation year or period of the plant (1998-99, 2000-01 and the years after) | none | Type: text. values: 1998-99, 2000-01, 2002-03, 2004-05, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 (read 2026-11-20). An empty cell: never empty. |
| `x_repower` | Whether the plant was repowered: partial repower or full repower | none | Type: text. values: full repower, partial repower (read 2026-11-20). An empty cell: Not repowered. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_factor` | The plant's capacity factor in calendar year 2025, a fraction (ratio) | ratio | 1,210 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/lbnl_wind_capacity_factors.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
