# Session 2835 report: Latvia's electricity production by type and balance a month from 2022 (AST, Electricity Market Review raw data)

26 October 2026, from about 08:02 to 08:08 UTC, on lab-desktop (the data machine), chain 145, unattended. Precheck passed (`runs/c145/pre2835.out`). Model spend USD 0. Pulls: 3 requests of 15 (2 by the probe, 1 by the fetch); one web search.

## Read these first

- **`ast_latvia_monthly` is new:** AST's raw data workbook for its Electricity Market Review, sheet 1, "Electricity production and consumption balance in Latvia, MWh", January 2022 to September 2026. It holds:
  - production by type (hydro, fossil gas, wind, biomass, biogas, solar, battery storage) and its total;
  - the total's split between the transmission and distribution grids;
  - electricity received into and transferred from the transmission network, and the net exchange;
  - consumption.

  755 rows, 57 months. The table has been written, validated, archived and put in coverage. It is held from the live set.
- **Its licence is internal:** AST links no terms of reuse from the review page (read 1655). Session 2839's round looks for them.
- **Latvia's statistics office** is on chain 118's branch, and this table does not take its figures. AST is the grid operator.
- **Cross-check:** AST's total production against `eurostat_electricity_monthly`'s Latvian net production, over 56 months. **The median ratio is 1.0006** (10th to 90th percentile 0.9992 to 1.0212). August 2026, for one, gives 368,098 MWh here and 368,000 at Eurostat. AST's 2025 consumption, 7,201,106 MWh, is the figure its own 2025 review gives.
- **The sheet's quirks, kept as published and counted:**
  - **August and September 2025 each appear twice.** September's rows are identical. August's differ in solar, the transmission grid and the total (433,503.19 against 433,410.08 MWh). The later row is kept, and the repeats are listed in the run log.
  - **The four balances hold in 222 of 228 cases.** In March and April 2026 the net exchange disagrees with received less transferred by 198,718 and 219,991 MWh, and with production against consumption by the same. July 2026 is off by 1,251 MWh, and March 2026's types by 2 MWh.
  - The two grid columns carry a leading en dash, which the connector drops in code (written as `chr(0x2013)`, never as the character).
  - The last column, the share of consumption covered by local generation, is not written: it is computed from the rows written.

## The requests

| n | What | Outcome |
|---|---|---|
| 1 | www.ast.lv's robots file | 200, Drupal's paths closed, not the files |
| 2 | the Electricity Market Review page (probe) | 200, the raw data link |
| 3 | `Market overview - for download.xlsx` (fetch, 8.4 MB, last modified 20 October 2026) | 200 |

Reads recorded: 1654 and 1655.

## Decisions made without you

- **A month given twice keeps the sheet's later row,** the repeat counted.
- **Licence internal** until AST's terms are read.
- **Only sheet 1 taken.** The other sheets (prices in EUR, interconnection loads, guarantees of origin, balancing) are left. The Baltic balance repeats ENTSO-E's figures.

## For Samuel's ruling

- None new.

## Files

- New:
  - `warehouse/connectors/ast_latvia.py`
  - `tests/test_session2835.py` (4 tests, passing)
  - this report
- Changed:
  - the table's registration and holds;
  - the license record (reads 1654 and 1655) and `docs/licenses.md`;
  - coverage, sources, the archive manifest and the release v1 records.
- On the data machine only:
  - `runs/c145/s2835/`, `runs/license_reads/s2835/`;
  - `warehouse/raw/ast_latvia/`.
