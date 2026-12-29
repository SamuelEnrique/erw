# Session 49101 report (chain 1010, lab-desktop, window 1): the January 4 method fixes

Samuel's prompt of 28 December 2026 (chain 1010, with "tonight's additions") and his second message of the night (the
list as a file on the Desktop). Branch `wip/c1010-methods`, pushed after every commit, at most one push every eight
minutes. Nothing is landed: no push to main or to a `task/` branch, no pull request, no deploy, no table load, no
connector run, no data lock, no Redivis click, no email, no post. Model spend: USD 0, no paid API called. Session 49100
began the chain before the list could be read; session 49101 is the one that read it whole from disk and carried on.

## Unexpected differences

None on the site: nothing was deployed, so no snapshot was owed (rule 8). Two things to know before any landing are
under "To know before landing".

## What was done

The list holds 224 ids. The table of `docs/state/progress_c1010.md` has one line an id, in the list's order, with the
commit, the test, both exit codes and what the page says now. The rows are in `docs/state/landing_request_window1.md`
between the chain's two marks.

| Count | What |
|---:|---|
| 224 | ids in the list |
| 207 | ids committed (205 lines of the table, two of them naming two ids), each line with a test that exits 1 on its parent and 0 on its commit |
| 17 | ids with no commit: 13 B items that read "needs rebuild" (FOR-09, LIB-04, BIL-01, BIL-10, AST-02, AST-03, AST-09, SIT-07, QRY-01, QRY-02, QRY-04, ECO-05, PRI-05), GEN-05, and three sentences not reproduced (IMP-12, IMP-15, IMP-16) |
| 50 | ids with a question for Samuel in the OWNER table at the top of the progress file |

The work ran in the one worktree `erw-c1010`, by the orchestrator and at most three lanes at a time (four lanes over the
night, never more than three together):

- **The orchestrator:** group M (the connector and Ask), group K (home, tour, data, terms), AIE-14 of group J, group N's
  words items, group L whole (TEA-01 to TEA-25 with the problem sets' sentences, the kept record made again and the
  edition of 29 December 2026), group G (BIL-12, BIL-04, BIL-07, BIL-08, BIL-09), the sentences BIL-02, BIL-13, BIL-14,
  AIE-04, 05, 06, 10, 11, 15, and TAX-13.
- **Lane 1 (forecast and demand):** groups A and B, Part 2's forecast and grid sentences.
- **Lane 2 (congestion, the board, generators, batteries):** groups C and D, Part 2's curtailment, board, generator and
  battery sentences.
- **Lane 3 (local impact, companies, queues, severance):** groups F, H, I and E, Part 2's severance, local impact,
  data center, queue and AI energy sentences.
- **Lane 4 (supply, storage, terms):** Part 2's supply, storage, companies, policy, data and terms sentences.

## The OWNER items, for one sitting

The table at the top of `docs/state/progress_c1010.md` gives each with its commit and its question. Those the list
itself marks OWNER, each a commit of its own:

- **LIB-08** `cd6a0df22d`: the part that deletes nothing was made. Not made: taking the seven tables that are not
  public out of the files git tracks, because the night's rule was to delete no file git tracks.
- **LIB-14** `16504075af`: /terms carries the sentence verbatim. "write to us" has no address on /terms.
- **SIT-01** `4df9fb0ef7` and **SIT-11** `f4a2331727`: Samuel's open questions 8 and 5 of 21 December. SIT-11 changes
  one visible line on two live pages (/demos, /demos/datacenter) when it lands.
- **TAX-06** `fdca050b00`: whether to reverse his landing of 29 November on Louisiana condensate. Reverting the commit
  keeps his landing.

Decisions this window made without a person, each also in that table:

- **BIL-04:** SDG&E's allowance and hours were re-read on 29 December; the prices kept are the total rates of 1 August
  2026 though its pricing page showed prices effective 1 November 2026.
- **BIL-08:** Oncor's Interim Surcharge is out of the monthly lines as of 1 January 2027, the Mobile Generation Rider is
  out with a note, and the Texas default energy charge is derived again (0.0870).
- **BIL-09:** the links lead to pages of SCE's tariff book with words on which file to open; the rate sheet itself did
  not open, so no price was typed.
- **BIL-02:** "most states" and "about $50 to $275" are not printed (the two publishers that count the states refuse
  this reader by name in their robots files); two states are given as examples with their links.
- **BIL-14:** a month counts among the twelve when it holds a price for at least nine tenths of its hours.
- **TEA-18:** the edition of 29 December 2026 was built on this branch with the read-only public key; the three older
  editions are marked "Replaced on" and kept.

Questions the lanes left (figures the list gives that did not reproduce, or a slot only a person can fill): ECO-02,
ECO-06, ECO-07, ECO-11, ECO-12, FOR-19 and FOR-20, LIB-10, LIB-12, LIB-15, BIL-03, QRY-08, QRY-12, PRI-08, PRI-15,
PRI-16, TAX-16, GEN-03, GEN-04, GEN-05, GEN-08, GEN-14, BAT-02, BAT-04, BAT-05, BAT-07, BAT-09, BAT-11, BAT-13, BAT-14,
BAT-19, SIT-02, SIT-03, SIT-13, SIT-14, SIT-16, SIT-17, IMP-16, AST-05, AST-10, AST-13, AIE-06.

## What could not be done

**Needs rebuild (no builder was run).** Drive C stayed under 14 GB all night (7.72 GB at the start, 13.41 GB after the
allowed clearing, 8.1 GB at 12:53 UTC on 29 December), so by the night's rule only W items were worked. The B items:
FOR-09, LIB-04, BIL-01 and BIL-10 (one builder run after EIA's release of 29 December), AST-02, AST-03, AST-09, SIT-07,
QRY-01, QRY-02, QRY-04, ECO-05, PRI-05. The B parts of items whose words are in: the pictures of PRI-06, PRI-07 and
QRY-03; TEA-09's 85 authority files and region files; FOR-06, 08, 14, 15, 17; ECO-01, ECO-04, LIB-01, LIB-09, LIB-10,
LIB-17; PRI-01, PRI-02, PRI-08, PRI-15, TAX-04, GEN-01, GEN-13, BAT-14; AST-04, IMP-07's new file, the rows of
price_years_by_window after SIT-03; the tables ai_energy_published, impact_tax_rules, the refund finder's table, the
states page's files, state_generation_mix_monthly and known_data_faults (AST-13's row).

**Not done.** GEN-05: the publisher's host refused the robots request (403), so the report was not asked for and none of
its figures was changed. IMP-12, IMP-15: not reproduced, nothing printed. IMP-16: not printed as worded, because the
two figures come from stale rows in the ERW's own state generation table, not from EIA.

**Not reproduced, so not printed** (each says so in its row): in the orchestrator's items AIE-06's 96, BIL-02's count
and range, BIL-09's rate sheet; in the lanes' items IMP-04 (the Texas exemption rule), IMP-06 (68.8), IMP-09 (70
percent), IMP-10 (277), SIT-01 (four figures), SIT-02 (SPP's 4.72; the table gives 4.75), SIT-10 (USD 13.85), SIT-13
(1.36), SIT-17 (the 136 loads), TAX-03's oil clause, TAX-22's 0.18, BAT-04 (936), BAT-05, BAT-07 (10.11), BAT-09,
BAT-11 (6.5 percent), BAT-13 (about USD 74), GEN-04 (Waha's 1.15), GEN-08 (1.75 times), PRI-09 (5.75), FOR-19, FOR-20,
ECO-07, LIB-10 (10 June 2022; the page prints 13 June from its file), AST-05 (6,168 MW), AST-13 (524 and 596 MWh).

**Stata** is not on this machine: the `replicate.do` files that changed were edited to match and checked against their
Python twins, not run.

## To know before landing

1. **BIL-08 should land on or after 1 January 2027.** It takes Oncor's Interim Surcharge out of the bill as of that day.
2. **SIT-02's commit message, already pushed, names the year in which a held grid's queue line ends.** Say whether the
   branch's history should be rewritten before a landing. No public file carries it.
3. SIT-11 and BAT-15 change what a visitor sees (two live demo pages; the battery tab's whole note, shown).
4. SIT-03 changes "Your load" shifting figures (27.05, was 25.05). SIT-01 rewrote two research cards.
5. California's bill cards stay on September 2026: October and November 2026 lack 24 and 25 hours of prices in the
   table on this machine.
6. The edition of 29 December 2026 exists only on this branch. It includes the forecast's report card, and three pins
   that said "not yet in an edition" were moved for that reason.
7. LIB-05's words for the Redivis description (a person's click): "California (ba = CISO): demand from 16 June 2022 to
   2 December 2025 Pacific, and on 14 June 2022, belongs to the hour before utc_hour_start."
8. Not run, because they need a built and served site: the prerender of the pages (the build did not finish, see "The
   end checks"), the browser checks, `check-values.mjs`, `check-mix.mjs`, `check-datacenter-scenarios.mjs` (changed by
   SIT-12), the curtailment checks file. A landing's gate (`scripts/land_check.py`) builds the site first.

## Pins moved

Each in the commit of its item, with the reason in the commit's message. The orchestrator's: tests 4051, 7534,
149_checks, 369, 288, 293, 10404, 12213, audit_problems_1 and 2, ready_forecast_problem_set_listed, 7533 (the bill),
c1010_export, and the value check's rules for the bill's year and the gas tax. The lanes': tests 15006, 144_page, 331,
502 (by way of site/lib/gridtables.ts), 215, 13512_lbpages, audit_ai_energy_1, `supply-added.mjs`,
`check-battery-scenarios.mjs`, `check-seller-scenarios.mjs`.

Four more were found by the whole suite at the end and moved in one commit, `2a5ea514e9`: test 5161 (five data files a
browser-side file now imports, each read whole and then listed: BAT-04's two storm files, the gas file /severance
reads, IMP-02's JEDI file, ECO-12's tie file); test 241c (BIL-03's one table stands in no grid); the Research
replication's kept page figures (SIT-01 and ECO-11 changed three cards; test 3701); and the chain's own BIL-12 test,
which now skips on a copy with no site packages.

## The end checks

**The whole suite** (`python scripts/suite_gate.py --ref HEAD --batch 40`, output to a file, exit code read), twice:

| Run (UTC, 29 December) | Commit | Exit | Failing tests |
|---|---|---:|---|
| 12:58 to 13:28 | `8b112a2760` | 1 | 11 of 16,612 |
| 13:35 to 14:05 | `2a5ea514e9` | 1 | 7 of 16,612 |

The first run's 11: seven in `tests/test_session30103_freshness.py` and four this chain had made (tests 5161, 241c and
3701, and the chain's own BIL-12 test on a copy with no site packages). The four were mended in `2a5ea514e9` (under
"Pins moved"). The seven that remain are not this chain's: the same seven fail on a clean copy of `f6e758a518`, the
commit of main this branch stands on (run the way the gate runs them, `runs/c1010/base_check.sh`), where 5161, 241c
and 3701 pass; the chain changed no file of the freshness step; and the file passes in the worktree, which has the
machine's tables. So the gate's exit is 1 for main's own reason. The commits after `2a5ea514e9` change only this
report and the two progress documents.

**The type check** (`tsc --noEmit` in `site/`, on `2a5ea514e9`): exit 0, no error. Through the night it showed 13
errors on this worktree, all for files only a build writes (the route types and `content/waits.json`); once the build
below had written them the check ran clean.

**The site build: not completed.** `npm run build` was started at 13:33 UTC between `python scripts/buildlock.py
acquire c1010` and `release c1010`, with 8.02 GB free on drive C. The prebuild steps ran, Turbopack reported "Compiled
successfully in 8.2s", and the harness stopped the build during its type check because the machine was critically low
on memory (16 GB, shared with another window and the findings worker). It was not started again: a second try would
push the page file onto a drive with 8 GB left, a few hours before the data machine's own run. So the pages were
compiled and type checked, and not prerendered. What the build left was put back: its output folder and the copied
settings file (both ignored by git, both this worktree's own) removed, the one tracked file it rewrote restored, the
build lock released.

`python warehouse/held_public.py --only docs` (with the main checkout's tables) exited 0 before every commit of docs.

Tests that failed in the worktree during the night and are not this chain's (the worktree has the machine's tables
and settings, which the suite's clean copy has not; all of them pass or skip in the suite above): 8410 events regions, 8901 country sets, 1011, 143, 148 (`test-ask-speed.mjs`), 168, audit_prices_5, 8430, 241c,
14101_generator, 161, 163, 5161, 7601_map, audit_allgrids_3, alt_battery_awards_1 and 4, alt_interconnection_1,
audit_ai_energy_2, 17030, 30050_gas_headline, 720, 190, five checks of `test-map-read.mjs`, rows 6 and 12 of
`test-demand-read.mjs`. `tests/test_audit_supply_1, 3, 4, 5, 6.py` are written for pytest and run no test under
unittest (exit 5), before and after.

## Web requests

Every request named the client "ERW-research-reader/1.0" (lane 3: "research-reader/1.0"), with no address of a person
in any header; a host's robots file was asked alone first, then its terms, except where noted.

- **Refused, nothing further asked:** eia.gov (403 to the robots request, so BIL-01 and BIL-10 wait); Lazard's host
  (403, GEN-05); ncsl.org and congress.gov (their robots files disallow this reader by name: no page read);
  uptimeinstitute.com (terms forbid republishing: no page asked); NextEra's host (robots answered 503: no page asked);
  tcss.legis.texas.gov (robots 404, no page asked); nmonesource.com (one page, 403); statutes.capitol.texas.gov (one
  page, a script with no text).
- **Read:** pubs.usgs.gov (2 requests); pge.com (2); sdge.com (8 and one redirect); cpuc.ca.gov (2); oncor.com (3);
  sce.com (8); afdc.energy.gov (4); www.clearwayenergygroup.com (8, ten seconds apart as its robots file asks);
  arxiv.org; www.ercot.com; www.cso.ie; legis.la.gov; revenue.louisiana.gov and dam.ldr.la.gov; comptroller.texas.gov.
- **Two faults in the order of reading, both the orchestrator's:** sdge.com's terms were read after its tariff files,
  not before; and one address on sce.com was redirected twice by sce.com to SCE's document host, which answered 403,
  before that host's robots file had been read. Nothing came back from it and no further request was made to it.
- One guessed address on cso.ie answered 404 before the right one.
- Web searches: four by the orchestrator (two for SDG&E's tariff, one for Oncor's, one for the road fee a state
  charges an EV) and three by lane 4 (the Daggett and Waiawa batteries). Nothing was typed from a search result.

## Decisions made without Samuel

- The set sentences of Part 2 were done before TEA-18, which the list puts "last of all, once every set fix is in".
- Pushes were held to one every eight minutes (every `wip/` push is a Vercel deployment, and the account's daily count
  is shared with main's own deploys).
- A small script that only reads tables and writes one small page file inside the worktree was not counted as a
  builder's run.
- Where the list's figure did not reproduce and the table's own figure did, the page prints the table's figure and the
  row says so (PRI-08, PRI-15, SIT-02, SIT-14, LIB-12, AST-10, LIB-10).
- Questions the lanes wrote in their notes were set down as OWNER lines by the orchestrator, so the progress file lists
  them in one place.

## To finish

Nothing is landed and nothing is half made on the branch. To carry it on: read the list from
`C:/Users/Shared/Desktop/chain_1010_desktop.txt` and the table of `docs/state/progress_c1010.md`; rule on the OWNER
table; run the builders for the "needs rebuild" lines on the data machine once drive C has room; then gate and land in
the usual way, BIL-08 on or after 1 January 2027.
