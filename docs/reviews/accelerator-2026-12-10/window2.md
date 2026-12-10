# Window 2 (chain 825): Thesis Builder and Research, for Friday 11 December

Short bullets, kept current. Everything here is in the internal view only. Written by lab-desktop window 2.

## Money

- Cap: USD 30 (your line of 10 December). No new run at USD 27. Spent so far: USD 4.05 at 09:28 UTC (six Thesis Builder runs, each USD 0.66 to 0.70 and 3.0 to 3.5 minutes).

## Why the reports of 4 to 6 December failed (part A1)

Read from the nine rounds' second-reader verdicts (eight verdict files: nuclear rounds 5, 6, 8, 9 and the standing report; enrichment rounds 5 and 6; datacenter round 5). Scores: standing 3, round 5 four each, round 6 five each, rounds 8 and 9 six. The bar is 7.

Points are estimated: the gap between each verdict's score and 10, shared out by how the reader graded each fault (blocks showing, should be mended, minor). Counted on the best report, nuclear round 9 (6 of 10).

| Cause | Seen in | Points (round 9) | Mended in |
|---|---|---:|---|
| A wrong figure in a warehouse table: 95 reactors beside EIA's 94 | nuclear r5, r6, r8, r9 (r9's fault 1, "blocks showing") | 1.0 | the table (row 57 for window 1: 20 of 20 years now equal EIA); the checks (a Fact whose own cited page gives another figure for the same thing is refused) |
| A risk or row that is stale: a tax credit question Congress settled in July 2025; Oklo, Westinghouse, Holtec a step behind | nuclear r8, r9 (r9's faults 2 and 8) | 1.0 | the search (each risk's question asked as it stands today); the checks (a risk resting on a page older than a law that answers it) |
| What changed in twelve months missing: X-energy's listing and Series D, Meta's agreements, TerraPower's construction start | nuclear r6, r8, r9; enrichment r5, r6; datacenter r5 | 0.8 | the writer (a dated event in Companies, Capital or Policy offered to the list); the search (the last 90 days by company name) |
| A trend from a neighbouring series (the existing fleet's output; generators' queues for datacenter load; utilities' enrichment purchases) | every round | 0.5 | the series choice (a series must count the niche's own subject, or the Fact says plainly what it counts) |
| Cells left blank that a cited page fills ("not disclosed" investors, "not confirmed" dates) | nuclear r6, r8, r9 | 0.4 | the checks (a cell the cited page states is filled from it) |
| Sources a careful investor would not accept (advocacy sites, blogs, a structured-note prospectus) | every round | 0.3 | the search (primary page first); the checks (a figure held only by a low-trust page is searched again) |
| Prose that says nothing, or reads as made by a machine ("Stage: being installed.", a sentence three times, EDF unexplained, "up 1.1%" for one reactor) | every round | 0.3 | the writer and the checks |
| Structure: two dates for one event, half of a two-way award, a part-public sum among private rounds | nuclear r8, r9; enrichment r6 | 0.4 | the writer (one date per event, the action's not the notice's; an award's every named recipient) |
| Thin landscape: obvious companies missing (GE Vernova Hitachi, TVA as owner; no private company for datacenter power) | nuclear r5, r9; datacenter r5 | 0.3 | the search (a company for each sub-segment the Scope names) |

What held in every round and must not break: every Fact's figures equal to its table; every status right; no listed company given a venture round; the Scope sharp; Policy from primary pages; neutral throughout.

## The three reports (part A4), kept current

Each read by two fresh second readers with the brief of 6 December unchanged; 7 of 10 from both clears.

| Report | Try | Run | Cost, time | Readers | What held it back |
|---|---|---|---|---|---|
| Nuclear restarts and uprates | 1 | 1a6cba | USD 0.70, 3.4 min | 4, 4 | a title crediting uprates for two new reactors' capacity; the regulator's 32 applications through 2032 read as through 2026; Holtec's withdrawn listing missing; Policy padded with renewals |
| Nuclear restarts and uprates | 2 | 6dd2ca | USD 0.66, 3.5 min | 6, 6 | no chart measured uprates or restarts themselves (fleet totals only); offtake deals of January and September missing |
| Nuclear restarts and uprates | 3 | 74ecd0 | USD 0.67, 3.0 min | with readers | now draws the NRC's approved uprates (count and MWt, from `nrc_license_actions`) |

## Research today (part B, step 1)

1. The one box is `AskForm`, on `/research` in the internal view only (`site/app/research/page.tsx:273`).
2. It sends a question, up to ten tables and an email to `POST /api/analysis` as finding `reader_question`.
3. The route checks the internal cookie and the fields; no table or template is chosen.
4. `analysis_request` (migration 027) writes a `queued` row in `analysis_requests`.
5. The page says the answer comes by email.
6. **It stops there:** the findings worker skips `reader_question` rows (`warehouse/analysis/findings/worker.py:98`), so the row stays queued.
7. Nothing reads those rows to answer them; the internal Requests list shows them as "answered by a person".
8. Nothing maps free text to a template: the templates run weekly for the chart of the week, and the eleven queueable findings take fixed inputs.
9. What a finding already gives, once run: a card with one chart, a CSV of its rows, and a Python and a Stata file that reproduce it (`findings_common.write_card`).
10. `/internal/research` holds one route (the findings awaiting approval) and no page.
