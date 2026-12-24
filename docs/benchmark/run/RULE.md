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
