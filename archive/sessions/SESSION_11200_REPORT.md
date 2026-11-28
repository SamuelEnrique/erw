# Session 11200 report (chain 760, the first session; lab-desktop, data machine, the one window of the weekend)

Chain: `queue/done/760-weekend-28-november-desktop-desk-regions-forecast.md`. Progress, line by line: `docs/state/progress_c760.md`. Note for Samuel: `docs/state/note_2026-11-28_data_c760.md`. Started 10:32 UTC on 28 November 2026. Model spend USD 0: no model API called.

## What a reader now sees

- Every page is in review, so a visitor sees no change.
- In review, after landing 1: `/forecast` has SPP's own load forecast table behind it for a third cross-check, the 35 more authorities two to seven days ahead, and a day the method cannot forecast says why.
- After landing 2: the regions files and their builder are on main (the section that draws them waits in gate 3); the old laptop's nine audit word fixes on `/forecast`, `/equities` and `/impact`; the equities list names only tables that exist; four coal miners' industry reads "Bituminous Coal & Lignite Mining" from the next daily run.

## Built

- Part B, where the next gigawatts can go: contract (pushed 10:53 UTC with example files), builder, method note, replication (1,732 of 1,732), test, daily step, and the files: 37 places, ten sections, monthly trends and five years on six counts, license holds read from `site/data/license_status.json`, demand screened for impossible hours, per-operator source addresses. Five readers' cases (`docs/reviews/readers-c760-2026-11-28.md`).
- Predict request 21: SPP South Hub in the hub history (97,949 rows; table 617,113 to 715,062), and its earlier months pulling into a scratch folder.
- Part D: chain 730's longer backtest further ahead finished and documented (section 30); its three rebuilt files replicated (37,944, 3,936, 3,020 of as many).
- Part E: four causes of failed steps fixed at the cause with tests (the price board on a missing EIA file, HTML in recorded reasons twice, the research tables' run log); the four research tables rewritten under the lock.

## Desk

- Landing 1 (`eaff80f63`): chain 701's `spp_mtlf_hourly`, window2 rows 12 to 14.
- Landing 2 (`9306ba1c3`): the old laptop's rows 135 to 143, the regions builder, five-tools 68 and 69, the per-hub pull.
- Landing 3 (pushed 16:16 UTC, gate 3 at `803a4501f`): chain 780's rows 68 to 74 (the regions section and its fixes), the old laptop's rows 144 to 149, the regions and desk branches' later commits (requests 586 to 590, the demand screen, five years, part E's repairs, the nightly commit's rebase), v9.
- Data requests answered: done-line 582 to 590 (chain 780); five-tools 60 to 81 (61, 65, 66 and 71 in part; 62 after 27 December; 72 waits on an allowed host); predict 17 and 21 brought forward.

## Snapshots

- Start: `c760-start-before`/`-after`, 0 differences. Contract: `c760-B1-before`/`c760-d1-after`, 0. Doc pushes: `c760-d1`, `c760-d3`, 0.
- Landing 1: `c760-L1-before` (11:16) and `c760-L1-after` (12:01), 0 differences (expected: every page in review).
- Landing 2: `c760-L2-before` (12:54) and `c760-L2-after` (13:44), 0 differences (expected).
- Landing 3: `c760-L3-before` and `c760-L3-after`, 0 differences (expected).
- Landing 4 (`4b009a27a`, merged 18:30 UTC, deployed 18:37): `c760-L4-before` (17:49) and `c760-L4-after` (18:37), 0 differences (expected); `c760-L3-after` against `c760-L4-before`, across the doc pushes between, 0.

## Faults of this session

- Two heredocs and three mistyped commands that waited on input (11:13, 12:50, 13:00); each stopped before it ran anything. Commit messages go through `-m`.
- A merge slip in gate 1's first merge (`git checkout --ours` took a whole test file); found before the gate, redone hunk by hunk.
- Four CIK numbers first written from memory into the EDGAR script; replaced by `equity_universe`'s before any request.
- The first trial of five-tools request 63 drew the ledger's own making; rerun with the ledger set aside.
- Gate 3's first full run failed its site build for memory while a replication ran beside it; rerun.
- Drive C filled (1 GB free at 14:14 UTC): the SPP South pull, run with `--out-dir warehouse/output`, put its 31 GB raw capture under `warehouse/output/raw/`. A scratch back-pull died on the full disk and gate 3's second run failed 165 tests on it. The capture was gzipped in place (SHA-256 checked, 25.7 GB freed) and moved to `warehouse/raw/`; a memory note written.

- Two gate runs failed tonight on tests I had not run first: gate 5 (`05d035d32`) on the research replication's do-file and held-callout count (tests 3701, 474, 5074), and gate 7 (`595ae3d5f`) on the brand block's selector text (tests 238, 267, 268). Each fixed and gated again; a grep of the tests for the files changed, before the gate, would have caught both.
- Two sed edits misfired (a backslash in a pattern; a replacement that wrote a placeholder line into render-cards.mjs); both seen at once and redone with Edit.

## Decisions made without you

- The 24 empty SPA rows of the demand ledger removed (five-tools 64).
- SIC 1220 named as the SEC's SIC code list names it (five-tools 69).
- A region's demand and interchange in the regions files are its members' sums; demand passes the warehouse's rule for impossible hours first (TVA's 44,377 MW hour of 20 October was one; BANC leaves the list).
- The hub history adds SPP South and CAISO ZP26 under Samuel's order of 27 November for "more places"; test 49 names them.
- ERCOT's Panhandle hub not added this weekend: six pages enumerate ERCOT's six hubs.
- The forecast's backtests become tables kept to their last 730 days (the cut that chooses the method): the whole span from July 2019 is about 8 million rows of demand (1.2 GB), which neither the archive nor Redivis is asked to hold; the scores of the whole span stay in the page files.
- The regions files' `retrieved` is the later of coverage's `last_run` and the rows' own newest `retrieved_at`, never earlier than the table's last write (five-tools 95).
- The battery steps file takes the page's `settle()` rule (five-tools 82); the audit's test merged.
- The impact study's default control is SPP South Hub's day-ahead price, the one other USD/MWh price on another grid that holds Winter Storm Uri's days (CAISO ZP26 starts in June 2023); SPP was hit by Uri too, so the default card measures ERCOT's change beyond its neighbour's (done-line 591).
- The impact card's two pictures first removed, then drawn again once two renderer faults were mended (the font check counted unloaded subset faces; the frame lacked the brand's colour tokens): the frame takes the token block only, not the brand's fonts (session 238's choice kept).
- The five-grid and gas cards' October pictures left: they print statistics from held prices, line 14, Samuel's (not the raw held prices the impact card printed).
- Gate 5 lands after tonight's data run has pushed (about 05:00 UTC on 29 November), not tonight: its regions files, findings cards and steps file are written by that run too, and a conflict on a page file stops the run's push of the whole day.
- Five-tools 83 answered as a ruling's skip, not a failure: no allowed ERCOT path was sought (a source to choose is Samuel's).

## For Samuel's ruling (default taken)

- Arizona's 2026 standard deduction: the statute's base is USD 15,750 single, adjusted yearly; azdor.gov disallows ClaudeBot by name (default: the rules file left).
- The three subsidiaries' rows carrying their parent's figures (Consumers Energy's own net income 391 against CMS's 123) and the capex lines the four concepts miss: figures move only on your ruling (default: left).
