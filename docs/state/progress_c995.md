# Chain 995 progress (lab-desktop window 4, sessions 36000 to 36999)

The goal: Samuel's word of 21 December 2026. The Thesis Builder must be perfect and ready to sell by 4 January 2027, and
the ERW goes public that day with every tool that is ready. This window is the judgment the other windows lack: it
reads and tests, and builds nothing that lands. Branch `wip/c995-judgment` only, worktree `erw-c995`, from
`origin/main` with `origin/wip/c975-thesis-store` merged in. No file under `site/` or `warehouse/` is changed. No npm
install, no build, never the whole test suite. Model spend: USD 0 (no model API; the readers are agents of this
session).

**If this window stops here:** (11:16, 22 December) Part A is half done. Done: the 112 verdicts tallied (`docs/state/c995/tally/`, counts in `docs/state/c995/tally_count.out`); the renewable gas report written by hand (`docs/state/c995/hand/rng_hand.md`); three blind readers started on it beside the tool's last try (`docs/state/c995/blind/rng_x.md` and `rng_y.md`, brief `docs/state/c995/blind_brief.md`, verdicts to come in `docs/state/c995/verdicts/`; which letter is which is in `runs/c995/blind_key_rng.txt` on lab-desktop until the verdicts are in). Next: the uranium report by hand, its three readers, the line by line account and the page for Samuel. Parts B, C and D are not begun. To push: `bash docs/state/c995/push.sh` from the worktree's root (held_public over `docs/`, then the push).

## The four parts

| Part | What | Where it ends | State |
|---|---|---|---|
| A | Why the Thesis Builder stays at 6: the verdicts read, two reports written by hand from the store, three fresh readers each, the line by line account | `docs/reviews/review-2026-12-22-thesis-judgment.md` | begun |
| B | The investor's five minutes: three investors open the best report | the same page | not begun |
| C | The research editor: what Samuel's yes and no have in common, a proposed standard, tested on thirty findings | `docs/reviews/` (a proposal beside the present standard) | not begun |
| D | The stranger on 4 January: the launch audit's ready pages read by three strangers | one ranked list | waits for `origin/wip/c990-launch-audit` (not there at 10:53) |

## Decisions made without a person

| UTC | Decision | Why |
|---|---|---|
| 10:57 | The merge's conflicts: `warehouse/thesis/run.py` from chain 975; the seven connectors, the derived script, four tests and `landing_request_window1.md` from main | The reports under study were written by chain 975's tool; the other files landed on main after the gate mended them. This branch lands nothing |
| 10:58 | The precheck was run as a dry run from the main checkout (6 of 6 passed), so the machine's duty mark was not touched | The prompt keeps this window's work in its own worktree; three other windows already hold the machine on duty |

## Steps

| UTC | Session | Step |
|---|---|---|
| 10:53 | 36000 | Start. Sessions 36000 to 36999 free (no commit on any branch names one, no report in `archive/sessions/`). `git fetch`; worktree `erw-c995` and branch `wip/c995-judgment` from `origin/main` (578d7259fe); `origin/wip/c975-thesis-store` (1879715ae5) merged, 14 conflicts settled as above. Precheck dry run 6 of 6; no freeze. `origin/wip/c990-launch-audit` does not exist yet |
| 11:10 | 36001 | Part A. Twelve agents of this session tallied chain 975's 112 verdicts into one file a niche under `docs/state/c995/tally/` (brief: `docs/state/c995/tally_brief.md`); `docs/state/c995/tally_count.py` counts them. Scores 4 to 7, mean 5.79, none at 8; by try 4.67, 5.17, 5.83, 5.98, 6.11, 6.30; faults a reading 14.7 at try 1 and 12.2 at try 6; in each niche's last try 62% of faults are of composition and 35% of the store; rows marked right 975, wrong 38, not verified 76 |
| 11:10 | 36001 | Part A. The renewable gas report written by hand from the same store and tables: `docs/state/c995/hand/rng_hand.md`, 113 sources, about 6,400 words against the tool's 9,900 |
| 11:16 | 36002 | Part A. Blind copies of the pair (the header's run name and clock removed, nothing else changed), order drawn by `random.SystemRandom`; three fresh readers started under chain 975's reader brief with `docs/state/c995/blind_brief.md` |
