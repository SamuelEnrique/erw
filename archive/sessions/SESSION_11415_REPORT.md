# Session 11415 report (chain 770, part D: the All grids tab's regions section audited)

Old laptop, 28 November 2026, 16:14 to about 16:50 UTC. Model spend USD 0. No table written, no lock, no build, no browser. Worktree `../erw-c770-v`.

## What was asked

Part D's audit of the All grids tab of "What a datacenter pays" (`https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions`), its new regions section read as an AI lab's siting lead, on the desk's gate 3 (`origin/wip/c760-g3` at `803a4501f`), in the form of the 26 November audits.

## What was made

- `docs/reviews/allgrids-model-audit-2026-11-28.md` and its folder of evidence (scripts and printouts), on `wip/audit-allgrids-doc` (cut from origin/main, documents only).
- Six finding branches, each cut from `origin/wip/c760-g3`:

| Branch | Head | Kind | Base |
|---|---|---|---|
| `wip/audit-allgrids-1` | `379059578` | figure: test only, for Samuel's ruling (the Northwest without WACM, WAUW, BHBA, SWPW) | gate 3 |
| `wip/audit-allgrids-2` | `3e9f6df0f` | code, moves nothing (a held count no longer sorts the table or reaches the CSV) | gate 3 |
| `wip/audit-allgrids-3` | `d87551483` | words (hub, clock, dollars, the queue's kind in the hovers and the CSV) | gate 3 |
| `wip/audit-allgrids-4` | `18ae387c7` | words (a trend's two months hold the season) | stacked on 3 |
| `wip/audit-allgrids-5` | `20979423d` | chain 760's builder, moves nothing (held sources, a wrong source, held months; request 90) | gate 3 |
| `wip/audit-allgrids-6` | `faeedc0c1` | data request, test only (ERCOT "retrieved" before its period ends) | gate 3 |

- All six merged together onto the gate's head without conflict; their tests with `test_session11600_regions_section.py` and `test_session11200_siting_regions.py`: 39 passed.

## Key results

- The arithmetic is right: 370 cells of the default view (207 figures, 114 words, 49 blanks) restated from the place files, 0 differ; `table.json` against the place files, 925 cells, 0 differ; 25 of 25 sorts reproducible from the CSV; the replication's 1,732 checks counted on these files (equal to the desk's 1,732 of 1,732; not run here, no demand table).
- No license-held or paused value in any file, chart or CSV on these files.
- Trends as the note says (131 of 131 testable own figures, 38 of 38 price means); the one disagreement is the Northwest (finding 1).
- ERCOT's load zones pay USD 0.28 to 4.42 per MWh above the Hub Average the table shows.

## Decisions taken without a human

- Finding 2 changes code, not words, but moves no figure on the files audited (measured: every row identical), so it was made, as a words fix is.
- Finding 4 is stacked on finding 3: both touch the trend's hover line.
- Finding 5 mends chain 760's builder on this machine's own branch; the files are not rebuilt here (no demand table), so they change at the desk's next build. A dated line was added to the contract on that branch.
- A place with no price keeps the curtailment key for its negative-price hours (the contract wants a key); said in the branch.

## For the main session to write

- **Landing rows (after gate 3 lands):** `wip/audit-allgrids-2` (code, nothing moves); `wip/audit-allgrids-3` and `wip/audit-allgrids-4` (words; 4 holds 3). For the desk: `wip/audit-allgrids-5` (chain 760's builder).
- **Not for landing:** `wip/audit-allgrids-1` (ruling), `wip/audit-allgrids-6` (data request).
- **Rulings, default "left as it is":** the Northwest's member rule (about +5.3 GW, +9.1 percent at 2025's peak); the same month a year before in a trend's hover; the word "held" in "Facilities held", "Large-load rules held", "Hours held".
- **Data requests (chain 760):** the Northwest's period figures with members counted over the hours they report, and which members the rule drops elsewhere; ERCOT price source's `retrieved` (coverage `last_run` 2026-09-26 against its last hour 2026-11-28); `replicate.py` exits 1 not 2 when a table is missing; request 586 (3) ("1 outlets") still open; request 90 still so on gate 3's head (mended on branch 5).

## Slips

- One command ran an empty heredoc into Python (`python -I - <<EOF`), against the chain's rule; it opened Python's prompt, wrote nothing, and was stopped with TaskStop after its 120-second timeout.
- Site code was not type-checked with `tsc` (memory): the changes were run through the site's own loader in every test.
