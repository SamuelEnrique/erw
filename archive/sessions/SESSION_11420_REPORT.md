# Session 11420 report (chain 770, part C, the old laptop, 28 November 2026)

One item: `docs/reviews/weekend-2026-11-28.md` on origin/main, part 3.3, line 190, "All grids, the regions section's carbon column" (finding 70 of "Gate 4 of 28 November" in `docs/reviews/changed-since-audit-2026-11-28.md`). Page: https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions

## What was made

- Branch `wip/ready-allgrids-carbon-80`, head `a4ef0450a`, cut from origin/main `0c8409745`, pushed. Not requested: it waits for Samuel's ruling (default "left as it is").
  - `warehouse/derived/siting_regions.py`, `build_mix_carbon`: the period's carbon intensity ("last 12 months") and its hour-of-day profile print only when the place holds at least 80 percent of the period's hours (`COVER_FLOOR`, 0.8, the same value as `YEAR_FLOOR`, the five years' floor). Under it both are null with the reason in the words the hub price and the congestion share already use: `too few: N of the period's H hours held (the floor is 80 percent)`, and the period becomes the span held, as the hub price's does. Hours are counted once each (`nunique`), not rows. The monthly trend and the five years are as before.
  - `docs/methods/siting_regions.md`: one sentence beside the carbon intensity saying so, naming SPP and the weekly pull.
  - `tests/test_ready_allgrids_carbon_80.py`: session 11419's `tests/test_audit_changed_70.py` carried over (cherry-picked `033fb7ae4`, then renamed and rewritten to assert the floor). 8 tests: ten days blank with their reason and span, the profile blank too, the trend still showing its month; exactly 7,008 of 8,760 hours prints; 7,007 is blank; a whole period prints as before; an hour held twice counts once; the reason words shared with the hub floor; the site's `HELD_KINDS` knows "too few". On origin/main 4 fail and 4 pass; on the branch 8 pass. With the two other test files that import the builder (`test_session11200_siting_regions.py`, `test_session11600_regions_section.py`): 32 passed, 1 skipped.
- Site files (`site/data/siting/regions/`) not rebuilt here: this machine does not hold `eia930_ba_demand_hourly`, so the full builder cannot run. Site files rebuilt at landing by the desk.

## Before and after (measured, never estimated)

Script `runs/c770/11420/measure_carbon.py` (in the worktree, not committed: `runs/` is ignored) calls the builder's own `build_mix_carbon` for the 37 places of origin/main's `site/data/siting/regions/index.json` (with the builder's `carbon_code` rule), on this machine's `carbon_intensity_hourly` (read only, restored as of the run of 6 November, reach to 2 November), as on 28 November: period 2025-11-01..2026-10-31, 8,760 hours.

| | origin/main | branch |
|---|---|---|
| Places printing a carbon intensity today | 10 | 9 |
| CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, New England, New York, Texas | 138.4, 304.2, 229.6, 435.2, 261.5, 336.2, 229.6, 261.5, 304.2 (each equal to the site file's) | the same, to the digit |
| SPP (`op-spp`) | 408.2 kgCO2/MWh, from 5,664 of 8,760 hours (64.7 percent) | null, "too few: 5,664 of the period's 8,760 hours held (the floor is 80 percent)"; its profile null; its five years unchanged |
| The 27 blank today (17 authorities, 10 regions), each given ten days (240 hours, the first Sunday pull's shape, a placeholder value) | 27 of 27 print a 12-month figure | 0 of 27; each "too few: 240 of the period's 8,760 hours held (the floor is 80 percent)" |
| The 10 printing today, cut to the period's last ten days | 10 of 10 print | 0 of 10, profiles 0 of 10 |

## Slips and what the main session should know

- **Today's figures do not all stay: one moves.** The prompt expected none to move. SPP prints 408.2 kgCO2/MWh today from 64.7 percent of its period: EIA's own CO2 for SPP (`eia930_all_emissions`, and so `carbon_intensity_hourly`) holds no hour from December 2025 to February 2026, 504 in November 2025, 528 in March, 456 in May, 504 in June (`runs/c770/11420/spp_months.out`). The site file's 408.2 equals this machine's mean, so the desk's table has the same gap. So the 80 percent rule, as the page line words it, also blanks SPP's figure and its profile, a figure on a page in review today. This is the same defect as finding 70, already printed. For Samuel's line: "Give it only at 80 percent of its hours: 27 places stay blank in December instead of resting on 2.7 percent, and SPP's 408.2 (64.7 percent of its hours) becomes blank with its reason." A narrower branch (the floor only for the places the weekly pull feeds) was not made: it would keep a figure the same rule calls too thin; it can be made on request.
- The full builder was not run (this machine lacks `eia930_ba_demand_hourly`); the measure calls the changed function on the places of the site's own index, and the nine unchanged figures equal the site files to the digit.
- No model call, no table written, no lock, no build, no browser, no heredoc. First commit attempt failed on a stale path in `git add` (the rename was already staged), so the first push carried only the cherry-picked test commit `72d8c1808`; the second push added the change (`a4ef0450a`).

## Rows for the main session to write

- Weekend page, part 3.3 line 190: ready `wip/ready-allgrids-carbon-80` `a4ef0450a`; before 10 places print, after 9 (SPP's 408.2 blank, 5,664 of 8,760 hours); the 27 stay blank on ten days; test `tests/test_ready_allgrids_carbon_80.py`. Not requested.
- No landing row, no data request (the desk still owns the whole-history pull, finding 70's other choice).
