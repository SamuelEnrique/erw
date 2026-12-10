# Chain of 10 December 2026, day: sessions 15800 to 15999, data machine (lab-desktop), window 1, unattended, about 10 hours: carbon at the marginal rate on every decision, and Research answering any question the warehouse can answer

machine: data

Written by Claude in chat with Samuel on 10 December 2026 at about 09:45 PST and uploaded by him to `queue/next`. It is not a machine's successor file, and no machine writes a successor to it. Folder: `C:\Users\Shared\Documents\erw`. Model: Opus 5.5, high effort. Window 1 of two on the desktop; the other is chain 845 on Fable in `erw-w2`. Run it unattended. Do not stop to ask questions. No heredocs or long inline scripts: use the Edit and Write tools, and put scripts in `runs/`.

**Model spend: the hard cap is the dollar figure in the line Samuel pasted to start this window. If that line names no figure, the cap is USD 0 and no model is called.** Every call goes in the cost ledger; the total is checked before each call; at 90 percent of the cap no new call starts.

## Why this chain

Last night landed carbon on the battery decision, the Decisions record, Texas curtailment by zone and hour, and Research with ten stored answers. Samuel reviews all of it in depth tonight. Until then the desktop keeps the ERW moving forward, and not only for Friday's meeting with the Stanford Sustainability Accelerator: the value of the ERW has to be plain to anyone who opens it.

Two things from last night stand between the ERW and that:

1. **The carbon figure rests on the wrong rate.** The CO2 row uses the grid's average rate in each hour. The ERW's own method note says a decision should rest on the marginal rate, and that against a published study the choice of rate changes the sign. A figure whose sign may be wrong is the most exposed number on the site. The marginal rate is also published research, some of it from the same Stanford group whose grid platform the Accelerator already funds, so holding it is how the ERW builds on that work in fact.
2. **Research answers ten questions, chosen by matching words.** Samuel's aim for it (29 November): one thing that finds an insight on everything in the ERW. Ten hand-written questions do not show that. A reader has to be able to ask what the warehouse can answer and be refused, by name, what it cannot.

## The two windows (who owns what)

| Window | Chain | Owns |
|---|---|---|
| Desktop window 1 (this one) | 840 | every landing; every warehouse table; the workflows; the battery and generator tabs; Decisions; curtailment; the Research engine (`warehouse/analysis/research/`) and `/internal/research` |
| Desktop window 2, Fable | 845 | Thesis Builder's writer and stores (`warehouse/thesis/`); `docs/reviews/accelerator-2026-12-10/friday.md`; the value read; no landing |

A window edits only what it owns. A fault on the other window's work is a row in its landing request file.

## Rules

- **The rules of chain 820 hold word for word** (`queue/done/820-night-10-december-desktop-decision-carbon-curtailment.md`), the freeze to the end of 20 December (UTC) among them, with these changes:
- **Session numbers** 15800 to 15999, each checked free on origin/main and every branch first.
- **A figure the ERW cannot stand behind is not shown.** Where a marginal rate is not held for a grid, a year or an hour, the cell says what is missing. No rate is estimated, borrowed from a neighbouring grid or filled from a model's memory.
- **A new number is "for your read".** The marginal row is added beside the average row; the average row is not removed and no existing figure changes. Which row leads is Samuel's ruling tonight.
- **One planner.** Research does not get a second way of turning a question into a query. It uses the one Ask already has (`site/lib/chat/`, frozen: imported unchanged, read from the server side as Ask's own route reads it). If that cannot be done without changing a frozen file, the general path is built to the edge of it, kept on its branch, and written as one row in `docs/state/after_freeze.md`.
- **Every figure is one a table gave.** A model may choose tables and write a query. It never states a number, and no answer is shown whose number the query did not return.
- **Neutral.** An answer states and compares. It does not advise.
- **The repository is public; nothing from Samuel's private conversations goes into it. No machine writes proposal text.**
- **Deploy cutoff:** no landing between 14:00 and 16:15 UTC.
- **The note is kept current from the first hour.** The weekly limit resets Friday 14:00 PST and stops a window without warning.
- **Never end idle, and never wait on a watch loop.** When parts A to C are landed and the other window has no row open, go to part D. Check for the other window's rows between steps, not by sleeping.

## The start (session 15800, long end 0:20)

1. The folder at `origin/main`, nothing stray, the daily run green. This chain's file moved to `queue/done`.
2. **The laptop's loose end.** The personal laptop's window closed at about 06:40 PST. Its branch `wip/c830-docs` holds five commits of document corrections not on main: read them, merge them (documents only), push. `queue/next/831-resume-chain-830.md` removed in one commit; what chain 830 left undone is one line each in `docs/state/progress_c840.md` under "Taken over". Its branch `wip/c830-own-file`: confirm it landed with row 77, or land it.
3. The resume file `queue/next/841-resume-chain-840.md`, committed alone and pushed.
4. `docs/state/progress_c840.md`, one line a step, pushed after each.

## Part A: carbon at the marginal rate (first)

1. **Find what is published, and check the right to hold it before pulling anything** (`docs/licenses.md`). Candidates to read, none assumed to be usable: the marginal emission factor estimates published by Carnegie Mellon's Center for Climate and Energy Decision Making and the papers behind them (Siler-Evans, Azevedo and Morgan, 2012, and later updates); the US Environmental Protection Agency's AVERT regional data and its eGRID non-baseload rates; any marginal series a grid operator publishes itself. A commercial provider's signal is not pulled. For each: what it measures (by region, by hour of day, by season, by year), its latest year, its license as read today, its address.
2. **Hold what the license allows,** through a connector and the validator like any other source, with source, read time, vintage and license. If nothing may be held, stop part A here, write what was read and why, and go to part B.
3. **The marginal row.** On the battery tab, the generator tab and each worked record on Decisions: a second CO2 figure at the marginal rate, beside the average one, each labeled with its rate and its source's year. Where the marginal series is coarser than the dispatch (a rate by hour of day and season, not by hour of the year), the hover says so in one line.
4. **Checked before it lands:** one day by hand to the kilogram; the replication files print both figures; the sign and size at the marginal rate against the published study already in `docs/methods/battery_carbon.md`, and against one more if one can be read; the method note says plainly which figure a decision should rest on and why the two can differ in sign.
5. **`docs/reviews/accelerator-2026-12-10/window1.md` gains one section,** for Samuel tonight: both figures for the default case and for the four worked records, and whether any sign turns.

## Part B: Research answers any question the warehouse can answer

1. **Read first:** how Ask turns a question into tables and a query; how last night's Research engine picks one of its ten modules; the laptop's rows FV7, FV8 and FV13 and what is left of them. Ten lines in the progress file.
2. **The general path.** A typed question goes to the one planner. The planner's tables and query are run. The answer comes back in Research's form: one sentence with its number, one chart in the brand, the rows behind it with table, publisher, license and read date, and a CSV, a Python file and a Stata file that reproduce the number. The ten written questions stay as they are and are tried first.
3. **Refusal is part of the product.** A question about a place, a measure or a year the warehouse does not hold is refused by name: what was asked, what is held nearest to it, and nothing else. A held grid's figures are never shown. A question that is not about energy data is refused in one line.
4. **The test:** sixty questions written before the engine is run on them, in a file: fifteen each as a developer, an investor, a commission's staff and a student would ask, across power, gas, oil, nuclear, storage, transmission, prices and policy. Ten of the sixty are ones the warehouse cannot answer. For each: answered or refused, and for every answer a hand check of the number by another route. The path lands only if no answered question carries a wrong number and no unanswerable one is answered. The share answered is reported as it is.
5. **Cost and time** of one question, written down. If one question costs more than USD 0.05 or takes more than 60 seconds, say so in the review page.
6. **Shown** on `/internal/research`, with the stored answers under it. The public Research page is not touched.

## Part C: what last night left open on this window's pages

- The laptop's open rows against window 1, read again against main: mend what is not a ruling.
- Chain 845's rows from its browser walk of Friday's path, as they come: these go first, ahead of anything else in this chain, because the walk is for tomorrow.

## Part D: after parts A to C, until stopped

- The marginal row on the large-load cost page's site A and site B, built beside the frozen files and kept for after 20 December.
- Twenty more test questions for Research in the two weakest of the eight subjects, and the mends they call for.
- A worked Decisions record at the marginal rate for curtailed energy used in California.

## For Samuel, kept current

`docs/reviews/review-2026-12-10-day.md`, short bullets, for his review tonight: each page's full address, what to click step by step and what he should see; both carbon figures and any sign that turns; the sixty questions with answered, refused and wrong counted; dollars spent against the cap; what did not get done and why; at most five yes or no questions, each with a default that holds after 24 hours.

## The last session

- `docs/state/note_2026-12-10_data_c840.md` in short bullets, kept current.
- The resume file is removed only when parts A to C have landed. No queue step is run.
