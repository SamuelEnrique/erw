# The benchmark, asked for the first time: review for Samuel, 24 December 2026

**Do not show a lab the 139 of 144 on its own.** On our own questions the ERW's tools win narrowly. On questions from a writer who never saw the ERW they lose badly, and mostly because the connector cannot reach tables the warehouse already holds.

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
- **5 questions of 144 is not a proven lead.** Web and code missed eight that the connector got; the connector missed three that web and code got. A split like that comes up by chance about one time in four.
- **The connector never declined on our questions, and its five misses were all the warehouse's own faults**: the double count four times, Labor Day once. It gave all five with confidence.
- **It is not faster.** The middle page of ten questions took it 8.5 and 8.0 minutes, against 4.4 for web and code.
- **What it alone could do:** figures the publisher overwrites (ERCOT's and SPP's queues as they stood on 21 December), an ERCOT wind report whose week had left the public page, and our own battery model.

## Why it lost on the outsider's set

27 of the 40 were missed in both runs:

| Why | Questions |
|---|---|
| The warehouse holds it, but not where the connector reads | 9 |
| The warehouse does not hold it | 7 |
| Held back for a license (New York ISO prices) | 5 |
| The warehouse is behind the publisher | 5 |
| Held only in part, so it approximated | 1 |

The connector lists 164 of the warehouse's 732 tables, and refuses 39 of those for a license. **Loading the tables behind those nine questions is the cheapest gain there is.** Five would do it: ERCOT load by zone, weekly gas storage, reactor status, product spot prices, and delivered fuel cost.

This set leans the other way from ours. Its writer and its checker both had the web and code, so every question can be answered that way.

## Ten questions that show the gap best

All ten are from our own 144. The ERW's tools got each right in both runs; web search alone got none. On the first six, web and code was right too.

| Question, in short | Answer | Web search | Web and code |
|---|---|---|---|
| r35. The grid with the least carbon per unit used, 15 December | New England | **California** | right |
| j34. Capacity factor of Pennsylvania's reactors, September | 98.96% | **90.9%**, 80% sure | right |
| v35. Ohio's power from gas, July 2025 | 7.95 TWh | **8.41**, the figure before revision | right |
| j08. California's batteries against its highest hour, 6 to 12 December | 55.1% | **60.3%** | right |
| v49. Alabama's power from gas, January 2025 | 6.40 TWh | **6.14**, the figure before revision | right |
| j45. CO2 for each dollar an industrial buyer in Texas spends | 4.87 kg | **4.72** | right |
| r26. How far ERCOT's wind fell short of its limits, 1 to 7 December | 7.73% | declined | declined |
| j28. Solar in ERCOT's queue for each MW running | 4.16 | **4.43** | **4.51** |
| j30. Wind in SPP's queue against wind running | 62.8% | declined | **66.7%** |
| r42. What a 4-hour battery at SP15 would have earned in November | 5,943 USD/MW | declined | declined |

Without tools, Claude declined nine and got r35 wrong. r42 is our own model, so nobody else can be expected to match it.

## What changed after the hostile read

He made 13 charges. The two he called fatal cannot be mended in our set: **the keys and the tool are one database, and we wrote the questions from the tables the connector serves.** The outsider's set is the answer to both.

- **Added:** the web-and-code arm; the outsider's 40 questions, with the connector frozen before they were asked and the set's hash committed first; a second reader who worked 43 of our keys from the publishers' own files.
- **Keys changed, six, each with a second reader** (`docs/benchmark/run/keys_changed.csv`):

| Key | From | To | Why |
|---|---|---|---|
| r23 | 630.2 | 527.0 GWh | SPP's double count |
| r24 | 155.8 | 115.0 GWh | the same |
| r25 | 10.23 | 8.90% | the same |
| j40 | 5.51 | 4.89 | the same |
| j25 | 5.00 | 5.21 USD | Labor Day |
| j39 | 6.34 | 6.29 | round 1 only: the key used November's list, the question named October's. The question now names November, and the key is 6.34 |

- **Questions:** one dropped (r49), 14 reworded before round 2, seven given a few words more after it. No key moved for a rewording.
- **The connector:** one tool added (`list_values`, with tests), of the eight allowed, and a wrong entity name is now answered with near ones. Both came from misses in round 1, so round 2's 139 is a score on questions the connector was tuned on.
- **Of the 43 keys checked at the publishers,** 34 agreed, three did not (r23 to r25), and six could not be reached, since ERCOT's robots file bars the path.

## What this does not show

- **One model family, asked through this tool.** No other lab's model was run, and Claude was run inside Claude Code, not through the API.
- **It does not show the ERW is right.** Our own keys come from the ERW. The publishers' check found one table wrong.
- **Few runs.** Two runs of most arms, one of web search and one of web and code on our own set. The spread seen is not the spread there is.
- **The readers saw this repository's `CLAUDE.md`,** which says what the ERW is. No reader opened the keys: every step was checked by script.
- **Our questions and keys are public on GitHub,** so any later model may have read them. The outsider's 40 are not: only their counts and hashes are published.
- **Fewer facts than questions.** Several of our 144 turn on one correction.

**The sentence that holds:** Claude reading the ERW gets back what the ERW holds nearly every time, with its source; on US energy at large, the open web with code still answers far more.

## Slips to know about

- **ERCOT's robots file** bars two paths where its price reports sit. Seven of the 15 web-and-code pages name them in their commands, and all but one page went out before the rule was written in, and the second reader made seven listing requests there. The ERW's own ERCOT connectors use those paths too, which already waits for your ruling.
- **On the outsider's set,** one reader sent one request to a path zenodo.org's robots file disallows, and opened one page of usnuclearpowerplants.com whose robots file may bar it. The set's writer made two or three requests to the Bureau of Labor Statistics' API, whose robots file bars all; nothing from it was kept.

## For Samuel's ruling

1. **Fix SPP's curtailment now?** Recommended: yes, before anyone at a lab sees the page. It changes a published series from October 2022 on.
2. **Load the five tables into the live set?** Recommended: yes, and with them the most used of the other public tables. Then have a new outsider write 40 more. Asking the same 40 again would be marking our own homework: we have now seen where they failed.
3. **What to show a lab until then?** Recommended: both columns of the first table, never one.

Files: rule `docs/benchmark/run/RULE.md`; results `round1.json`, `round2.json`, `fresh.json`, `cost.json` beside it; preview `site/app/design/labs`; brief `docs/reviews/labs-brief-2026-12-24.md`.
