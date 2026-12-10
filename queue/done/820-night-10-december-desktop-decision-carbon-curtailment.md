# Chain of 10 December 2026, overnight and day: sessions 15000 to 15199, data machine (lab-desktop), window 1, unattended, about 20 hours: one decision carried from question to dollars to tons of carbon, a record of decisions, and curtailment by place and hour for Texas

machine: data

Written by Claude in chat with Samuel on 10 December 2026 at about 00:30 PST and uploaded by him to `queue/next`. It is not a machine's successor file, and no machine writes a successor to it. Folder: `C:\Users\Shared\Documents\erw`. Model: Opus 5.5, high effort. Window 1 of two on the desktop. Run it unattended. Do not stop to ask questions. Model spend USD 0: call no model API. No heredocs or long inline scripts: use the Edit and Write tools, and put scripts in `runs/`.

## Why this chain

The Stanford Climate Ventures application is in and its reviewer pages are frozen. The next audience is the Stanford Sustainability Accelerator. On Friday 11 December Samuel shows the Energy Research Warehouse (ERW) itself to the Accelerator's team, from his own account, in the internal view. He shows a few things, and they must be things no other grid data project shows.

The Accelerator already funds a grid platform at Stanford that gathers public grid data into one view for policymakers and the public. A second project that gathers and cleans public grid data will not be funded. The test Samuel was given: which decision does the ERW make possible, for whom, and why does no existing tool serve it. The Accelerator's own feedback on the letter of intent asked for the emissions impact in numbers.

This window builds the answer to both at once: a decision a developer or an investor really makes (where a battery or a large load goes), at the level of a node and a project, after tax, with the tons of carbon that choice changes, and with every figure traced to its row. The ERW has the decision tools. It does not yet put carbon on them. That is tonight.

## The three windows (who owns what)

| Window | Chain | Owns |
|---|---|---|
| Desktop window 1 (this one) | 820 | every landing; every warehouse table; the workflows; the battery and generator tabs; the new decision record; curtailment; `docs/reviews/accelerator-2026-12-10/index.md` |
| Desktop window 2 | 825 | Thesis Builder's writer and stores (`warehouse/thesis/`); the Research engine (`warehouse/analysis/`); `/internal/research` |
| Personal laptop | 830 | `docs/positioning.md`; the Friday walk (`docs/reviews/accelerator-2026-12-10/friday.md`); the `erw` package's own-file check |

A window edits only what it owns. A fault on another window's page is a row in that window's landing request file.

## Rules

- **The rules of chain 800 hold word for word** (`queue/done/800-night-4-december-desktop-desk-grid-datacenters-reviewer.md`, and through it chains 790, 760 and 701 and the owner's rules of 16 November), with these changes:
- **Session numbers** 15000 to 15199, each checked free on origin/main and every branch first.
- **The freeze stands until the end of 20 December (UTC).** No landing changes a file `scripts/scv_freeze.py files` lists. `scripts/scv_freeze.py check` is run before every landing. No machine writes a row in `docs/reviews/scv-freeze-waivers.md` and no machine rewrites the manifest: both are Samuel's words alone. Work that needs a frozen file changed is built beside it (a new file that imports the frozen one unchanged) or kept on its branch and written as one row in `docs/state/after_freeze.md` with the branch name.
- **`site/lib/reviewer.ts` and `site/lib/release.ts` are untouched.** Everything here is seen in the internal view only. Nothing new is reachable by a reviewer link: prove it with the reviewer walk of chain 800 on a local build before each landing.
- **Batteries are back.** The rule of 4 December kept batteries off the reviewer pages. It does not apply to the internal view. The reviewer pages stay as they are.
- **The repository is public. Nothing from Samuel's private conversations goes into it:** no person's plans, no project's unreleased plans, no name of anyone outside the ERW's team except as the author of a published page. Another project is described only from its public pages, read on the day, with the address and the date.
- **No machine writes proposal text.** The Accelerator proposal is Samuel's, written in chat (his rule of 14 October). Machines build the product and its evidence.
- **A new number is "for your read".** A page or a figure that did not exist before tonight is listed on the review page with its inputs. No default on an existing page changes a number without his word.
- **Neutral.** A decision record states and compares. It never says which choice is better.
- **Deploy cutoff:** no landing between 14:00 and 16:15 UTC.
- **The note is kept current from the first hour,** because the weekly limit (Friday 14:00 PST) stops a window without warning.
- **Never end idle.** After part C, part D, until Samuel stops the window or the weekly limit.

## The start (session 15000, long end 0:20)

1. The folder at `origin/main`, nothing stray, the daily run green. This chain's file moved to `queue/done` (`scripts\chain_queue.py next --file` with this file's name; if that is refused, a plain move in one commit).
2. Chain 810 is finished: `queue/next/811-resume-chain-810.md` removed in one commit. Chains 800 and 805: any resume file of theirs still in `queue/next` removed the same way, their open items one line each in `docs/state/progress_c820.md` under "Taken over".
3. The resume file `queue/next/821-resume-chain-820.md`, committed alone and pushed, in the form of 811.
4. `docs/state/progress_c820.md`: one line a step, pushed after each. `docs/reviews/accelerator-2026-12-10/index.md` begun: one line a window, linking each window's page.

## Part A: carbon on the battery decision (first)

The battery tab (`/cost-of-power/battery`) answers what a battery earns at a place, before and after tax. It does not say what the battery does to emissions. Add it.

1. **Read the after-tax model of 6 December end to end, as a lender would.** Every input, every default and its source, the tax lines against the statute as read on 6 December. Faults fixed or listed. A hand calculation of one project, one year, written beside the page's figures.
2. **Tons of carbon, from tables the warehouse holds.** For the modeled dispatch at the chosen place: for each hour, energy discharged times that grid's carbon intensity, less energy charged times the intensity of the hour it charged (`carbon_intensity_hourly`). Summed to metric tons of CO2 a year, and per MW. The method is the average rate of the grid in each hour, and the page says so in a hover tip: it is not a marginal rate, and the warehouse holds no marginal rates yet. No figure is shown for a grid or a year where the intensity series has a gap; the cell says what is missing.
3. **On the page:** one result row, tons a year, beside the dollars, for scenario A and scenario B, and the difference between them. Results on the right, inputs on the left, as the brand says. No paragraph of explanation on the page.
4. **Checked before it lands:** one day's tons computed by hand from the two tables and matched to the page to the ton; a replication file a reader can run (Stata and Python, as the tab's other figures have); a method note under `docs/methods/`; the sign and size of the result compared with one published study of storage and emissions, with the difference explained in two lines. If no such study can be read, say so and name what was looked for.
5. **The same row on the generator tab** (`/cost-of-power/seller`), where its inputs allow it, after the battery tab's row has landed.

## Part B: the decision record

The Accelerator proposal's measurement method is this: each decision a user makes with the ERW is written down with its megawatts, its place, and the difference in carbon against the alternative. Tonight that record exists and can be opened.

1. **One new page in the internal view,** reached from the internal index and by its address. The menu (`Nav.tsx`) is frozen and is not touched. The page name is a plain noun: Decisions.
2. **What a record holds:** the question in one line; option A and option B (a place, megawatts, the key assumptions); for each, the dollars a year and the tons of CO2 a year; the difference; and under it every table read, its publisher, its license and its read date. One record fits one screen at 1280 px.
3. **Where records come from:** the battery tab's A and B comparison writes one (a button on that tab, "Record this comparison"). For a large load, the record reads the existing site A and site B model (`site/lib/datacenter/`, frozen: imported unchanged) and adds the carbon difference from `carbon_intensity_hourly` and the wait from `large_load_waits` where a wait is held. Records are kept in the browser, not on the server, with one line a reader can copy that cites the record's tables.
4. **Three worked records, made tonight from real rows, for Samuel to open on Friday.** No figure typed by hand:
   - A 100 MW, 2 hour battery at two Texas places, after tax.
   - A 300 MW flat load in Texas against the same load on one other public grid: cost of power, the wait where held, carbon.
   - A flexible 50 MW load in California run in the hours of curtailment (`caiso_curtailment_intervals`) against the same energy taken flat.
   Each with its inputs listed on the review page as "for your read". If a record cannot be made honestly from what the warehouse holds, it is not made, and the reason is one line.
5. **A count the page shows:** records made, megawatts covered, tons of difference summed, each labeled as modeled under the stated assumptions. Never called savings.

## Part C: curtailment by place and hour, Texas first

No open dataset known to this repository gives curtailment by place and hour for Texas. California and the Southwest Power Pool are held at the system level (`caiso_curtailment_*`, `spp_curtailment_daily`). This part starts the dataset the proposal names.

1. **Check the right to publish first** (`docs/licenses.md`): the ERCOT disclosure reports used, their terms as read today. If the terms do not allow it, the table is internal and the page says "license needed".
2. **The method:** from ERCOT's public 60-day disclosure of each wind and solar resource's high sustained limit against its dispatched output, an estimate of energy curtailed for each resource and hour, rolled up to load zone and hub. `warehouse/analysis/ercot_disclosure_sample.py` is the starting point. The pull is bounded: calendar 2025 and 2026 to date, no older year without Samuel's word.
3. **Checked:** the annual total against one published figure for ERCOT's wind and solar curtailment, with the address and date; a gap above ten percent is explained or the table stays internal. The validator passes. The license is on the table.
4. **Seen:** on `/curtailment`, in the internal view: Texas by zone and hour, with the existing page's content kept. Upgrade the page itself, no second page.
5. **Then California by place** if the public reports carry it below the system level.

## Part D: after part C, until stopped

- Landing requests from windows 2 and the laptop, as they come, gated in full.
- A worked record for each public grid where the three inputs (price, wait, carbon) are held.
- The decision record's large load case with the on-site gas alternative: the same load on gas it builds itself against the grid it would have joined, with a cited emissions rate for the gas plant. Only with published inputs, each with its address.
- The faults the laptop's Friday walk lists against this window's pages.

## For Samuel, kept current

`docs/reviews/accelerator-2026-12-10/window1.md`, short bullets: each page's full address, what to click step by step and what he should see, screenshots at 1280 px; the three worked records with every input; the hand checks; what did not get done and why; at most five yes or no questions, each with a default that applies after 24 hours of silence.

## The last session

- `docs/state/note_2026-12-10_data_c820.md` in short bullets, kept current.
- The resume file is removed only when parts A to C have landed. No queue step is run.
