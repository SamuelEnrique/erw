# Session 11412 report: chain 770 part E, what changed since the audits of 26 November, read again

Energy Research Warehouse (ERW). Old laptop (`samueloldlaptop`, code role), 28 November 2026, about 15:10 to 15:45 UTC. Worktree `../erw-c770-s`, read on `origin/main` at `bf75bb46e`. The audit: `docs/reviews/changed-since-audit-2026-11-28.md`; evidence `docs/reviews/changed-since-audit-2026-11-28/`.

## What was asked

Part E's third bullet of chain 770: every page audited on 26 November (and earlier) that changed since its audit, read again for what changed, as a hostile expert in that tool's audit; leaving out the pages chain 770 audited today (`/forecast`, `/equities`, datacenters on `/impact`, `/congestion`, `/conditions`, the price board).

## How it was done

- `since.py` listed, for 30 audits of 26 November, the commits since each audit's first commit that touch the files its ground names, without the audit's own fix branches; the battery and generator audits of 20 November and the impact read of 16 November were added by hand, and every `site/data` and `site/public` directory changed since was listed so that no page file was missed (`site/data/states/*.json`, `site/data/policy/monitor.json`, `site/data/siting/` were outside the parsed grounds).
- Three forks of this session read the five largest changes in parallel, each in its own worktree, each with its own branches (numbers 1 to 9, 11 to 29, 31 to 49): `/impact`'s new plant types; the battery's new window and the policy monitor; `/companies` and `/states`. This session read the rest: the Network view's held prices, the large-load rules file, `/storage/places` and `/map` on the October edition, the generator page, `/data`'s new tables, the waiting problem sets, and a held-grid sweep of 553 changed page files.

## Results

- The arithmetic of every change re-done is right (see the audit's In short).
- Findings for Samuel's ruling (figures, test only): 1 (`/impact`: seven states' gas-plant rules and sixteen machinery exemptions not given to coal, biopower, the trough; California coal USD 38.3 million first-year property tax where none is shown), 5 (coal's capacity factor 0.85 against the fleet's 0.46; Iowa USD 2.90 million a year to 1.55 to 1.58 million), 21 (Rhode Island's change of 20 November held for a literal date; 94 to 95 changes), 31 (`/companies` operating October, planned September: 5,906.7 MW at 51 companies counted twice).
- Findings in words, fixed with a test and drawn: 2, 3, 4 (`/impact`), 12 (battery do-files), 32 (`/companies`), 41 (`/states`), 51 (Network note).
- A code fault for the desk: 11 (the battery steps file's builder takes a 90-percent month; CAISO day-ahead's steps not offered since 27 November).
- Data and process rows: 14 (`ercot_as_prices` not pulled since 30 October), 52 (the held Kansas Gas and Electric row has no state or grid), 53 (evergy.com not on the research reader's barred list), the companies rebuild, the merchant snapshot rebuild, the October EIA-860M tables, three impact data requests (JEDI's fuel in operating jobs, the trough's cost and sales tax, the 2025 coal fleet).

## Branches (all pushed)

| Branch | Head | Kind |
|---|---|---|
| `wip/audit-changed-doc` | this commit | the audit, evidence and this report |
| `wip/audit-changed-1` | `0bd58ac3e` | figures, test only |
| `wip/audit-changed-2` | `e0a08c880` | words |
| `wip/audit-changed-3` | `f7cfaed0a` | words |
| `wip/audit-changed-4` | `3af51d294` | words |
| `wip/audit-changed-5` | `ff3b48d14` | figures, test only |
| `wip/audit-changed-11` | `a71984072` | code fault, test only (for the desk) |
| `wip/audit-changed-12` | `6f727b794` | words |
| `wip/audit-changed-21` | `a1356587e` | figures, test only |
| `wip/audit-changed-31` | `c0f7b527b` | figures, test only |
| `wip/audit-changed-32` | `b2b1e5ea0` | words |
| `wip/audit-changed-41` | `4f8f347e3` | words |
| `wip/audit-changed-51` | `1799c60ff` | words |

Branches 2 and 4 both edit `site/lib/forecastui.ts`, on different lines. Do not land `wip/audit-companies-8` (its DTE line is false on the rebuilt files).

## Tests run (this machine's rule: no whole suite, no build)

- Branch 51: its test, the 22 test files naming `grid_network.md` or `networkV3`, and the method-note sweeps `test_session142`, `144`, `147`, `158`, `160`, each in its own process: all pass. The note drawn with `lib/markdown.ts`'s `render`.
- The forks' branches: each its new test and every test file naming its changed files, each in its own process (details in each section of the audit).

## Left

- `/map`'s October edition not drawn or restated (356 to 518 MB free); `/storage/places` not restated against EIA-860M October (this machine holds September).
- The waiting problem sets' answers end to end; coal's Georgia and Iowa jobs, earnings and income; the external figures each new impact parameter cites.
- The daily replays' figures beyond the held-grid sweep and the leaf-by-leaf comparison.

## Slips

- One `python -c` one-liner of about a line (this session, reading the network files' keys; it wrote nothing), against the brief's "a few words". The battery and policy fork ran one empty heredoc to /dev/null and two `python -c` one-liners; the companies fork ran `python -` with stdin from /dev/null once (hung 120 s, stopped; nothing changed). No model call, no table written, no lock, no em dash, no push to main or a task branch.
- The `content/docs.json` the site's alias loader writes when missing was written in branch 51's worktree (ignored by git; the worktree removed).
