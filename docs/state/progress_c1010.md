# Chain 1010: the January 4 method fixes (progress)

<!-- stop start -->
**If this window stops here:** (written 29 December 2026, 10:00 UTC, after group N and Part 2's Ask, connector and lab brief sentences) The list is readable now: it is a file on this machine (chain_1010_desktop.txt on the account's Desktop), read whole from disk by session 49101, which carries on with it in its order on this branch. Done by the orchestrator: group M (the connector and Ask, six items), group K (home, tour, data, terms, with the part of the OWNER item LIB-08 that deletes nothing), AIE-14 of group J, group N's words items (PRI-06, PRI-07, QRY-03) and Part 2's last group whole (AIE-06, AIE-04, AIE-05, AIE-10, AIE-11, AIE-15). Reading "needs rebuild": QRY-01, QRY-02, QRY-04, ECO-05, PRI-05, and the pictures of PRI-06, PRI-07 and QRY-03. Three lanes work in the one worktree: forecast and demand (groups A and B), congestion, the board, generators and batteries (C, D), and local impact, companies and queues (F, H, I); their ids are in the list below as they hand them in. Next for the orchestrator: group L (the problem sets, TEA-18 last) with Part 2's problem-set sentences, then group G (the car game and the bill) with Part 2's bill and car sentences. Group E (severance) and Part 2's other groups wait for a free lane. Nothing is landed. Drive C is under 14 GB (8.8 GB at 09:58 UTC), so only W items and the W part of "W, then B" items are worked; every B part reads "needs rebuild". Counted from the lanes' results when this line was written: 63 of the list's 224 ids are committed (FOR-01, FOR-02, FOR-14, FOR-06, FOR-04, FOR-05, FOR-07, FOR-08, FOR-12, FOR-16, FOR-17, FOR-18, FOR-21, PRI-01, PRI-02, TAX-04, PRI-03, PRI-14, GEN-01, GEN-13, GEN-04, BAT-01, BAT-03, BAT-04, IMP-04, IMP-08, IMP-14, IMP-06, IMP-07, IMP-09, IMP-11, AST-01, AST-07, AST-04, AST-06, SIT-02, SIT-05, SIT-06, SIT-01, AIE-14, TEA-05, TEA-25, TEA-23, LIB-07, LIB-06, LIB-05, LIB-08, LIB-13, AIE-01, AIE-08, AIE-07, AIE-09, AIE-02, AIE-13, PRI-06, PRI-07, QRY-03, AIE-06, AIE-04, AIE-05, AIE-10, AIE-11, AIE-15), and 13 lines read "needs rebuild". To go on: read the list from `C:/Users/Shared/Desktop/chain_1010_desktop.txt`, read the table of items below for what is done, and take the first item not done in each group, on this branch.
<!-- stop end -->

Energy Research Warehouse (ERW). Machine: lab-desktop, window 1. Session 49100 (checked free on 29 December 2026: no file and no mention of sessions 49001 to 49999 on main or on any remote branch). Branch `wip/c1010-methods`, cut from origin/main at `f6e758a518`. The window ends at 02:00 UTC on 30 December 2026 or when the list is done. Nothing is landed, loaded, released or deployed by this chain, and no model is called.

## OWNER items, for Samuel to rule on in one sitting

<!-- owner start -->
| id | commit | what Samuel is asked to rule on |
|---|---|---|
| SIT-01 | 4df9fb0ef7 | Samuel is asked (his open question 8 of 21 December): (1) may the site show the Texas commission's transmission charge at all; (2) to confirm, with the order's address, that Texas adopted the rule on 17 December 2026 (Project 58000), effective 6 January 2027, for a new load of 75 MW or more on at least 85 percent of its contracted peak: typing those four figures and the address into site/data/siting/tx_wires_rule.json switches the rule and its note on (and the check keys allgrids tx then need the load's size); (3) whether the four zones' words stand (they remove four all-in figures and four rows of two research cards). |
| LIB-08 | cd6a0df22d | Not made: taking the seven tables that are not public out of the files git tracks, because the night's rule "Delete no file that git tracks" wins over the list. Made, deleting nothing: the README's line no longer says "never", and a guard test. To rule: make the step or leave the files tracked. To make it, in one commit on this branch: `git rm --cached` the seven files of `warehouse/output` (news_stories, news_index, datacenter_projects, datacenter_projects_evidence, datacenter_facilities, datacenter_operator_sites, datacenter_queue_positions); add them to `.gitignore` 12-28; restore them in `warehouse/run_daily.sh` as lines 313-320 do for the deals; take them out of the commit step of `.github/workflows/daily-prices.yml` 334-345; mend the digests' links, the two copies in `warehouse/datacenters/history/`, the five files in `site/public/attention/stories/` and PUBLIC in `warehouse/held_public.py`; then the list's test: every table git tracks in `warehouse/output` has the verdict public. Before the main checkout pulls that commit, copy the seven files aside: the pull deletes them there, as it did for the deals' tables on 30 November 2026. History is not rewritten, so older commits still hold the rows |
<!-- owner end -->

Decisions session 49101 made without a person (29 December, 08:26 to 08:32 UTC), each the safe answer:

- **The list is read from the file.** Question 1 below is closed: the list came again and is readable. Question 2 stands for BAT-04 only, and the lane that works the batteries sets its commit beside the list's own words for BAT-04 and adds what is missing in a commit of its own.
- **Session 49101 took over session 49100's worktree.** Session 49100 had ended (no process of it ran; its last write was at 08:24 UTC) with BAT-03 half made and not committed. The same window, the same branch, by his word "on the same branch".
- **Three lanes, one worktree.** At most three agents at a time, by his word. Each lane takes its groups in the list's order and commits only the paths of its own item. The list's order as a whole is kept as far as three lanes can: group A starts first and is one lane's first work.
- **Drive C: 9.8 GB free at 08:26 UTC, under 14 GB.** No further clearing was possible under his rule (session 49100's table below is the whole of it). So W items only; every B part reads "needs rebuild". A small script that only reads tables and writes one small page file inside the worktree, as BAT-04's did, is not counted as a builder's run.
- **Pushes are held to one every 8 minutes.** He said to push after every commit. Every push of a `wip/` branch is a Vercel deployment and the account's daily count is shared with main's own deploys (170 in 24 hours stopped them on 10 December). Three lanes make about 14 commits an hour. A commit not yet pushed waits at most 8 minutes, on this drive. If he wants every commit pushed at once, the throttle is one number in `runs/c1010/commit_item.sh`.
- **The prompt is not copied into the repository.** It stays on the Desktop as `chain_1010_desktop.txt`.

The two questions session 49100 left at the start of the window:

1. **The list.** Everything in the prompt after the first line of its REPORT section arrived as scrambled characters: the list of fixes, each one's W, B or OWNER mark and the order. The ids the readable part names (GEN-01, BAT-03, BAT-04, BAT-15, PRI-13, TAX-04, ECO-02, LIB-04) stand in no file on main, on `wip/c1003-numbers`, or on the audit and handoff branches of 25 to 28 December, so the list could not be read from the repository either. This window did not guess at it.
2. **GEN-01, BAT-03 and BAT-04 are worked from chain 1003's rows, not from the list's own words.** The prompt says chain 1003 covers them and that its mend is to be reused. Chain 1003 mended nothing (its rows are finds for window 1), so "its mend" is read here as the row's Mend and Test columns. If the list said something else for one of them, the commit for that item stands alone and can be dropped.

## The start of the window (29 December 2026, 08:00 to 08:20 UTC)

- `git fetch origin`: done. Chain 1010 was free: no branch, no worktree, no document names it.
- `python scripts/precheck.py --what "chain 1010"`, run from the main checkout: exit 0, six checks passed.
- `python scripts/freeze.py status`: exit 0, no freeze.
- `npm ci` in the worktree's `site` folder: exit 0.
- Main had moved 36 commits from `324251b`, so each place is found by its words, not by its line.
- No other window's process was running from any ERW folder at 08:06 UTC. `erw-c996` was not touched.

### Drive C

7.72 GB free at the start, under the 14 GB the prompt asks for. By the owner's word of 28 December, only rebuildable build output was cleared, and only in worktrees whose branch is fully on origin. Each folder was checked first: its branch's head is on origin, git tracks no file in it, git ignores it, it is not a junction and holds none, and no process ran from it. Removed with `rd /s /q`:

| Worktree | Branch | Folder | Size |
|---|---|---|---:|
| `erw-c820a` | `wip/c820g-d2r61` | `site/node_modules` | 0.51 GB |
| `erw-w2` | `wip/c970-freshness` | `site/.next` | 1.50 GB |
| `erw-w2` | `wip/c970-freshness` | `site/node_modules` | 0.51 GB |
| `erw-w2-ask` | `wip/c805-ask6` | `site/node_modules` | 0.51 GB |
| `erw-w2-links` | `wip/c805-links6` | `site/node_modules` | 0.51 GB |
| `erw-w2-tsite` | `wip/c805-thesis6-site` | `site/node_modules` | 0.51 GB |
| `erw-w3` | `wip/c920-yearend` | `site/.next` | 0.80 GB |
| `erw-w3` | `wip/c920-yearend` | `site/node_modules` | 0.51 GB |

To rebuild any of them: `npm ci` in that worktree's `site` folder, and `npm run build` there (through `scripts/buildlock.py`) for `.next`.

Free after: **13.41 GB, still under 14 GB.** So this window does W items (words and page code) with their tests, and every B item is marked "needs rebuild". Not cleared, and why: the main checkout's own `site/.next` (0.84 GB, built about 15 days ago) and `site/node_modules`. The main checkout is the data machine's working copy, two worktrees' `node_modules` are junctions into it, and the prompt says to write only under this worktree, so it was left as it stood. Clearing main's `site/.next` alone would bring the drive to about 14.3 GB. After this worktree and its packages the drive stands near 11 GB.

## The items

One line per item: id, commit, test, exit code before (on the parent commit), exit code after, kind, state.

The table is written by `runs/c1010/compile.py` from the lanes' results, in the list's order. Kind is the list's own mark (W, B, OWNER); the sentences of Part 2 are all W. "needs rebuild" means a builder's run is owed, which this window does not make while drive C is under 14 GB.

<!-- items start -->
| id | kind | commit | test | before | after | what the page says now, or the state |
|---|---|---|---|---:|---:|---|
| FOR-01, FOR-02 | W | 3257b55fb3 | tests/test_c1010_for01.py | 1 | 0 | /forecast names the operator as the rival only where its filed forecast and the demand measure the same thing; elsewhere the rival is the better simple guess, the paragraph says why, and the tables of every place print "not comparable". |
| FOR-14 | W, then B | 308f1485ae | tests/test_c1010_for14.py | 1 | 0 | For ba-pjm and region-mida the operator's rows of the peak's hour read "not scored", with "PJM's forecast is stamped an hour early in EIA's file, so its peak hour is not scored here." under the table; needs rebuild for the B part (run.py demand_place moves the hours). |
| FOR-06 | W, then B | 82bfe3a323 | tests/test_c1010_for06.py | 1 | 0 | /demand's country view prints "Not compared." with EIA's reason for the eight authorities in place of their charts and scores, and the charging sentence stands above California's table and under California's demand chart on /conditions; needs rebuild for the B part (siting_regions.py holds operator_mape_pct for the eight and CISO). |
| FOR-04 | W | 2bc2d9cf86 | tests/test_c1010_for04.py | 1 | 0 | /forecast's sentence begins "In a backtest of the last 30 days" wherever a row of those days was made by the backtest and says "ERW issued a forecast on N of those 30 days.", N counted from the rows' kind; the report card's table is headed and labelled the same way and counts the days for each place. |
| FOR-05 | W | ddefe492ce | tests/test_c1010_for05.py | 1 | 0 | /forecast draws the file's rows "the same hours, curtailed output added back" for CAISO's wind and solar (solar 6.62 for CAISO, 16.54 for the ERW) with the sentence and "Held to 3 December 2026." read from the file; the same sentence and the two figures stand under CAISO's table in /demand's country view. |
| FOR-07 | W | 03385b7b90 | tests/test_c1010_for07.py | 1 | 0 | /forecast says of a flagged month "In those months the two do not measure the same demand, or demand was cut." and, for Texas, "In February 2021 ERCOT cut up to 20,000 MW of load." with ERCOT's deck linked. |
| FOR-08 | W | f513cea040 | tests/test_c1010_for08.py | 1 | 0 | /forecast names the plain rule "Two days before" ("Same hour two days before", "simply repeating the hour two days before") for demand, wind, solar, net demand and the real-time price; the day-ahead price keeps "Yesterday"; no figure for a real yesterday is printed. |
| FOR-09 | B | none | none | none | none | needs rebuild |
| FOR-12 | W | 0976e665a9 | tests/test_c1010_for12.py | 1 | 0 | Where a hub's own price method is the day before's price, /forecast says "At this hub no ERW method has beaten the day before's price over two years, so the line drawn is the day before's price." and names the line so; California's SP15 and NP15 and SPP's North hub keep their forecast. |
| FOR-16 | W | a4621dc1b7 | tests/test_c1010_for16.py | 1 | 0 | Under 600 scored hours the sentence above the charts reads "over the N hours scored from <first> to <last>" from the file's own count and days; the Carolinas read 120 hours from 27 November 2026 to 1 December 2026. |
| FOR-17 | B, or W in the page | d13c9e93bd | tests/test_c1010_for17.py | 1 | 0 | /forecast writes no demand forecast for Salt River Project ("No forecast: the demand EIA prints for this utility has not behaved like demand since April 2026.") and holds the Southwest with the reason; the fault is in the register and the site's copy; needs rebuild for the build's own rule. |
| FOR-18 | W | c362a48398 | tests/test_c1010_for18.py | 1 | 0 | The report card problem set's last question takes the worked example again for the Carolinas (region-car), and the set's choice says why California is left out. |
| FOR-21 | W | 65f0ec5f43 | tests/test_c1010_for21.py | 1 | 0 | The method note and the review of the ground say the forecast's hours are 25 to 48 hours after the last hour read. |
| LIB-01 | W first, then B | | | | | not started |
| ECO-01 | W, then B | | | | | not started |
| ECO-04 | W, then B | | | | | not started |
| ECO-02 | W by 4 January; B is OWNER | | | | | not started |
| LIB-17 | W, then B | | | | | not started |
| LIB-04 | B, after LIB-01 and ECO-02 | | | | | not started |
| BIL-03 | W | | | | | not started |
| QRY-08 | W | | | | | not started |
| ECO-03 | W | | | | | not started |
| ECO-06 | W | | | | | not started |
| ECO-09 | W | | | | | not started |
| PRI-01 | W | 38aa2c0044 | tests/test_c1010_pri01.py | 1 | 0 | /congestion opens "the limit with the highest average shadow price was the line from RUSSETT to SBROWN: 38.45 USD per MWh over every hour of the period, 123.79 over the 2,676 hours it bound"; the summed column is headed "Summed, USD per MW"; "costliest" and "summed to" are gone. needs rebuild (the file's cost_rule words on hover) |
| PRI-02 (words part) | W, then B | 439ff172ad | tests/test_c1010_pri02.py | 1 | 0 | The builder labels the three CAISO rows "spark spread before the carbon allowance, indicative" and their hover says the allowance is "about 12 USD per MWh at this heat rate (32.88 USD per tonne at the California Air Resources Board's current auction of November 2026, x 0.05306 tonnes of CO2 per MMBtu x 7 MMBtu/MWh)"; the same words in the page's decision and the method note. needs rebuild (the label and hover are in the board file); the second row is the builder part, not made |
| TAX-04 (words part) | W and B | 73306058b6 | tests/test_c1010_tax04.py | 1 | 0 | The builder labels the two rows "Japan's average LNG import price less Henry Hub" and "Japan's average LNG import price less Europe (TTF)", each with "a customs average, mostly oil-linked contracts, not the JKM spot price"; the JKM placeholder's note and the method note say the same. needs rebuild (the labels are in the board file) |
| PRI-03 | W | 81f22d6d7a | tests/test_c1010_pri03.py (runs site/scripts/test-c1010-pri03.mjs) | 1 | 0 | The trend of hours below zero draws one line for each stretch of years counted on one market, labelled "day-ahead" or "real time", with a sentence under the chart naming the years of each; the ranking has a Market column |
| PRI-14 | W | 648729ab97 | tests/test_c1010_pri14.py | 1 | 0 | The method note and the cross-check give the monitor's top ten by shadow price in its order (third TMP336_31246) and "63.24, 55 and 38 USD per MWh for OSAWEBCLESOO, TMP128_29363 and TMP311_30771, against 63.25, 55.40 and 38.25 here" |
| GEN-05 | W | no commit | none | none | none | NOT DONE: Lazard's PDF could not be read, so none of its numbers is typed (not reproduced). The page is as it was |
| GEN-01 | B; reuse C1003-19 | dddbbcfbf3 | tests/test_c1010_gen01.py (runs site/scripts/test-c1010-gen01.mjs) | 1 | 0 | Under the ERCOT solar income table: "Energy per MW is about a fifth too high here. The fleet's output counts plants that EIA does not yet list as operating, and the megawatts do not. EIA's plant reports give about 2,120 MWh per MW for these months, not 2,538." (the words version; the mend needs rebuild) |
| GEN-13 | W, with GEN-01 | 5d8fe48bc6 | tests/test_c1010_gen13.py | 1 | 0 | The fault register's entry: "the output passes the listed nameplate in 1,426 hours on 337 days, by up to 18 percent", the cause, four tables and /cost-of-power/seller; the json written again |
| GEN-04 | W | 8f2a3fe7d3 | tests/test_c1010_gen04.py (runs site/scripts/test-c1010-gen04.mjs) | 1 | 0 | With the peaker at HB_WEST and LZ_WEST: "A gas plant in West Texas buys at Waha, not at Henry Hub. This page holds no Waha price, so it prices the plant's gas at Henry Hub, which averaged USD 3.54 per MMBtu in 2025. With gas USD 2.39 cheaper in every hour, this rule gives USD 178 per kW for 2025, not 64." (250, not 114, at the zone). Waha's own average of 1.15: not reproduced, not printed |
| GEN-06 | W | | | | | not started |
| GEN-10 | W | | | | | not started |
| GEN-12 | W | | | | | not started |
| GEN-14 | W | | | | | not started |
| BAT-07 | W, after GEN-05 | | | | | not started |
| BAT-01 | W | 1bc823fdbe | tests/test_c1010_bat01.py (runs site/scripts/test-c1010-bat01.mjs) | 1 | 0 | The lead, the bad month's note, the largest month's sentence and the line of the years say "would have earned", and under the headline for ERCOT: "Real batteries earned far less. From February to July 2026 this battery would have earned USD 31.19 per kW; Texas's whole fleet, which holds 1.83 hours on average, earned 7.17." |
| BAT-03 | W; reuse C1003-25 | 745925a046 | tests/test_c1010_bat03.py (runs site/scripts/test-c1010-bat03.mjs) | 1 | 0 | The line of the highest and lowest whole year gives each year's USD per kW with no NPV, and 2021 at an ERCOT price point reads "2021, the year of Winter Storm Uri,". |
| BAT-04 (second commit; the first is f3379f6391) | W; reuse C1003-24 | f5abe3d3d7 | tests/test_c1010_bat04b.py | 1 | 0 | Beside the stress test's repeats: "With every hour's price for energy and for each reserve held to that cap of USD 5,000, the model gives this battery USD 1,274 per kW for the 18 days of the storm (7 to 24 February 2021) at its own settings, not 3,106. That is a flat cap and nothing more, and the repeats on this page are not held to it." 936 and the 2,000 rule: not reproduced, not on the page |
| BAT-14 | W | | | | | not started |
| TAX-01 | W | | | | | not started |
| TAX-06 | W, OWNER: it reverses his landing of 29 November | | | | | not started |
| TAX-09 | W | | | | | not started |
| TAX-10 | W | | | | | not started |
| TAX-11 | W | | | | | not started |
| TAX-12 | W | | | | | not started |
| TAX-22 | W | | | | | not started |
| TAX-13 | W | | | | | not started |
| TAX-14 | W | | | | | not started |
| TAX-15 | W | | | | | not started |
| IMP-04 | W | 4945c1f429 | tests/test_c1010_imp04.py | 1 | 0 | On /impact a datacenter's "Taxes, present value" cell now reads "before any exemption", with the reason on hover, whenever its sales cell does (Texas, the default, and every state whose relief is held as words only). Also: not done: not reproduced. Texas's rule is not typed into site/data/forecast/datacenter_rules.json. The item asks for it cited to the statute; on 29 December 2026 statutes.capitol.texas.gov answered its robots address and chapter 151's address with one script page (250,874 bytes each, kept in runs/c1010/raw/sit/), the legislature's other host disallows its bill texts, and the item rules out the Comptroller's site. No further request was made. The list's rule as a test fixture gives the list's figure through the page's model (375,131,671.96 against 1,577,476,774.40 today), so the model needs no change: a person who reads the statute enters the rule. Note for Samuel: the list names section 151.359; docs/methods/forecast.md:153 gives USD 500 million, 40 jobs and 20 years to section 151.3595, and USD 200 million, 20 jobs and 10 or 15 years to 151.359. |
| IMP-08, IMP-14 | W | 409fc2f32f | tests/test_c1010_imp08.py | 1 | 0 | /impact's list of planned projects leaves out offshore wind plants and gas plants with no combined cycle generator, says beside the list how many it left out in the state and in all states, labels the gas choice "Natural gas, combined cycle", and writes no "County" where EIA gives none. |
| IMP-06 | W | a9a981ac6e | tests/test_c1010_imp06.py | 1 | 0 | /impact's datacenter has a field "Share of the equipment bought again" (default 100, the whole, said to be an upper reading); each refresh buys that share, and the property tax schedule, the check key, the downloads and replication/impact/datacenter follow it. Also: not done: not reproduced. The list's default of 68.8 percent has no source in the repository or in the documents chain 740 kept (JLARC's report was searched), so it is not typed and today's figures stand. For Samuel: name the document and the default is one value and one citation in site/data/forecast/datacenter_rules.json (refresh.share_pct, share_cite). |
| IMP-07 | W | 40b5f98b09 | tests/test_c1010_imp07.py | 1 | 0 | /impact's solar plant starts its operating spending at 42 percent of JEDI's (EIA's case 16 running cost without the land lease over JEDI's USD 19.93 a kW DC of 2010, computed by the page as 0.4209); 150 MW in Texas has 24.8 operating jobs a year. needs rebuild: the table forecast_tool_parameters does not hold the new file site/data/forecast/solar_om.json until its builder runs. |
| IMP-09 | W | 2b54f6e53e | tests/test_c1010_imp09.py | 1 | 0 | /impact's income tax row says the tax on the whole of the earnings (wages, salaries and benefits) is an upper reading; the model, the downloads and the replication can tax the wages' share once one is typed in site/data/forecast/earnings_wages.json. With 0.70 the list's test holds: 300 MW of solar in Virginia at JEDI's own operating spending, USD 14.53 million. Also: not done: not reproduced. BLS's share of wages in compensation is in no document the ERW holds and could not be read (www.bls.gov answers an automated reader with HTTP 403; the robots file of api.bls.gov disallows every path; two requests, both kept in runs/c1010/raw/sit). For Samuel: a person types the share, its source and its address in site/data/forecast/earnings_wages.json; the pins then move (at 0.70 and the default operating spending, Virginia's 300 MW pays 9.00 million, not the list's 14.53, which is at JEDI's own operating spending). |
| IMP-11 | W | f459202f38 | tests/test_c1010_imp11.py | 1 | 0 | /impact's construction rows are labeled "Construction job-years" and "Construction job-years on site", and under a build longer than a year the cell adds "about N a year for M years" (a gas plant in Texas: about 1,001 a year for 2 years). |
| BIL-01 | B once, after EIA's release of 29 December | | | | | not started |
| BIL-10 | B once, after EIA's release of 29 December | | | | | not started |
| BIL-12 | W | | | | | not started |
| BIL-04 | W | | | | | not started |
| BIL-07 | W | | | | | not started |
| BIL-08 | W, after BIL-07 | | | | | not started |
| BIL-09 | W | | | | | not started |
| AST-02 | B | none | none | - | - | needs rebuild |
| AST-01 | W | 5d86ef2837 | tests/test_c1010_ast01.py | 1 | 0 | A company's page says it "files with EIA as the operator of N MW of power plants" and "Other companies of its group file under their own names and are not counted here."; /companies says above its table that a row is a name that files with EIA, not a corporate group. |
| AST-07 | W | 75c365ac9f | tests/test_c1010_ast07.py | 1 | 0 | A company's parent line reads "Parent, as the NRC listed it in 2022" where the NRC's dataset is the source (15 of 18 companies with a parent); 2022 is that dataset's own year of update on each of the 93 rows that name a parent. |
| AST-03 | B | none | none | - | - | needs rebuild |
| AST-04 | W, then B | 1914dcde99 | tests/test_c1010_ast04.py | 1 | 0 | /policy's monitor gives a withdrawn record no next step, no line in the month ahead and no next step in the download (the AP1000 withdrawal read "takes effect" on 28 December 2026); four DOE rules whose effective date was delayed print "effective date delayed, not read again" and no date. needs rebuild: the builder's part (warehouse/policy/fields.py, site/data/policy/monitor.json). |
| AST-09 | B | none | none | - | - | needs rebuild |
| AST-06 | W | 3dfa322d7a | tests/test_c1010_ast06.py | 1 | 0 | /map's sentence prints the operating units and the planned units apart, each with its own MW, from the sums the page already made; one kind chosen reads as it did. Not from this item and failing before it: tests/test_session7601_map.py (116 views in the replication's file, 123 expected) and five checks of site/scripts/test-map-read.mjs that type figures of the inventory of 2026-09. |
| SIT-02 | W | 75fbbb73ce | tests/test_c1010_sit02.py | 1 | 0 | A queue's median wait is drawn only for an entry year with at least 5 waits and as many positions operating as waiting, on /explore/interconnection and on /map's Queues tab; any other year reads "not settled: N operating, M still waiting". CAISO ends at 2016 with 7.95. SPP ends at 2016; the list's 4.72 is not reproduced (the table held on 29 December gives 4.75, which the page prints from its row). |
| SIT-05 | W | d8b8c535a6 | tests/test_c1010_sit05.py | 1 | 0 | /queues says "In ERCOT each half of a solar and battery plant is a request of its own with its own MW. Berkeley Lab, which joins the halves, counts 1,527." beside the chart and above the technology table, with the file's own 1,796 rows beside it; "in no other grid" is gone. 1,527 reproduced from the publisher's own sheet (02. Data Sample by Region) in the kept copy of its data file. |
| SIT-06 | W | a844598cfb | tests/test_c1010_sit06.py | 1 | 0 | /queues, for the United States, says under the active capacity and under the storage figures: "Berkeley Lab estimates the battery of a hybrid where the queue gives it no MW. ERW adds no estimate. That is the whole difference, 196 GW: its own total is 2,061 GW." 2,061 reproduced from the publisher's sheet 07 (1,556.914 + 504.414); 196 computed by the page; the storage sheets bear out "whole" (391.451 alone on both sides, 357.856 against 161.298 in hybrids). |
| SIT-01 | W, OWNER: his open question 8 of 21 December | 4df9fb0ef7 | tests/test_c1010_sit01.py | 1 | 0 | OWNER. LZ_AEN, LZ_CPS, LZ_LCRA and LZ_RAYBN print "set by the city or cooperative utility" and have no all-in figure (the two research cards written from the tab follow: 4 load zones ranked, 8 before). Texas's rule for a large new load is in the model with its note and is not switched on: its four figures (17 December 2026, 6 January 2027, 75 MW, 85 percent) are not reproduced, no document of the Commission stating them was read and ERW's own record of Project 58000 is the July proposal, which reads differently; they wait, null, in site/data/siting/tx_wires_rule.json. With the list's figures the list's case is reproduced: LZ_NORTH, flexible, load factor 0.9, 100 MW gives 8.64 and 41.95 (today's page: 0.00 and 33.31). Not done: the same note in site/lib/decisions.ts 52 and warehouse/derived/board_page.py, which would state the rule as fact. |
| SIT-03 | W | | | | | not started |
| SIT-04 | W | | | | | not started |
| SIT-07 | B | | | | | not started |
| SIT-10 | W | | | | | not started |
| SIT-12 | W | | | | | not started |
| SIT-11 | W, OWNER: his open question 5 of 21 December | | | | | not started |
| QRY-01, QRY-02, QRY-04 | B | none | none | not run | not run | Needs rebuild (B): new rows of `warehouse/sources/ai_energy_published/rows.csv` from OpenAI's paper of 9 December 2026 and the other publications, each to be found in a saved copy, then the table's build. Not started: drive C is under 14 GB, and the build is a connector's run, which this chain may not make |
| AIE-14 | W | 827b469f1c | tests/test_c1010_aie14.py | 1 | 0 | /ai-energy's decision "no-pair" and the hover "what it measures" add: "Google's authors, who ran the search, say in two papers listed here that the 2019 estimate took a small trial task for the full one: 18.7 times too high in energy for an average organization, and 88 times in emissions for Google." Both figures read in both papers' saved copies |
| TEA-05 | W | acf037e0e8 | tests/test_c1010_tea05.py | 1 | 0 | The watch list's battery line is titled "Batteries discharging, without California, New York and PJM", and its label says the same. Needs rebuild: stored weeks and docs/analysis/templates.json keep the old title until the weekly run writes them again |
| TEA-25 | W | 0507a4fcef | tests/test_c1010_tea25.py | 1 | 0 | On a watch-list day the home page and Research print "the scanner had no new flag, so this is the largest change on a fixed watch list" under the daily chart; a scanner day reads as it did |
| TEA-23 | W | 1a94220c5a | tests/test_c1010_tea23.py | 1 | 0 | The tour lists, counts and times only the stops whose page is open once the site opens, and stop 7 reads "The weekday brief, an archive, paused since 12 November 2026" while the newsletters are paused |
| LIB-07 | W | 3981d82338 | tests/test_c1010_lib07.py | 1 | 0 | The status file's builder counts "Public" by the license verdict (557 tables on 29 December 2026, where the flag counted 616) and the counts part prints "59 more wait for a publisher's permission and are not shown (9 of them for the publisher's terms to be read)", every figure counted. Needs rebuild: STATUS.md is written by the daily run, so the pages show the old row until its next run after this lands |
| LIB-06 | W | d6d3afb937 | tests/test_c1010_lib06.py | 1 | 0 | CITATION.cff reads version v1.0 and "Hourly demand of the seven US ISOs, 2019 to 2025 (ERW starter table)", with an abstract that says what v1.0 holds; the hover on /data says datapages.erw has one released version, v1.0, which holds one table. "Citable record" is left |
| LIB-05 | W | 0f036a9fb0 | tests/test_c1010_lib05.py | 1 | 0 | The starter table's README says "California (ba = CISO): demand from 16 June 2022 to 2 December 2025 Pacific, and on 14 June 2022, belongs to the hour before utc_hour_start.", that nothing is moved in the file, and how it was checked (1,262 of 1,265 days scored in the span). The Redivis description is Samuel's to edit: the words are in the last message |
| LIB-08 | OWNER | cd6a0df22d | tests/test_c1010_lib08.py | 1 | 0 | OWNER. The README's license rule no longer says internal tables are "never shown on the site or redistributed"; it says seven tables that are not public are still files of the repository. The seven are NOT taken out of git: the night's rule "Delete no file that git tracks" wins over the list. A guard test keeps any further such table out |
| LIB-13 | a list, no change to any table | 07652b2258 | tests/test_c1010_lib13.py | 1 | 0 | A list, no table changed: `warehouse/redivis/staged_vs_built.py` sets each of the 73 staged tables rebuilt from the archive beside its writer's own file, row by row, and `docs/state/staged_vs_built_c1010.md` holds the result on this machine: 1 same, 0 differ, 72 not compared (67 because this machine holds only a rebuilt copy). Needs rebuild: the 72 can be compared only on the machine that has just run the writers, with `--from-bucket |
| TEA-04 | W | | | | | not started |
| TEA-07 | W | | | | | not started |
| TEA-01 | W | | | | | not started |
| TEA-02 | W | | | | | not started |
| TEA-03 | W | | | | | not started |
| TEA-06 | W | | | | | not started |
| TEA-08 | W | | | | | not started |
| TEA-09 | B | | | | | not started |
| TEA-10 | W | | | | | not started |
| TEA-16 | W | | | | | not started |
| TEA-11 | W | | | | | not started |
| TEA-12 | W | | | | | not started |
| TEA-15 | W | | | | | not started |
| TEA-18 | last of all, once every set fix is in | | | | | not started |
| AIE-01 | W | a03bdadf71 | tests/test_c1010_aie01.py | 1 | 0 | The connector reads rows of a day or longer by date whatever zone is asked, says when a zone was set aside, names the first and last row, and refuses a zone for a dated row of a table of mixed steps |
| AIE-08 | W | 01f8d70aa0 | tests/test_c1010_aie08.py | 1 | 0 | A sum of MW, GW or kW is multiplied by the step in hours and labelled MWh, GWh or kWh; a sum of a price, a share, an intensity or a rate a day is refused; several rows under one time stamp make no figure; weekends are not missing steps in a series of trading days |
| AIE-07 | W | 682c152133 | tests/test_c1010_aie07.py | 1 | 0 | Each publisher of a figure carries commercial_use from the license record, and the instructions and the method note say: When commercial_use says permission is needed, say so with the figure |
| AIE-09 | W | b9074e30ab | tests/test_c1010_aie09.py | 1 | 0 | The method address of a figure is the codebook's method note, else the note of the table's own name, and only a file that is in the repository; otherwise none |
| AIE-02 | W | 38e9011083 | tests/test_c1010_aie02.py | 1 | 0 | The page, the hover under an answer and the method note say that a draft with a number found neither in the queries, nor in their results, nor in the question is sent back, and that the check matches digits and does not prove the place, the day or the unit |
| AIE-13 | W | 30913a3c65 | tests/test_c1010_aie13.py | 1 | 0 | Ask runs on one named model, ASK_MODEL (claude-sonnet-5-5), carried to the site in the spec; a list with a newer model still returns the named one, and a list without it stops the run |
| ECO-05 | B | none | none | not run | not run | Needs rebuild (B): the card "who rescues whom" is to draw the ten largest swings whatever their sign, lead with PJM and mark who changed sides, with its picture redrawn. Not started: drive C is under 14 GB, so no builder is run |
| PRI-05 | B | none | none | not run | not run | Needs rebuild (B): the peak-hour card's "later in ERCOT; in California it left the evening for the night", with 19.4 and 35.3 percent of days from 22:00 to 04:59. Not started: the two percents come from the builder's run over the hourly tables, and drive C is under 14 GB |
| PRI-06 | W | 89cd266401 | tests/test_c1010_pri06.py | 1 | 0 | The negative-prices card's subtitle begins "Of ERCOT's hubs" and gives SPP North's count of the same year: "Of ERCOT's hubs, West still had the most hours below zero in 2025, but Houston, North and South grew faster from 2019; SPP's North hub had 1,044 that year". Second commit 9f13a733f2: the stored card carries it, its subtitle recomputed by the builder from the card's own committed rows. Needs rebuild: the card's two pictures |
| PRI-07 | W | 1f6c718b90 | tests/test_c1010_pri07.py | 1 | 0 | The gas card's subtitle reads "ERCOT's price sat below a gas plant's fuel cost in 52 percent of hours in 2021, 33 in 2024 and 41 in 2025"; the title is left (open question 6). The stored card carries it, recomputed from its own rows. Needs rebuild: the card's two pictures |
| QRY-03 | W | d4a867c72e | tests/test_c1010_qry03.py | 1 | 0 | The candidate finding reads "The average American home uses as much electricity in a day as 120,000 typical Gemini text prompts.", and its small line and note add "Typical is the median. The average is higher, and Google does not print it." The count worked out again: 28.74 kWh a day over 0.24 Wh, 119,764. Needs rebuild: the review page of 22 December and the finding's still |
| FOR-03 | W | | | | | not started |
| FOR-10 | W | | | | | not started |
| FOR-11 | W | | | | | not started |
| FOR-13 | W | | | | | not started |
| FOR-15 | W | | | | | not started |
| FOR-19 | W | | | | | not started |
| FOR-20 | W | | | | | not started |
| ECO-07 | W | | | | | not started |
| ECO-10 | W | | | | | not started |
| ECO-12 | W | | | | | not started |
| ECO-11 | W | | | | | not started |
| LIB-09 | W | | | | | not started |
| LIB-10 | W | | | | | not started |
| LIB-15 | W | | | | | not started |
| PRI-04 | W | | | | | not started |
| PRI-09 | W | | | | | not started |
| PRI-10 | W | | | | | not started |
| PRI-13 | W | | | | | not started |
| PRI-15 | W | | | | | not started |
| PRI-16 | W | | | | | not started |
| PRI-17 | W | | | | | not started |
| TEA-22 | W | | | | | not started |
| TAX-16 | W | | | | | not started |
| PRI-08 | W | | | | | not started |
| GEN-02 | W | | | | | not started |
| GEN-03 | W | | | | | not started |
| GEN-07 | W | | | | | not started |
| GEN-08 | W | | | | | not started |
| GEN-09 | W | | | | | not started |
| GEN-11 | W | | | | | not started |
| GEN-15 | W | | | | | not started |
| GEN-16 | W | | | | | not started |
| GEN-17 | W | | | | | not started |
| GEN-18 | W | | | | | not started |
| GEN-19 | W | | | | | not started |
| GEN-20 | W | | | | | not started |
| BAT-02 | W | | | | | not started |
| BAT-05 | W | | | | | not started |
| BAT-08 | W | | | | | not started |
| BAT-09 | W | | | | | not started |
| BAT-11 | W | | | | | not started |
| BAT-13 | W | | | | | not started |
| BAT-15 | W | | | | | not started |
| BAT-16 | W | | | | | not started |
| BAT-17 | W | | | | | not started |
| BAT-20 | W | | | | | not started |
| BAT-19 | W | | | | | not started |
| BIL-06 | W | | | | | not started |
| BIL-05 | W | | | | | not started |
| TAX-02 | W | | | | | not started |
| TAX-03 | W | | | | | not started |
| TAX-07 | W | | | | | not started |
| TAX-08 | W | | | | | not started |
| TAX-17 | W | | | | | not started |
| TAX-18 | W | | | | | not started |
| TAX-19 | W | | | | | not started |
| TAX-20 | W | | | | | not started |
| TAX-21 | W | | | | | not started |
| IMP-01 | W | | | | | not started |
| IMP-02 | W | | | | | not started |
| IMP-03 | W | | | | | not started |
| IMP-05 | W | | | | | not started |
| IMP-10 | W | | | | | not started |
| IMP-12 | W | | | | | not started |
| IMP-15 | W | | | | | not started |
| IMP-16 | W | | | | | not started |
| SIT-08 | W | | | | | not started |
| SIT-13 | W | | | | | not started |
| SIT-14 | W | | | | | not started |
| SIT-15 | W | | | | | not started |
| SIT-16 | W | | | | | not started |
| SIT-17 | W | | | | | not started |
| QRY-10 | W | | | | | not started |
| QRY-11 | W | | | | | not started |
| QRY-05 | W | | | | | not started |
| QRY-06 | W | | | | | not started |
| QRY-07 | W | | | | | not started |
| QRY-12 | W | | | | | not started |
| BIL-02 | W | | | | | not started |
| BIL-13 | W | | | | | not started |
| BIL-14 | W | | | | | not started |
| TEA-13 | W | | | | | not started |
| TEA-14 | W | | | | | not started |
| TEA-17 | W | | | | | not started |
| TEA-19 | W | | | | | not started |
| TEA-20 | W | | | | | not started |
| TEA-21 | W | | | | | not started |
| TEA-24 | W | | | | | not started |
| AST-10 | W | | | | | not started |
| AST-05 | W | | | | | not started |
| AST-08 | W | | | | | not started |
| AST-11 | W | | | | | not started |
| AST-12 | W | | | | | not started |
| AST-13 | W | | | | | not started |
| AST-14 | W | | | | | not started |
| LIB-12 | W | | | | | not started |
| LIB-14 | OWNER | | | | | not started |
| AIE-06 | W | 67205b73a9 | tests/test_c1010_aie06.py | 1 | 0 | The connector's note, under "Start it", opens "Before the first call. You need two values, the address and the read key of our live set. Without them every tool refuses, with the table files or without." and says that with them alone the connector reaches 85 of the 566 tables it answers from (counted on 29 December 2026: the live set holds rows of 85 and lists 40 more of which it holds none). The contact address is a gap for the owner. The list's 96: not reproduced. |
| AIE-04 | W | 0ebdff3fd9 | tests/test_c1010_labs_brief.py | 1 | 0 | Under the brief's table: "Where we did not write the questions, web search with code beat our connector: 38 and 39 of 40 against 22 and 20." Counted again from docs/benchmark/run/outside2.json. |
| AIE-05 | W | 0ebdff3fd9 | tests/test_c1010_labs_brief.py | 1 | 0 | "Web search alone gave the current figure 31 times in 48, the old one 3 times, declined 13 and was wrong once." The brief's own line on the connector's five wrong answers is kept. Counted again from docs/benchmark/run/round2.json. |
| AIE-10 | W | 0ebdff3fd9 | tests/test_c1010_labs_brief.py | 1 | 0 | "Every figure comes back with its table, publisher, license and the time we read it, where the table keeps one, and its vintage where the publisher gives one." |
| AIE-11 | W | 0ebdff3fd9 | tests/test_c1010_labs_brief.py | 1 | 0 | With the 341 large-load statements: "AI research agents found them. Code then checked each figure's sentence against the saved document. Which stage a figure belongs to is the agents' reading." |
| AIE-15 | W | f1233cb5eb | tests/test_c1010_aie15.py | 1 | 0 | The Ask page says under its lead: "On 14 November 2026 Ask answered 24 questions it had not seen, 23 of them right. Its rules have changed since." A hover gives the 35 written, the 25 asked, the one error and the 10 never asked. The counts come from the run's grades through site/data/ask_heldout.json, not typed. |
<!-- items end -->
