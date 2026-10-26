# Session 2834 report: queue file 146 written first; Slovakia's gross electricity production and consumption a year, 1983 to 2019 (SEPS)

26 October 2026, from about 07:56 to 08:04 UTC, on lab-desktop (the data machine), chain 145, unattended. Precheck passed first (`runs/c145/pre2834.out`). Model spend USD 0. Pulls: 3 requests of 15 (2 by the probe, 1 by the fetch); one web search.

## Read these first

- **Queue file 146 first:**
  - `queue/next/146-day-16-december-data-mepso-cges-kostt-ost.md` (sessions 2848 to 2861) was written from file 145 by `runs/c145/write_146.py`, made by exact replacements from chain 144's writer (`runs/c145/make_write_146.py`). It keeps the rules word for word.
  - 146 was the next free number, and 2848 to 2861 were free on main and on every branch.
  - **Its sources are the Western Balkans' transmission system operators:** North Macedonia's MEPSO, Montenegro's CGES, Kosovo's KOSTT and Albania's OST. None is in the record, the queue or the unlanded chains' branches.
  - Pushed to main alone as `f192ff34`; snapshots `c145-q146w-before` and `c145-q146w-after` show **0 differences**.
- **Chain 145's worktree:** `erw-c145` on `wip/2834-2847-data`, from main at `f192ff34`.
- **Test 205's bound** is raised by 40 for this chain's reads, from 1652.
- **`seps_slovakia_annual` is new:** SEPS's workbook "Brutto výroba a spotreba elektriny Slovenska /GWh/", Slovakia's gross electricity production, consumption and exchange balance (import positive), a year, 1983 to 2019.
  - 111 rows, in MWh.
  - The table has been written, validated, archived and put in coverage. It is held from the live set.
- **Its licence is internal:** SEPS links no terms of reuse from the page (read 1653). Session 2839's round looks for them.
- **Why this file and not later years:** SEPS last modified the workbook on 7 April 2020 and the page offers no later one. Its yearbooks (PDFs, 2024 and 2025 among them) carry the later years. The daily and 15-minute data sit behind SEPS's interactive application (Damas, dae.sepsas.sk), which was not asked.
- **Figures:**
  - 1983: production 19,594 GWh, consumption 24,706, imports 5,112.
  - Slovakia became a net exporter in 1999 (43 GWh) and stayed one to 2006 (4,156 GWh in 2002), then imported again.
  - 2019: production 28,610 GWh, consumption 30,309, imports 1,700.
- **The check:** consumption less production equals the balance in all 37 years.
- **Cross-check** against `eurostat_electricity_production_annual` (Slovakia, gross total): SEPS over Eurostat is 0.921 in 1990, 0.991 in 2000, 0.995 in 2010 and 1.006 in 2019.
- **The workbook's English title has a typo** ("Elekctricity"); the connector's check reads past it.

## The requests

| n | What | Outcome |
|---|---|---|
| 1 | www.sepsas.sk's robots file | 200, `/media/` open |
| 2 | the yearly operational data page (probe) | 200 |
| 3 | `vyroba-spotreba-1983-2019.xlsx` (fetch) | 200, last modified 7 April 2020 |

Reads recorded: 1652 and 1653.

## Decisions made without you

- **The yearly workbook taken, ending at 2019,** rather than the interactive application or the PDF yearbooks.
- **Licence internal** until SEPS's terms are read.

## For Samuel's ruling

- None new.

## Files

- New:
  - `warehouse/connectors/seps_slovakia.py`
  - `tests/test_session2834.py` (4 tests, passing)
  - this report
- Changed:
  - `tests/test_session205.py` (the bound);
  - the table's registration and holds;
  - the license record (reads 1652 and 1653) and `docs/licenses.md`;
  - coverage, sources, the archive manifest and the release v1 records.
- On the data machine only:
  - `runs/c145/make_write_146.py`, `runs/c145/write_146.py`, `runs/c145/raise205.py`, `runs/c145/s2834/`, `runs/license_reads/s2834/`;
  - `warehouse/raw/seps_slovakia/`.
