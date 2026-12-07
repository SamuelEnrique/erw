# D25: the weekly hunt's card, faults 1 and 4 mended, fault 5 documented and left

Chain 805, session 14506, 7 December 2026 UTC (01:45 to 02:10). Worktree `C:\Users\Shared\Documents\erw-w2h`, branch `wip/ready-hunt-words`, pushed, not landed. Line numbers are `warehouse/analysis/findings/hunt.py` at origin/main `171e5dd52`.

## At the top

- **Fault 5 is NOT mended**, by the coordinator's correction during the work: the count is test 1's and decides it. No code for it was ever changed, so nothing was reverted. One test documents it; a candidate wording is below, not applied.
- **Fault 4's rule (a) is my reading of the brief**, for Samuel to accept or tighten: a figure is printed at least to its own first digit. A stricter rule (two significant digits) was not taken; under mine 0.149 at one decimal still prints "0.1".

## Fault 1: "The three tests", "5 of 3"

- **Cause.** Lines 599 to 600: the box's label was the literal "The three tests" and its count `passed of 3`, a fixed 3, while `test_claim` has returned five tests since session 316.
- **Mend.** Label "The tests" (the words `deep/builder.py` already uses), count `passed of len(c["tests"])`. The key names and "years on its side" are as they were.
- **Test, failing before and passing after.** `TheTestsBox`: `test_the_two_drafts_passed_five_of_five`, `test_the_count_is_over_the_tests_that_decided`, `test_no_box_prints_more_passed_than_there_are`, `test_the_label_names_no_number`.
- **Existing tests changed.** None: no test and no site file held "The three tests" or "of 3" for this box. The site draws `c.label` as text (`FindingCard.tsx` line 136) and uses it in a hover key only through a grid-name lookup.

## Fault 4: "0.1" for 0.052, and three numbers that do not subtract

- **Cause.** Lines 378 to 379: `val` prints every figure with the pattern's fixed `decimals` (1 for `stress_day_imports`) through `common.fmt`, the cards' one formatter (fixed decimals; no significant-digit helper exists in the folder). Used at 383 (fact line), 466 (caption), 597 (box "The claim") and 596 (the chart's `decimals`, which `card_image` prints the marked point and the first year's line with).
- **Mend.** New `hunt.claim_decimals(P, c)` returns (decimals of the two values, decimals of the change): the smallest count from the pattern's own to four more at which (a) none of first, last and change, when not zero, is smaller than one unit of the last printed digit and (b) printed last less printed first equals printed change, checked on the printed strings. When no count does both, the change gets one decimal more than the values. The four places above use it; `val`'s signature is unchanged.
- **Result.** ERCOT: 0.54, 0.05, a change of -0.49 (was 0.5, 0.1, -0.5). CAISO: 21.6, 11.5, -10.1, as before. Whole numbers and exact figures keep the pattern's decimals. The picture was drawn and read by eye: "0.05 (2025)", "2019: 0.54" (`d25_pic/`).
- **Test, failing before and passing after.** `ThePrintedFigures`, 11 of its 13 tests failed before, among them `test_ercots_caption_subtracts`, `test_the_three_printed_numbers_subtract_on_both_drafts`, `test_no_printed_value_is_off_by_more_than_half_its_own_first_digit`.
- **Existing tests changed.** None: every pinned string elsewhere uses exact made-up figures and prints as before.

## Fault 5: "The direction holds in 5 of the 6 full years", not mended

- **What is counted.** Line 384 prints `years_held` of `years_after`. `years_held` (lines 323 and 355) is the count of full years after the first whose value lies on the claim's side of the first year's value. It is test 1's count (pass at 2 or more) and the box "years on its side". It is not a count of yearly moves.
- **CAISO.** By sides 5 of 6 (only 2020 lies above 2019). By yearly moves 2 down and 4 up. ERCOT: 4 of 6 either way.
- **Candidate wording, not applied.** Test 1's own words in place of the sentence: "5 of the 6 full years after 2019 lie below 2019's value."
- **Test (passes on unmended and mended code alike).** `TheDirectionLine.test_the_line_prints_test_1s_count_of_sides_not_the_yearly_moves`. It pins today's sentence, so a ruling that changes the words changes this test.

## Tests run

- Before any mend, the full draft of the new file: 19 failed, 5 passed, exit 1 (`d25_before.out`; that draft still held my first tests for fault 5, replaced after the correction).
- At each commit, guarded in the same shell call: the new file (5, 18, 19 passed, exit 0) and the 52 other files that import or name `hunt`, `hunt_measures` or `findings_common` (393 passed, 7 skipped, exit 0, each time; `d25_c1_*`, `d25_c2_*`, `d25_c3_*.out`).
- At the pushed head, all 53 files in one call: 412 passed, 7 skipped, exit 0 (`d25_head_verbose.out`). Per file (`d25_counts.out`), passed and skipped:
  - `test_session14506_hunt_words` 19; `test_session233` 33; `test_session251` 15; `test_session252` 7; `test_session258` 23; `test_session267` 27; `test_session286` 7; `test_session308` 7 and 2; `test_session316` 10; `test_session351` 4; `test_session355` 4; `test_session361` 10; `test_session381` 8; `test_session444` 5 and 1; `test_session720` 4
  - `test_session170` 27 and 2; `test_session1744` 5; `test_session181` 47 and 1; `test_session182` 41; `test_session12600_research_daily` 17 and 1; `test_audit_analysis_13` 3; `test_audit_analysis_5` 3; `test_c795_analysis_circular` 9; `test_c795_analysis_statistics` 10; `test_ready_held_out_analysis` 4
  - `test_session3001` 7; `3002` 3; `3003` 2; `3004` 3; `3005` 2; `3006` to `3008` 1 each; `3009` 3; `3010` to `3014` 1 each; `3015` 2; `3016` 1; `3017` 3; `3018` 2; `3175`, `3176`, `3177`, `3179` 1 each
  - `test_session8201` 6; `8206` 6; `8213` 3; `8222` 2; `test_session8900_crude_share` 3; `test_session9601_findings_phone` 3

## Commits, on `wip/ready-hunt-words`

| Commit | What |
|---|---|
| `82e4a538e` | fault 1: `hunt.py`, the new test file |
| `5c6e032c1` | fault 4: `hunt.py`, the new test file |
| `395d7acc2` | fault 5: the documenting test only, no code |

Pushed head: `395d7acc2e40dc6cfedc1a2b86da69ca8c7f28d0`, equal to `git ls-remote`. No push to main or a task branch.

## Seen and not touched

- **Fault 2's words everywhere**: the caption's "Checked three ways", the two mirrors, the log line "pass the three tests", the module's docstrings, `docs/methods/automated_analysis_findings.md` line 140.
- **Fault 3**: where "a step, not a trend" is said.
- **The tests' own words and the "How large" box keep the pattern's decimals**: ERCOT's window test still reads "-0.4 ... -0.4" beside a change now printed -0.49, and its typical move "0.3".
- **`deep/builder.py` has its own `val` and sentence** with the same fixed decimals; not changed, and not checked for the same fault.
- **The stored drafts keep the old words.** The two rebuilt cards get the same ids as the run's, so the review list would not take them again; only a newly built draft shows the mend.
- **The marked point's longer label** ("0.05 (2025)") ends a few pixels past the plot's right edge on the square picture, inside the canvas.
- **origin/main moved** after the branch was made (`docs/state/progress_c800.md`); not merged in.

## Not verified

- The full suite, the node tests, the site build and any page: only the 53 files above ran. No browser.
- The hunt was not run on the warehouse; no database, review list, network (but the push) or model was used.
- How many of the other 23 passing claims print with more decimals under rule (b): not counted (their yearly values are not in the run file).
- The 1200 by 627 picture and CAISO's pictures were drawn but not read by eye.
- No dash of either kind in the two committed files or the three messages (checked at each commit); this report was checked after writing.
