# Chain 1003 progress (lab-desktop, sessions 45000 to 45999): the numbers a visitor will read on 4 January

Times UTC. Model spend USD 0 (no model API called). Branch `wip/c1003-numbers`, worktree `erw-c1003`. Nothing lands from here. The review for Samuel:
`docs/reviews/review-2026-12-25-numbers.md`.

## If this window stops here (kept current)

- **The chain is finished.** Nothing is left in its queue and no helper runs. The review is `docs/reviews/review-2026-12-25-numbers.md`; the rows, C1003-1 to 261, are in this branch's copy of
  `docs/state/landing_request_window1.md` for window 1. All of it is built by `docs/state/c1003/build.py` from `docs/state/c1003/results.json`: change that file and run it.
- Helpers' reports are on lab-desktop in `runs/c1003/first/` and `runs/c1003/second/`, and what is held for a license in `runs/c1003/held_page_files.md`. None of these is in git, and `runs/` goes with the worktree: keep
  the worktree `erw-c1003` until the rows are landed.
- Left as found: `bt.parquet`, `dem.parquet` and `fe.parquet` (69 MB) in the worktree's root, which no helper called its own.

## Steps

- 21:15 Start. Drive C 17 GB free. No commit names a session from 45000 to 45999. No freeze.
- 21:17 106 addresses of production read once with the internal view open (one unlock), to `runs/c1003/pages/` (not in git).
- 21:20 The shared tools: `pub.py` (one request a host every ten seconds across all helpers, robots and terms first), `live.py` (the live set, read only).
- 21:41 `/curtailment`: right with a named mend, six rows (C1003-1 to 6). The first six pages went out at 21:22; five are with their second helper.
- 21:44 `/storage`: right with a named mend, four rows (C1003-7 to 10): its owners tab is September's inventory.
- 21:46 `/board`: right with a named mend, eight rows (C1003-11 to 18). C1003-12 is urgent for window 1: the data machine's gas price table is the unmended one.
- 21:47 `/cost-of-power/seller`: **do not open** as it stands, five rows (C1003-19 to 23). The two helpers differed on Texas solar, so a third count was made here (`code/seller_third.py`): 2,114 MWh per MW in 2025 by EIA's survey, 2,597 on the page.
- 21:48 `/cost-of-power/battery`: right with a named mend, seven rows (C1003-24 to 30). Every month solved again and equal; the storm case is not possible under today's cap.
- 21:48 `/grid` for the Lower 48: first read done, with its second helper.
- 21:55 `/grid?grid=ercot`: right with a named mend, seven rows (C1003-31 to 37): five false records, nuclear projects shown as hybrid.
- 21:57 `/grid?view=network`: first read done, with its second helper (the lead sentence's net flows).
- 21:58 `/grid` for the Lower 48: right with a named mend, three rows (C1003-38 to 40).
- 21:58 `/grid?grid=caiso`: first read done, with its second helper (demand that counts batteries charging; the clean view's 2024 and 2025).
- 22:01 `/grid?grid=spp`: first read done, with its second helper.
- 22:04 `/grid?view=network`: **do not open** with its first sentence, five rows (C1003-41 to 45). The public film on `/demos/network` takes the same sums.
- 22:07 `/datacenters`: first read done, with its second helper. The four public demo pages moved to the front of the queue.
- 22:09 `/cost-of-power`, all grids: first read done, with its second helper.
- 22:10 `/cost-of-power`: first read done, with its second helper.
- 22:14 `/datacenters`: right with a named mend, five rows (C1003-46 to 50).
- 22:15 `/demos` (public now): first read done, with its second helper.
- 22:17 `/grid?grid=caiso`: **do not open** as it stands, six rows (C1003-51 to 56).
- 22:19 `/cost-of-power`, all grids: right with a named mend, eight rows (C1003-57 to 64).
- 22:21 `/grid?grid=spp`: right with a named mend, six rows (C1003-65 to 70). C1003-65 closes the whole of `/grid` until it is mended; its details are on this machine only.
- 22:23 `/demos` (public now): right with a named mend, four rows (C1003-71 to 74); no film has to come down. `wip/c970-demos` must not land as written.
- 22:24 `/cost-of-power`: right with a named mend, eight rows (C1003-75 to 82).
- 22:27 `/queues`: first read done, with its second helper (requests counted twice in New York).
- 22:29 Drive C fell to 4.2 GB at 22:27 (Windows' page file grew by 3.8 GB with the nightly run and another window's tests beside this one), back to 7.1 at 22:31. From here at most four helpers at once. `/forecast`: first read done; its second helper waits for a place.
- 22:30 `/demand`: first read done; its second helper waits for a place, after `/forecast`'s.
- 22:33 `/prices` and `/prices/compare`: first read done; its second helper waits for a place, after `/demand`'s. `/forecast`: second helper at work.
- 22:35 `/demand`, consumption and country: first read done; its second helper waits for a place. `/demand` and `/prices`: second helpers at work.
- 22:37 `/supply`: first read done, with its second helper (gas storage against normal is not by EIA's rule).
- 22:39 `/queues`: right with a named mend, four rows (C1003-83 to 86).
- 22:45 `/demand`, metered and weather: right with a named mend, four rows (C1003-87 to 90).
- 22:46 `/demand`, consumption and region: right with a named mend, four rows (C1003-91 to 94).
- 22:46 `/prices` and `/prices/compare`: right with a named mend, five rows (C1003-95 to 99).
- 22:47 `/supply`: **do not open** as it stands, five rows (C1003-100 to 104).
- 22:48 `/forecast`: **do not open** as it stands, seven rows (C1003-105 to 111).
- 22:49 ERCOT's prices by hour: first read done, with its second helper, which also looks for what breaks on 1 January.
- 22:54 `/cost-of-power/battery/awards` (the only page of awards): first read done, with its second helper.
- 22:55 `/battery/customer`: first read done, with its second helper.
- 22:58 `/congestion` and `/curtailment/where-when`: first read done, with their second helper.
- 22:59 `/conditions`: first read done, with its second helper.
- 23:03 `/grid/caiso/alerts`: first read done, with its second helper.
- 23:03 For under a minute seven helpers ran, one over the limit of six: the newest (the states' pages) was stopped and is next in the queue.
- 23:03 `/cost-of-power/battery/awards`: right with a named mend, four rows (C1003-112 to 115); a question for Samuel on ERCOT's paths.
- 23:06 `/battery/customer`: right with a named mend, six rows (C1003-116 to 121).
- 23:08 `/congestion`: right with a named mend, four rows (C1003-122 to 125). `/curtailment/where-when`: **do not open** as it stands, five rows (C1003-126 to 130).
- 23:08 ERCOT's prices by hour: right with a named mend, six rows (C1003-131 to 136). **C1003-131 to 133 are wanted before 1 January.**
- 23:11 `/grid/caiso/alerts`: right with a named mend, three rows (C1003-137 to 139).
- 23:12 Five idle `python -` processes of this chain's helpers were ended after window 1 pointed to them (a sixth had ended); the briefs now forbid the form.
- 23:14 `/conditions`: **do not open** as it stands, five rows (C1003-140 to 144).
- 23:15 `/states`: first read done, with its second helper.
- 23:17 `/storage/places`, `/queues/places`, `/map`: first read done, with their second helper.
- 23:22 `/companies`, `/policy`, `/industry`: first read done, with their second helper.
- 23:24 `/impact`, `/severance`, `/ai-energy`: first read done, with their second helper.
- 23:25 `/queues/places`, `/storage/places`, `/map`: each right with a named mend, eight rows (C1003-145 to 152).
- 23:26 `/states`: right with a named mend, six rows (C1003-153 to 158).
- 23:29 Heat events (four pages): first read done, with their second helper.
- 23:31 `/policy`: **do not open** as it stands; `/companies` and `/industry`: right with a named mend. Seven rows (C1003-159 to 165).
- 23:33 `/events`, the storm and cold events: first read done, with their second helper.
- 23:33 `/severance`, `/impact`, `/ai-energy`: each right with a named mend, six rows (C1003-166 to 171).
- 23:36 `/explore/demand-growth`, `/explore/interconnection`, `/learn/bill`: first read done, with their second helper.
- 23:42 Heat events: 2020 **do not open** as it stands; 2022, 2023 and 2025 right with a named mend; the method notes **do not open** (C1003-172 to 182).
- 23:43 Research's first seven findings and the problem sets and games: first reads done, with their second helpers.
- 23:46 `/explore/interconnection`, `/explore/demand-growth`, `/learn/bill`: each right with a named mend, nine rows (C1003-182 to 190).
- 23:48 Home, about, start, tour, known faults and ask: first read done, with their second helper.
- 23:53 `/play/ev`: **do not open** as it stands; `/learn/problems` and `/play/battery`: right with a named mend. Seven rows (C1003-191 to 197).
- 23:55 Storm and cold events: COVID **do not open** as it stands, the list and the other four right with a named mend; Research's first seven findings: two right, five with a named mend. Eleven rows (C1003-198 to 208).
- 23:56 Research's last seven findings: first read done, with their second helper. The two groups of cards and proposed findings 1 to 16 are on their first read.
- 23:58 `/data/faults`, `/about`, `/start`: **do not open** as they stand; home, tour and ask: right with a named mend. Nine rows (C1003-209 to 217).
- 23:59 The rest of `/research` (charts of the day and their archive), the thesis report, `/digest`, `/roundup` and `/data`: added to the queue, first read begun. It is the last first read.
- 23:59 A slip of this chain's: commit f2d0647476 was pushed at 23:58 UTC a few seconds after it was made, before its own held check had ended (two pushes overlapped). Its check runs after the push and its result goes in the next line; the new code files in it were searched by eye for figures and held none. From here one push at a time, and only the commit that was checked.
- 00:01 The held check of f2d0647476 ended with nothing new.
- 00:07 Research's 13 cards: first reads done, with their second helpers.
- 00:08 Research's last seven findings: trade between regions **do not open** as it stands, commercial sales right, five right with a named mend. Six rows (C1003-218 to 223).
- 00:09 Research's first six cards: three **do not open** as they stand, three right with a named mend. Eight rows (C1003-224 to 231).
- 00:10 Proposed findings 9 to 16: first read done, with their second helper.
- 00:12 Proposed findings 1 to 8: first read done, with their second helper.
- 00:15 Research's last seven cards: two **do not open** as they stand, one right, four right with a named mend. Eight rows (C1003-232 to 239).
- 00:19 Proposed findings 9 to 16: two **not as written**, one right, five right with a named mend. Seven rows (C1003-240 to 246).
- 00:19 Research's charts, the thesis, the digest, the Roundup and `/data`: first read done, with their second helper. No first read is left.
- 00:22 Proposed findings 1 to 8: one **not as written** (3), one right (6), six right with a named mend. Seven rows (C1003-247 to 253). Findings 3, 5, 7 and 8 belong on that review's list of those to run again.
- 00:33 Research's charts and weeks, the digest, the Roundup, `/data` and the gas export report: right with a named mend; `/data/standard` right. Eight rows (C1003-254 to 261).
- 00:33 End. 109 pages, findings and cards, 261 rows. Session numbers used: 45000 to 45031. Nothing landed; the main checkout, the warehouse and the site were read only.
