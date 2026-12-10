# Chain of 10 December 2026, overnight and day: sessions 15200 to 15399, lab-desktop window 2, unattended, about 20 hours: the ERW as a research agent: Thesis Builder reports that clear the bar, and Research answering a typed question with a finding a reader can check

machine: lab-desktop-window2

Written by Claude in chat with Samuel on 10 December 2026 at about 00:30 PST and uploaded by him to `queue/next`. It is not a machine's successor file, and no machine writes a successor to it. Folder: `C:\Users\Shared\Documents\erw-w2` and worktrees beside it; it never checks out, pulls or edits in `C:\Users\Shared\Documents\erw`. Python is `C:\Users\Shared\Documents\erw\.venv\Scripts\python.exe` by its full path. Model: Opus 5.5, high effort. Window 2 of two on the desktop. Run it unattended. Do not stop to ask questions. No heredocs or long inline scripts: use the Edit and Write tools, and put scripts in `runs/`.

**Model spend: the hard cap is the dollar figure in the line Samuel pasted to start this window. If that line names no figure, the cap is USD 0 and no model is called.** Every call is written to the cost ledger. The running total is checked before each run; at 90 percent of the cap no new run starts. The ledger's total at the start is written down first.

## Why this chain

The next audience is the Stanford Sustainability Accelerator. On Friday 11 December Samuel shows the Energy Research Warehouse (ERW) itself to the Accelerator's team, from his own account, in the internal view. The Accelerator already funds a grid platform at Stanford that shows public grid data to policymakers. Gathering and cleaning public data is not enough to be funded beside it, and Samuel was told so plainly.

His answer: the ERW does not stop at making data usable. It does the research. A reader names a niche and gets a market report whose every figure is traced (Thesis Builder). A reader asks a question and gets a finding with its chart, its rows and a file that reproduces it (Research). A dashboard cannot do either. But the claim is only as good as the output, and today the output is not good enough: on 6 December the best Thesis Builder report of nine rounds scored 6 of 10 against Samuel's bar of 7, so no finished report exists. This window closes that gap in the engines, which are not frozen.

## The three windows (who owns what)

| Window | Chain | Owns |
|---|---|---|
| Desktop window 1 | 820 | every landing; every warehouse table; the workflows; the battery and generator tabs; the decision record; curtailment |
| Desktop window 2 (this one) | 825 | Thesis Builder's writer and stores (`warehouse/thesis/`); the Research engine (`warehouse/analysis/`); `/internal/research` |
| Personal laptop | 830 | `docs/positioning.md`; the Friday walk; the `erw` package's own-file check |

A window edits only what it owns. A fault on another window's page is a row in that window's landing request file.

## Rules

- **The rules of chain 805 hold word for word** (`queue/done/805-night-4-december-window2-thesis-ask-about.md`, and through it chain 795), with these changes:
- **Session numbers** 15200 to 15399, each checked free on origin/main and every branch first.
- **This window does not land.** Requests are rows in `docs/state/landing_request_window2.md`, each with its tests run here. A fix to a warehouse table is a row for window 1, with the corrected rows and their source attached; this window does not wait for it and works from a local copy.
- **The freeze stands until the end of 20 December (UTC).** `site/lib/thesis/`, `site/components/thesis/`, `site/components/research/`, `site/components/analysis/`, `site/app/thesis`, `site/app/research` and `site/lib/chat/` are frozen: not one of their files changes. `scripts/scv_freeze.py check` is run before every landing request. No machine writes a waiver row. What needs a frozen file changed is kept on its branch and written as one row in `docs/state/after_freeze.md`.
- **The bar does not move.** A report is finished when fresh second readers, who did not see it written and are given the reading rules of 6 December unchanged, give it 7 of 10 or more twice. The rules, the readers' instructions and the scoring are not edited tonight. A report is never rewritten to please a reader at the cost of a true figure.
- **Every figure is one the run fetched.** No figure from a model's memory, no placeholder, no rounding that changes a meaning. A figure that cannot be traced to a row or a page read is cut.
- **Neutral.** Thesis Builder and Research state and compare. They take no view and name no company as a good or bad investment.
- **PitchBook.** No PitchBook figure is shown, stored or sent anywhere.
- **Batteries are back** for niches and questions. The reviewer pages stay as they are.
- **The repository is public. Nothing from Samuel's private conversations goes into it,** and no machine writes proposal text (his rule of 14 October).
- **Checks run against a local build, never production.**
- **The note is kept current from the first hour,** because the weekly limit (Friday 14:00 PST) stops a window without warning.
- **Never end idle.** After part C, part D, until Samuel stops the window or the weekly limit.

## The start (session 15200, long end 0:20)

1. The folder at `origin/main`, nothing stray. This chain's file moved to `queue/done` in one commit. Any resume file of chain 805 still in `queue/next` removed, its open items one line each in `docs/state/progress_c825.md` under "Taken over".
2. The resume file `queue/next/826-resume-chain-825.md`, committed alone and pushed, in the form of 811.
3. `docs/state/progress_c825.md`: one line a step, pushed after each. The cost ledger's total and the cap from the start line written down.

## Part A: Thesis Builder clears the bar (first)

1. **Read why it failed, before any run.** The nine rounds of 4 to 6 December: every second reader's notes, sorted by cause (a wrong or stale figure in a table; a figure with no source; a trend with no series behind it; thin company landscape; prose that says nothing; structure). One table: cause, how many points it cost, where it is mended (a warehouse table, the writer, the checks). This costs no model spend.
2. **Mend the data first.** The known fault: the reactor fleet table counts Palisades in 2026 and gives 95 reactors against the Energy Information Administration's 94. Find every table a report reads that fails the same kind of check (a count against its publisher's own total, on the day), and send the corrections to window 1 as rows.
3. **Mend the writer** (`warehouse/thesis/run.py`, `build.py`, `series.py`, `tie.py`) where step 1 says the points were lost. Before a paid run, the stage is tried on stored inputs of an earlier run wherever the code allows it, so a dollar is spent only on a change that has already passed its checks.
4. **Three finished reports.** In this order, each run until it clears the bar or has failed three times:
   - Nuclear restarts and uprates (the report of 6 December, mended).
   - Datacenter time to power: grid connection, the wait, and power built on site.
   - Storage where curtailment is rising: grid batteries sited to take energy that is now curtailed.
   For each: every figure traced to its table or page; every trend drawn from a series the warehouse holds; the run's time and cost written down. A report that fails three times is not shown, and its cause is one line for Samuel.
5. **Where Samuel reads them:** in the internal view, through what the page already does for his own account. If a finished report cannot be opened there without changing a frozen file, export it whole to `docs/thesis/` as the page's own rendering saved to a file he can open, and write the one-line change that would list it as a row in `docs/state/after_freeze.md`.

## Part B: Research answers a typed question

Samuel's vision for Research (29 November): one thing that finds an insight on everything in the ERW. His rule of 8 October: analyses on the spot, not only on a schedule, with outputs he can reproduce in Stata.

1. **Read it as it stands:** `warehouse/analysis/run.py`, the templates, the findings store, the findings hunt, `/internal/research`. Write down in ten lines what a typed question does today, from the box to the finding, and where it stops.
2. **Make the typed path work end to end in the internal view:** a question in; the engine picks the tables and a template; the finding comes back as one sentence with its number, one chart in the brand, the rows behind it with table, publisher and read date, and a Stata file and a Python file that reproduce the number. A question the warehouse cannot answer gets a plain refusal that says what is held and what is not.
3. **Five questions, each a decision someone makes, for Friday.** Each asked three times; a question is kept only if all three answers agree and the number matches a hand check against the tables:
   - How far has the evening price premium in Texas fallen as batteries were added, year by year?
   - In which hours of the year does a 2 hour battery in Texas earn half of its revenue?
   - Where did curtailment of wind and solar rise fastest in the last two years, among the grids held?
   - How long did large loads in New York wait to connect, against the time the rules state?
   - For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year?
   If the warehouse cannot answer one honestly, replace it with the nearest question it can, and say which was replaced and why.
4. **Checked:** each finding's Stata file run and matched to the number. If Stata is not on this machine, the Python file is run and the Stata file is marked "not run here".
5. **Shown:** on `/internal/research` (not frozen), importing the frozen chart and finding components unchanged. The public Research page is not touched.

## Part C: the trace

Every figure in a finished report and in a finding opens its origin: the table, the publisher, the license, the read date, the row. Where the engines already record this, prove it on the three reports and the five findings by opening twenty figures at random and writing the result. Where a figure cannot be opened, mend the engine's record or cut the figure.

## Part D: after part C, until stopped

- A fourth and fifth report, if the cap allows: long-distance transmission; geothermal subsurface mapping.
- Five more questions, chosen across the system, none repeating a table already used.
- The faults the laptop's Friday walk lists against this window's pages.

## For Samuel, kept current

`docs/reviews/accelerator-2026-12-10/window2.md`, short bullets: the table of why reports failed; each finished report with its two scores, run time and cost, and the full address or file where he opens it; the five questions with the figure on the day and the hand check; the twenty figures opened; the dollars spent against the cap; at most five yes or no questions, each with a default that applies after 24 hours of silence.

## The last session

- `docs/state/note_2026-12-10_window2_c825.md` in short bullets, kept current.
- The resume file is removed only when parts A to C are requested for landing. No queue step is run.
