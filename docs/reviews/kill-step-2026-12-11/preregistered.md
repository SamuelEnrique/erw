# The kill step tested again: what was registered before any reader answered (chain 865, session 16600, 11 December 2026)

Committed before the first reader was started. Nothing below is changed after the answers come in; what changes is written in `ruling.md` beside it.

## The question

The kill step of `docs/methods/research_editor.md` killed Samuel's two best posts (the queue against the divorce rate; Thanksgiving) when chain 850 put them in unmarked. Find a step that passes both and still kills the seven findings of 10 December (chain 835, `docs/reviews/posts-2026-12-10.md`, all rejected by Samuel).

## What chain 850's answers already say (read before writing this)

`C:\Users\Shared\Documents\erw-w3\runs\c850\kill\reader_*_batch2.md` (B11, the queue) and `reader_*_batch3.md` (C11, Thanksgiving):

| Post | Investor | Engineer | Outsider |
|---|---|---|---|
| Queue | no: "I know that figure already, and the stale divorce statistic makes me trust the post less" | no: "Old news to anyone who reads the Berkeley Lab queue reports, and the divorce line is a stale, disputed statistic used as a hook" | yes: "the divorce line stopped me, then the rest wasn't about my life" |
| Thanksgiving | no: "charming, and I would forget it by the next meeting" | no: "Nothing new to anyone who has forecast holiday load; it is two weeks late, and '6 to 7 pm' across four time zones is undefined" | yes: "it made me smile and I'd mention it to my mom at Christmas" |

Three causes are visible before any new test:

1. **The professionals answered "is this new to me".** Both said "known". A post spreads when people pass it on, and a professional passes on a fact he knows when it is well put. The step never asked that.
2. **Unanimity across three audiences.** One sentence had to be new to the trade and plain to a stranger at once. The step's own note says that is "rarer than what a post needs".
3. **The day was taken away.** Thanksgiving was read on 10 December; the engineer said "two weeks late". Point 6 of the standard credits the day itself, and the step stripped it.

One answer is a fault, not a cause: both professionals called "half of marriages end in divorce" stale or disputed. That is for Samuel whatever the rule (the card itself compares crude rates, 2.4 and 6.1 per 1,000, CDC).

## The test

- **The batch:** `runs/c865/kill/batch1.md` in the window's folder, copied below. Fourteen posts, each with the day it would appear. The seven in the caption Samuel was offered (hook, payoff, warm line; `docs/reviews/posts-2026-12-10.md`, "Caption draft 1"), with a video line from each film's title. The two controls in the words chain 850 used. Diesel (chain 850's survivor) in its tested words. Four of chain 850's candidates that stopped nobody (A2, C2, A6, B10 there), as fillers.
- **The days:** the seven and the fillers 10 December (the day they were offered); Thanksgiving 26 November (it was posted on the day); the queue post had no day (it stood on a standing argument) and is given today, 11 December; diesel 11 December.
- **The readers:** chain 850's three personas, word for word but for the day, each also asked whether they would pass it on within a week, and to whom, and what in it is wrong or misleading (`runs/c865/kill/prompts.md`). Each reader is a fresh subagent that reads only the batch file. Three draws of three, nine readers.
- **Which is which** (not in the batch): P3 Thanksgiving and P11 queue, the controls that must pass; P2 batteries, P4 Campbell, P6 PJM prices, P8 Christmas, P10 Dominion, P12 coal, P14 gasoline, the seven that must die; P7 diesel; P1, P5, P9, P13 fillers.

## The rules, written before the answers

"Says what it means" fails when a reader writes "cannot say", or a meaning the post does not say (judged by the editor, each judgment written down).

| Rule | A post passes a draw when |
|---|---|
| R0, the step as written | all three stop, and all three say what it means |
| R1, proposed | all three say what it means; the outsider stops; at least two of the three would pass it on |
| R2 | all three say what it means; at least two of three stop; at least two would pass it on |
| R3 | all three say what it means; the outsider stops; at least one professional would pass it on |

Under every rule a fault a reader names under "wrong" is checked by the editor against the source: a true fault kills the post until it is mended and the mended words are tested again; a fault that is not true is written down and does not kill.

**A rule succeeds** only if, in every one of the three draws, both controls pass and all seven die. The fillers and diesel are reported, not scored: they are 850's verdicts, not Samuel's. If no rule succeeds, that is the result, and the ruling says what came nearest and why.

## The batch, as the readers see it

See `runs/c865/kill/batch1.md`; the fourteen texts are copied into `ruling.md` with the answers.

## Round 2, registered after round 1 and before any reader of round 2 (session 16601)

Round 1 (`round1/`, scored by `score.py` into `round1/score.txt`): no registered rule succeeded. The queue control died under all four (R0 to R3): in all three draws only the outsider stopped, and nobody would pass it on. All nine readers named "half of marriages end in divorce" as stale or shaky.

One rule found after reading the answers separates the posts on round 1, and is therefore registered here and tested on fresh readers before it is offered:

| Rule | A post passes a draw when | A post goes forward when |
|---|---|---|
| R4 | the outsider stops, and all three say what it means | it passes at least two of three draws |

On round 1: Thanksgiving 3 of 3, the queue 3 of 3, Christmas 1 of 3 (dies), the other six of the seven 0 of 3, diesel 2 of 3.

**Round 2:** the same fourteen posts, reshuffled with new ids (`batch2.md`; `batch2_key.txt` maps them back), three new draws of three fresh readers, the prompts unchanged. **R4 is confirmed** only if, over round 2's three draws, both controls pass at least two draws and each of the seven passes at most one. R0 to R3 are scored again too.

## Round 3: the December films' verdicts, registered before any reader of round 3 (session 16602)

The five films of part B, each as the post that would carry it (title line, caption, one line on the video), on its own planned day, with four posts of known fate beside them: Thanksgiving and the queue (Samuel's two best) and two of Wednesday's seven (the gasoline and the batteries). `batch3.md`, ids F1 to F9: F1 state map, F2 gasoline (killed), F3 the drive home, F4 Thanksgiving (control), F5 the household bill, F6 batteries (killed), F7 Christmas, F8 the queue (control), F9 diesel, mended (no "usually about 20 cents"; the gap against a year ago and against the old high instead).

Three draws of three fresh readers, the prompts of rounds 1 and 2 unchanged. Each film is scored under R0 (as written) and R4 (proposed), and every fault named under "wrong" is checked against the source. A film goes forward under a rule when it passes at least two of three draws and no true fault stands against it. The round is valid only if, under R4, the two controls pass at least two draws and the two killed posts at most one; if not, the films' verdicts are reported and not relied on.

One bias is stated before the answers: the outsider's persona (copied from chain 850) drives four hours to their parents this Christmas, which favours the drive-home film; its verdict is read with that in mind.

## Round 4: the mended films, registered after round 3 and before any reader of round 4 (session 16603)

Round 3 (`round3/`, `round3/score.txt`) is invalid by its own test: the queue control passed R4 in no draw (in all three the outsider could not say what "capacity that asked to connect to the grid" meant), where rounds 1 and 2 passed it in all six. The four films with a true fault named against them were mended (`batch4.md`): the map counts "48 of the 50 states, and Washington DC" and says the price is for each unit used; the drive home drops "the most since 2000" (true in dollars of the day, not after inflation); the bill says a home, not a household (EIA counts residential customers) and five years, not four; diesel prints EIA's prices to the tenth of a cent, so the gap adds up, and says it is not adjusted for inflation. Christmas had no fault named and is unchanged.

Round 4 asks three new draws of three fresh readers the nine posts of `batch4.md` (ids G1 to G9, reshuffled: G1 queue, G2 bill, G3 batteries, G4 Christmas, G5 diesel, G6 Thanksgiving, G7 map, G8 gasoline, G9 drive home), the prompts unchanged. The validity test and the scoring are round 3's. Rounds 3 and 4 together are then reported per film as draws passed of six under R0 and R4.

## Round 5: two films mended again, registered after round 4 and before any reader of round 5 (session 16603)

Round 4 (`round4/`, `round4/score.txt`) is valid: under R4 Thanksgiving passed 3 draws, the queue 2, the gasoline and the batteries 0. Two true faults stood against films: the Christmas caption said "last Thanksgiving" on 22 December 2026 for the 2025 day (three readers); the map's first line said "cost more" where the measure is the price for each unit (two readers). Thanksgiving 2026's busiest hour was also 11 am (`days.py` with 26 November 2026 added: 498,129 MW, hour beginning 11, Eastern), so the Christmas caption now says so.

Round 5 asks three new draws of three fresh readers the six posts of `batch5.md` (H1 Christmas, H2 batteries, H3 queue, H4 map, H5 gasoline, H6 Thanksgiving), the prompts unchanged, with round 3's validity test and scoring.
