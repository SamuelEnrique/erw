# Progress, chain 1004 (lab-desktop, the flagship research piece)

Energy Research Warehouse (ERW). Sessions 46000 to 46999 (checked free on 25 December 2026: no commit, report or state file names one). Branch `wip/c1004-flagship`, cut from `origin/main` `324251bda6` in the worktree `erw-c997`, whose own branch `wip/c997-labs` was clean and pushed (0 ahead, 0 behind) before the switch. Its ignored folders `runs/c975` and `runs/c997` were left where they are.

## The rules of this chain

- It lands nothing and pushes only `wip/c1004-flagship`.
- Tables are read from `C:\Users\Shared\Documents\erw\warehouse\output`, never written. No connector is run. Only tables whose verdict in `docs/licenses.md` is public are used in the piece.
- Model spend is USD 0: no model API is called. The helpers and readers are subagents of this session.
- No npm install, no site build. No file is deleted.
- `held_public` runs over `docs/` and `runs/` before every push.
- Working files are in `runs/c1004/` (ignored by git). What the piece needs is under `docs/research/flagship/`.

## Where it stands

- 21:26 UTC, 25 December 2026: branch cut, this note written, step A begun (five helpers, brief in `docs/research/flagship/brief_helpers.md`).
- 22:32 UTC: four of the five helpers have reported (night demand; two places and the forecasts; prices; who generates at night). Candidates 1 to 7 are in `docs/research/flagship/candidates.md`. The fifth (place, imports, batteries, hours of joint stress) is still counting. The hostile helper has begun on 1 to 7 (brief in `brief_hostile.md`).
- The lead's own second counts so far: candidate 1 by a different route (+42.4 GW against the helper's +41.0), candidate 5 from its sentence alone (157 days against 155).
- `scripts/night_floor.py` makes the night floor by region and the comparison with Berkeley Lab straight from the table, in 14 seconds.

- 23:11 UTC: all five helpers have reported; nine numbered candidates and one rider (ten in all) are in `candidates.md`. The hostile helper is writing its verdicts on them. While it does, the lead has written the likely winner in full from its own scripts: `docs/research/flagship/draft.md`, five charts in `charts/`, their data in `data/`, the code in `scripts/`. Every figure the piece quotes is printed by `scripts/sums.py` from the data files alone.
- The headline moved from +42.4 to +41.2 GW: EIA's California demand is too low in early 2019 (the ERW's own register of source faults), so California is read from June to November in every year, and its hours of November 2023 to December 2025 are set back one hour. Both are in `scripts/common.py`; as published the figure is still 42.4 and the piece says so.

- 00:04 UTC, 26 December: steps A and B are done and step C stands in a new draft. The hostile helper's verdicts are in `docs/research/flagship/verdicts.md`: the best three are the quietest hour (with the gas and Texas findings under it), Texas's free power, and the forecasts graded. The headline was recounted at one moment, every balancing authority in the same hour: 316.6 GW in 2019, 359.8 in 2026, and 434 hours of 2019 under 359 GW against none in 2026. `draft.md` is recast on it (about 2,320 words, five charts). `scripts/run_all.py` makes every file and chart in four minutes and ends by checking 53 figures' lines and 16 claims of the draft against `data/`.
- EIA's own national line, a daily one, was found in the public tables and set beside the rebuilt sum: on the median day they are within 0.2 GW in every year but 2026 (0.8).
- The recounter has been at work since 22:50 UTC on the numbers alone. Its interim agrees with the lead on the headline within 0.5 GW.

- 00:12 UTC: the other two finalists are written, one page each (`page_texas.md`, `page_forecasts.md`), with a check of every figure (`scripts/sums_pages.py`).
- 00:17 to 00:24 UTC: the first pass of three readers reported (6.5, 6.5 and 6 of 10; two would forward it, narrowly, and one would not).
- About 00:24 UTC: **Samuel's word: save the allowance, start no new helper, pass or step, finish what is in hand, and stop.** The recounter had its report written and was stopped. No helper is running.
- 00:29 UTC: the draft is mended on what the recount and the first pass found. `sums.py` finds 57 lines of figures and 16 claims right and none wrong; `sums_pages.py` 24 and 8. The recount is in `recount.md`, the readers in `readers.md`, Samuel's page in `docs/reviews/review-2026-12-25-flagship.md`. Steps A, B, C and E are done. Step D is done for the recount and for one reading pass of up to four.

## Left undone

1. **Readers:** passes 2 to 4. Nobody has read the mended draft, and nobody has read the two pages. The piece has not had a cold proofread.
2. **The other half of the 43 GW.** Every reader asked for a table of what it could be. Looked at and not filed, 2019 to 2026: Far West Texas +4.3 GW (filed, `quietest_hours_by_texas_zone`); sales in Virginia, commerce +4.1 GW and everything +3.8; in Texas commerce +5.1, industry +5.0, homes +2.3; battery-electric cars up by 5.1 million since the end of 2018 (`afdc_vehicle_registrations_annual`). For bitcoin mines we hold no meter, and EIA's estimate was not opened (its site refuses automated readers).
3. **Charts:** 2, 4 and 5 from noon to noon, and Texas year by year. The line of chart 1 at 357 GW in place of 359: 409, 427, 199, 141, 77, 17 and 0 hours in 2019 and 2021 to 2026.
4. **Why the cheap Texas nights went in 2025.** Tried and not filed: a rule learned from demand less wind in 2019 to 2023 gives 92, 51 and 23 cheap night hours for 2024, 2025 and 2026. There were 130, 17 and 4. So demand and wind explain most of the fall and not all of it. Batteries charging at night, the price of gas and the new market of 5 December 2025 were not tested.
5. **Weather by year.** Tried and not filed: at the same temperature the night rise over 2019 is 3.0, 12.6, 15.4, 23.9, 31.7 and 43.3 GW in 2021 to 2026. The jump of 2026 is therefore not the weather.
6. **The gas figures.** The recount has gas up 49.35 GW at night where the piece has 50.2. The cause was not found.
7. **Not recounted:** the average and highest hour, and `gas_room`.
8. **December.** The count stops at 30 November. Counting the whole of 2026 means changing the window in the scripts (`common.py`, `one_moment.py` and those that test for November) and running `run_all.py` again.
9. **ERCOT.** A reader saw, in search results only, a notice of 18 December that approvals have partly resumed. It was not opened, and the piece does not mention it.
10. `run_all.py` was not run from end to end after the last mends. Each script changed since was run on its own, and `gas_night.py` changed only in its opening note.

## If this window stops here

It has stopped, by Samuel's word. Everything is pushed on `wip/c1004-flagship` and nothing has landed. To take it up again: read `docs/reviews/review-2026-12-25-flagship.md` for Samuel's answers, then the list above from the top.

To run a script, set `ERW_OUTPUT` to the main checkout's `warehouse/output` and use the main checkout's `.venv`. Before every push run `bash runs/c1004/check_tree.sh` (about three minutes): `held_public` over `docs/` and `runs/`, and the em dash count, must both pass on the tree that is pushed. The working files, among them the trials named above, are in `runs/c1004/own/` on lab-desktop, which git ignores.
