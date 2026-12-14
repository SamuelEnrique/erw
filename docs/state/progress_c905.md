# Progress of chain 905 (lab-desktop window 2, sessions 22000 to 22999)

Chain file: `queue/done/905-day-14-december-window2-thesis-niche-fit.md` (Samuel's line, word for word). One line a step: its time (UTC), its state and session. Newest at the bottom.

Cap: USD 20 of model calls from 10:30 UTC 14 December, no new call at USD 18 (`runs/c905/spend.py`, exit 3 at the stop). The weekly limit resets Tuesday 15 December 20:00 PST (04:00 UTC 16 December) and may stop the window without warning.

## Taken over

- Chain 875's code (`wip/c875-thesis`, code head `4219ee02e`, row C875-1 of `docs/state/landing_request_window2.md`) is not on main. `wip/c905-thesis` starts from it with origin/main `1337b9875` merged.
- Row BW74 of chain 845 is no longer in main's `landing_request_window1.md`: window 1 mended it (chain 870, `docs/reviews/review-2026-12-11-evening.md` line 43) and the file as main holds it was taken in the merge. (The merge commit's message says BW74 was "already in it": it was not; it was mended and gone.)
- No niche has cleared: nuclear restarts and uprates best 6 and 6, datacenter time to power best 5 and 5, each stopped after three failures on 11 December. The cause standing: bar line 2, no series that measures the niche's own question.

## Steps

- 10:33 to 10:50 UTC, the start (22000): sessions 22000 to 22999 free (no commit message on any branch and no test file names one; no chain 905 anywhere). No `REVIEW_FREEZE` file. `wip/c905-thesis` cut, main merged (two documents in conflict, resolved). Chain file written from the line; spend guard `runs/c905/spend.py` (USD 0.00 of 20). done, 22000
