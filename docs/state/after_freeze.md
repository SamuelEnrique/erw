# After the freeze: changes that need a frozen file

The freeze of chain 825's file stands until the end of 20 December 2026 (UTC): not one file changes in `site/lib/thesis/`,
`site/components/thesis/`, `site/components/research/`, `site/components/analysis/`, `site/app/thesis`, `site/app/research`
or `site/lib/chat/`. What needs one of them is written here, one row each, and made after the freeze ends. No machine
writes a waiver. Started by lab-desktop window 2 (chain 825), 10 December 2026.

| # | Frozen file | The change | Why | From | State |
|---|---|---|---|---|---|
| AF1 | `site/lib/thesis/showcase.ts` | `SHOWCASE` loses its three `internalOnly` entries (`20261206T234951Z-b8277f`, `20261206T235016Z-0dab26`, `20261205T100847Z-aaea5a`), so the internal view's "Finished reports" lists none; a report is added back only when it clears the bar (7 of 10 from two fresh readers, twice) | No report has cleared the bar (best 6 of 10); the first of the three stands on the reactor table row 57 corrects. A reviewer already sees none (`showcaseFor(true)` is empty); this is the internal view, which Samuel uses on 11 December | the laptop's row FV1 for window 2 | waits for 21 December; until then `docs/reviews/accelerator-2026-12-10/friday.md` tells Samuel not to open them |
| AF2 | `site/app/thesis/page.tsx`, the "Runs" table | The Companies count read from the report's own Companies tab; the PitchBook column out of the table until it holds something a reader may see | 55 of 70 rows read "Companies 0" and "PitchBook pending": an outside reader asks what is pending | the laptop's row FV4 for window 2 | waits for 21 December |
| AF3 | `site/components/thesis/` (the chart's source line of a report) | The source line of a drawn warehouse series names its table's license, which the run's record now holds (`series.license`, `warehouse/thesis/run.py`, chain 825 part C) | Part C opens each figure to its table, publisher, license, read date and row; the record holds all five, the page shows four | chain 825, part C | waits for 21 December |
