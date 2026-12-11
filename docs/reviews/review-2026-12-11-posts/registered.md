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
