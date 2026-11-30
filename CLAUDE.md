# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working in this repository.

It is adapted from the `CLAUDE.md` of the Item Response Warehouse (IRW, github.com/ben-domingue/irw), whose owner has allowed us to copy its infrastructure and documents. Where this file and the IRW differ, this file governs the ERW.

## What the ERW is

The **Energy Research Warehouse (ERW)** is the live, citable record of the US energy system: prices, flows, projects, deals and policy across power, natural gas, oil, nuclear, renewables, storage and transmission, with the global prices and events that move US markets included. AI's demand for power is the sharpest current lens on that system, not its boundary. Coverage is US first, world later. Every source is reshaped into a small number of standard table shapes so that they can be joined and compared. The ERW is the shared data layer of a 31-tool energy intelligence platform (20 until session 18, 25 since session 19, 26 since session 23, 31 in the plan since session 24, five of them planned) ([`docs/platform-tools.md`](docs/platform-tools.md)). Every tool on that platform reads the ERW; none keeps its own private copy of a source.

Note on the name: in sustainability circles "ERW" also means enhanced rock weathering. In this repository ERW always means Energy Research Warehouse.

**Start with [`ARCHITECTURE.md`](ARCHITECTURE.md):** how a dataset travels, and which document wins when two disagree.

## The stack

| Layer | Tool | Role |
|---|---|---|
| Ingestion | Python 3 | One connector per source in `warehouse/connectors/`, writing standard CSVs to `warehouse/output/` |
| Warehouse of record | Redivis | The published, versioned copy of every table (`warehouse/redivis/`). Uploads write a draft; what Redivis has released is what the ERW says |
| Live layer | Supabase Postgres | A small live set (`warehouse/supabase/`): public reads through row-level security. Derived from the warehouse, never the other way round |
| Public site | Next.js on Vercel (`site/`) | Price board, prices, digest, data and methods, the ERCOT peak-premium explorer, and `/ask`. Reads Supabase with the anon key only |
| Schedules | GitHub Actions, started by pg_cron in Supabase | Everything that runs on a clock in the cloud (`.github/workflows/`: the daily run, the 15-minute latest prices, the hourly network, the Sunday Energy Roundup with Automated Analysis, the weekly vacuum and the 15-minute chain watch). Since session 59 pg_cron in Supabase starts each on time through GitHub's `workflow_dispatch` (migrations 015 and 022, `warehouse/supabase/scheduler.py --status`; the token in Supabase Vault, never in the repository); each workflow's own `schedule` stays as the fallback, and the daily run and the Roundup skip a second start on a day one already succeeded. No crontabs on anyone's machine for these. The data machine's own jobs (its daily run, the weekly hunt, the findings worker) are Windows scheduled tasks registered by `scripts/register_*.ps1` ([`docs/machines.md`](docs/machines.md)) |
| Scoring and chat | Claude API | News scoring, the weekday digest with its fun fact and the Sunday Roundup (`warehouse/news/`), the chart-of-the-week note (`warehouse/analysis/`), and question answering over the warehouse (`warehouse/chat/`, `/ask`) |

## Non-negotiables

1. **Real data only.** Never generate, fabricate, or fill in placeholder numbers. If a data pull fails, fail loudly, log the exact error, and continue with other work. No output file is better than a partial or synthetic one.
2. **No em dashes** in any file written to this repository. Use commas, periods, or colons.
3. **Do not delete or overwrite existing files.** Read them first and extend them.
4. **Commit after each unit of work** with a clear message. The daily workflow commits and pushes metadata; sessions push only after merging origin/main (session 28: this replaces "do not push unless a human asks", which the workflow never followed).
5. **Every number traces to its source.** Each output file records, in its header comment and in the run log, the exact source report it came from and when it was retrieved.
6. **Nothing publishes to Redivis without a human.** Uploads, when they exist, write a draft version only. Releasing a Redivis version is always a human click after reviewing the diff. No scheduled job ever publishes.
7. **Gate commands are never piped.** The validator, the coverage builder, the tests, the site build and the loader are run so that their own exit code is what the shell sees: no `| tail`, `| head`, `| grep` or `| tee` after them (a pipe returns the last command's status and hides a failure), and the exit code is read before the next step. To keep a long output, redirect it to a file and print the exit code (`cmd > runs/x.out 2>&1; echo "exit=$?"`). Session 64's `build_coverage.py | tail` hid a failed build and the loader ran on stale coverage; since session 65 the loader also refuses to run when `coverage.csv` no longer describes the tables on the machine.

## The live pages and the freeze

The pages open to visitors (`live` in `site/lib/release.ts`, the one list): four, `/demos`, `/demos/battery`, `/demos/network` and `/demos/datacenter`, since 30 November 2026 (session 11808, the owner's instruction for these four and no other page); they show a visitor no link into a tool. Every other page is in review. From session 166 until then none was open. Since session 166 (the owner's instruction of 8 October 2026) every page is `review`, `/cost-of-power/battery`, `/network` and `/storage` included, and every new page starts as `review`; a visitor sees the in-review page at every address (session 268 corrected this line, which still named those three as live). (Session 126, the owner's instruction of 5 October 2026: the home page `/`, `/about`, `/terms`, `/cost-of-power/seller` and the four methods pages those tools link to were live until then and are now `review`. The snapshot script still reads all 25 addresses: one in review is read as a visitor sees it, the in-review page.)

8. **No deploy without a before and after snapshot of the live pages, every difference listed.** A push to `main` or to a `task/` branch deploys. Before it, `node site/scripts/snapshot-live.mjs take <before>`; after the deploy, `take <after>` and `compare <before> <after>`. The comparison's lines go into the session report, each marked expected or not; a difference that was not meant is reported at the top of the report. The same holds for a load into the live set of a table a live page reads. The script reads 29 pages as a visitor (25 until session 11808, which added the four demo pages) (the six above, with the battery page for both grids at 2, 4 and 8 hours under both strategies, since session 82 the seller tab's California solar and wind, and since session 90 `/terms` and the four live methods pages) and keeps each page's HTML, every checked number and the visible text in `runs/snapshots/` (session 76 found the rule; session 77 made it permanent). Since session 90 the home page is never cached with a failed read in it (`required` in `site/lib/supabase.ts`: a failed read fails the build, or keeps the last good page), the build's reads take turns, and the workflow warms the live pages before its route check.
9. **A freeze is honoured by every session.** A freeze begins when a file named `REVIEW_FREEZE` exists in the repository root, and nothing else declares one. The file holds the freeze's first and last day on two lines, `start: YYYY-MM-DD` and `end: YYYY-MM-DD` (UTC days, both included; a line beginning with `#` is a note). While the file is there and today is from its start to its end, a reviewer is using the site: no session changes what a visitor sees on a live page, or any table a live page reads, unless its prompt names the one deploy that may. Sessions then push to `wip/` branches and write the exact remaining commands under "To finish". **Until that file exists there is no freeze, and a deploy with rule 8's snapshot is allowed**; the same holds before the file's start and after its end. A file that cannot be read as two dates in order is a freeze until a person corrects or removes it. Only a person creates or removes the file. `python scripts/freeze.py status` says which holds (exit `0` no freeze, `1` frozen, `2` the file cannot be read, so frozen); a session pulls main and runs it before a push that deploys. (Session 116: this rule replaces the dated line that stood here, a freeze of 3 to 6 October 2026.)

## Repository layout

| Path | Contents |
|---|---|
| `warehouse/connectors/` | One self-contained Python script per source. Each pulls, reshapes to the data standard, and writes to `warehouse/output/` |
| `warehouse/output/` | Standard-shaped CSVs, each with a provenance header comment. Everything here should pass the validator. Not in git (session 9) except the news tables; backed up in Redivis |
| `warehouse/validate/` | `erw_validate.py`, the one validator. It is the gate a table passes before upload |
| `warehouse/derived/` | Tables the ERW computes from other ERW tables (the ERCOT peak premium), each with a method in `docs/methods/` |
| `warehouse/news/` | News ingest, scoring (rubric in `rubric.md`) and the daily Energy Digest (`docs/digest/`) |
| `warehouse/metadata/` | `coverage.csv` (generated), `sources.csv` (the source registry and licenses), `run_status.csv` (every run and every gap) |
| `warehouse/redivis/`, `warehouse/supabase/` | The uploader to the Redivis draft, and the Supabase migrations, live set and loader |
| `warehouse/chat/` | Question answering: four tools over the `erw` package, the loop with its number check, and the evaluation set |
| `package/` | The `erw` Python client (local, Redivis and Supabase backends) and `llms.txt`, the briefing for AI assistants |
| `site/` | The public Next.js site; its README has the Vercel steps |
| `docs/datastandard.md` | The ERW data standard. Single source of truth for table shapes, column names, units and file naming |
| `docs/coverage.md`, `docs/platform-tools.md` | What the warehouse holds (generated), and the status of each of the 20 platform tools |
| `.claude/skills/` | Claude Code skills for repeatable ERW workflows |
| `PRIORITIES.md` | What kind of work to do next |
| `archive/sessions/` | Per-session prompts and reports (`SESSION_*_PROMPT.md`, `SESSION_*_REPORT.md`): what was asked, what was built, decisions, errors, open questions (moved from the root in session 28) |
| `warehouse/archive/` | The append-only durable store (session 28): every table's new or changed rows by month, copied to the private Supabase storage bucket `erw-archive`; `restore.py` rebuilds any table (`ARCHITECTURE.md` section 1a) |
| `scripts/` | The machines' tools (session 59 on): `sync.py`, `precheck.py`, `freeze.py`, `duty.py`, `chain_queue.py`, `taskqueue.py` and `worker.py`, `setup.ps1` and `setup.sh`, the alerts and the Task Scheduler registrations ([`docs/machines.md`](docs/machines.md)) |
| `queue/` | Two queues ([`queue/README.md`](queue/README.md)): `next/`, the chain prompt files a machine takes with `scripts/chain_queue.py next`; `todo/`, `doing/` and `done/`, the task files of `scripts/taskqueue.py`. A taken file of either ends in `done/` |
| `exports/` | Packaged copies of tables for a named reader, each with its README and codebook (`exports/redivis-starter/`, session 59, built by `warehouse/exports/redivis_starter.py`) |

## Running things

```bash
python scripts/precheck.py --what "session N"            # what a chain session runs first: exit 1 stops it
python scripts/sync.py                                    # every session: pull main, restore a missing or behind table
python warehouse/lock.py role                             # this machine's role (data or code) and name
python warehouse/lock.py status                           # who holds the data lock, if anyone
pip install -r requirements.txt
bash warehouse/run_daily.sh                               # the full daily sequence, as the workflow runs it
python warehouse/validate/erw_validate.py warehouse/output/*.csv   # a gate: never piped, read its exit code
python warehouse/supabase/load.py                         # the live set (writes only what changed)
python warehouse/chat/ask.py "question"                   # ask the warehouse
cd site && npm install && npm run build && npm start      # the public site
```

Validator exit codes: `0` pass, `1` blocked, `2` bad input.

## Data format

The full rules live in **[`docs/datastandard.md`](docs/datastandard.md)**, which overrides this file on output format. Quick reference: there are three table shapes, `series` (one row per observation: `entity, variable, ts_utc, value` first), `entities` (one row per physical or corporate thing) and `events` (one row per deal, filing or announcement). Timestamps are UTC. Power is MW, prices are USD per MWh, unless a `unit` column says otherwise.

## Key conventions

- Connectors are self-contained. Do not introduce shared dependencies between connectors until two of them need the same code.
- Connectors write CSV only, with a `#` comment header naming the source report, source URL and retrieval timestamp.
- Credentials live outside the repository and are read from the environment. Never commit a key.
- A publisher in `warehouse/metadata/paused_sources.csv` is never requested (session 89). Every connector that reaches a publisher's servers asks `iso_prices.paused()` first. MISO is paused since 4 October 2026: its terms forbid automated access, pending a review ([`docs/methods/miso_pause.md`](docs/methods/miso_pause.md)). Its tables and pages stay as they are; only a person lifts a pause. The Virginia State Corporation Commission is paused since 10 October 2026: its robots file disallows every automated request ([`docs/methods/vascc_pause.md`](docs/methods/vascc_pause.md)); the policy monitor's refresh and every other connector consult the file, and `iso_prices.paused_host()` refuses a paused publisher's host whatever the caller.
- Every data write needs the data lock (session 59, `warehouse/lock.py`), and only a machine whose role is `data` takes it. The connectors' writer, the loader, the uploader, the archive and the vacuum refuse without it; a write outside `warehouse/output` and a test run are exempt ([`docs/machines.md`](docs/machines.md), "The data lock").
- Code work reaches `main` through a `task/` branch: a push to `task/**` runs `.github/workflows/code-branch.yml` (the tests, the site build, check-routes against the live site), which merges the branch when they pass. Work not ready to land waits on a `wip/` branch.
- When a decision has to be made without a human, make a reasonable one, write it down in the session report, and continue.
- Design and browser tools (session 201). On the code machine, at the user level of Claude Code and outside this repository: Impeccable, UI/UX Pro Max, frontend-design, web-design-guidelines, react-best-practices, chrome-devtools-mcp and AccessLint. [`docs/tooling.md`](docs/tooling.md) says which a session uses for a design critique, an accessibility check, a performance review and a browser check, and what each may not do unattended (no question asked, no `PRODUCT.md`, `DESIGN.md` or `.impeccable/` written, no hook installed, no browser left running). None of them is a gate; their findings on words or structure go under "For Samuel's ruling". [`docs/brand.md`](docs/brand.md) is the one design document (session 209, the owner's ruling of 12 October 2026): no `PRODUCT.md` or `DESIGN.md` is written, by a tool or by a session. Every python command of a chain names the repository's interpreter, `.venv\Scripts\python.exe` on Windows, and the allow rules of `.claude/settings.json` carry that form beside the bare `python`.
