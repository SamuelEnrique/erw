# Progress of chain 870 (lab-desktop, window 1, sessions 17000 to 17199: curtailment by place, Texas waits, Ask's Today line, the turbine's heat rate)

Samuel's start line (11 December 2026): unattended until 20:00 PST (04:00 UTC 12 December), never stop to ask; rules of chain 860; model spend cap USD 3. HARD RULE: Samuel presents at 14:00 PST; no landing before 16:00 PST (00:00 UTC 12 December). Build on branches until then; after it, land with the full gate and a walk of `docs/reviews/accelerator-2026-12-10/friday.md`. This window owns every landing and every warehouse table; windows 2 to 4 (chains 875, 880, 885) send rows. Review page: `docs/reviews/review-2026-12-11-evening.md`.

One line a step: UTC time, session, what. Newest at the bottom.

## Taken over

- Chain 860's worktree `erw-c840` (clean, on `wip/c860-F`, not to land) reused for this chain's code: new branch from origin/main `5271b8e6f`. Chain 860's `wip/c860-C` and `wip/c860-F` hold notes and a trial not to land; its three landings of the day are in main.

## Steps

- 20:25 (17000): clock read; `freeze.py status` 0 (no freeze); role data, lock free; C: 8.8 GB free. Peers: chains 875 and 880 and a Redivis session.
- 20:30 (17000): two research agents sent (no fetch from this shell): A, CAISO's and SPP's public reports below the system level; B, ERCOT's Protocol 3.2.7 report and any dated ERCOT figure of a wait.
- 20:31 (17020), part C: `/internal/ask` summed every step of `site_api_calls` for its Today and month lines; `site_ask_admit` (migration 035) sums every step but `site_ask_eval`. Mended on `wip/c870-CD` (`74a9ecc56`): the lines sum the public steps alone (`site/lib/askspend.ts`), the evaluation's day on a line of its own against `ASK_EVAL_DAILY_USD`. Node cases 11 of 11 (the 18:15 UTC case: public day 0.00 "under", evaluation 3.6337 on its own line); tests 17020, 128, 177, 9812, 314: 65 pass.
- 20:36 (17030), part D: record 4's heat rate is the reader's choice (`38c663181`): EIA's tested fleet rate 10,975 Btu/kWh (Electric Power Annual Table 8.2, Gas Turbine, Natural Gas, 2025, full load, capacity-weighted; the workbook chain 860 kept, sha256 4bff5a80...c971f) by default, or AEO2026's new unit 9,447. `plant.fleet` added to `worked.json` and `worked_marginal.json` by `runs/c870/add_fleet.py` (nothing else in either file moved, checked). At 9,447 the record gives Friday's figures to the dollar and the ton (+USD 18,048,565, +508,295 t, -149,524 t at the marginal rate). At 10,975: turbine USD 121,967,513 and 1,509,322 t (= 300 x 8,664 x 10.975 x 52.91 / 1000), B less A +USD 32,427,965 and +718,431 t; at the marginal rate +60,612 t: the sign does not turn. Tests 17030, 15003, 15006, 15008, 12213, 15802, 16400: 73 pass, 1 skipped.
