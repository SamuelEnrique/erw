# `msha_coal_production_quarterly`

One coal mine's production, employee hours or average employees in one calendar quarter, its subunits summed, from MSHA's Quarterly Mine Employment and Production.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the calendar quarter's first day at 00:00:00Z; freq P3M; from 2010. |
| Span | 2010-01-01T00:00:00Z to 2026-04-01T00:00:00Z (P3M) |
| Rows | 294,323 in the staged file; 294,323 in coverage.csv; 294,323 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T19:29:38Z to 2026-10-23T19:29:38Z (each row's retrieved_at); header: Retrieved: 20261023T193441Z (UTC) by warehouse/connectors/msha_mines.py |
| Revisions | Rewritten whole as one snapshot by each run from MSHA's file (the newest quarters grow as operators report); vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | count; short_ton |
| Publishers | U.S. Department of Labor, Mine Safety and Health Administration (MSHA) |
| Source | U.S. Department of Labor, Mine Safety and Health Administration (MSHA), Open Government Data: Mines; Quarterly Mine Employment and Production, https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp |
| License | public (a work of the U.S. Department of Labor; cite "Mine Safety and Health Administration, Open Government Data"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/msha_coal_mines.md |

## Cite

U.S. Department of Labor, Mine Safety and Health Administration (MSHA). Open Government Data: Mines; Quarterly Mine Employment and Production. Via the Energy Research Warehouse (ERW), table `msha_coal_production_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: msha_mine:<MINE_ID>. Type: text. for example msha_mine:0100328, msha_mine:0100329, msha_mine:0100347; 3378 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2026-04-01T00:00:00Z; 66 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 0, highest 31354008; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 27 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The mine's name (the last a quarter's rows give), not a pricing node. Type: text. for example # 1 Refuse, # 2, # 4; 3130 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: msha:open_government_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://arlweb.msha.gov/OpenGovernmentData/DataSets/MinesProdQuarterly.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T19:29:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-10-23T11:58:32Z (read 2026-11-20). |
| `x_subunits` | The mine's subunits reported in the quarter and summed | count | Unit: count. Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: never empty. |
| `x_production_blank` | The subunits whose production MSHA leaves empty in the quarter (the others are summed) | count | Unit: count. Type: integer. values: 0, 1, 2, 3 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `average_employees` | The subunits' average employees in the quarter, summed | count | 98,108 |
| `coal_production` | Coal produced in the quarter (MSHA's tons, short tons) | short_ton | 98,107 |
| `employee_hours` | The hours the operator reports its employees worked in the quarter | count | 98,108 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/msha_coal_production_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
