# D16: the three drafts that entered the reading list at 01:01 UTC, re-done from the tables on the data machine

Chain 805, part D, fourth run, by the method of D9 and D13. Written 2026-12-07T01:09:49Z (UTC) by `runs/c805/partd/d16_report_build.py` from `runs/c805/partd/d16_result.csv` (made 2026-12-07T01:05:46Z by `d16_run.py`; log `d16_run.out`). Internal review. Only new files were written, all under `runs/c805/partd/`: those prefixed `d16_`, and `d13_result_public.csv` as asked; no `d4_`, `d9_` or existing `d13_` file was changed; no request, no model call, no git command; the tables of `C:/Users/Shared/Documents/erw/warehouse/output/` were read and never written.

The list (`C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv`) has 147 rows now. Its rows not yet run are exactly the three named; the slugs already run that are no longer in it: ['cold-2026-fla', 'east-heat-2025-car']. Rows with `held_area` in `notes`: [('122', 'pair-side-gap-rg-midw-se'), ('133', 'pair-flow-rp-can-midw'), ('141', 'max-temp-wt-midw'), ('146', 'ba-co2-intensity-ba-isne'), ('147', 'ba-co2-intensity-ba-miso')].

## In one screen

- **Same: 3 of 3. Moved: 0. Could not run: 0.** 3 of 3 equal the script's own "# Expected" line to 6 decimals. Tolerance as D9.
- **Held area: 2 drafts (orders 146, 147).** Their figures were compared and none is written: not in `d16_result.csv` (the four columns say "not printed (held area)", and so does every other place a figure would stand), not in the log, not in `d16_work/<order>/out.txt` (each line keeps its year and its observations). The list does not repeat the sentence of a held area draft (its `sentence` column says "(not repeated here: the draft holds it)"), so for these two the sentence compared is the finding line of the draft's own `.md`.
- **A check that none slipped through.** `d16_public.py` looked for 128 printed forms of the two drafts' values (their `.csv`, their `.md`, their script's first line, and today's values from one more run in memory) in the 21 files of this run: 2 lines, all in `d16_work/146/ba-co2-intensity-ba-isne.reproduce.py`, `d16_work/147/ba-co2-intensity-ba-miso.reproduce.py`. Those are the byte copies of the two scripts, whose first line states the draft's figures; `d16_cleanup.py` removed both copies afterwards, each only after its sha256 was found equal to the original's (2 removed). The same search after the cleanup (`d16_public_after.out`; without today's values, the extracts being gone): 0 lines in 25 files, a build of this report among them.
- **Tables written after the draft:** 2 (orders 146, 147); in each the 2026 figure differs from the draft's `.csv`, on more observations, and no full year changed. A newer full year: 0; cannot tell: 0.
- **No control for the two held area drafts.** Their tables are 1,110 MB and 1,232 MB; the extracts (61,492,314 bytes, removed after) hold the rows of the two authorities for the one variable each script reads, and the extract's row count was found a second way in the same pass: True and True.
- **Scripts read first** (`d16_survey.out`): two shapes, both new; imports `sys`, `numpy`, `pandas`; no word of a write or a request. `d16_result.csv` has the columns of `d9_result.csv`: yes.

## The drafts

| Order | Draft | Tables | On disk | Outcome | Sentence's figures | Today's figures | Expected | Years that differ from the draft's csv | Newer full year | Later years, not full | Full years | Ran on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 137 | `queues_deals_datacenters/hosting-pay-pay518-ny` | `census_cbp_hosting_annual` | yes | same | 2023: 247.2; 2012: 101.1 (USD thousand a year) | 2023: 247.172313; 2012: 101.093778 | yes | none | none | none | 12 | the disk table itself |
| 146 | `authorities/ba-co2-intensity-ba-isne` | `eia930_all_emissions`, `eia930_ba_supply_hourly` | yes | same | not printed (held area) | not printed (held area) | yes | changed: 2026 (observations, 2026: 7584 then, 7704 today) | none | 2026 (7704 observations) | 7 | extract of the disk table |
| 147 | `authorities/ba-co2-intensity-ba-miso` | `eia930_all_emissions`, `eia930_ba_supply_hourly` | yes | same | not printed (held area) | not printed (held area) | yes | changed: 2026 (observations, 2026: 7512 then, 7632 today) | none | 2026 (7632 observations) | 7 | extract of the disk table |

- Order 137 (`hosting-pay-pay518-ny`): full years in the .csv: 12 (2012 to 2023); the list's years column: 12; an earlier year is held and not full: none; every year prints one observation: whether a year is full cannot be read from the script's output.
- Order 146 (`ba-co2-intensity-ba-isne`): full years in the .csv: 7 (2019 to 2025); the list's years column: 7; an earlier year is held and not full: 2018 (4392 observations); thinnest full year: 2019, 8760 of the fullest year's 8784 observations (99.7 percent); the sentence's first year 2019: 8760 (99.7 percent); its last year 2025: 8760 (99.7 percent).
- Order 147 (`ba-co2-intensity-ba-miso`): full years in the .csv: 7 (2019 to 2025); the list's years column: 7; an earlier year is held and not full: 2018 (4320 observations); thinnest full year: 2019, 8592 of the fullest year's 8760 observations (98.1 percent); the sentence's first year 2019: 8592 (98.1 percent); its last year 2025: 8712 (99.5 percent).

## `d13_result_public.csv`

Written by `d16_public.py` (`d16_public.out`): 29 of its lines are those of `d13_result.csv` byte for byte and 3 are changed, the rows of `pair-side-gap-rg-midw-se`, `pair-flow-rp-can-midw` and `max-temp-wt-midw`.

**One more change than asked.** 15 fields differ, five a row, not four: the four columns named, and the `note` column. In `d13_result.csv` the `note` of each of those rows begins "at the sentence's precision today:" followed by the sentence's two figures; a copy that kept it would still state them. In the public copy that clause reads "at the sentence's precision today: not printed (held area)"; the rest of `note` (years, counts of observations, percents of hours held) is unchanged. If the four columns alone are wanted, say so and the clause goes back. After the change no figure of the three drafts is left in their rows (checked by `d16_public.py`).

## Does `d13_report.md` state a figure of the three Midwest drafts

Yes, on 5 lines (their orders in D13 were 122, 133 and 142). It was not edited.

| Line of `d13_report.md` | Where | Draft | What the line states |
|---|---|---|---|
| 35 | the table under 'The drafts' | `pair-side-gap-rg-midw-se` (order 122 in D13) | the sentence's two figures; today's two figures at 6 decimals |
| 40 | the table under 'The drafts' | `pair-flow-rp-can-midw` (order 133 in D13) | the sentence's two figures; today's two figures at 6 decimals |
| 45 | the table under 'The drafts' | `max-temp-wt-midw` (order 142 in D13) | the sentence's two figures; today's two figures at 6 decimals |
| 63 | the table under 'Drafts that moved' | `pair-side-gap-rg-midw-se` (order 122 in D13) | the 2026 figure then and today |
| 65 | the table under 'Drafts that moved' | `pair-flow-rp-can-midw` (order 133 in D13) | the 2026 figure then and today |

Lines that name one of the three and state no figure of its measure (years, counts of observations, percents of hours, or words): 11, 15, 92, 93, 95, 104.

Not asked, said so that it is known: other `d13_` files hold figures of the three as well, by their making: `d13_result.csv`, `d13_run.out`, `d13_survey.out` (it prints each sentence and each script's first line), and under `d13_work/` the three drafts' folders (the script's byte copy and its `out.txt`). A search by figure found at least: `d13_result.csv` 3 line(s); `d13_run.out` 5 line(s); `d13_survey.out` 3 line(s); `d13_work/122/out.txt` 3 line(s); `d13_work/122/pair-side-gap-rg-midw-se.reproduce.py` 1 line(s); `d13_work/133/out.txt` 3 line(s); `d13_work/133/pair-flow-rp-can-midw.reproduce.py` 1 line(s); `d13_work/142/max-temp-wt-midw.reproduce.py` 1 line(s); `d13_work/142/out.txt` 2 line(s). None was changed.

## What I did not do

- No control run on the whole tables for the two held area drafts (too large to hold); no second source; no newer vintage fetched.
- The byte copies of the two held area scripts are not kept (removed after the run, sha256 equal to the originals, which are untouched); `d16_run.py` makes them again.
- `d16_survey.out` prints the two held area scripts' code with their comment lines left out, and their `.csv` years, counts and flags, never a value.
- `hosting-pay-pay518-ny` names New York the state on a Census table; its row of the list has no `held_area` note, so its figures are printed.
- No `step_or_trend`, no Stata; memory not measured.

## Files

- `runs/c805/partd/d16_spec.py`, `d16_survey.py`, `d16_survey.out`, `d16_shape.py`, `d16_shape.out` (the two sentences' words, every figure masked), `d16_extract.py`, `d16_extract.out`, `d16_run.py`, `d16_run.out`, `d16_result.csv`, `d16_public.py`, `d16_public.out`, `d16_public_after.out`, `d16_debug.py` (prints to the terminal only), `d16_cleanup.py`, `d16_cleanup.out`, `d16_report_build.py`, `d16_dashcheck.py`.
- `runs/c805/partd/d13_result_public.csv`. `runs/c805/partd/d16_work/<order>/out.txt` for the three; the script's copy for `hosting-pay-pay518-ny` only.
