# The Energy Research Warehouse, for a lab's energy lead

*24 December 2026. A draft for Samuel to send or not. Each count names the file it was read from.*

**What it is.** A public record of the US energy system in which every table carries its publisher and the time it was read, and its license where we have recorded it. It holds 733 tables, 616 of them public (`warehouse/metadata/coverage.csv`).

## Three things you can use

**1. What grids and utilities say about large loads.** 341 statements from 124 public documents: 250 give megawatts, and 74 give a wait to connect. They come from 55 utilities, grids and other parties, in 31 states and Washington, D.C., dated May 2024 to September 2026. Every row links to its document, and 237 give the page (`large_load_public`). AI research agents found them. Code then checked each figure's sentence against the saved document. Which stage a figure belongs to is the agents' reading. Beside it stand 101 utility rules for large customers (25 still proposed), 94 changes to such rules, the terms of 22 utility tariff schedules, the connection steps of 13 grid and utility documents, and 27 state laws and bills.

**2. A connector for your model.** Six tools over the Model Context Protocol, run on your own computer from a copy of our repository (`connector/METHOD.md`). It is an early version. It answers from 566 of the 733 tables, and refuses the other 167: a publisher's license does not let us pass them on, or they are our own working tables. Among the refused are 50 of the 616: public at the publisher, but with a license that holds us back. Most of the 566 are read from table files that are not in the repository: a user without them reaches only the part in our live database. Every figure comes back with its table, publisher, license and the time we read it, where the table keeps one, and its vintage where the publisher gives one.

**3. A benchmark.** 144 questions on US energy, with keys: 49 on recent weeks, 47 that need two tables, and 48 on figures later revised (`docs/benchmark/`). A further 80, in two sets of 40, were written from publishers' files by fresh copies of Claude told to ignore the warehouse, and are kept private.

## What we measured

Claude Opus 5.6, asked on 24 December 2026, a fresh reader for each ten questions, marked blind (`docs/benchmark/run/round2.json`, `outside2.json`, `fresh.json`).

| What Claude could use | Our own 144, right | Outsiders' new 40, right | An earlier outsider's 40, since seen |
|---|---|---|---|
| Nothing | 1 and 1 | not run | 0 |
| Web search, no code | 71 | not run | not run |
| Web search and its own code | 134 | 38 and 39 | 33 and 37 |
| Our connector only | 139 and 139 | 22 and 20 | 12 and 12 |

Where we did not write the questions, web search with code beat our connector: 38 and 39 of 40 against 22 and 20.

Two numbers are two runs. We mended the connector after the earlier 40 and froze it before the new 40 were written. Our own set was asked before the mend. Our own set was first asked in full, when the connector got 137 and 139 of 145. We then mended faults, added a tool and asked 30 questions again; the other 114 answers were carried over. **Claude also wrote, checked and marked the questions,** each time as a fresh reader, and every reader started with this project's instructions in view.

**Read every column.** The first is written from our tables, and favors us. The others are written from publishers' files on any US energy topic, and favor the web. On ours, the connector and the web with code are level: of the ten that the web with code missed, four turn on how we count and three ask for our own battery model. Together the columns say: what we serve, a model gets back nearly every time; of the 40 new questions, about half ask for what we do not yet serve.

## Where it helps today

- **When the model has no code.** With our tools and no code, Claude did as well on our questions as with the web and its own code, and twice as well as with web search alone.
- **What gets revised.** 48 questions turn on a figure that later changed. The connector gave the current one all 48 times, in both runs, as web and code did. Web search alone gave the current figure 31 times in 48, the old one 3 times, declined 13 and was wrong once.
- **Declining, on questions from outside.** Of the new 40, the connector declined 18 in one run and 19 in the other, and gave one wrong answer, unsure of it. On our own 144 it declined none: its five wrong answers in each run were given with confidence, and came from faults in our tables.

## What we do not claim

One model family was run, and no other lab's. The keys to our own questions come from our own tables. A check of 43 at the publishers reached 37 and found three wrong, all from one table. We changed six keys in all, for that and other faults; the table's mend is written and tested, and waits to land. Some publishers allow public use but ask for written permission for commercial use; the connector names the license with each figure.

Ten questions that show the gap: `docs/reviews/review-2026-12-24-labs.md`.
