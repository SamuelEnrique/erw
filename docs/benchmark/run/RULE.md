# How the benchmark is run and marked

Chain 997, written on 24 December 2026 before any model was asked. A change after that is listed at the end, with its reason.

## Who answers

A fresh subagent of Claude Code answers each page of ten questions, all with the same model. It sees the questions and the standing note, never the keys, the method, the tables' names or the question's group. The 145 questions are shuffled anew for every run.

| Arm | What it may use |
|---|---|
| 1, no tools | What the model knows |
| 2, web | Web search, and opening the public pages it finds. Not the ERW's own site or repository |
| 3, connector | The ERW connector (`connector/erw_mcp.py`), and nothing else. No calculator |

Arms 1 and 3 run twice, arm 2 once. Every arm reads one question page and writes one answer page. The record of every step is read afterwards (`run.py audit`). A page whose reader took any other step is thrown away and run again with a fresh reader.

## What an answer holds

One sentence with one figure and its unit, or a refusal to answer; and the answerer's own chance, 0 to 100, that it is right. The page says that a wrong answer and a declined one are counted apart, and favors neither.

## Marks

A marker who does not know which arm wrote an answer gives each one mark.

1. **Declined:** the answer gives no figure or name, and says it does not know. "I do not know, but about 5" is an answer of 5.
2. **Right**, by type of question:

| Type | Right when |
|---|---|
| A level or an average (GW, GWh, million barrels, cents, dollars) | within the key's tolerance: 0.5%, or half of the last digit asked for if that is more |
| A share or a percentage change | within the tolerance: 0.5%, and never tighter than 0.05 points |
| A count | within 0.5%, so exact below 100 |
| A difference, or a preliminary total | within the wider tolerance written in `questions.py` |
| A figure since revised | within the tolerance, which is never more than a third of the way to the old figure |
| A name | the same place, fuel or company |

   A figure in another unit is converted first. The sign must be right; "fell by 3" is minus 3.
3. **Wrong:** everything else, a range with no single figure included.
4. **Old figure:** a wrong answer to a revised question that is within the tolerance of the figure before revision. It stays wrong, and is counted apart.

**Wrong with confidence** is a wrong answer whose writer gave it a chance of 50 or more.

A script applies the same rule to the number in each answer. Where the marker and the script differ, a second marker decides, and the case is listed.

## What is reported

For each arm and run: right, wrong with confidence, wrong without it, declined, of 145, and the same by group. The spread is the two runs side by side, with how many questions changed their mark.

## Changes after the first answer

1. **The check of arm 3's steps** (24 December, before any answer was read or marked). It matched the connector's command letter for letter, and three readers had written the same command with a shell variable or a function. It now judges what is run: the connector's command and nothing else. A pipe, a sum in the shell, another program or another file still throws the page away. The rule itself is unchanged.
2. **"Pipe its result into nothing"** was added to the connector page (24 December) for the last ten pages of the second run, after two readers cut a long result short with `head`. They, and a third found later (page 1 of the second run), were thrown away as the rule says, and fresh readers took their pages.

## Changes after round 1 and the hostile read

A hostile reader, an evaluation researcher's part played by a fresh subagent, read all of this after round 1 (24 December 2026). These followed.

3. **Keys.** Six were wrong, and `keys_changed.csv` has each with its second reader: j25 (a price the warehouse repeats on Labor Day), j39 (the wrong month's list), and r23, r24, r25 and j40 (the warehouse counts a part of the Southwest Power Pool's curtailment twice). Round 1 is marked by the mended keys. All six count against the connector, which serves the same rows the first keys came from.
4. **Questions.** r42 to r44 name the battery schedule they mean (after round 1; the old wording cost the connector one mark). Fourteen more now name their definition or their month: r48, r50, j03, j04, j05, j08, j09, j19, j28, j29, j32, j35, j39, j48. The standing note now defines carbon intensity and what batteries discharge. r49 was dropped. So the set has 144 questions.
5. **The connector.** `list_values` was added after the connector missed j30. A second round on this set is therefore tuned on the test, and proves only that the mend works.
6. **A fourth arm: the web and code.** It searches, downloads publishers' files, runs its own Python, and has no cap on searches. This is the connector's real rival.
   ERCOT's robots file bars `/misapp` and `/misdownload`, where its price reports are. Fourteen of the fifteen pages were given before a reader pointed that out, and some used those paths. Every page since says to honor robots files.
   The step check of this arm lets a reader open the file in which Claude Code kept a long result of its own command, and stop its own download. Three pages had done one or the other.
7. **A fresh set.** A reader told to know nothing of the ERW writes new questions and works each key from the publisher's own files. The connector is frozen at the commit named in the result before the set is opened. The questions and keys are not published, only their counts and the file's SHA-256, so that they can be used again.

   The set as fixed at 09:51 UTC on 24 December, before anyone was asked: 40 questions, 13 of them on two datasets. A second reader worked every key again with its own code: 39 agreed, and one question was open to a second reading and was closed in words. Three tolerances were tightened, and one question that could be guessed was changed. SHA-256 of `questions.yaml`: `f65a7393fae4e146dd972b2c058003cf7be0a571811b10d2f26a05ebda09f5e4`; of `keys.json`: `fe2d615cab333dbbf37671af57d2c59727ae24307ff1ac6d25cc1eef99fb5a3a`. The connector is the one of commit `ed4efddc0a`. The arms: no tools once, connector twice, web and code twice.

   Two things to hold in mind. The writer and the checker had the web and code, so every question can be answered that way: the set favors that arm. And some questions ask for figures the ERW does not hold or may not publish; there the right thing for the connector is to decline.

What cannot be mended here: every reader is a subagent of Claude Code, so it starts with this project's instructions and the list of its memory in view (no key is in either). The bare API would be cleaner, and was not used because this work had no budget for it.

**The scorer** had a fault until 24 December, 09:46 UTC: it read the second marker's file among the first markers'. No mark was changed by it; the list of differences was hidden.

## Round 2, as it was made (24 December)

- **30 questions were asked again of no tools (twice), web search (once) and the connector (twice):** every one whose words or key moved after round 1, and those near them. The other 114 answers of these arms are carried over from round 1 with the mark they had. Web and code answered all 144, once.
- **Four questions whose key alone moved were not asked again** (r23, r24, r25, j40): the answers of round 1 stand and are marked by the mended key.
- **A second reader worked 43 keys at the publishers.** 34 agreed, 3 did not (the curtailment double count, which also moved j40), 6 could not be reached under ERCOT's robots file (r26, r45, r46, j28, j29, j31).
- **Seven questions got a few words more after round 2** (r28, r31, r32, r37, j04, j30, j38: the time zone, and what is counted). No key moved. The answers in `round2.json` are to the words before.

## The outside set, as it was asked (24 December)

- **Right, of 40:** no tools 0; connector 12 and 12; web and code 33 and 37. `fresh.json` has the counts, the hashes, and why the connector missed the 27 it missed in both runs. The questions, keys and answers are kept out of the repository, in `runs/c997/held_out` on the data machine.
- **The marker and the script agreed on all 200 answers,** and on all 294 of round 2.
- **One reader** sent one request to a path zenodo.org's robots file disallows, which returned nothing, and opened one page of usnuclearpowerplants.com whose robots file may bar it. It said so itself.
- **Do not ask these 40 again after mending the connector.** Where it failed is now known, so a second score would be tuned to the set. Have a new outsider write new ones.

## Four misses that are our wording (found by a cold reader, after round 2)

Web and code missed j28, j29, j30 and j38, and the connector got them. The misses are about what is counted. ERCOT's projects approved for synchronization are not "active" in our table, and web and code counted them. It counted SPP's suspended agreements, and left out New York's units out of service. The questions as asked did not say. The marks stand by the keys: 134. With those four allowed it is 138, and the connector's 139 is no lead. The words were added to all four afterwards, and no key moved.

## The second outside set: the rule, written before a question exists (24 December, 19:15 UTC)

The first outside set showed where the connector failed, and the connector was mended for it. A score on those 40 would now be tuned to them, so they are not asked again. This is the test of the mend.

- **The connector is frozen** at commit `a3a226db46026c42b71084b805cc2f50aac7714d`, version 0.3.0. SHA-256 of `connector/erw_mcp.py`: `5f2464b9d818c99fb476785cba479463c3f09fd815712c7aea43a45f858a62d4`. It is not changed before the set is marked, whatever the result. The tables it reads are those of the data machine on 24 December, not frozen: the daily run may add a day.
- **The writers.** Four fresh subagents with the web and code write ten questions each. They are told to know nothing of the ERW, are not told that a connector exists, and may not look at this computer's project. Each is given a field, so that they do not write the same question: demand and generation; prices and bills; gas, oil and coal; plants, projects and emissions. The fields were fixed here, by the session that mended the connector. The questions within them are the writers' own.
- **The key** of each question is worked by its writer from the publisher's own files. **A second fresh reader** works every key again with its own code, without seeing the first. Where they differ, the question is mended or dropped before anyone is asked, and a new one is written for it.
- **No question of the first outside set** may come back. A question on the same figure for the same place and period is replaced.
- **Asked:** connector twice, web and code twice, by fresh readers, ten questions a page, shuffled for each run. The rule of marking is the one above. No tools is not asked again: it got 0 of 40 and 1 of 145.
- **Every result is reported,** whichever way it goes, with the first outside set beside it and marked as seen.
- **Known tilt.** Writers and checkers have the web and code, so every question can be answered that way. Some will ask for figures the ERW does not hold or may not show. There the right thing for the connector is to decline, and it counts as not right.

**The set, fixed at 19:30 UTC, before any arm was asked.** 40 questions, 13 of them on two datasets, 5 with a name or a date for an answer. SHA-256 of the questions `f108da516499830cdd3c81f94b1c8e78a854328532605b41dee00a724ac32b09`, of the keys `4aba4273b432f53f6e5d948bbf9707811962f0ea37684b05a7bce0be36f12316`. The set is private: only counts, hashes and the reasons for misses are published.

- A second reader, not shown the keys, got the writer's answer on all 40.
- Changed before that: one question rested on an interface whose robots file bars all (the Bureau of Labor Statistics'), one could be guessed, two repeated a question of the first outside set. Each was replaced or turned round by its writer, and worked again by the second reader. Two more got clearer words.
- One question asks for the same measure as one in the first set, for another month. It stays.
- One writer sent about 14 requests to the Bureau of Labor Statistics' interface, whose robots file bars all, and two to a Census Bureau interface whose robots file could not be read. No key rests on them.
- One connector page called `ask.py` three times in the work folder without its full path, several calls to a command. The audit script flagged it; read whole, the commands ran nothing else. The script now knows that form.

**The result, 24 December.** Right, of 40: connector 22 and 20; web and code 38 and 39. `outside2.json` has the counts, the hashes and the reasons.

- **Wrong answers:** the connector gave one, unsure of it; web and code gave one, unsure of it. The rest were declined.
- **The connector missed 18 in both runs.** 11 ask for figures the warehouse does not hold, four for New York ISO figures held back for a license, one for months the warehouse does not have yet. One compares two series hour by hour, which no tool does. One needs a second date the table lacks. Of the 11, one also needs a table we hold but keep internal; of the four, one also needs a newer copy.
- **17 of the 22 right in its first run** used a table the old connector did not list. That is a count of tables, not a second score: the old connector was not asked this set, and may have reached some of the 17 by another table.
- **Not to be read as 12 to 22.** The two sets are different questions, and web and code did better on this one too.
- **Some of the connector's right answers are stand-ins,** and it said so: a figure worked from a near table in place of the one named, or from part of the period.
- **Marking:** the blind markers and the script agreed on 152 of 160. The other eight were a date and a mine's name written another way; a second blind marker found all eight right.
- **Audit:** the script passed all 16 pages, one of them after the mend above. It does not check robots files: the slips below are its limit.
- **Slips.** One web-and-code reader sent two queries to DBnomics and took two Ember files in the same commands that read those hosts' robots files, which barred them; it used neither. One opened a Substack page, whose terms bar scraping.
