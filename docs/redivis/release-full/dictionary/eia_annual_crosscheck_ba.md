# `eia_annual_crosscheck_ba`

One balancing authority's (or the Lower 48's) year of EIA-930's hourly net generation summed, set against EIA-923's annual figure, with the gap and the hours counted.

| | |
|---|---|
| Shape | series (eia family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y); EIA-930's hours are summed by their UTC start. |
| Span | 2023-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 144 in the staged file; 144 in coverage.csv; 144 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-19T23:00:42Z to 2026-10-19T23:00:42Z (each row's retrieved_at); header: Retrieved: 20261019T230042Z (UTC) by warehouse/derived/eia_annual_crosscheck.py |
| Revisions | Rewritten whole by each run of the builder (the file is deleted, then written); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Cross-check of EIA-930's hourly sums against EIA-923's annual net generation by balancing authority (session 323), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_annual_crosscheck.md |
| License | public (derived from EIA's public-domain data). Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_annual_crosscheck.md |

## Cite

Energy Research Warehouse (ERW), derived. Cross-check of EIA-930's hourly sums against EIA-923's annual net generation by balancing authority (session 323). Via the Energy Research Warehouse (ERW), table `eia_annual_crosscheck_ba`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA>, eia930:US48 for the Lower 48. Type: text. values: eia930:CISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:NYIS, eia930:PJM, eia930:SWPP, eia930:US48 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -214127374.999, highest 4494650070.999; 104 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:eia_annual_crosscheck_ba (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_annual_crosscheck.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-19T23:00:42Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_reason` | The likely reason for the gap, by the ERW's rule (within 2 percent, missing hours, or the likely cause by the gap's sign); hypotheses, not EIA's statements | none | Type: text. values: likely: EIA-930 higher because the BA meters generation from plants EIA-923 codes to another balancing authority (dynamic schedules, pseudo-ties), or EIA-930's own reporting, likely: EIA-930 higher because the BA meters generation from plants EIA-923 codes to another balancing authority (dynamic schedules, pseudo-ties), or EIA-930's own reporting (EIA-930 also lacks 1 of the year's 8784 hours), likely: EIA-930 lower because it counts what the balancing authority meters, while EIA-923 counts each plant's own net generation, industrial self-generation consumed on site among it; or plants coded to the BA are scheduled into a neighbour, likely: EIA-930 lower because it counts what the balancing authority meters, while EIA-923 counts each plant's own net generation, industrial self-generation consumed on site among it; or plants coded to the BA are scheduled into a neighbour (EIA-930 also lacks 2 of the year's 8760 hours), likely: EIA-930 lower because it counts what the balancing authority meters, while EIA-923 counts each plant's own net generation, industrial self-generation consumed on site among it; or plants coded to the BA are scheduled into a neighbour (EIA-930 also lacks 23 of the year's 8760 hours), likely: EIA-930 lower because it counts what the balancing authority meters, while EIA-923 counts each plant's own net generation, industrial self-generation consumed on site among it; or plants coded to the BA are scheduled into a neighbour (EIA-930 also lacks 24 of the year's 8784 hours), likely: EIA-930 lower because it counts what the balancing authority meters, while EIA-923 counts each plant's own net generation, industrial self-generation consumed on site among it; or plants coded to the BA are scheduled into a neighbour (EIA-930 also lacks 48 of the year's 8760 hours), likely: EIA-930 lower because it counts what the balancing authority meters, while EIA-923 counts each plant's own net generation, industrial self-generation consumed [...] |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `eia923_net_generation_mwh` | EIA-923's annual net generation of the plants coded to the authority, storage included, MWh | MWh | 24 |
| `eia930_hours` | The hours EIA-930 reported in the year | count | 24 |
| `eia930_net_generation_mwh` | The year's sum of EIA-930's hourly net generation for the authority, MWh | MWh | 24 |
| `expected_hours` | The hours in the year | count | 24 |
| `gap_mwh` | EIA-930's sum less EIA-923's, MWh | MWh | 24 |
| `gap_pct` | The gap as a percent of EIA-923's figure | pct | 24 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_annual_crosscheck_ba.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
