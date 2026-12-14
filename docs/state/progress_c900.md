# Chain 900 progress (lab-desktop window 1, data machine, sessions 21000 to 21999)

One line a step, newest last. Times UTC. Model spend: USD 0 (no model API called).

## Start

- 10:33 Main checkout found stopped mid-merge (MERGE_HEAD of 13 Dec 09:00 PST): the data machine's sync merged origin/main into its page files of 12 Dec and stopped on conflicts in generated metadata and 17 board files; the 13 Dec run then failed its coverage gate on the markers in docs/coverage.md, and the board page on those in board.json.
- 10:35 Resolved: board files from the later side (this machine's 12 Dec run), metadata by scripts/resolve_metadata.py; committed 1319ce38b (session 21000). The 13 Dec run's 762 page files committed 593749065. Push guard (scripts/push_guard.py, the suite on a clean copy) running before the push to main; before snapshot c900-before taken (29 pages, 0 failed).
- 10:40 Daily run causes found. 11 Dec: the Supabase load refused, "coverage describes the run 2026-12-11T15:14:39Z, the file is from 2026-11-30T04:00:30Z" on iso_hub_prices_history: chain 840's FW31 taught build_coverage.last_run the hub histories' Appended: line, load.py's coverage_stale still read the first Retrieved: line. 12 and 13 Dec: held_public found news_stories ids (internal) in docs/redivis/release-full/variables.csv (chain 885's staging) and stopped the run before the live set, the commit and the Redivis draft: no Daily prices commit on 12 or 13 Dec.
- 10:45 Mends on task/c900-daily-mend (e4566fb89): load.py reads the header by build_coverage's rule; the ids of news_stories and large_load_statements removed from three release-full descriptions (held_public --only: nothing new); sync.py resolves or aborts a stopped merge. Tests: tests/test_c900_load_header.py, tests/test_c900_sync_merge.py, and test_session59, test_session65, test_session10000_sync_retrieved pass.
- 10:47 epa_avert.py --offline under the data lock: epa_avert_co2_rates_annual 604 rows, epa_avert_marginal_co2_hourly 17,520 rows; validator exit 0. Not yet in coverage.csv: registration after part A (sources.csv rows written by the connector, left modified in main).
- 10:55 Part A drafted: docs/accelerator/impact_pathway.md, every figure printed by runs/c900/impact_pathway.py (output runs/c900/impact_pathway.out, labels A0 to G4). The four Decisions records recomputed from the page files equal chain 840's figures of 10 December to the ton.
- 11:00 The push guard refused the merged main: 10 page-consistency tests failed on the page files of 12 and 13 Dec (push_guard put 593749065 on wip/red-dm-2026-12-13). Main returned to origin/main, as the daily run's own rule does; only the run's generated records (coverage, archive manifest, Redivis record, sources, findings_recompute, coverage.md, llms.txt) replayed onto task/c900-daily-mend (c6e712047; tests 378, 410, 275, 3298, 2718, 1008, 505 pass). scv_freeze check exit 0; no site file in the branch. Pushed 10:59 to task/ (run 49270626079).
- 11:05 Drive C was full (42 MB free). Removed seven clean, pushed worktrees of earlier chains (c790d, c795h, c701e, c795b, c118, c119, c370; none held a junction another used): 13 GB free.
- 11:13 Part B walked on a local build of main 1337b9875 (internal view, 1440 and 1280 px, runs/c900/walk_monday.mjs): no sideways scroll, no page error. Decisions shows record 4 at EIA's fleet heat rate since chain 870 (+718,431 t, +60,612 t; same sign); part A corrected to give both heat rates. Research: only the written wording is taken without a model (runs/c900/research_check.py). docs/reviews/demo-2026-12-14.md written.
- 11:19 task/c900-daily-mend merged (861a10f0f, run 49270626079). Deploy success 11:29; after snapshot c900-after-mend, compare with c900-before: 29 pages, 0 differences (expected: no site file in the mend).
- 11:15 to 11:30 Part C on wip/c900-C (cut from origin/main 861a10f0f): warehouse/derived/battery_as_bounds.py, site/data/battery_as_bounds.json, replication CSV, .py and .do, the block AncillaryBounds.tsx (internal view and ERCOT only) and docs/methods/battery_stack.md's new section. Default case Jan to Aug 2026, USD per kW: model 17.10, fleet awards 3.00 (17.5 percent); the 4-hour class was awarded 0.01. Agrees with the session 178 line (2.1378 and 0.3747 a month). 3,790 related tests pass. Lands after 22:30 UTC, not before (demo path).
- 11:31 to 11:58 The AVERT tables registered on task/c900-avert (1ea9e8bac): source rows (epa:avert_rates, epa:avert_rdf), a sector rule (power;carbon), coverage rows under the lock, license record, codebook files and documents, held out of v1 and out of the live catalogue as the other late tables are (no Redivis upload). Without them tonight's 17:00 data run would stop at coverage. Tests: 145 registration tests pass; the wider 3,317 fail 4 node and page tests that main fails the same way with a local build present. scv_freeze check 0; reviewer links on a local build 599 pages, 0 faults. Before snapshot c900-before-avert 11:58; pushed 11:58.
- 12:05 Part D: SPP's 2025 gap checked (runs/c900/spp_gap.py, .out; SPP's March 2025 monthly file requested once, robots address serves the portal app, no rules): the definition matches 2019 and 2024; SPP's public files equal the table; the monitor's own report gives 1,382 (p. 54) and "just over 1,300" (p. 82) for 2025. SPP stays internal. docs/methods/curtailment.md corrected and extended (curtailment tests pass but test_session149_map, which fails on main too).
- 12:15 The curtailment note change taken off this branch (its page opens to a reviewer): row AF9 of after_freeze.md, the text in runs/c900/curtailment_c900_proposed.md. Part E: ercot.com robots read, 13 ERCOT documents read once each under the lock (runs/c900/ercot_overviews.py): 16 rows in the internal table analysis_internal/ercot_large_load_overview (approved to energize from 31 May 2023, overviews' peaks June to October 2026); docs/reviews/ercot-large-load-history-2026-12-14.md; row AF10 for the method note.
- 12:12 Part C walked on a local build of wip/c900-C (runs/c900/walk_c.mjs): the block drawn in the internal view for ERCOT at 1440, 1280 and 390 px, no sideways scroll; absent for CAISO; a visitor gets the in-review page and no block; the three replication files answer 404 to a visitor as every /battery/ file does (site/proxy.ts CLOSED_FILES).
- 12:16 Part E, Oncor: www.sec.gov robots read; 62 SEC requests through the connector's client (submissions, 20 earnings 8-Ks' indexes and Exhibit 99.1, 20 10-Q/10-K); 27 rows in the internal table analysis_internal/oncor_lci_queue (runs/c900/oncor_queue.py). Queue stocks only, no wait.
- 12:24 Part A: California's line added to section 2 [E4]: CEC decks fetched after robots (4 PDFs, energy.ca.gov), 23,278 MW of data-center capacity requests reported in December 2025 by utilities in CAISO; runs/c900/cec_read.py reprints it. PNNL-38441 not read: its redirect host pnnldoc.pnnl.gov answers 403 to its robots file.
- 12:26 Part E, Ontario (Canada): IESO Application Status JSON, 15 copies (Archive 2019-2026 plus today); 248 load proposals followed; internal table analysis_internal/ieso_load_waits.csv (364 rows); runs/c900/ieso_waits.py; AF11 for the method note. AVERT landing: tests passed, build running at 12:24.
- 12:26 Part C build: check-reviewer-links passed (599 pages, 1,864 links, 0 faults; port 4943 released).
- 12:29 Part A rerun on main after the 12 December replay: one line changed (ercot_large_load_status's last run in coverage, 5 to 12 December); every figure the same. Output replaced.
- 12:33 AVERT registration landed: merge 01950e859 (run 49280917741, checks success 12:27:07); Vercel success 12:32:41. Snapshot c900-after-avert against c900-before-avert: 29 pages, 0 differences (expected: no page reads the registration). epa_avert_co2_rates_annual and epa_avert_marginal_co2_hourly are in coverage.csv on main.
- 12:36 Notes landing started: task/c900-notes-1 (ee36abf02), one commit from origin/main 01950e859 with the 40 document and script files; before snapshot c900-before-notes (29 pages, 0 failed). Held off main and out of the new commit: runs/c900/spp_raw/ (SPP's terms need written permission), runs/c900/walk/, walk_c/ and ask_spend/ (internal pages). They were pushed earlier on wip/c900-notes, whose history still holds them; a force push to rewrite it was refused, so that branch is left for Samuel to delete. Notes continue on wip/c900-notes2.
- 12:56 Part C: wip/c900-C merged with origin/main 01950e859 (0ee832eb4, pushed). Tests on the merge: Part C's own and the first 120 of 400 related files, 1,112 passed, 65 skipped. Two failures seen in a wider run are environmental and fail on main too: test_audit_prices_5's node legend test (node_modules present; the gate skips it), test_session1011's llms copy (a stale site/content from an earlier build; the gate has none). Lands after 22:30 UTC.
- 13:02 Notes landed: merge 8e8b34acd (run 49287557285, checks success 12:57:01); Vercel success 13:01:54. Snapshot c900-after-notes against c900-before-notes: 29 pages, 0 differences (expected: documents and scripts only). Main checkout at 8e8b34acd. The next notes landing will carry what is on wip/c900-notes2 since.

- 13:05 Part E, PG&E (California): its quarterly earnings slides (SEC 8-K exhibits, 11 decks fetched) give the data-center pipeline by stage, February 2025 to September 2026; 56 rows in the internal table analysis_internal/pge_data_center_pipeline.csv (runs/c900/pge_slides.py). CenterPoint's releases name no queue figure (runs/c900/centerpoint.out).
- 13:06 Part E, Dominion: 12 earnings exhibits from the SEC hold no data-center capacity figure (risk factors only); recorded under leads.
- 13:07 Part E, Southern, Entergy, Xcel, AEP: SEC earnings exhibits searched; only AEP's state GW figures (two dates, system-wide); recorded under leads, no table.
- 13:09 Part B on the deployed site (runs/c900/walk_monday.mjs against erw-flame.vercel.app, internal view; output kept on the data machine): the same battery CO2 rows (4,721 t; -9,942 t). The Grid page's first load served a copy from the hourly file of 11 December (hour 2026-12-08 05:00 UTC, 'EIA has published nothing newer'), the second the refresh of 13:05 (2026-12-13 04:00 UTC). The demo sheet now says: load the Grid tab twice; reload once if the hour is days old.
- 13:12 Part D: SPP's twelve monthly VER files of 2025 fetched (11 requests; kept on the data machine) and compared with spp_curtailment_daily: every month equal to 0.1 MWh; wind redispatch and manual 11,507,105.8 MWh, 1,313.6 MW, the table's figure. No revision explains the gap to the monitor's 1,382 MW (p. 54); its p. 82 ('just over 1,300 MW') agrees with SPP's data. runs/c900/spp_months.py; its output stays on the data machine.
- 13:13 C905-1 (window 905's request, wip/c905-thesis at f62fded6d): lands combined with the notes, without its two method-note changes (docs/methods/thesis.md, thesis_builder.md: pages open to a reviewer), which wait as row AF12. The branch head has moved on to de4abc112; the row's head is landed.
- 13:14 Combined landing pushed: task/c900-land-2 at fe8a8eda2 (run 49294661220): C905-1 (f62fded6d merged; the two thesis notes kept at main's text, AF12) and the notes since 8e8b34acd. Before snapshot c900-before-land2 (29 pages, 0 failed). Frozen files in the diff: 0.
- 13:15 AF9 is not held by the freeze: /data/methods/curtailment is shut to a reviewer by NEVER (site/lib/reviewer.ts). The note's SPP paragraph (page 54, the check of 14 December, the twelve months) is applied on wip/c900-notes2 as one changed line against main; it lands after 16:15 UTC. Test 17080 pins only sections left alone.
- 13:22 Part E: four more leads read; none lists load requests. Berkeley Lab's three large-load reviews are summaries of other reports; PSE's queue address is gone (404); CAISO's EL26-71 report (20 July 2026) has no load list; FERC's ISO-NE order (EL26-72) quotes 'a couple hundred MW of large loads in the formal study phase' (ISO-NE, 27 March 2026). Recorded under 'Leads not read'; runs/c900/lbnl_lll.py.
- 13:28 Part E: large_load_waits brought current (6 requests to the publishers, robots read first; 490 of 1,500 across sessions). 2,819 rows (was 2,745); 32 waits newly measured; the summary was rebuilt (150 rows, 53 changed; Alberta's median request to energized is 5.55 to 8.77 months, was 8.66 to 10.66, moved by one short wait). Row AF13 for the method note.
## To finish (if this window stops before Part C lands)

Part C (`wip/c900-C`, head `0ee832eb4`, merged with main 01950e859) lands only after 22:30 UTC on 14 December (after
the demo window of 21:00 to 22:30 UTC, and outside 14:00 to 16:15 UTC). From the data machine's main checkout:

```
cd C:/Users/Shared/Documents/erw && git pull --ff-only origin main
.venv/Scripts/python.exe scripts/freeze.py status            # exit 0: no REVIEW_FREEZE
cd C:/Users/Shared/Documents/erw-c900c && git fetch origin && git merge --no-edit origin/main
C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe scripts/scv_freeze.py check > ../erw/runs/c900/c_scv.out 2>&1; echo "exit=$?"   # 0
C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe -m pytest tests/test_c900_as_bounds.py -q > ../erw/runs/c900/c_own.out 2>&1; echo "exit=$?"
cd site && node scripts/check-reviewer-links.mjs --port 4943 > ../../erw/runs/c900/c_links.out 2>&1; echo "exit=$?"   # needs a build: npm run build first if site/ changed
cd C:/Users/Shared/Documents/erw && node site/scripts/snapshot-live.mjs take c900-before-C
cd C:/Users/Shared/Documents/erw-c900c && git push origin HEAD:task/c900-as-bounds
# when the merge's Vercel status is success:
cd C:/Users/Shared/Documents/erw && node site/scripts/snapshot-live.mjs take c900-after-C && node site/scripts/snapshot-live.mjs compare c900-before-C c900-after-C
```

Expected: 0 differences on the 29 live pages (the block is internal only; /cost-of-power/battery shows a visitor the
in-review page). The block reads `site/data/battery_as_bounds.json`; rebuild it with
`.venv/Scripts/python.exe warehouse/derived/battery_as_bounds.py` only if battery_stack_monthly or
ercot_storage_dam_awards_monthly changed.

### The other landings still queued (written 13:31 UTC)

- **After 16:15 UTC (outside the deploy cutoff), one combined `task/` branch from main:** C915-1
  (`wip/c915-private-data`, its head when landed; a new address `/data/methods/private_data` that no page links to:
  prove it with `check-reviewer-links.mjs` on a local build, which the method notes need), C910-2 (`wip/c910-notes`,
  documents only), and `wip/c900-notes2`'s documents since the second landing (among them row AF9's one changed line
  in `docs/methods/curtailment.md`, whose page a reviewer cannot open). Snapshots before and after; 0 differences
  expected on the 29 pages.
- **After 22:30 UTC (Monday's path, /internal/research):** C910-1 (`wip/c910-research-land` at `ef2af86c6`) then
  C910-4 (`6e830f023`, on top of it), with Part C, or Part C alone first. After landing, the row's check on the data
  machine: `set RESEARCH_GENERAL=off`, `run_twenty.py --questions warehouse/analysis/research/thirty_c910.json`
  (expected 17 answered, 13 refused).
- **Not requested:** C910-3 (waits on Samuel's ruling, question 4 of window 910's review page).
