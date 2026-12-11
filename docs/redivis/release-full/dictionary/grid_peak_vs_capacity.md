# `grid_peak_vs_capacity`

One ISO grid's value of one measure setting its peak demand of the last whole year against the net summer capacity of its balancing authority's generators.

| | |
|---|---|
| Shape | series (grid family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the peak's year at 00:00:00Z (freq P1Y); x_at is the peak hour's start, UTC. |
| Span | 2025-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 56 in the staged file; 56 in coverage.csv; 56 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T08:07:02Z to 2026-10-21T08:07:02Z (each row's retrieved_at); header: Retrieved: 20261022T094659Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rewritten whole by each run of the builder (a snapshot); vintage is not filled, and x_vintage holds the month of the EIA-860M list read. |
| Staged from | this machine's warehouse/output |
| Units | MW; pct; ratio |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Each grid's peak demand against its balancing authority's generators' net summer capacity (docs/methods/grid_peak_vs_capacity.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_peak_vs_capacity.md |
| License | public (works of the U.S. government; cite "U.S. Energy Information Administration, Forms EIA-930 and EIA-860M"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_peak_vs_capacity.md |

## Cite

Energy Research Warehouse (ERW), derived. Each grid's peak demand against its balancing authority's generators' net summer capacity (docs/methods/grid_peak_vs_capacity.md). Via the Energy Research Warehouse (ERW), table `grid_peak_vs_capacity`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: grid_peak_vs_capacity:<grid> (caiso, ercot, isone, miso, nyiso, pjm, spp). Type: text. values: grid_peak_vs_capacity:caiso, grid_peak_vs_capacity:ercot, grid_peak_vs_capacity:isone, grid_peak_vs_capacity:miso, grid_peak_vs_capacity:nyiso, grid_peak_vs_capacity:pjm, grid_peak_vs_capacity:spp (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.4857, highest 213259.4; 56 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, pct, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The grid's name in capitals (CAISO, ERCOT, ISONE, MISO, NYISO, PJM, SPP), not a pricing node. Type: text. values: CAISO, ERCOT, ISONE, MISO, NYISO, PJM, SPP (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:grid_peak_vs_capacity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_peak_vs_capacity.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T08:07:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_at` | The start of the peak hour, UTC | none | Type: utc time. values: 2025-06-23T21:00:00Z, 2025-06-24T22:00:00Z, 2025-07-24T20:00:00Z, 2025-07-29T21:00:00Z, 2025-08-18T22:00:00Z, 2025-08-22T01:00:00Z (read 2026-11-20). An empty cell: Empty on every row but peak_demand_mw. |
| `x_vintage` | The month of the EIA-860M generator list read (YYYY-MM) | none | Type: text. values: 2026-08 (read 2026-11-20). An empty cell: never empty. |
| `x_states` | The states the grid's generators stand in, two-letter codes joined by semicolons | none | Type: text. values: AR;CO;IA;KS;LA;MN;MO;MT;ND;NE;NM;OK;SD;TX, AR;IA;IL;IN;KY;LA;MI;MN;MO;MS;MT;ND;SD;TX;WI, AZ;CA;NM;NV, CT;MA;ME;NH;NY;RI;VT, DC;DE;IL;IN;KY;MD;MI;MN;NC;NJ;OH;PA;TN;VA;WV, NJ;NY, OK;TX (read 2026-11-20). An empty cell: never empty. |
| `x_split_states` | The states with more than 1 percent of their capacity in another balancing authority, joined by semicolons | none | Type: text. values: AR;CO;IA;LA;MN;MO;MT;ND;NM;OK;SD;TX, AR;IA;IL;IN;KY;LA;MI;MO;MS;MT;ND;SD;TX, AZ;CA;NM;NV, IL;IN;KY;MI;MN;NC;NJ;TN, ME;NY, NJ, OK;TX (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_mw` | Net summer capacity of the generators in the EIA-860M list that began operating by the end of the peak's year | MW | 7 |
| `capacity_mw_listed` | Net summer capacity of every operating generator in the list (its month in x_vintage) | MW | 7 |
| `capacity_over_peak_pct` | capacity_mw less peak_demand_mw, as a percent of peak_demand_mw | pct | 7 |
| `capacity_solar_mw` | The solar part of capacity_mw (energy source SUN) | MW | 7 |
| `capacity_storage_mw` | The storage part of capacity_mw (energy source MWH) | MW | 7 |
| `capacity_wind_mw` | The wind part of capacity_mw (energy source WND) | MW | 7 |
| `peak_demand_mw` | The year's peak hour of demand, from eia930_demand_growth (x_at its start) | MW | 7 |
| `peak_to_capacity` | peak_demand_mw over capacity_mw, a ratio (not a planner's reserve margin) | ratio | 7 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/grid_peak_vs_capacity.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
