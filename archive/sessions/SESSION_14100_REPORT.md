# Session 14100 report (chain 800, window 1): the final run before the committee's link

Samuel's word, 6 December 2026, 13:45 PST. Window 1 landed changes for both windows; window 2 (chain 805) asked for rows. No model spend in this window.

## Unexpected differences

None. Every landing's snapshot of the 29 live pages, before and after, showed 0 differences (runs/snapshots, `c800-L35` to `c800-L38`).

## A. Reviewer links

`scripts\reviewer_token.py` made reviewer-1 (the committee) and reviewer-2 (testing). The two links and the two pairs are only in `C:\Users\Shared\Documents\scv-private\reviewer-links.txt`, never in the repository or a log. Every test used reviewer-2. Neither the reviewer-1 link nor its token was opened.

## B. Samuel's rulings, landed

1. **Thesis Builder:** the form is shown with Run switched off. The line under it reads "Live runs are off for this preview: each run calls a paid model." The server answers a reviewer's run request with a 403 and the same words (read on production). `/start`'s limits line no longer promises Thesis runs.
2. **All grids:** the priced rows come first (19). Then one "license needed" row for each held grid: ISO-NE, MISO, NYISO and PJM, 23 rows in all against 48 before.
3. **The menu** fits two lines at 390 px, measured from 320 to 390 px.

## C. Reviewer pages

- Window 2's rows 53 to 56 landed (Terms links, Ask starters, Thesis with Run off and no report listed, the paid-model line).
- Window 1 landed the link audit's mends: every link and button on a reviewer page now leads to a page a reviewer can open.
- Both siting cards are named Datacenters and were rebuilt today.
- `/start`'s Thesis steps follow what the page shows.
- **Thesis report cards, open for Samuel.** No finished report reached his bar: window 2's second readers scored the best 6 of 10, against 7. So the page lists none. The three cards he asked for are not shown.

| Landing | Merge | Deployed (UTC) | Snapshot |
|---|---|---|---|
| L35 | `d149eaf58` | 6 Dec | 0 differences |
| L36 | `dbae7db6d` | 00:22, 7 Dec | 0 differences |
| L37 | `aa56b5749` | 01:02 | 0 differences (Claude Code stopped the landing watcher for low memory; its steps were finished by hand) |
| L38 | `171e5dd52` | 01:46 | 0 differences |
| Freeze | `4ddffaf47` | 06:14 | 0 differences |
| Battery after-tax | `38cebc170` | 06:49 | 0 differences |
| Generator | `ebc89befe` | 07:18 | 0 differences |

## The walk on production, as a reviewer (reviewer-2), after L38

- **Pages:** 66 pages at 1280 and 390 px, and 872 links fetched as a reviewer. None led to the in-review page, and no page scrolled sideways.
- **Controls:** every control on 13 pages at both widths: 0 faults, 0 page errors. `/start`'s box worked for ERCOT, CAISO and SPP.
- **Thesis:** Run is disabled, and a run request gets a 403.
- **Ask:** window 2 asked one question on production (USD 0.17), and the answer was right.
- **Payload scan** (a copy of `check-reviewer-payload.mjs` reading production): no battery figure and no held figure. Two findings were left as they are:
  - The note `price_board_v4` carries NYISO and ISO-NE as names, with no figure.
  - The scan built its list from this machine's `site/data/findings`, which holds an untracked hand-run card (`queue_divorce__first_year-2010`). Production does not have that card, so it answered 404. The walk found no page linking it.
- **Result:** `docs/reviews/scv-go.md` (pushed 02:30 UTC, `60e584574`), one row a page with its pictures.

## E. The freeze (05:00 UTC), landed

- **What is frozen:**
  - `scripts/scv_freeze.py` lists the 339 code files the reviewer pages are made of: their own files, everything they import, and the API routes they call.
  - `docs/reviews/scv-freeze-manifest.json` holds each file's digest as it stood at 05:00 UTC.
  - `tests/test_session14100_scv_freeze.py` pins the manifest's digest (`d8016957...`). It refuses any change to a listed file until 20 December, unless `docs/reviews/scv-freeze-waivers.md` has a row with Samuel's words. After 20 December the test passes by itself.
  - Data files are not covered, so data refreshes pass. No scheduled commit of the last 14 days touched a covered file.
- **The snapshots:** the reviewer pages read through reviewer-2 on production at 05:00 UTC, 66 pages at 1280 and 390 px. The HTML, text and pictures are in `runs/snapshots/scv-freeze-2026-12-07`, and their digests are in `docs/reviews/scv-freeze-snapshots.md`. The token is in none of them.
- **The move to the private folder:**
  - Copied to `C:\Users\Shared\Documents\scv-private\2026-12-07-reviews`: `docs/reviews/scv-2026-12-04*` and `scv-2026-12-05*` (356 files, each compared byte for byte with git's copy), plus both landing request files' sections "Faults to mend from the hostile read" (`hostile-read-sections.md`).
  - Removed from main. The two sections are each replaced by a line saying where they went.
  - Kept in main: `docs/reviews/scv-2026-12-04/research-queue/` and `research-queue.md`. They are the research builder and Samuel's approval record: `site/lib/daily.ts` names them, and tests 12600, 12603 and 13503 read them. `scv-go.md` stays.
- **Landing:** `4ddffaf47`, deployed 06:14 UTC; snapshots `c800-freeze-before/after`: 0 differences.

## F. Forward work

- **Battery after-tax model** (`wip/c800-s141-tax`): ITC under 48E with its adders, the 50 percent basis reduction, MACRS computed from the statute, bonus depreciation, the NOL 80 percent limit, the credit floor and its carryforward, and transfer. Landed as `38cebc170`. It reads on production in the internal view as "After tax, to an operator's depth"; a visitor's page holds none of it.
- **Generator tool** (the seller page, internal view only), landed as `ebc89befe` and read on production in the internal view. A visitor's page holds none of it:
  - What negative prices do to a plant's sales: stopping below zero, or below minus the credit over one less the tax rate when the plant earns a production credit.
  - The 45Y against 48E election for three owners: a tax-paying owner, a project company alone (loss carryforward, the credit floor, the 22-year carryforward), and a project that sells the credit (6418).
  - The breakeven production credit. At the page's defaults: ERCOT solar USD 27.22 per MWh, CAISO solar 35.97.
  - Statute citations read at law.cornell.edu on 7 December. The helper's first draft had cited the 10-year period and the inflation factor wrongly; both are corrected.
  - The 48(a)(12)(C) domestic content increase (2 or 10 points) confirms the battery module's constants.
- **Data:** ERCOT zone prices end on 29 November. This is not a code fault: ERCOT posts a weekly workbook, and the data machine's runs of 5 and 6 December were closed at `dm_predict_ahead`, before the refresh. Task result 0xC000013A; the cause was not found. The 17:00 UTC run on 7 December refreshes them. By hand, after that run lets go of the lock: `warehouse/connectors/ercot_zone_prices.py --refresh` under `lock.py run`, then the validator, coverage, archive and the Redivis draft for that table, then `bash runs/c800/rebuild_d14.sh`.

## Decisions made without Samuel

- **No Thesis report is shown,** because none reached the bar he set. One line in `site/lib/thesis/showcase.ts` lists one after the freeze, on his word.
- **The freeze covers code only:** 339 code files, the reviewer pages' own files and everything they import, plus the API routes they call. Data files are left out, so data refreshes pass. No scheduled data commit of the last 14 days touched a covered file.
- **Four landed worktrees were removed** to free drive C (5.5 GB free before, 12 GB after).

## To finish

1. **The ERCOT zone price refresh.** The data machine's 17:00 UTC run on 7 December should do it. Check `runs/daily_dm_ercot_zone_prices.out` and `runs/daily_dm_datacenter_page.out` afterwards. If the run is closed again at `dm_predict_ahead`, use the by-hand commands under "Forward work, Data". Any commit of `site/data/datacenter` is a data refresh, so the freeze allows it, but it still needs rule 8's snapshots.
2. **For Samuel:**
   - **Thesis report cards:** none is shown, because none reached his bar. One line in `site/lib/thesis/showcase.ts` lists one. That file is frozen: it needs his words in `docs/reviews/scv-freeze-waivers.md`.
   - **The research queue folder:** it stayed in `docs/reviews/scv-2026-12-04/` (see E).
3. **Worktrees left for the next session to remove:**
   - `erw-s141-freeze`, `erw-s141-tax` and `erw-s141-gen` are landed. The generator helper's plan and logs are in `erw-s141-gen/runs/c800/s141/gen/` (ignored by git); copy them aside before `git worktree remove`, which deletes ignored files.
   - Drive C has 14 GB free.
4. **Local commits not yet in main:** none.
