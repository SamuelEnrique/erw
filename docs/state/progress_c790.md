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
