# The benchmark, asked for the first time: review for Samuel, 24 December 2026

**Do not show a lab the 139 of 144 on its own.** On our own questions the ERW's tools tie with a model that has the web and its own code. On an outsider's questions they lose badly: 12 of 40 against 33 and 37. The largest single cause, nine questions of the 27 missed, is tables the warehouse holds and the connector cannot reach.

| What Claude could use | Our own 144 questions, right | An outsider's 40, right |
|---|---|---|
| Nothing | 1 and 1 | 0 |
| Web search, no code | 71 | not run |
| **Web search and its own code** | **134** | **33 and 37** |
| **The ERW's tools only** | **139 and 139** | **12 and 12** |

Two numbers in a cell are two runs. Every arm is Claude Opus 5.6 as a fresh reader for each ten questions, blind to the keys. The marker was blind to the arm.

**Two faults in the warehouse came out of this, and one is on the site:**

1. **SPP's curtailment is too high from 27 October 2022 on: by 20% for 2024, 16% for 2025.** We add a column that is already part of another. For 2024 we hold 15.65 TWh; without the double count it is 13.06, and SPP's Market Monitor gives 13.03. The curtailment page reads it.
2. **Labor Day has a price it should not have** (7 September 2026, WTI and Henry Hub). EIA leaves the day blank; we repeat Friday's.

Neither is mended: this window reads the warehouse and does not write it. Both are written up for the data chain in `docs/state/progress_c997.md`.

## The gap, honestly

- **Most of the first gap was a handicap.** Round 1 set the connector against web search with no code: 137 and 139 against 69, of 145. The hostile reader called that unfair, and it was. Given code, the same model went to 134 of 144.
- **139 against 134 is a tie.** Web and code missed eight that the connector got. Four of those turn on how we count, not on data only we hold: j28 and j29 (it counted ERCOT projects approved for synchronization, which we leave out), j30 (it counted suspended agreements) and j38 (it left out units out of service). As asked, the questions did not settle it. Allow those four and it has 138.
- **What the connector alone could do is small:** an ERCOT wind report whose week had left the public page (r26), and our own battery model (r42 to r44).
- **What it does do:** give a model with no code the same score as one with the web and code, with the table, publisher and license beside each figure.
- **It never declined on our questions, and its five misses were all the warehouse's own faults**: the double count four times, Labor Day once. It gave all five with confidence.
- **It is not clearly faster.** The middle page of ten questions took 4.2 to 8.5 minutes with the connector, and 4.4 to 5.7 with web and code.

## Why it lost on the outsider's set

27 of the 40 were missed in both runs:

| Why | Questions |
|---|---|
| The warehouse holds it, but not where the connector reads | 9 |
| The warehouse does not hold it | 7 |
| Held back for a license (New York ISO prices) | 5 |
| The warehouse is behind the publisher | 5 |
| Held only in part, so it approximated | 1 |

The connector lists 164 of the warehouse's 732 tables, and refuses 39 of those for a license. **Loading the tables behind those nine questions is the cheapest gain there is.** It takes five, and nobody has yet tried whether they give the nine answers: ERCOT load by zone, weekly gas storage, reactor status, product spot prices, and delivered fuel cost.

This set leans the other way from ours. Its writer and its checker both had the web and code, so every question can be answered that way.

## Ten questions that show the gap best

The gap here is over web search with no code. All ten are from our own 144; the ERW's tools got each right in both runs, and web search got none. Web and code was right on the first eight.

| Question, in short | Answer | Web search | Web and code |
|---|---|---|---|
| r35. The grid with the least carbon per unit used, 15 December | New England | **California** | right |
| j34. Capacity factor of Pennsylvania's reactors, September | 98.96% | **90.9%**, 80% sure | right |
| v35. Ohio's power from gas, July 2025 | 7.95 TWh | **8.41**, the figure before revision | right |
| v37. Indiana's power from gas, July 2025 | 4.07 TWh | **4.40**, the figure before revision | right |
| v49. Alabama's power from gas, January 2025 | 6.40 TWh | **6.14**, close to the figure before revision (6.11) | right |
| r50. California's highest hour of demand, 6 to 12 December | 31.3 GW | **28.6** | right |
| j08. California's batteries against that hour | 55.1% | **60.3%** | right |
| j45. CO2 for each dollar an industrial buyer in Texas spends | 4.87 kg | **4.72** | right |
| r26. How far ERCOT's wind fell short of its limits, 1 to 7 December | 7.73% | declined | declined |
| r42. What a 4-hour battery at SP15 would have earned in November | 5,943 USD/MW | declined | declined |

Without tools, Claude declined nine and got r35 wrong. r42 is our own model, so nobody else can be expected to match it.

## What changed after the hostile read

He made 13 charges. Two he called fatal: **the keys and the tool are one database, and we wrote the questions from the tables the connector serves.** The first can only be mended by working every key at the publishers. He reworked 63 of our keys from EIA's own interface, and 62 agreed; a second reader did 43 more. The second cannot be mended in our set at all. The outsider's set is the answer to both.

- **Added:** the web-and-code arm; the outsider's 40 questions, with the connector frozen before they were asked and the set's hash committed first; the 43 keys worked from the publishers' own files.
- **Keys changed, six, each with a second reader** (`docs/benchmark/run/keys_changed.csv`):

| Key | From | To | Why |
|---|---|---|---|
| r23 | 630.2 | 527.0 GWh | SPP's double count |
| r24 | 155.8 | 115.0 GWh | the same |
| r25 | 10.23 | 8.90% | the same |
| j40 | 5.51 | 4.89 | the same |
| j25 | 5.00 | 5.21 USD | Labor Day |
| j39 | 6.34 | 6.29 | round 1 only: the key used November's list, the question named October's. The question now names November, and the key is 6.34 |

- Two more keys (j21, j22) moved inside their tolerance when they were rebuilt.
- **Questions:** one dropped (r49), and 23 given new words: 17 before round 2 and nine after it, three of them in both. The nine say what is counted and in whose time zone. For j28, j29, j30 and j38 the words were added **after** web and code had missed them, so its answers stand against the older words.
- **The connector:** one tool added (`list_values`, with tests), of the eight allowed, and a wrong entity name is now answered with near ones. The tool came from a miss in round 1. So round 2's 139 is a score on questions the connector was tuned on, and 114 of its 144 answers are carried over from round 1.
- **Of the 43 keys checked at the publishers,** 34 agreed, three did not (r23 to r25), and six could not be reached, since ERCOT's robots file bars the path.

## What this does not show

- **One model family, asked through this tool.** No other lab's model was run, and Claude was run inside Claude Code, not through the API.
- **It does not show the ERW is right.** Our own keys come from the ERW. The checks at the publishers found one table wrong, and one repeated price.
- **Few runs.** Two runs of most arms, one of web search and one of web and code on our own set. The spread seen is not the spread there is.
- **Every reader started with this project's instructions and list of memories in view,** the outsider who wrote the 40 included. They say what the ERW is; the outsider was told to ignore it. No reader opened the keys: every step was checked by script.
- **Our questions and keys are public on GitHub,** so any later model may have read them. The outsider's 40 are not: only their counts and hashes are published.
- **Fewer facts than questions.** Several of our 144 turn on one correction.

**The sentence that holds:** with the ERW's tools and no code, Claude gets back what the ERW serves nearly every time, with its source; on US energy at large, the open web with code still answers far more.

## Slips to know about

- **ERCOT's robots file** bars two paths where its price reports sit. Seven of the 15 web-and-code pages name them in their commands, and all but one page went out before the rule was written in, and the second reader made seven listing requests there. The ERW's own ERCOT connectors use those paths too, which already waits for your ruling.
- **On the outsider's set,** one reader sent one request to a path zenodo.org's robots file disallows, and opened one page of usnuclearpowerplants.com whose robots file may bar it. The set's writer made two or three requests to the Bureau of Labor Statistics' API, whose robots file bars all; nothing from it was kept.

## For Samuel's ruling

1. **Fix SPP's curtailment now?** Recommended: yes, before anyone at a lab sees the page. It changes a published series from October 2022 on.
2. **Load the five tables into the live set?** Recommended: yes, and with them the most used of the other public tables. Then have a new outsider write 40 more. Asking the same 40 again would be marking our own homework: we have now seen where they failed.
3. **What to show a lab until then?** Recommended: both columns of the first table, never one.

Files: rule `docs/benchmark/run/RULE.md`; results `round1.json`, `round2.json`, `fresh.json`, `cost.json` beside it; preview `site/app/design/labs`; brief `docs/reviews/labs-brief-2026-12-24.md`.
