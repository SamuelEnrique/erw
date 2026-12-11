# `grid_network_nodes`

One balancing authority's value of one measure of the grid network, over the last week held or, for the seven ISO authorities, in the latest hour held.

| | |
|---|---|
| Shape | series (grid family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | interchange_volume_mwh: ts_utc is the first hour of the 168-hour window (freq PT168H); demand_mw and intensity_generation: ts_utc is the start of the latest hour held, UTC (freq PT1H). |
| Span | 2026-12-03T00:00:00Z to 2026-12-09T23:00:00Z (PT168H;PT1H) |
| Rows | 84 in the staged file; 84 in coverage.csv; 84 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-11T14:51:25Z to 2026-12-11T14:51:25Z (each row's retrieved_at); header: Retrieved: 20261211T145125Z (UTC) by warehouse/derived/grid_network.py |
| Revisions | A rolling snapshot, rewritten whole by each build of the builder; vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW; MWh; kgCO2/MWh |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, The grid network (warehouse/derived/grid_network.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network.md |

## Cite

Energy Research Warehouse (ERW), derived. The grid network (warehouse/derived/grid_network.py). Via the Energy Research Warehouse (ERW), table `grid_network_nodes`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<code>, one per balancing authority in the window; EIA's regions and country totals are left out. Type: text. for example eia930:AECI, eia930:AESO, eia930:AVA; 70 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-11-08T00:00:00Z, 2026-11-12T23:00:00Z, 2026-11-15T23:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1266462.0; 83 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, kgCO2/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT168H, PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:grid_network (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-15T14:59:29Z, 2026-11-16T14:37:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Type: text. for example aeci, aeso, ava; 70 distinct values (read 2026-11-20). |
| `x_name` | The authority's name as EIA writes it | none | Type: text. for example Alberta Electric System Operator, Alcoa Power Generating, Inc. - Yadkin Division, Arizona Public Service Company; 70 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_iso` | The ISO the authority is, where it is one of the seven (CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP) | none | Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP (read 2026-11-20). An empty cell: The authority is not one of the seven ISOs. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_mw` | Demand in the latest hour held (the seven ISO authorities only) | MW | 7 |
| `intensity_generation` | Carbon intensity of generation in the latest hour held, kg of CO2 per MWh (the seven ISO authorities only) | kgCO2/MWh | 7 |
| `interchange_volume_mwh` | The sum over the window of the absolute hourly flow on every link of the authority | MWh | 70 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/grid_network_nodes.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
