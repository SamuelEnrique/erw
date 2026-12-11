# Chain 880: what was registered before any reader answered

Each section is committed before the readers it names are started. Nothing in a section is changed after its answers come in; what follows from them is written in `docs/reviews/review-2026-12-11-posts.md`.

## Round K: R4 proved again on the controls and the seven (session 17400, 11 December 2026, 20:31 UTC)

**The question.** Applied as a variant beside the step as written (`docs/methods/research_editor.md`, "The kill step, variant R4"), does R4 pass the owner's two best posts on their own days and still kill all seven findings of 10 December, on readers who never saw chain 865's rounds?

**The batches.** `batchK1.md` and `batchK2.md`, built by `runs/c880/make_batchK.py` from chain 865's `batch1.md` (fixed seeds 8801 and 8802; keys in `batchK1_key.txt`, `batchK2_key.txt`). Twelve posts in each, the same words as chain 865's rounds 1 and 2: the two controls, the seven, three fillers (the Texas and California bills, seven years of rising prices, the 5.4-year wait). Diesel and the peak-hour filler are left out (neither is part of the test). The days: Thanksgiving Thursday 26 November 2026 (its own day); the queue post Friday 11 December 2026 (it had no day of its own; it is read today); the seven and the fillers Thursday 10 December 2026 (the day the seven were offered).

**The readers.** `prompts.md`: chain 865's three personas and five questions, unchanged but for saving the answers to a file. Round K1: three draws of three fresh general-purpose subagents on `batchK1.md`; round K2: three more draws of three on `batchK2.md`. Eighteen readers, none of whom saw any other file.

**Scoring.** `kill_score.py`, which reproduces chain 865's round 1 to the draw (Thanksgiving 3, queue 3, Christmas 1, the other six of the seven 0; run on its answer files before this was registered). Mechanical "cannot say" first; every editor judgment that overrides it is written into `judged_K.txt` with its reason before the totals are read.

**R4 holds on a round** when both controls pass at least two of its three draws and each of the seven passes at most one. **R4 is proved here** when it holds on both K1 and K2. If it fails on either, that is the result and is reported, and the hunt of part B still records both verdicts for every candidate, so nothing chosen depends on R4 alone.

**Faults.** Every "wrong" a reader names against a control is checked against the source and listed. The queue's divorce line is a known fault (ruling 2); its words are not mended here, because the test is of the posts as the owner posted them.
