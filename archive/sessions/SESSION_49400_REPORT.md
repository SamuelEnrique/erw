# Session 49400 report: chain 1015 (the nightly run, chain 1010's fixes, the preview routes)

Energy Research Warehouse (ERW). lab-desktop, window 1, 1 January 2027, 12:28 UTC to about 15:00 UTC and 22:00 to 22:10 UTC. Sessions 49400 (this one), 49401, 49402 and 49403 (agents). Model spend USD 0 (no model call by any script). The full record, hour by hour, is [`docs/state/progress_c1015.md`](../../docs/state/progress_c1015.md); this report is its summary.

## At the top

1. **Nothing landed, and the nightly commit of 1 January was refused like the seven before it.** The account's usage limit stopped this window from about 15:00 UTC to 22:00 UTC. The landing of the mends, gated clean at 13:42 UTC, was to be pushed at 16:15 UTC (the prompt forbids landing from 14:00 to 16:15) and never was. The chain ended at 21:45 UTC; nothing was landed after its end.
2. **The cause of the refusals is found and its mend is ready.** Tonight's guard named ten tests; all ten are among eleven this session mended on `wip/c1015-nightly`, and the eleven pass on the mends joined with tonight's refused commit. The mends passed the full gate on the main that still stands (`6efb17e842`). Landing them is six commands and about 25 minutes (below).
3. **No deploy was made, so rule 8 has no comparison to report.** One trial snapshot was taken (`c1015-trial`, 12:48 UTC: 29 pages read, 0 failed); nothing was compared.
4. **A finding about chain 1010's fixes:** many of their tests hold a figure of 29 December that a night's page files move. The gate cannot see it (it reads main's files). Four such tests are named below; one of them (FOR-18) sits in a batch that passed the full gate. Landed, each would have had every nightly commit refused.

## Part 1. The nightly run

**Each refusal's cause, in one line.**

| Night | Commit | Failing tests | Cause |
|---|---|---|---|
| 30 December | `449a39442b` | 1 | `test_session707`, wrong about the night's carbon file (mended and landed by chain 1013) |
| 31 December, 06:18 UTC (by hand) | `b0cfcb1492` | 1 | `test_audit_congestion_3`: the newest year held all 365 days and the test said fewer than 365 always |
| 31 December, 18:12 UTC | `56c8baea2d` | 10 | three wrong about fresh data (`test_audit_congestion_3`, `test_session144_page`, `test_session15008`) and seven that read the clock's year, the guard having run after 00:00 UTC on 1 January |
| 1 January, 12:41 UTC (by hand) | `c58a448dc` | 10 | the same seven by the year, `test_session144_page`, `test_session15008`, and `test_session169` (the machine's own date: a made-up grant dated 2025 fell out of a table on 1 January local time) |

**The mends** (eleven test files, commits `3e42945f0f`, `14cf5d959c`, `fc2600cd6c` on `wip/c1015-nightly`; no guard, runner or page file touched). Each fails before and passes after, on a clean copy of main and on the refused commit's files:

- Seven tests that wrote 2026 or 2027 into a question or a fixture now take the year from the clock (`test_session15210_research`, `15806`, `22000_fit`, `22108_titles`, `23013`, `23025`, `23028`).
- `test_session169`: the made-up grant is dated last year by the machine's date, the clock the code reads.
- `test_audit_congestion_3`: the newest year may hold the year's own count of days.
- `test_session15008`: the carbon ratio is held to the break-even the method note argues from, and the note to its dated sentence, in place of one night's 1.45.
- `test_session144_page` (session 49401): a finished month without a curtailment share must carry the builder's own reason, with the month's own days and hours under 95 percent; it no longer allows one such month only.

**Gates.** Gate 1 (nine mends) failed at 13:00 UTC on `test_session169`, which the guard had not met yet. Gate 2 (`fc2600cd6c`, eleven mends) passed at 13:42 UTC: the whole suite in a clean copy (15,740 tests, OK, 685 skipped), the build, check-values, check-routes, check-cross-checks, check-csp (107 pages, 0 violations).

**The nightly task** was started by hand at 12:41 UTC and ended with its commit refused (ten tests, above) and pushed to `origin/wip/red-dm-2027-01-01`. The data lock is free; the checkout is on `6efb17e842`.

**The three pages** were read once, before the run (13:04 UTC, through the internal view): `/forecast` "Files built 2026-12-25", `/congestion` "to 2026-12-25, the newest day held", `/conditions` "Files built 2026-12-26", demand held to 2026-12-24. They stand so: no nightly commit reached main.

## To finish Part 1

From the main checkout on lab-desktop, not between 14:00 and 16:15 UTC:

```bash
python scripts/freeze.py status                                        # exit 0
git fetch origin main                                                  # main must still be 6efb17e842; if not, merge it into wip/c1015-nightly and gate again
python runs/c1015/gh.py busy commit                                    # exit 0: no run is committing to main
bash runs/c1015/snap.sh before > runs/c1015/snap_sh_before.out 2>&1; echo $?
bash runs/c1015/land_go.sh 2 task/c1015-land-92 before
bash runs/c1015/land_after.sh task/c1015-land-92 before after 60       # the comparison's lines; twelve test files, so none is expected
```

Then the nightly task by hand (`Start-ScheduledTask "ERW data machine daily"`) or the schedule at 17:00 UTC. Landed before 14:00 UTC, the mends also let GitHub's daily run pass its first step. The scripts under `runs/c1015/` are on lab-desktop only (`runs/` is ignored by git).

## Part 2. Chain 1010's fixes

Session 49402 classed the 224 ids and picked the landable ones onto main in five batches (126 ids, 104 picks, 5 mends of its own): `wip/c1015-methods-b1` to `-b5`, each holding the ones before it. Its report is [`docs/state/c1015/methods_report.md`](../../docs/state/c1015/methods_report.md).

| Batch | Ids | Full gate | On a night's files |
|---|---|---|---|
| 1 | 32 | clean (gate 3, `02531f5ddb`, 15,942 tests) | clean on both nights |
| 2 | 24 | clean (gate 4, `7106450b1e`, 16,066 tests) | `test_c1010_for18` fails on the night of 1 January (wants 6.96, finds 6.957) |
| 3 | 48 | not gated | `test_c1010_pri04` and `test_c1010_tea06` fail; SIT-12 edits two files a night rewrites, and the night's rebase would stop on them |
| 4 | 15 | not gated | none found |
| 5 | 7 | not gated | none found; it changes two files the live pages share, so it lands by itself |

Nothing of Part 2 landed. The lists for Samuel (the 50 with an OWNER question, the 13 that need a rebuild, the 4 not done, the 33 that wait on an OWNER item, and the 4 held by this chain) are in the progress file under "For Samuel: what does not land from chain 1010".

One test of batch 3 was mended by this session (`85548c4f01`, on the local branch `wip/c1015-stack`, pushed as `wip/c1015-stack`): the Palo Verde sentence of TEA-24 is held to the page's own rule. Session 49403 was mending PRI-04's and TEA-06's tests when the limit stopped it; its two branches are local in `erw-c1015m`, unchecked and not pushed.

## Part 3. The preview routes

Not done. At 22:01 UTC both progress files begin "ready for the desk": `/design/kit` and `/design/front` at `923fab9bb2` on `wip/c1016-kit`; `/design/home` and `/design/home/[id]` at `22755cdc0e` on `wip/c1017-home`. Both change `site/lib/release.ts`. `docs/reviews/review-2027-01-01-click-through.md` was not written: there is no landed address to list.

## Decisions made without a person

- The nightly task was started at 12:41 UTC, before the mend had landed, so that its verdict would fall inside the chain. It turned out that GitHub's daily run could not have run today in any case (its first step is the suite, red by the calendar).
- Nothing was landed after the chain's end at 21:45 UTC, though the window came back at 22:00 UTC with a gated landing in hand.
- The refused commits were not replayed onto main (the forecast ledgers' rule, left for Samuel by chain 1013).
- Batches 3 to 5 were held back from landing before the night; SIT-12 was taken out of the stack.
- Page words found wrong were listed, not changed.

## Errors

- Gate 1 failed (one test, above). Mended, gate 2 passed.
- The harness stopped a background suite for low memory at 14:35 UTC; it was started again detached.
- Twice a clock time was written from an estimate and corrected after `date -u`.
- The scratch folder of the look ahead kept a built `site/content/llms.json` between runs, and `test_session1011` failed there three times for that reason alone.

## Found and not mended (for Samuel's ruling)

In the progress file, with the evidence for each: the congestion page says "the year is not whole" of a whole year one day a year; CAISO's November 2026 has no curtailment share because 16 November's output was never pulled (one command would pull it); a fall clock-change day is never held in `caiso_fuel_supply`; the shares builder takes "the month in progress" from the UTC clock; the nuclear outage card is asked by the clock's year and answers for the table's; the ERCOT large-load status step fails since the year turned (ERCOT's page for 2026 answers 404); Thesis Builder reads the machine's local date, so its year turns eight hours after UTC's.

## What is left on lab-desktop

Worktrees of this chain: `erw-c1015` (`wip/c1015-nightly`), `erw-c1015g` (`wip/c1015-gate-b2`), `erw-c1015m` (session 49403's `wip/c1015-stack-a`), `erw-c1015-red` (the refused commit of 31 December with mended tests copied in, uncommitted), `erw-c1015-pre` (scratch: a commit joined with the refused nightly commit, left uncommitted; it may be removed). No gate copy is left (`erw-land-*` of gates 1 to 4 were cleared). No server is running. Drive C: 43 GB free.
