# Chain 998 progress (lab-desktop window 4, sessions 42000 to 42999)

The goal: Samuel's word of 24 December 2026: a Thesis Builder report on power for AI datacenters that does not wait for the grid, polished enough that a venture
investor would pay for it. Branch `wip/c998-thesis-aipower` only, worktree `erw-c998`, from `origin/wip/c975-thesis-store`. Nothing lands. No file under `site/`
is changed, the warehouse's tables are read only, no npm, no build. Model spend: USD 0 (the fillers, readers and writers are agents of this session).

**If this window stops here:** (09:33 UTC, 24 December) part A: the store is built by `bash docs/state/c998/store.sh gas_young gas_listed fuelcells sites batteries reactors buyers_rules funders mend_A mend_B
mend_C mend_D` (704 of 716 cells stand; 77 companies, 240 events, 36 startups' cards; every part in `docs/state/c998/fills/`, its second reader's marks in `docs/state/c998/marks/`). Round 2, by
`docs/state/c998/round2.md`, writes `agent/aipower/lists/fill2.json` and `fills/round2_cards.json`; then `bash docs/state/c998/course.sh` makes `sheet2.json`, a second reader (by `marker.md`) writes
`marks2.json`, `cards.py merge` takes the cards, and `course.sh` goes on to its gather step and then the writing. The writer is given `thesis_brief.md`, `tables_note.md`, `press_notes.md`,
`funders_checked.md`, `cards.json` and `charts/` besides what the course's task names. Do not run `store.sh` again after `fill2.json` is there: it makes fill 1 anew, and round 2 stands on it.

| Part | What | State |
|---|---|---|
| A | The checked store | round 1 done: 1,040 cells read by second readers, 65 of them wrong; most of those written again and read again, the rest left out; round 2 running |
| B | The form | done 09:14: chain 996's `a_thesis_form.md` (eight theses of seven firms, form only; the prompt called it `form.md`), built into `docs/state/c998/thesis_brief.md` |
| C | The thesis by the course | |
| D | Up to four passes, three fresh readers after each | |
| E | The designer's brief | |
| | `docs/reviews/review-2026-12-24-thesis-aipower.md` | |

## Decisions made without a person

- `docs/state/c975/course.sh` goes to chain 975's own folder and does not know this niche, so `docs/state/c998/course.sh` runs the same `course.py` here.
- "Warehouse reads only" is read as the data tables. The store's own files (`warehouse/thesis/lists/store/`, text in the repository) are written on this branch, as chain 975 did.
- The course's store has no cell for problem, solution, founders, people, founded or place: `docs/state/c998/cards.py` holds them under the same rules.
- The course bars a trend or a title about batteries. Batteries are in this niche by Samuel's word: they stand in the tables and the text, not in a trend's title.
- The course's store stops asking once its least numbers are met, so the mends and later news are made part of the first fill (`mend_A` to `mend_D`), and `store.sh` builds the store again.
- `course_check.py`'s word range became a setting (`THESIS_COURSE_WORDS`, its default unchanged): 34 startups on seven facts do not fit in 7,500 words. Nothing else of the check changed.
- The thesis tests (182): one fails, `test_session15201_thesis.LongSpanLead.test_a_short_span_and_a_missing_point`. It fails the same on chain 975's branch, without this chain's change; not mended here.
