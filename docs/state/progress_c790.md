# Progress of chain 790 (data machine, lab-desktop, one window, evening of 29 November 2026)

One line a step: its state and session, pushed after each. The chain file is `queue/done/790-evening-29-november-desktop-demos-poster-pitch.md`.

## The start (session 11800)

- start 1, precheck and main: done (23:43 UTC 29 November). Precheck exit 0, on duty until 2026-11-30 15:42 UTC; freeze: none. Main fast-forwarded to origin/main, nothing local ahead, so no `wip/c790-local-2026-11-29`; the checkout's uncommitted files are tonight's daily run of the data machine, still running and holding the data lock (left as they are). Session numbers 11800 to 11999: none used on origin/main or any branch.
- start 1, disk: 16 to 17 GB free on drive C at 23:43 UTC, 4.8 GB of memory free. 22 landed gate worktrees of 16 to 20 November (each a detached commit of origin/main, its ignored files build output only) being removed.
- start 2, the chain file taken (`chain_queue.py next --file`, `8bbd99e0b`, pushed 23:42 UTC); `queue/next/761-resume-chain-760.md` removed in one commit.
- start 3, the resume file `queue/next/791-resume-chain-790.md`: committed alone, pushed.
- start 4, this file.

## Taken over, for part H (chain 760's open items, as its progress file left them)

- Gate 7 (`wip/c760-g7`, gated head `7e2468d74`, every check passed on 28 November 22:45 UTC): gates 5 and 6, desk 3, hubs 2, gen87, the card renderer's fix, the old laptop's rows 150 to 161, the portable's row 75, done-line 591, five-tools 82, 85, 86, 90, 93, 95 to 97, 100, 103. It moves a figure on `/cost-of-power/battery` (CAISO day-ahead's steps), so it waits for the freeze on the three demo pages to end. Merge main again first, gate again on a conflict (the impact card's files now conflict with part A's refusal: keep SPP South Hub's control only if part A's withholding still holds).
- Under the data lock, when the daily run has released it: `keep_hub.py` cuts and the SPP South (before 1 September 2024) and ZP26 (before 26 August 2026) merges; `iso_hub_prices_history_2018` (439,440 rows, dry run passed the validator); the whole CO2 pull (`eia930_emissions.py --more`, the 30 workbooks, about 1.5 GB, before 1 December); the backtest tables and their registrations (`wip/c760-predtab`); ERCOT's real time of 16 November (`runs/c760/fill_ercot_1116.py`); the generator group (five-tools 87, `wip/c760-gen87`).
- The regions files rebuilt after the CO2 pull, so they show carbon for every place.
- The five-grid research cards overflow the wide picture's frame by 28 px (`runs/c760/overflowprobe.mjs`): left for the desk.
- `render-cards.mjs`'s docstring names `scripts/test-render-fonts.mjs`, which does not exist.
- For Samuel, each with its default taken: the items of `docs/state/note_2026-11-28_data_c760.md`, "For Samuel".

## The parts
- **Samuel's addition to part H (pasted to this window about 00:24 UTC 30 November), its first item after the desk, word for word:** "a test that keeps held data out of public files. Write a check that fails when any figure of a table whose license is held, internal or paused appears in a file a visitor can reach or download: everything under site/public, the site's page files under site/data, the downloadable files under docs, the package's bundled data, and the tables loaded to the live set. Prove it by trying: in the test, attempt to publish a held table through each of those paths and require the refusal. Put it in the gate (scripts/land_check.py's suite) and in the daily run, so a landing or a nightly run that would publish a held figure stops. Run it on main as it stands after part A's landing and list anything it still finds, by file, for me. No figure on any page moves. Everything else in the chain holds, and the demos still come first."
- A, staged (session 11800, 23:50 to 00:05 UTC): `wip/c790-a`: `wip/ready-held-out` (two conflicts, `site/data/policy/monitor.json` and `site/public/network/daily_2026.json`, resolved as main's newer files with the branch's own rule applied: 38 Texas records out of 1,590, MISO's hub prices out of the 2026 days) and the 18 word-only branches (battery 6, 8 and 9 touch neighbouring lines of one method note: joined line by line). Tests that pinned the moving battery figures of 20 November, or read the held deals from git, changed. The four held cards' eight pictures drawn again (no held figure in them, each read); the renderer waited for a canvas and its charts are SVG since November. Both deals files copied aside first (`runs/c790/aside/`, and `erw_aside_c790` beside the checkout, SHA-256 kept).
- A, gate 1 (`bf29b2562`, 00:06 to 00:23 UTC): 10 tests of three files still read the held deals table from git (the old laptop has the file on disk, so they passed there). Being fixed; the suite took 16 minutes with a browser beside it.
- B, built (session 11802): `wip/c790-b` on top of part A: `warehouse/config/switches.env` (NEWSLETTERS, MODEL_STEPS, one line each), read by run_daily.sh, health.py budget and roundup.yml, with tests; `docs/reviews/api-spend-2026-11-29.md`. To gate with or after part A.
- C, prepared: the recorder (`motion/demos/record.mjs`, `demos.mjs`, `compose.mjs`, `composite.py`) and the battery's, the network's and (begun) the datacenter's scripts; test takes read. The takes to keep wait for part A's words to be live.
