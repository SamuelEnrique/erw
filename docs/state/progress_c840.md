# Progress of chain 840 (the data machine, lab-desktop, window 1, sessions 15800 to 15999: carbon at the marginal rate, Research answering any question)

Chain file: `queue/done/840-day-10-december-desktop-marginal-carbon-research-any-question.md`. One line a step: its state, session and time (UTC). Newest at the top of "Steps".

Samuel's start line (10 December 2026): model spend cap USD 5, his approval of 10 December; after part C, part D until he stops the window. Every model call goes in the cost ledger; at USD 4.50 no new call starts.

## Taken over

- Chain 830 (the personal laptop) closed at about 06:40 PST. Its `wip/c830-docs` (five commits, documents only) merged into main by this chain; `queue/next/831-resume-chain-830.md` removed. Its `wip/c830-own-file` landed with row 77 on 10 December (an ancestor of main).
- Chain 830's Friday walk browser reads (its part B): not taken; the walk is chain 845's now (`friday.md`).
- Row FW33 (worked record 3's window typed to 1 December against `caiso_curtailment_intervals`, whose newest hour may be 2 November): open, the worst open row if it holds. Taken here, part C.
- Rows FW31 (the read stamp of the two hub history tables older than their rows) and FW32 (the two nuclear outage daily tables stop on 21 October): open, taken here, part C.
- Row FW18 (one verb for the two CO2 rows): Samuel's ruling, left.
- Row FW6's rest (the battery page's decimals and session marks): Samuel's ruling, left.
- Window 2's rows on the Research engine, FV7, FV8, FV13 and FV14 (the engine is this window's since chain 840): taken here, parts B and C. FV1, FV3, FV4 (Thesis Builder's stores): chain 845's.

## Steps

- 19:2x, start 1 to 2 (15800): main's half-finished merge of the queue upload (19:08 UTC, an editor that never closed) concluded and pushed with this chain's take (`b3908962b`). The data machine's daily run had been stopped at `dm_predict` at 18:53 UTC (exit 0xC000013A) with its page files uncommitted in main; restarted by its task at 19:12 UTC (holds the data lock). GitHub's daily run of 14:00 UTC: success. Precheck passed. Drive C: 8.6 GB free.
- 19:42, part A1 to A5 built (15801, 15802): EPA AVERT read and held by a new connector (published annual rates; hourly 2023 marginal rates for Texas and California, replicating EPA's rate to 0.2 percent); the marginal row on the battery tab, the generator tab and the four worked records; replication .py and .do print both figures; one day by hand to the kilogram; method notes; 11 tests pass. On `wip/c840-A`. Not landed: the tables wait for the data lock (the daily run holds it until about 23:00).
- 19:47, part B1, read first (15803), ten lines:
  1. Ask (`site/lib/chat/ask.ts` `ask()`, frozen) is a model loop: the model reads the catalogue (list_tables, describe_table), then calls `query` or `compare` with table, entity, variable, start, end, where, aggregation, group_by and tz; at most 8 tool calls.
  2. Three shapes of question (an ERCOT hub price, generation by source, a reserve price) are planned by rule with no reading turn (`plan.ts`); every other question is planned by the model.
  3. Its check: every number of the answer must appear in a tool result (or the question) at the precision written, every cited table must have been read; one retry, then refusal (`refused_unverified`).
  4. Held grids and paused MISO are kept out inside the tools (`heldGridOf`, `MISO_PAUSED`); a table the site cannot read is named, not answered from another.
  5. `opts.record` returns every tool call with its input and result; the eval runner (`site/scripts/eval-ask-site-loop.mjs`) runs `ask()` with no build, reads with the anon key and writes each call to `site_api_calls` under `site_ask_eval` (the only steps the ledger allows: site_ask, site_ask_ercot, site_ask_eval).
  6. Cost and time today: the last site-loop run (session 6192, 25 questions, Sonnet 5.5) cost USD 0.068 a question on average (median 0.047, highest 0.158) and 6.8 s median (15.8 s at most): one question in three above USD 0.05.
  7. Research (`warehouse/analysis/research/engine.py`, no model) picks one of ten modules whose every group of words the question holds; before that it refuses a held grid's places (HELD), PJM, hydrogen, Europe and forecasts (NOT_HELD); after it, a place or measure the module does not cover is refused (FV7, FV8, mended in chain 825).
  8. A typed question goes through the queue (`/internal/research/ask` to `analysis_request`), the data machine's worker answers it with the engine and writes the card into the row, which the page reads back. Every refusal that is not a held grid is where the general path now goes.
  9. Left of FV7 and FV8: nothing wrong is answered, but every question outside the ten is refused; that is what part B changes. FV13 (stored cards say "You asked" for questions nobody typed, and repeat the question under the sentence) and FV14 (a read day older than the card's own rows, which is FW31's header fault) are open; both are this window's now.
  10. The plan: the planner (Ask, imported unchanged) plans and reads; the engine reruns each of its reads on the warehouse's own files through `warehouse/chat/tools.py` (the same query, another code path and another copy of the table), takes the rows behind it for the CSV, and shows the card only if every number of the sentence comes back from those rows.
- 20:00 to 20:21, part B2 to B6 (15803, 15804): the general path built (`warehouse/analysis/research/general.py`, `site/scripts/research-general.mjs`): the planner (Ask, unchanged) plans and reads; each read is run again on the warehouse's own copy; shown only if every number comes back and the Python file prints it again. Sixty questions written and committed (19:54) before any was asked; 57 asked, 3 not asked at the cap. 10 of 10 unanswerable refused; of 47 answerable, 30 answered, 17 refused; every answered number right by hand; 3 written cards answered a neighbouring question, mended (a named year, month or day goes to the planner). Spend USD 4.57 of 5.00: no more model calls this chain. Cost USD 0.104 a question on average (32 of 44 over USD 0.05), 13.9 s median, none over 60 s. Shown on `/internal/research`. FV13 and FV14 mended on the page. 37 tests pass.
