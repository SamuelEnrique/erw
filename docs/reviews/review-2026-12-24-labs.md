# The benchmark after the mends: review for Samuel, 24 December 2026

**The connector reaches more tables now, and the web with code still beats it well on questions not written from our tables: 22 and 20 of 40, against 38 and 39.** On our own questions the two tie. Do not show a lab the 139 of 144 on its own.

| What Claude could use | Our own 144, right | Outsiders' new 40, right | First outsider's 40, since seen |
|---|---|---|---|
| Nothing | 1 and 1 | not run | 0 |
| Web search, no code | 71 | not run | not run |
| **Web search and its own code** | **134** | **38 and 39** | 33 and 37 |
| **The ERW's tools only** | **139 and 139** | **22 and 20** | 12 and 12 |

Two numbers in a cell are two runs. Every arm is Claude Opus 5.6, a fresh reader for each ten questions, blind to the keys. The markers were blind to the arm.

**The last column is not a fair test any more.** We mended the connector knowing where it failed there, so those 40 were not asked again. The new 40 were written after the connector was frozen. The first column was asked before the mend, and only 30 of its 144 questions were asked again in the second round, after one tool had been added.

**Nothing here has landed.** The mends wait on the branch, as rows C997-1 to C997-5 for window 1. Window 1 has taken the first three into its next landing.

## Withdraw two findings first

Both wait for you in `docs/reviews/review-2026-12-15-yearend-findings.md`. Both rest on the SPP double count, and both are false once it is mended:

- **Item 159** says SPP curtailed the highest share of its wind since 2018 on 1 to 14 December. It is 10.0%, under 2022's 10.5%, and level with 2021's.
- **Item 114** says SPP held back more wind on 1 to 15 December than on those days in any of 13 years, 2.1 times 2025's. It is 537 GWh, 1.8 times 2025's, and 2021 had 579.

## What the mend gave, and what it did not

- **17 of the 22 right answers in the first run used a table the old connector did not list.** It now answers from 566 tables. Before, it listed 164 and refused 39 of those. The old connector was not asked the new 40, so this counts tables, not questions won.
- **Do not say it went from 12 to 22.** The sets are different questions, and web and code also did better on the new one.
- **On the new 40 it declined what it could not answer.** It gave one wrong answer in two runs, unsure of it; web and code did the same. **On our own 144 it never declined,** and gave five wrong in each run, all with confidence, all from faults in our own tables.
- **A few of its right answers are stand-ins,** and it said so. The least sure of them put itself at 45%.
- **It is not clearly faster.** A page of ten took 4.1 and 3.6 minutes at the median, against 6.7 and 4.6 with web and code. On our own questions it was the slower: 8.5 and 8.0 against 4.4.

## Why it still loses

18 of the 40 were missed in both runs:

| Why | Questions |
|---|---|
| The warehouse does not hold it | 11 |
| Held back for a license (New York ISO) | 4 |
| The warehouse is behind the publisher | 1 |
| The hours are there, but no tool can compare two series hour by hour | 1 |
| The table is there, but lacks one of the two dates asked for | 1 |

On the first set, the largest cause was tables we held and did not serve. On the data machine that is gone. **What is left is mostly data we do not have.** Three publishers account for six of the 11: the Census Bureau's survey of household bills, PJM's market monitor, and EPA's power plant emissions, two each. Two of the six also need a second table we lack or keep internal.

**This set leans to the web.** Its writers and checkers had the web and code, so every question can be answered that way.

## The two warehouse mends

**1. SPP's curtailment.** We added a column that is already part of another, from 27 October 2022 on. For 2024 the total was 15.65 TWh. It is now 13.06, and SPP's Market Monitor gives 13.03. For 2025 it is 11.60, which is 4.2% under the monitor. We do not know why.

**2. Prices on closed days.** EIA's interface gives a price on days the exchange was shut, and usually repeats the day before. 18 such rows go: 11 for WTI and seven for Henry Hub, Labor Day 2026 among them.

**Pages whose figures change.** All are in review, so no visitor sees a change.

| Page | What moves |
|---|---|
| `/curtailment` for SPP, and `/curtailment/where-when` | Every SPP total and share from October 2022. April 2025 goes from 17.8% to 15.5%. One part, prices below what the system pays, needs the two commands in row C997-4 |
| `/cost-of-power`, the regions | SPP and the Central region |
| `/ask`, `/data` | SPP's curtailment, and the 18 price rows. `/data` also shows documents that carry the old yearly totals |
| `/ask`, `/grid` and `/research`, stored answers | Two answers quote the old SPP totals, one of them on two pages. **No daily step rebuilds them** |
| `/severance`, `/severance/lease`, `/learn/problems` | Monthly means. September 2026 WTI goes from 97.10 to 97.31 USD |
| `/board`, `/equities` | The closed days leave the price lines |
| `/internal/decisions` | Henry Hub's monthly means |

`/cost-of-power/seller` does not move. The exact old and new figures are under the rows in `docs/state/landing_request_window1.md`.

## The page reader

`read_page.py` now keeps a crawl delay that stands above the first user-agent line. It looks for a new host's terms, and holds the page for a person to judge when they speak of robots, scraping or AI. Where it finds no terms, it reads the page. It refuses 128 hosts before any request, from the lists of chains 975, 996 and 998; 98 of them are closed by their terms.

One gap is left: a delay set for ClaudeBot by name is not read.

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

The codes in the first column are the questions' names in our set. Without tools, Claude got none of the ten. r42 is our own model, so nobody else can be expected to match it.

## What this does not show

- **One model family, asked through this tool.** No other lab's model was run. The same model wrote the questions, checked them, answered them and marked them, each time as a fresh reader.
- **It does not show the ERW is right.** Our own keys come from the ERW. A check of 37 of them at the publishers found three wrong, all from the SPP table.
- **139 against 134 is a tie.** Seven of web and code's ten misses on our own set are ours: four turn on how we count, which the questions did not say, and three ask for our own battery model. Allow the four and it has 138.
- **Few runs.** Two runs of most arms. More runs would show a wider spread.
- **Every reader started with this project's instructions and list of memories in view,** the writers of both outside sets included. They were told to ignore them. No reader opened the keys: a script checked every step, and one page it flagged was cleared by eye.
- **Our own questions and keys are public on GitHub.** The two outside sets are not: only counts, hashes and the reasons for misses are published.
- **Most of the 566 tables are read from files on the data machine.** A lab that downloads the connector does not have those files, and would not get 22 of 40.

**The sentence that holds:** with the ERW's tools and no code, Claude gets back what the ERW serves nearly every time, with its source; on these 40 questions from outside it answers about half, and the open web with code answers nearly all.

## Slips to know about

- **Closed interfaces.** One of the new set's writers sent about 14 requests to the Bureau of Labor Statistics' interface, whose robots file bars all, and two to a Census Bureau interface whose robots file could not be read. The question built on the first was replaced.
- **Two web readers** touched closed hosts: one queried DBnomics and took two Ember files in the same commands that read their robots files, and one opened a Substack page, whose terms bar scraping. The robots files of DBnomics and Ember barred those requests. The reader says it used nothing from them.
- **A test run of mine ran two old scripts in `runs/`** that edit a test file when they are loaded. I put the file back, and nothing else had changed.

## For Samuel's ruling

1. **Which data next?** Recommended: EPA's power plant emissions, the Census Bureau's household bills, and PJM's market monitor, after a reading of each one's terms. They would answer four of the 18, not all six.
2. **Ask New York ISO for permission to pass its figures on?** Recommended: yes. It cost four questions here and five on the first set, more than any other license. One of the four also needs a newer copy of its queue.
3. **How would a lab get the table files?** Recommended: decide this before sending the brief. Today the connector's full reach exists only on the data machine.
4. **What to show a lab until then?** Recommended: the whole first table, never one column.

Files: rule and result `docs/benchmark/run/RULE.md`; counts `round2.json`, `outside2.json`, `fresh.json`, `cost.json` beside it; preview `site/app/design/labs`; brief `docs/reviews/labs-brief-2026-12-24.md`. The review as it stood this morning, with the hostile reader's charges and the six changed keys, is this file at commit `b5aaa14115`.
