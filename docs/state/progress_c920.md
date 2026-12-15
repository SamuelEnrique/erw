# Progress, chain 920 (lab-desktop window 3, year-end findings)

Energy Research Warehouse (ERW). Sessions 25000 to 25999 (25000 checked free: no commit, report or state file names it). Branch `wip/c920-yearend`, cut from `origin/main` `9587fa216`. It lands nothing. Model spend is USD 0: no model API is called. The reader panel and the film checks are subagents of this session. Nothing is posted anywhere. The freeze of chain 840 holds to the end of 20 December UTC: nothing a visitor or a reviewer sees changes. Tables are read only from `C:\Users\Shared\Documents\erw\warehouse\output`, read-only, and only those whose verdict in `docs/licenses.md` is public. No connector is run.

## Clock (UTC, 15 December 2026, from the commit times)

- 10:22: branch cut from origin/main. The old branch `wip/c880-research` was already pushed (`042724b29`, the same on origin).
- 10:24: Part A, forty questions (`docs/state/c920/questions_40.md`), committed before any table was opened (`77ad9f5ee`). (An earlier version of this file said 10:45; the commit time is 10:24.)
- 10:40: Part B route 1, 38 answered and 2 refused, each with its CSV, Python and Stata files (`1d7e2a1a6`).
- 10:43: Part B route 2, 180 figures recounted by the csv module alone, 0 differ (`c55054b5d`).
- 10:44: reader round Y1 batch and registration (`ee855738d`). 10:49: round Y1 answered and scored, and round Y2 registered (`6e7be6cbd`).
- 10:52: round Y2 answered and scored (map, Easter and gasoline pass R4 in both rounds; the map passes R0 in both).
- 11:00: Part C stills, 13 specs and 26 stills (`d9d504eca`).
- 11:11: Part D, six films in two shapes, with thumbnails, all passing `check_post_film --strict` (`6c5b79588`).
- 11:16: the first-5-seconds test passes for all six films, and two mends were re-rendered (`af3917c03`).
- 11:20: Part C scoring of all 38 answers and the six findings kept (`906a06e48`).
- 11:21: the review page and this file with true times (`45f1797d7`).
- 11:20 to 11:23: the 66 tree-walking test files run on the branch (`OPENBLAS_NUM_THREADS=1`): 937 pass, 32 skipped, 5 fail, none in a file this branch changes (`test_session161`'s `/ask` node fixture; `test_session8410_events_regions` two and `test_session8430_supply_regions` two, pages against pinned copies).
- 11:23: row C920-1 for chain 900 pushed to main (`fa96fae73`, the landing file only, from a sparse worktree `erw-w3-row`). `freeze.py status` 0. Snapshots of the 29 live pages before (11:23:31) and after the deploy's `success` (11:27:54, taken 11:28:01): 0 differences (`runs/snapshots/c920-before`, `c920-after`, `runs/c920/snap_compare.out`). Expected: a docs push changes no page.
- 11:24: Part E, twenty more questions, committed before any table was opened for them (`00a20e8fe`, `docs/state/c920/questions_20.md`).
- 11:36: Part E answered: 18 of 20, 2 refused by name (q56, q58); route 2 recounts 80 figures by the csv module, 0 differ (`f9e126fc9`). A lone faulty hour (Public Service Company of Colorado, 13 February 2026) was found and is now left out by a stated rule.
- 11:40: round Y3 registered (`a666dcd35`), nine readers running.
- 11:41: round Y3 answered and scored (`01a0ee68c`): diesel survives R0 (9 of 9) and passes R4 3/3; the bill R4 3/3; the shortest day R4 2/3; calls to save power and winter peaks are trade notes; controls hold (Thanksgiving 3, negative 0). One true fault: Flex Alerts were counted by notice, not day.
- 11:43: the mends' figures (`357aad9fb`): Ohio's bill +13.0%, the calls counted by day; route 2 now 91 figures, 0 differ.
- 11:47: Part E stills, ten specs, twenty stills (`4a69c60d1`).
- 11:53 to 12:03: Part E films, diesel, the bill, sun and wind, both chart types, square and Reels; all twelve pass `check_post_film --strict` after four mends of empty space (`148026761`).
- 12:05 to 12:18: first-5-seconds check, eleven agents (six, then five on mended films): all say what each chart measures. Mends: the diesel axis label cut at the edge, the bill in cents, the window in the bill's title, the sun and wind title kept to what the rows show, "US" named, an axis label under a series label.
- 12:20: Part E scored and kept in `candidates.md`, film checks in `film_checks.md` (`686fc3a38`).
- 12:23: the review page ranks both batches together: the map, diesel, Easter, the bill, gasoline, the shortest day, then five trade notes.
- 12:22 to 12:25: the 66 tree-walking test files on 30d7a4e04: 937 pass, 32 skipped, the same 5 fail as before, none in a file this branch changes. Chain 900 had already landed C920-1 (`f471d27f7`, in main at d97b685b5); `git merge-tree` of the branch against that main: clean.
- 12:25: row C920-2 pushed to main (`8a00dc00c`), naming 30d7a4e04. `freeze.py status` 0. Snapshots of the 29 live pages before (12:24:58) and after the deploy's `success` (12:29:00, taken 12:29:03): 0 differences (`runs/snapshots/c920-2-before`, `c920-2-after`, `runs/c920/snap2_compare.out`). Expected.
- 12:31: Part F, twenty more questions (q61 to q80), committed before any table was opened for them (`83d2cc917`, `docs/state/c920/questions_f.md`).
- 12:37: Part F answered: 19 of 20, q65 (California's negative prices) refused by name, since its hourly prices are only in tables whose verdict is unsettled (`4d11a6e7c`).
- 12:39: route 2 recounts 103 figures by the csv module, 0 differ, after one tie mended in route 1: at 00:00 UTC on 15 May 2026 CAISO's clean output exactly equalled use (`4faeacc92`).
- 12:41: round Y4 registered (`b31d8d023`), nine readers running.
- 12:46: round Y4 scored (`feafe5f77`): the month bills peak and the gas price homes paid pass R4 3/3, and no reader would pass either on; Texas's batteries and West Texas below zero are trade notes, each passed on by 6 of 6 professionals; controls hold (Thanksgiving 3, negative 0). One true fault was found and mended: q70's count of states (CO and NM had been dropped by a 2026 filter, and Maine peaks in March). Route 2 now recounts 106 figures, 0 differ.
- 12:48: q68 reads every year from 2001 (2026 the dearest January to July, in dollars of each year), q70 summer and winter peaks for every state; route 2 now 185 figures, 0 differ (`386ff8c33`).
- 12:50 to 12:52: Part F specs (`build_specs_f.py`, 99 figure checks, all equal) and twelve stills (`3ad73670c`, `99714f549`). PostFilm gains `nameI` and `nameV`: a series named beside a chosen point, or at a chosen height.
- 13:04: Part F films, both chart types, square and Reels: 11 pass `check_post_film --strict` (`2869e7fd5`). West Texas bars in Reels is not offered: still 27% empty after three mends.
- 13:00 to 13:18: first-5-seconds check, fifteen agents (films 18 to 32): all say what each chart measures. Two rounds of mends (`3a272da95`, `6f706fce7`, `fb17e68cc`). The map names Maine and lights winter states within five seconds; the West names stand as a legend clear of the lines; the West bars carry their values without ticks the bars pass; the ticker says "the real-time price".
- 13:19: Part F scored and kept in `candidates.md` (`d95729df2`). 13:20: the review page ranks Part F in, at 6, 7, 10 and 13; for the ruling, the gas table ends in July (retrieved 21 October) and Maine's tile (`154ae17f2`).
- Chain 900's request of 15 December: from C920-3 on, landing rows go on this branch (`docs/state/landing_request_window1.md` here, not on main), and this window takes no snapshots. Chain 900 reads them by `git diff origin/main...origin/wip/c920-yearend`.

- About 13:25: row C920-3 on this branch (`1988abcb2`), head 232646be0 with origin/main merged; tree-walking tests 937 pass, 5 fail as on main. Chain 900 prepared it as landing M.
- 13:27: Part G, twenty more questions (q81 to q100), committed before any table was opened for them (`9f28d271b`).
- About 13:33: Part G answered, 19 of 20, q89 (gasoline on the West Coast) refused by name (`11b5805b7`). Route 2 by the csv module: 85 figures, 0 differ (`f9f1ae94d`); after q90 gained every October from 2012, 113 figures, 0 differ (`702f64381`).
- About 13:36 to 13:44: round Y5 (`8131acb6f` registered, `a396d0b03` scored). The household price since 2020 survives R0 and passes R4 3/3 (6 of 9 would pass it on); heating oil R0 and R4 3/3 (0 would pass it on: October is stale); trade notes, California's 7 pm batteries and Texas above 80 GW. Thanksgiving 3, negative 0, queue 0.
- 13:48: Part G specs (`build_specs_g.py`) and eighteen stills (`128b15dd0`).
- 13:50 to 14:21: Part G films, square and Reels, for the price since 2020, the batteries and Texas: 12 of 12 pass `check_post_film --strict` after mends (`4eb131123`, `8658a2a9c`). Twelve first-5-second agents (films 33 to 44) all said what each chart measures; mends after them: year names beside their lines, "gave more power than", "demand" said, the point's bars first.
- 14:12 to 14:15: drive C filled (0 MB free). Three renders failed and were redone. This window deleted nothing of others'; chain 900 freed 6.6 GB and asked that each render delete its own Temp folders. Since 14:22 every render runs through `runs/c920/render_locked.sh`, and my 32 earlier folders (812 MB) were removed.
- 14:23 to 14:24: Part G scored and kept in `candidates.md`, `film_checks.md` Part G (`5d6b79aea`); the review page ranks Part G in at 2, 10, 13 and 14 (`bf5765744`).
- About 14:30: row C920-4 on this branch (`2349fcd15`), head 91db6c1e1 with origin/main merged; tree-walking tests 937 pass, 5 fail as on main.
- 14:29: Part H, twenty more questions (q101 to q120), committed before any table was opened for them (`c0d3f8099`).
- 14:39: Part H answered, 18 of 20, q109 (homes by heating fuel) and q120 (wood pellet tonnage) refused by name (`7b4fe8f10`). Route 2: 80 figures, 0 differ. Part G's q89 refusal corrected: `eia_regional_retail_fuel_prices` holds regional gasoline (answered as q106).
- About 14:41 to 14:46: round Y6 (`c3a5aba47` registered, `6b5c44b6e` scored). Valid: Thanksgiving 3/3 (all nine stopped, all nine would pass it on), negative 0, queue 0. Hours without power R4 3/3 with 8 of 9 stops; the US share of the world's oil 3/3 (outsider only); energy jobs 2/3; EIA's 2027 price 3/3 but stale (the December outlook is not held: for Samuel's ruling). No candidate survived R0. q110 and q117 mended with the tables' figures (storms, crude alone); route 2 241 figures, then 293 after each state's solar and coal jobs (`139821d43`).
- About 14:50 to 19:16: stopped at the weekly limit; Samuel reset it and the chain went on.
- 19:16 to about 19:40: Part H specs (`build_specs_h.py`, 137 checks equal), fourteen stills, twelve films (12 of 12 pass `check_post_film --strict`), first-5-second agents for films 45 to 54 (all ten said what the chart measures); Part H in `candidates.md`, `film_checks.md` and the review page (`5c588ba26` to `487fb1e3f`).
- About 19:41: row C920-5 on this branch (`d97abea4a`), head 02a144b49 with origin/main 5fe41d522 merged; tree-walking tests 937 pass, 5 fail as on main. Chain 900 told.
- 19:45: Part I, twenty more questions (q121 to q140), committed before any table was opened for them (`f5a0dfebb`).
- About 19:53: Part I answered, 18 of 20 (the commit message `0281da2db` says 17 and 3 by mistake), q138 (PJM's energy prices: no public table) and q140 (electricity a person abroad: no population of China) refused by name. Route 2: 78 figures, 0 differ. q135 compares only the hours held whole in both years (5,691).
- About 19:56 to 19:59: round Y7 (`88fa8e32c` registered, `b7b8cffd3` scored). Valid: Thanksgiving 3/3, negative 0, queue 0. Energy burden R4 3/3 with 6 of 9 stops and 2 pass-ons; Christmas the quietest day, gasoline at Christmas and Iowa's wind 3/3 (outsider only). No candidate survived R0. Faults checked: 23 January was a Friday (Henry Hub); 32 of 211 coal plants are factory or campus plants.
- 20:06 to 20:31: Part I specs (`build_specs_i.py`, 161 checks equal), eighteen stills, twelve films (12 of 12 pass `check_post_film --strict` after mends: the gasoline run, three Reels bar films), first-5-second agents for films 55 to 61 (all seven said what the chart measures; the grey summer line is now named by 3 s), answers word for word in `posts/first5_i.md` (`563f0835d`, `c925570d7`).
- About 20:35: Part I in `candidates.md` (I1 burden, I2 Christmas, I3 gasoline filmed; I4 wind a still), `film_checks.md` and the review page, ranked 6, 14, 15 and 16, with two rulings (Christmas beside Easter, gasoline twice) (`7ec99ca8b`). q130's 16.1% is all the poorest's cost over all their income; Part H's q108 18% is the plain mean of states: both right, the page says which.
- About 20:37: row C920-6 on this branch (`8ea66c1f2`), head 21c048f76 with origin/main 190f8c3d1 merged; tree-walking tests 937 pass, 5 fail as on main. Chain 900 told.
- 20:30: Part J, twenty more questions (q141 to q160), committed before any table was opened for them (`81db04b08`).
- About 20:39: Part J answered, 18 of 20, q147 (weekly gasoline sold) and q160 (heating assistance) refused by name (`daca00b62`). Route 2: 62 figures, 0 differ. Days of `eia930_daily_demand` are EIA's Eastern day (8 March has 23 hours), so q148 compares mean MW; Y7's words table said "local day", corrected in `preregistered_y8.md` (Part I's figures stand).
- About 20:36 to 20:45: round Y8 (`d03468a1f` registered, `c407b1ef0` scored). Valid: Thanksgiving 3/3, negative 0, queue 0. The emergency oil reserve survived R0 and passed R4 3/3, with nine stops of nine and eight pass-ons. Every other candidate died; Virginia and jet fuel stopped every professional. The commit message of `c407b1ef0` calls the reserve the first to survive R0: wrong, it is the fifth (the map, diesel, the price since 2020, heating oil); `round_y8.md` is corrected. Faults checked: Canada's net in 2019 to 2022 was 42 to 53 million MWh; Virginia's industrial sales fell 1.7%; the reserve's fall began in the week to 27 March.
- 20:46 to 20:57: Part J specs (`build_specs_j.py`, 18 checks equal), four stills, four films (4 of 4 pass `check_post_film --strict` after mends: the square bars film's empty space, a note that never faded in, the Reels bars film's figure run through by the tall bars, found on its sheet), first-5-second agents for films 62 and 63 (both said what the chart measures), answers word for word in `posts/first5_j.md`. Part J in `candidates.md` (J1, the reserve), `film_checks.md` and the review page: the reserve is item 1, Virginia and jet fuel 28 and 29 for the trade, one ruling (the table ends on 4 December) (`610222b20` and the next commit).
- About 21:00: row C920-7 on this branch (`d6c5abc21`), head 734cb6418 (origin/main 190f8c3d1 already merged); tree-walking tests 937 pass, 5 fail as on main. Chain 900 told.
- 20:58: Part K, twenty more questions (q161 to q180), committed before any table was opened for them (`734cb6418`).
- About 21:08 to 21:10: Part K answered, all twenty (`7f0585d26`, `e153f902f`). Route 2: 85 figures, 0 differ. q176 now compares every year from 2001: 2026 is the only year in which wind and utility solar made more than nuclear from January to September (1.100; 2025 0.978). Nuclear made more than coal in 2020 and every year from 2023, so q175 is not new.
- 21:11: round Y9 registered before any reader (`3e3d2f68c`): nine Part K candidates, controls word for word; nine readers launched.
- About 21:16: round Y9 scored (`efde8cdca`). Valid: Thanksgiving 3/3, negative 0, queue 1. The reserve in days of use survived R0 (9 of 9 stops), the sixth candidate to do so, but every professional faulted "days of total use": the US was a net exporter in all 48 weeks of 2026. q167 extended with net imports: 136 days of net crude imports, J1's second line. Wind and solar farms against nuclear stopped every professional (six pass-ons), no outsider: for the trade. q171 to q173 now count status OP only (94 nuclear units, not 96).
- 21:16 to 22:00: Part K specs (`build_specs_k.py`, 65 checks equal), four stills, four films for the trade item (4 of 4 pass `check_post_film --strict`; the Reels bars film took seventeen renders, overlaps found on the sheets), first-5-second agents for films 64 and 65 (both said what the chart measures; film 64's tick label on the nuclear line mended), answers word for word in `posts/first5_k.md` (`dc6455e79` and the next commit). Part K in `candidates.md`, `film_checks.md` and the review page: J1's second line, item 30 for the trade, the eighth batch's dead, the status fault and one ruling.

## Where things are

- Questions and answers: `docs/state/c920/questions_40.md`, `questions_20.md`, `questions_f.md`, `questions_g.md`, `questions_h.md`, `questions_i.md`, `questions_j.md`, `questions_k.md`, `docs/state/c920/answers/` (`build.py`, `build20.py`, `build_f.py`, `build_g.py`, `build_h.py`, `answers.json`, `answers20.json`, `answersF.json`, `answersG.json`, `answersH.json`, `answersI.json`, `answersJ.json`, `answersK.json`).
- Reader rounds: `docs/reviews/yearend-2026-12-15/` (`round_y1.md` to `round_y9.md`, `answers/`).
- Scoring and the findings kept: `docs/state/c920/candidates.md`.
- Specs and their builder: `motion/specs/posts/c920/`, `docs/state/c920/posts/build_specs.py`, `build_specs20.py`, `build_specs_f.py`, `build_specs_g.py`, `build_specs_h.py`, `build_specs_i.py`, `build_specs_j.py`, `build_specs_k.py`.
- Stills, films, frames: `docs/research/motion/posts/c920/`. Film checks: `docs/state/c920/posts/film_checks.md`.
- Review page: `docs/reviews/review-2026-12-15-yearend-findings.md`.

## Next

- Row C920-8 on this branch (tree-walking tests first).
- Then Part L (q181 to q200): questions before any table, both routes, round Y10, films from 66.
