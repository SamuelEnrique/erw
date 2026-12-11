# Chain 880: what was registered before any reader answered

Each section is committed before the readers it names are started. Nothing in a section is changed after its answers come in; what follows from them is written in `docs/reviews/review-2026-12-11-posts.md`.

## Round K: R4 proved again on the controls and the seven (session 17400, 11 December 2026, 20:31 UTC)

**The question.** Applied as a variant beside the step as written (`docs/methods/research_editor.md`, "The kill step, variant R4"), does R4 pass the owner's two best posts on their own days and still kill all seven findings of 10 December, on readers who never saw chain 865's rounds?

**The batches.** `batchK1.md` and `batchK2.md`, built by `runs/c880/make_batchK.py` from chain 865's `batch1.md` (fixed seeds 8801 and 8802; keys in `batchK1_key.txt`, `batchK2_key.txt`). Twelve posts in each, the same words as chain 865's rounds 1 and 2: the two controls, the seven, three fillers (the Texas and California bills, seven years of rising prices, the 5.4-year wait). Diesel and the peak-hour filler are left out (neither is part of the test). The days: Thanksgiving Thursday 26 November 2026 (its own day); the queue post Friday 11 December 2026 (it had no day of its own; it is read today); the seven and the fillers Thursday 10 December 2026 (the day the seven were offered).

**The readers.** `prompts.md`: chain 865's three personas and five questions, unchanged but for saving the answers to a file. Round K1: three draws of three fresh general-purpose subagents on `batchK1.md`; round K2: three more draws of three on `batchK2.md`. Eighteen readers, none of whom saw any other file.

**Scoring.** `kill_score.py`, which reproduces chain 865's round 1 to the draw (Thanksgiving 3, queue 3, Christmas 1, the other six of the seven 0; run on its answer files before this was registered). Mechanical "cannot say" first; every editor judgment that overrides it is written into `judged_K.txt` with its reason before the totals are read.

**R4 holds on a round** when both controls pass at least two of its three draws and each of the seven passes at most one. **R4 is proved here** when it holds on both K1 and K2. If it fails on either, that is the result and is reported, and the hunt of part B still records both verdicts for every candidate, so nothing chosen depends on R4 alone.

**Faults.** Every "wrong" a reader names against a control is checked against the source and listed. The queue's divorce line is a known fault (ruling 2); its words are not mended here, because the test is of the posts as the owner posted them.

## Round H: the hunt's candidates under both steps (session 17402, 11 December 2026, registered before any reader of round H)

**Round K's result, read before this was written** (`roundK1/score.txt`, `roundK2/score.txt`): both controls passed R4 in 6 draws of 6; six of the seven passed none; Christmas passed 2 draws in K1 and 3 in K2, so R4 by its draws alone did not hold on either round. Every reader of both rounds named the divorce line, 9 of 18 named the Thanksgiving post's "ovens" as a cause the chart cannot show, and 5 of 18 named Christmas's comparison with weekdays. The answering subagent's Q2 checked that last fault against the table: Christmas 2025 was 19.2% below the weekdays of 1 to 20 December and 15.0% below that month's Sundays; in 2022 to 2024 it was 5.4% to 7.2% below the Sundays. The fault is judged true (the comparison makes the gap look larger, and 2025 is the widest year held), so Christmas does not go forward under R4's fault rule, and would go back for mending.

**The candidates.** 35 of the 39 questions were answered by two routes each and 1 was dropped (`answers.md` has every answer; Q30, the Texas large-load queue, holds no total requested). The editor chose 15 for the readers by the six points of the standard, and wrote the rest down with the point each fails (`answers.md`). Each candidate is set as a post on the day it would go out: `batchHA.md` (ten posts) and `batchHB.md` (nine), each holding both controls in the words of round K, keys in `batchHA_key.txt` and `batchHB_key.txt`.

**The readers.** `prompts.md`, unchanged. Three draws of three fresh subagents on each batch: eighteen readers.

**Scoring.** `kill_score.py`, R0 and R4, every editor judgment in `judged_H.txt` before totals are read; every fault named is checked against the source and listed with its verdict.

**The round is valid** when, on each batch, both controls pass at least two R4 draws (as in every round since chain 865's round 4). If a batch is not valid, its candidates' verdicts are reported and not relied on.

**What goes forward.** Under R4: at least two draws of three, and no true fault left standing (a true fault is mended and the mended words go to nine new readers, as R4 says). At most five films. Both verdicts, R0 and R4, are written for every candidate.

**The map's measure** is chosen among A1 (the bill), A5 (wind and sun) and A9 (the price) by, in order: the most of the nine readers who say correctly what it means; then the most draws in which the outsider stops; then the most R4 draws passed. The two professionals' faults on each are checked too; a map with a true fault left standing is mended before it is built.

## Round M: the mended survivors, and the map's tie (session 17403, 11 December 2026, registered after round H was scored and before any reader of round M)

**Round H, read before this was written** (`roundHA/score.txt`, `roundHB/score.txt`). HB is valid (both controls 3 draws of 3). **HA is not valid**: the queue control passed no draw (in all three the outsider could not say what "capacity that asked to connect to the grid" means, as in chain 865's round 3); by the rule registered above, HA's verdicts are reported and not relied on alone. Under R4 by draws: A1 bill map 3, A2 gasoline 3, A4 Easter 2, A6 lights 3, A8 electric car 3, A9 price map 3, B3 wholesale 3, B4 New Year's Eve 2, B5 eighth year 3. Dead by draws: A5 wind and sun 0, A10 Virginia 0 (trade too), B1 shortest day 0, B7 California renewables 0 (trade too), B8 a Tennessee 0 (trade too), B9 batteries 0. The map's registered tie-break did not separate the bill (A1) from the price (A9): 9 of 9 readers said each correctly, the outsider stopped in 3 draws for each, both passed 3 R4 draws.

**Faults checked, and the mends** (each against the source, in `faults_H.md`): A1 named no missing states (Colorado and New Mexico; true) and the bill mixes price and use (true; now said); A2 left out the run-up to $4.478 on 21 September (true; now said; second route: the weekly rows by grep); A4 framed weather as a holiday contest (true; now says a spring Sunday needs no heat or cooling) and "23rd from the bottom" tripped two outsiders (now "22 days used less"); A6 left out that old-style bulbs use more (true; now said, without a figure the ERW cannot source); A8 assumed home charging on a long drive (true; now says on a charge from home, and that road charging costs more) and named no fuel economy (now 30 miles a gallon); B3 set one southern hub against the whole state (true; now both main hubs pooled, $33.60 to $28.20 a megawatt-hour, -16.1%, by `runs/c880/check/hubs_ca.awk`, with the southern hub agreeing with the answering subagent's route) and implied the household price should follow (true; now says it pays for wires and grid too and follows slowly); B4's "midnight" is Eastern (true; now "on the East Coast"). B5's fault (a nominal streak, no price index held) cannot be mended from the ERW: it does not go forward. A9 drew only the inflation note it already carries: unchanged.

**The batch.** `batchM.md`: the eight above (A9 unchanged, the other seven mended) with both controls in round K's words, ten posts, key `batchM_key.txt`. Three draws of three fresh readers, `prompts.md` unchanged.

**Valid** when both controls pass at least two R4 draws. **Goes forward** under R4: at least two draws of three in round M, and no true fault left standing. If round M is not valid, rounds H and M are both reported and nothing is called a survivor on draws alone.

**The map** is chosen between M3 (the price) and M8 (the bill) on rounds HA and M together, by the registered order (readers who say it correctly; draws the outsider stops; R4 draws); if still tied, by the fewer true faults named in round M, and if still tied, the price (chain 865's map, already through five rounds).

## Round V: the last read of the survivors, with negative controls (session 17403, 11 December 2026, 20:56 UTC, registered after round M was scored and before any reader of round V)

**Round M, read before this was written** (`roundM/score.txt`). **Not valid**: the queue control passed no draw (in two the outsider could not say what "capacity that asked to connect to the grid" means; in the third the outsider did not stop); Thanksgiving passed all three. By the rule above, nothing is called a survivor on rounds H and M alone. Passed all three R4 draws in round M: M1 electric car, M3 price map, M4 Easter, M5 gasoline, M8 bill map, M9 lights. Passed none: M7 wholesale (mended), M10 New Year's Eve (mended): both are dropped.

**Faults in round M** (checked against the source): M1 still assumes home charging for a holiday road trip (true, 6 of 9): it goes back and is not read again in this chain. M4: Easter is low partly because rooftop panels hide load on a sunny spring Sunday (2 engineers; true: the table is demand served by the grid): mended to "draw from the grid". M5: "nearly 16%" against prices printed to the cent that make 15.4% (4 readers; true of the rounded prices): the post now prints EIA's prices to the tenth of a cent, 4.153 to 3.505, 15.6% (the weekly rows, read by grep; the answering subagent's route agrees). M8: the missing-states note and the weather confused readers (5; true as words). M3 and M9: no fault named that the posts do not already state.

**The map: the price (M3).** The registered order did not separate the price from the bill on rounds HA and M together (18 of 18 readers said each correctly; the outsider stopped in 6 draws of 6 for each; both passed 6 R4 draws). The next registered step, fewer true faults in round M, chooses the price: none against it, against the bill's two.

**The batch.** `batchV.md`, key `batchV_key.txt`: the four survivors to be filmed or offered as posts (lights M9 and the price map M3 unchanged; gasoline and Easter as mended above), the two positive controls in round K's words, and two negative controls, the batteries and the gasoline posts of 10 December (as in chain 865's rounds 3 to 5). Three draws of three fresh readers, `prompts.md` unchanged.

**Valid** when both positive controls pass at least two R4 draws and both negative controls pass at most one. **Registered now, because the queue control has failed two of this chain's last three rounds on one phrase:** if the queue control alone fails and every other control holds (Thanksgiving at least two draws, both negatives at most one), the round is reported as "valid but for the queue", and a candidate that passes at least two R4 draws here, and passed at least two in round M, with no true fault left standing, is offered as a survivor with that caveat written beside it. If any other control fails, nothing is called a survivor.

## Round W: the four survivors with their video lines as the films are built (session 17403, 11 December 2026, 21:22 UTC (first written as 21:25, corrected), registered before any reader of round W)

**Why.** Three of the four films could not be built as their posts' video line, read in rounds M and V, described (`../review-2026-12-11-posts.md`, part C): gasoline is two panels, the lights are a map, Easter is one year's line. The video lines are rewritten to say what the films show; the post words are round V's, unchanged. The map's line now says the order its tiles fill in.

**The batch.** `batchW.md`, key `batchW_key.txt`: the four, both positive controls and both negative controls of round V, in a new order. Three draws of three fresh readers, `prompts.md` unchanged.

**Valid** as round V: both positive controls at least two R4 draws and both negative controls at most one; if the queue alone fails and every other control holds, "valid but for the queue".

**Reading.** A survivor of round V stays a survivor with its new video line when it passes at least two R4 draws here and no new true fault is named against the line. One that passes fewer is reported with both rounds, and its video line goes back to the editor; the film is not changed to fit an old line.

## Round X: gasoline mended (session 17403, 11 December 2026, 21:26 UTC, registered after round W was scored and before any reader of round X)

**Round W, read before this was written** (`roundW/score.txt`): valid but for the queue (Thanksgiving 3, the two negative controls 0 each, the queue 0: in all three draws the outsider could not say what "capacity that asked to connect to the grid" means). With their video lines as built: Easter 2 draws, the price map 3, the lights 3, gasoline 3. All four keep their place.

**Faults in round W, checked.** Gasoline: one reader doubted that 2014 had a four-week fall that steep. True as words: the spell's three weeks end 29 December 2014, 5 January 2015 and 12 January 2015 (`2026-12-14/data/gas_weekly.csv` on the branch), and the film named it 2015 while the post said 2014. Both now say the winter of 2014 to 2015 (the film "2014-15"). One reader said the post stops at 30 November and does not say what gas costs now: true, and the newest week ($3.464, 7 December) is added. That listing 2008 and 2020 hints at a crash (4 readers): the post says the fall followed a climb and claims no cause; the ERW holds no cause to add; not mended. Easter (rooftop panels given without a figure; any mild Sunday would do): already worded as a spring Sunday; not mended. The map (no Ohio; nominal; Connecticut's cause): Ohio is on the map, the post says nominal, no cause is claimed; not mended. The lights: none named.

**The batch.** `batchX.md`, key `batchX_key.txt`: round W's eight in a new order, the gasoline post's words mended as above, nothing else changed. Three draws of three fresh readers.

**Valid** as round W. **Gasoline stays a survivor** when it passes at least two R4 draws here and no new true fault is named; otherwise it is reported with both rounds and does not go forward as mended.
