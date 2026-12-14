# The three extraction patches on one branch: what each does, its test, its trial, and what applying it takes

Energy Research Warehouse (ERW), chain 910, session 23006, the code machine, 14 December 2026. The readers of sessions 23001 to 23003 each left a patch described and not applied (`docs/reviews/extraction-read-2026-12-14.md` on `wip/c910-notes`). This session put the three on one branch, `wip/c910-extraction`, cut from `origin/main` at `861a10f0f`, each with a test and each with its reader's trial run again against the branch's code. Code and tests only: no table was written, no model was called, no request was made, nothing was deleted, and no file of `site/`, `CLAUDE.md` or `.claude/` was touched.

Beside this note: [`extraction_patches_trial.txt`](extraction_patches_trial.txt) (the three trials' prints, whole) and [`extraction_patches_tests.txt`](extraction_patches_tests.txt) (every test file run, each call's exit code, the skips).

## Read these first

- **Landing is not the same step for the three.** What reaching `main` does, patch by patch:

| Patch | What landing changes | What changes a stored row |
|---|---|---|
| Deals, `fields.reread` | Nothing. The function has no caller: no table changes by landing it | A caller that does not exist yet, written and run on the data machine under the lock |
| Policy, `warehouse/policy/fields.py` | **`policy_actions`, at the next run of the connector, with no further step.** `warehouse/connectors/policy_sources.py` (the daily run's step `policy_sources`, `warehouse/run_daily.sh` line 331) reads the fields of every document it lists again on every run | The daily run itself |
| Facilities, `STATUS_WORDS` | What a new extraction reads (`warehouse/datacenters/extract.py`, the daily run's step `datacenters`) | Nothing in this patch: the row stored as permitted stays as it is |

- **So the policy patch should not land before its changed rows have been read on the data machine.** A push of this branch to `wip/` lands nothing. The order that keeps the reading before the load is under "2. Policy", "What the data machine must do".
- **Every count of the readers was confirmed from the branch, none differs.** Deals: 13 of 106 rows change, 6 kind faults and 10 status-missed faults go, no other value changes, a second pass changes nothing. Policy: of 2,230 rows the instrument changes on 93, the status on 87, the docket ids on 39, 35 rows gain a date and none loses one; the digest of every changed value is the reader's, `3ef669b820787faa`. Facilities: the row stored as permitted whose words say "trees were cleared" is no longer read as permitted, and no other line of the reader's print changes.
- **No test failed.** The three new files: 45 passed. The 93 other test files that name a changed module or import a module that imports one: 1,371 passed, 29 skipped, 0 failed, in seven calls of at most 15 files. So no clean copy of `origin/main` was needed to tell an old failure from a new one. The 29 skips are cases that want something this worktree does not hold: a table (`energy_deals` 14, `policy_actions` 1, `policy_reads` 2, others), the site's `node_modules`, a saved file. They run on a machine that holds the tables; the tests file lists each with its reason.
- **None of the three code files is frozen.** `scripts/scv_freeze.py files`, run in the worktree, lists 339 files, every one under `site/`.

## The branch

| Commit | Patch | Files |
|---|---|---|
| `6b85dd947` | Deals | `warehouse/deals/fields.py` (24 lines added, none changed), `tests/test_session23006_deals_reread.py` |
| `ffb8404b8` | Policy | `warehouse/policy/fields.py` (43 lines added, 9 taken out), `tests/test_session23006_policy_fields.py` |
| `6f57ebd3e` | Facilities | `warehouse/datacenters/facility_fields.py` (one pattern, three comment lines), `tests/test_session23006_facility_cleared.py` |
| the commit after | This note and its two files | `docs/state/c910/`; and two cases moved between tests of the policy and facilities files, so that each test named "as before" also passes on the code before the patch |

Each patch is its reader's, as written. The policy patch is the file `runs/c910/policy_fields.patch` of session 23002, applied whole with `git apply` (it applied cleanly; no hunk was put in by hand). The deals function and the facilities line were put in with the editor from the diff in each reader's report. The three modules on `wip/c910-notes`, where the readers ran their trials, are the same as on `origin/main` (`git diff --stat` between the two is empty for the three folders).

## 1. Deals: `fields.reread(row, evidence, text)`

**What it does.** For a stored row of `energy_deals` whose `fields_version` is `upgraded`, it reads two fields again with what `fields.upgrade` did not have, the row's evidence sentences and its stories' words, and no model: `kind`, by `kind_of` as a new extraction passes it; and `stage`, from the first evidence sentence that says one (`stage_from_words`), only where `status` and `stage` are both empty. It returns the row (a copy) and its notes.

**It has no caller, and it changes no table by landing.** Nothing under `warehouse/` or `scripts/` calls it. The test holds that line too (`NoCaller`): when a caller is written under `warehouse/deals`, that test is the one to change, with the caller's own test beside it.

**The test** (`tests/test_session23006_deals_reread.py`, 12 cases, made-up rows, each built as the table holds one, a row of before session 2232 passed through `upgrade()`): a row whose kind changes with its evidence (other to project_finance on a credit backstop) and nothing else of it moves; the same row unchanged without the evidence; a nuclear loan whose stories say restart; a row with an empty status that gets the stage signed from the words, its status left for the caller; the first sentence that says a stage wins; a stored status or stage never replaced; a row of `fields_version` 2232, 2236 or empty returned unchanged; a second pass that changes nothing. Against the module before the patch 10 of the 12 fail (no such function) and 2 pass (the made-up rows as `upgrade` reads them; no caller).

**The trial** (part 1 of the trial file):

| | The reader (session 23001) | From the branch |
|---|---|---|
| Rows changed, of 106 | 13 | 13 (D001, D013, D021, D024, D026, D030, D051, D069, D076, D080, D081, D088, D103) |
| Kind faults removed | 6 | 6, and 0 kind changes off the reader's grade |
| Status-missed faults removed | 10 | 10, and 0 stages set where the reader graded the status otherwise |
| Any other value changed | none | 0 rows (every key but `kind`, `kind_basis` and `stage` compared) |
| A second pass | changes nothing | 0 rows changed |

The reader's dry run of every model-free rule (`deals_reread_refinish.py`) was also run against the branch: its print is the reader's to the letter (32 marks removed, 4 right values changed). Those other rules are not on this branch.

**What it does not do.**
- It sets `stage`, not `status`. The "status missed" faults leave the column the Roundup prints only when the caller writes the status from the stage, as `extract.py` does for a new extraction (session 2259: where the stage is one of announced, signed, closed, cancelled, rumored).
- It returns the stage's words only inside its note. The caller that writes `stage_text` to `energy_deals_evidence` reads the span with `fields.stage_from_words` on the same sentence.
- It reads no row of another `fields_version` (the 61 rows of version 2232 the mended extractor wrote).
- It reaches no other class: place, the AI tag, USD, the parties, a row that is not a deal. The reader's trial of those rules changes 4 values graded right on the sample; using them, and dropping a row, wait on a ruling.
- Its effect on the other 423 upgraded rows has not been read by anyone. The 106 are all the evidence there is.

**What the data machine must do to apply it** (a ruling first: item 1 of "For Samuel's ruling" in the readers' summary).
1. Write the caller, with its test: a script that takes the data lock (`warehouse/lock.py`), reads `energy_deals`, `energy_deals_evidence` and `news_stories`, and for each row of `energy_deals` with `fields_version` `upgraded` (529 of the 590 rows on 14 December, by the reader's count) gives `reread` the row, the `evidence` cells of the rows of `energy_deals_evidence` whose `deal_id` is the row's `event_id`, and the titles and summaries of those rows' `story_id`s in `news_stories`.
2. Run it first as a dry run that prints every note and writes nothing. **Every changed row is read before anything is written**: 13 of 106 changed on the sample, and the other 423 of the 529 have never been read against this function, so how many of them change is not known.
3. Then, under the lock: write `kind`, `kind_basis` and `stage` on the changed rows, the stage's span to `stage_text`, and the status from the stage as in the first bullet above; leave `fields_version` as `upgraded` (a second pass changes nothing, so the script may be run again).
4. The validator, the coverage builder and the loader as gates, never piped; `energy_deals` is in the live set (`warehouse/supabase/live_set.yaml`), so the changed rows are read before the load, and rule 8 holds for that load as for any other.

## 2. Policy: `warehouse/policy/fields.py`

**What it does**, rule by rule (the reader's hunks; each is marked "chain 910" in the file):

| Field | The change |
|---|---|
| `instrument` | A "Reasonable Period of Time" notice and a licensee's "Failure To File" are notices, not applications; "request for comment(s)" no longer makes an application; "Scoping Comment Sessions" and a "Site Review" are a meeting; a release that "Schedules ... Outreach" (a meeting, hearing, workshop, webinar, open house) is a meeting; a release that "Licenses" or "Authorizes" is an order; "Issuance of Multiple Exemptions", "...; Exemptions" with "Notice; issuance." and a construction permit with "Notice; issuance." are orders |
| `action_status` | Follows the instrument (filed to issued, announced to scheduled or issued); a cancellation is withdrawn; a "Termination of License ... Soliciting Comments" is proposed, not withdrawn |
| `dates` | "plans to issue an EA by" and a schedule's "Issuance of Notice of Availability of the draft or final (supplemental) EIS" give a review date; "Issuance of (the) Final Order" or "License Order" gives a decision date; a permit "immediately effective ... issued on" gives its effective date |
| `figure_value` | "dekatherms/day" and "Dth/day" are read as Dth/d |
| `docket_ids` | The labels "OE Docket No." and "ASLBP No." come off; a "CEQ ID" is no docket; a bare "446" after "50-445 and" becomes "50-446" |
| the evidence columns | A footnote's rule line, and the footnote marks before it, come off the end of a span |

**The test** (`tests/test_session23006_policy_fields.py`, 27 cases, every title, docket and text made up in the wording of the reader's examples P029, P037, P042, P045, P049, P053 and P055): one case a changed rule (an instrument that moves from application to notice and the status that follows it to issued; the releases; the exemptions and the permit; the meeting called off; the termination; a review date gained from "plans to issue an EA by" with its next step; the schedule's lines; the permit's effective date; 536,903 Dth/d; a docket id with its label taken off, the CEQ identifier dropped, the fragment completed; a rule line taken off a span), and one case for each wording the reader narrowed, which must not change:

| The narrowing | What the test holds |
|---|---|
| The plural "exemptions" | "...; Environmental Assessment, Finding of No Significant Impact, and Exemptions" with "Notice; issuance." stays an environmental review, issued |
| "notice of availability of the draft EIS on" | A draft's past notice of availability gives no date |
| "issue an EA by" under a revised schedule | The date an earlier notice gave ("a Notice of Intent that informed the public that Commission staff plans to issue an ... (EA) by March 2, 2026") gives no date; the revised schedule's own date is taken |

Against the module before the patch 19 of the 27 fail, each a changed rule, and 8 pass: the three narrowings and the five cases named "as before" or "still" (the tests file lists them by name).

**The trial** (part 2 of the trial file; the file before is `origin/main`'s, the file after is the branch's; every row of the main copy's `policy_actions`, from the stored printed text where this machine holds one and the row's own text elsewhere, without the Register's record, as the reader ran it):

| | The reader (session 23002) | From the branch |
|---|---|---|
| Rows | 2,230, of them 1,618 from a stored printed text | the same |
| `instrument` changes | 93 | 93: application to notice 65, announcement to meeting 11, notice to order 9, announcement to order 5, notice to meeting 3 |
| `action_status` changes | 87 | 87: filed to issued 63, announced to scheduled 11, announced to issued 5, issued to scheduled 3, scheduled to withdrawn 2, filed to effective 2, withdrawn to proposed 1 |
| `dates` | 35 rows gain a date, none loses one | 35 gain, 0 lose: a review date on 27 rows, a decision date on 7, an effective date on 2 |
| `next_step_date` | 29 | 29 |
| `figure_value` | 1 (536,903 Dth/d) | 1 |
| `docket_ids` | 39 | 39 |
| Rows whose evidence spans change | 92 | 92 |
| Digest of every changed value | `3ef669b820787faa` | `3ef669b820787faa` |

The branch's print is the reader's line for line, but for two summary lines this session's copy adds. The file before the patch gives the table's own instrument on 2,198 of the 2,230 rows, so the trial reads as the connector does on all but 32.

**What it does not do.**
- The place (`policy_sources.py`), the model's sector and significance, and the 24 rows never derived are untouched.
- Not read: a technical conference that "will convene", a site review's own date, a date or figure past the first paragraph where no printed text is held, a capacity under "Summary of the Proposed Project", "NRC Proposes Rule" as proposed, a loan closed as an award (a ruling).
- Docket ids, counted here on the branch's rule over the same table (`runs/c910/x_docket_forms.py`, read only): one fragment is completed (the reader's P029), and no row holds a bare number of one to three digits afterwards; **25 ids on 25 rows still carry a mark or a label the patch does not take off** (": BOEM-2025-0120" from "Docket ID: BOEM-...", "LICENSE NO. 11-27680-01MD", "BPA FILE NO.: BP-27", "ORDER NO. 914").
- The fragment rule would read a bare number after any id of the form NN-N or NNN-N as its fragment, a FERC project number too ("Project Nos. 137-242 and 77" would give "137-77"). No row of today's table has that form.
- A title or action line that holds "cancelled" or "cancellation" is withdrawn whatever is called off. Two rows today, both meetings.
- The trial ran without the Register's record (`effective_on`, `comments_close_on`), which this machine does not hold. The connector derives with it, so a row's `dates` and a status of effective can differ from the trial's print on the data machine.

**What the data machine must do.** There is no script to call: the connector applies the patch by running.
- On each run `policy_sources.py` derives the fields of every document it lists (the Register's window from 2025-10-01, and the releases its feeds still show): from the printed text where the machine's store holds it (`warehouse/raw/policy_sources/fr_text`; `pf.derive` at line 573), else from the record and summary (line 926), a release from its own words (line 690).
- It keeps the stored fields, old rules and all, for a document whose text was read before and is not in that machine's store (`keep_held`: on GitHub's runner, which has no store), and for a held row the run no longer lists (`fill_bare` fills only a row with no fields). So after landing the table can hold fields of the old rules and of the new side by side, and which rows change depends on the machine that runs. This session did not run the connector (it makes requests), so that split is read from the code, not counted.
- To keep the reading before the load:
  1. On the data machine, in a worktree of this branch, a trial run that writes nothing under `warehouse/output`: `policy_sources.py --out-dir <a directory elsewhere>` (session 154's option; no lock, since it writes outside `warehouse/output`; it makes the connector's usual requests within its ceilings).
  2. Compare the trial's table with the stored one on `instrument`, `action_status`, `dates`, `next_step_date`, `figure_value`, `figure_unit`, `docket_ids` and the three evidence columns, and **read every changed row**. Part 2 of the trial file lists this machine's changed rows by field, each with its title and its value before and after, to read against.
  3. Only then land the branch through a `task/` branch. The next daily run writes the fields under the lock as it does every day, and its loader carries `policy_actions` to the live set (`^policy_(actions|reads)$`).
  4. After that run: `warehouse/policy/records.py` and `warehouse/policy/monitor_site.py --daily` follow in the daily sequence (the records' status histories hold the instrument and the status); then `scripts/check_policy.py`, which this session could not run (see "Not done").

## 3. Facilities: "cleared" as permitted

**What it does.** One pattern of `STATUS_WORDS` in `warehouse/datacenters/facility_fields.py`: `\bcleared\b` becomes `\bcleared (?:by|for|to)\b`. "Trees were cleared" gives no status; "cleared by the commission", "cleared for construction" and "cleared to build" give permitted as before, and the span now holds the word that follows.

**The test** (`tests/test_session23006_facility_cleared.py`, 6 cases, made-up sentences): land cleared is no status (four wordings); cleared by a body or for a purpose is permitted; the other words for permitted (approves, approved, granted, rezoned) are as before; an earlier status in the list still wins; a later word is read where the bare word no longer is ("trees were cleared; developer plans a campus" is announced); only the one pattern changed. Against the module before the patch 4 fail and 2 pass (the two named "as before").

**The trial** (part 3 of the trial file; the reader's `facilities_wordrules.py` with the branch's `extract.py` and `facility_fields.py`):

| | The reader (session 23003) | From the branch |
|---|---|---|
| X29 (`datacenter:9af90d03d8a02efc`, stored permitted), what the rule reads from the cluster's words | permitted, from "cleared" | nothing |
| The other 31 rows written on 12 and 13 November | | each line as the reader's |
| The 60 sampled rows, fields the word rules would fill | country 19, state 3, status 2, power source 1 | the same |
| The 121 upgraded rows with one story no other row holds | country 33, state 5, status 5, power source 1 | the same |

The branch's print differs from the reader's on the one line of X29, and on the lines this session's copy adds.

**What it does not do.**
- It changes no stored row. X29 stays permitted in `datacenter_projects`, and in what `datacenter_facilities` derives from it, until the row is extracted again or corrected by a ruling. The patch reaches rows a later extraction writes.
- It does not prove where X29's stored status came from. The reader calls the word rule the likely source; the extraction logs of 12 and 13 November are not on this machine.
- "Cleared for" and "cleared to" are still read as permitted where no permission is meant ("land cleared for the campus", "trees cleared to make way"). The pattern is the reader's; such wordings were not counted.
- The other two wrong statuses of the 30 newer rows (X23 announced from "plans global backbone expansion", X13 cancelled) are untouched.
- The reader's item 1 (the stated country in `warehouse/derived/datacenter_facilities.py`) is **not built**, as the reader and this session's brief say: it is not ready and it changes what a page counts. Items 2 and 3 (the word rules over the older rows; the country list) are not built either. Nothing on this branch drops a row.

**What the data machine must do.** Nothing to apply. Once on `main` the daily run's `datacenters` step reads the narrowed word for the facilities it extracts from then on. Whether X29 is corrected is the owner's ruling, with the other stored rows (items 2 and 3 of "For Samuel's ruling").

## The trials: how each was run

Each reader's script was copied into this worktree's `runs/c910/` (not in git) and run from the worktree's root with the main copy's path as its argument. What each copy changes from the reader's script, and nothing else:

| Copy | The reader's script | Changed |
|---|---|---|
| `trial_deals_patchcheck.py` | `deals_reread_patchcheck.py` | The module is loaded from this worktree and its own `reread` is called (the reader's script carried the function's body beside the module); the reader's two working files are read from the main copy; three lines added to the print (the module's path, the rows where any other value changed, the rows a second pass changed) |
| `trial_deals_refinish.py` | `deals_reread_refinish.py` | The two working files' paths only |
| `trial_policy.py` | `policy_trial.py`, with the digest that `policy_trial_file.py` also prints | The block that set the mends on a second copy in memory is gone, because the branch's file holds them: before is `origin/main`'s file (written by `git show 861a10f0f:warehouse/policy/fields.py`), after is the worktree's; the table and the printed texts are read from the main copy; two summary lines added |
| `trial_facilities_wordrules.py` | `facilities_wordrules.py` | `extract.py` and `facility_fields.py` are loaded from this worktree; the working file and the tables are read from the main copy; four lines added (the modules' paths, the pattern in use, two counts after part 2) |

The tables were read in the main copy's `warehouse/output` (the checkout `erw` beside this worktree) and never copied.

## Not done, and why

- `scripts/check_policy.py` was not run: it starts `node` on the site's scripts, and this worktree has no `site/node_modules` (`tests/test_session1876.py` skips its two node cases here for the same reason). It also reads the table's stored columns, which no landing changes, so its telling run is the one after the data machine's first run. The reader named it as to be run because the docket id hunk changes ids. What was checked instead: `warehouse/policy/records.py` groups documents by the raw `docket` column (`proceeding_ids`), not by `docket_ids`, and `tests/test_policy_records.py`, `tests/test_session7002_policy.py`, `tests/test_audit_policy_4.py` and `tests/test_check_policy.py` are among the 93 files that passed.
- The connector was not run, so how many stored rows the first daily run after landing changes, on which machine, is not counted (section 2).
- The whole suite, the site build, the validator on tables and every loader: not run, by this session's brief. The landing gate runs them.
- The trial scripts are in `runs/c910/` of the worktree `erw-c910-extraction` on the code machine, which git does not hold. The readers' originals are in the main copy's `runs/c910/`.
