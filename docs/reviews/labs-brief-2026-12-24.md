# The Energy Research Warehouse, for a lab's energy lead

*24 December 2026. A draft for Samuel to send or not. Each count names the file it was read from.*

**What it is.** A public record of the US energy system in which every table carries its publisher, its license and the time it was read. It holds 732 tables, 615 of them public (`warehouse/metadata/coverage.csv`).

## Three things you can use

**1. What grids and utilities say about large loads.** 341 statements from 124 public documents: 250 give megawatts, and 74 give a wait to connect. They come from 55 utilities, grids and other parties, in 31 states and Washington, D.C., dated May 2024 to September 2026. Every row links to its document, and 237 give the page (`large_load_public`). Beside it stand 101 utility rules for large customers (25 still proposed), 94 changes to such rules, the terms of 22 utility tariff schedules, the connection steps of 13 grid and utility documents, and 27 state laws and bills.

**2. A connector for your model.** Five tools over the Model Context Protocol, run on your own computer from a copy of our repository (`connector/METHOD.md`). It is a first version. It lists 164 of the 732 tables, and refuses 39 of those by name because a publisher's license does not let us pass them on. Every figure comes back with its table, publisher, license and the time we read it, and its vintage where the publisher gives one.

**3. A benchmark.** 144 questions on US energy, with keys: 49 on recent weeks, 47 that need two tables, and 48 on figures later revised (`docs/benchmark/`). A further 40 were written from publishers' files by a reader told to ignore the warehouse, and are kept private.

## What we measured

Claude Opus 5.6, asked on 24 December 2026, a fresh reader for each ten questions, marked blind (`docs/benchmark/run/round2.json`, `fresh.json`).

| What Claude could use | Our own 144, right | The outsider's 40, right |
|---|---|---|
| Nothing | 1 and 1 | 0 |
| Web search, no code | 71 | not run |
| Web search and its own code | 134 | 33 and 37 |
| Our connector only | 139 and 139 | 12 and 12 |

Two numbers are two runs. Our own set was asked twice, with faults mended between; the first asking gave the connector 137 and 139 of 145.

**Read both columns.** The first is written from our tables, and favors us. The second is written from publishers' files on any US energy topic, and favors the web. On ours, the connector and the web with code are level: four of the ten the web missed turn on how we count. Together the columns say: what we serve, a model gets back nearly every time; much of what an outsider asks, we do not yet serve.

## Where it helps today

- **When the model has no code.** With our five tools and no code, Claude did as well on our questions as with the web and its own code, and twice as well as with web search alone.
- **What gets revised.** 48 questions turn on a figure that later changed. The connector gave the current one all 48 times, in both runs, as web and code did. Web search alone gave it 31 times.
- **Knowing when it does not know.** Of the outsider's 40, the connector declined 25 in each run, and gave a wrong figure for three.

## What we do not claim

One model family was run, and no other lab's. The keys to our own questions come from our own tables. A check of 43 at the publishers reached 37 and found three wrong, all from one table; we mended the keys, and the table is still to be mended. Some publishers allow public use but ask for written permission for commercial use; the connector names the license with each figure.

Ten questions that show the gap: `docs/reviews/review-2026-12-24-labs.md`.
