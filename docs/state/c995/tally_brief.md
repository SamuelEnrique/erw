# Brief: tally one niche's verdicts (chain 995, part A, 22 December 2026)

You are given one niche KEY of chain 975's Thesis Builder trials. Readers (agents playing a skeptical venture
principal) scored each try of the tool's market report from 0 to 10 and listed its faults. Your job is to turn every
verdict of that niche into one structured record, so that 112 verdicts can be counted together. You judge nothing
about the reports yourself; you record what the readers said, faithfully.

Work only by reading files. Read every file `docs/state/c975/verdicts/KEY_t*_*.md` under
`C:/Users/Shared/Documents/erw-c995/` end to end (there are about ten; each is 10 to 20 KB). Do not open the reports,
do not search the web, do not run the tool, do not commit or push. Write exactly one file:
`C:/Users/Shared/Documents/erw-c995/docs/state/c995/tally/KEY.json` (UTF-8, plain hyphens, no em dashes).

## The file

```json
{
  "niche": "KEY",
  "verdicts": [
    {
      "file": "KEY_t5_a.md",
      "try": 5, "reader": "a",
      "decision": "SHOW" or "NOT YET",
      "score": 7.0,
      "bar": {"1": "pass", "2": "pass", "3": "pass", "4": "pass", "5": "pass", "6": "pass", "7": "fail"},
      "faults": [
        {"n": 1, "class": "I", "part": "writer", "serious": "mend", "repeat_of_earlier_try": false,
         "what": "at most 25 words, in your words: what the reader says is wrong"}
      ],
      "rows": {"company_right": 40, "company_wrong": 1, "company_unverified": 2,
               "capital_right": 17, "capital_wrong": 0, "capital_unverified": 1},
      "wants": [{"kind": "economics", "what": "at most 25 words"}],
      "strong": ["at most 20 words each, up to three"]
    }
  ],
  "trajectory": "at most 150 words: across the tries, which faults were mended and stayed mended, which kinds came back, and what, in the readers' own account, kept the last try from 8"
}
```

- `bar`: the seven bar lines as the reader marked them; "pass with faults" counts as "pass"; a line the reader did
  not mark is "none".
- `faults`: every numbered fault of the verdict's fault list, in its order. `part` is the part of the tool the reader
  blamed, one of: search, writer, checks, store, chart, several, none. `serious` is one of: blocks, mend, minor.
- `repeat_of_earlier_try`: true when a verdict of an EARLIER try of this niche (either reader) named the same fault
  (the same missing company, the same wrong line, the same kind of repeat in the same place). For the first try read
  it is always false.
- `rows`: counts from the verdict's company and capital row marks; use null where the verdict gives no marks.
- `wants`: the verdict's section "what a principal would still want"; `kind` is one of: economics (unit costs,
  margins, returns, payback, price per unit), size (how big the market or segment is), comparison (deals or
  companies set side by side), map (who sits where in the chain, who competes with whom), cause (why something moved),
  forward (an outlook, a view, what happens next), fact (one more fact or figure), other.

## The fault classes (use the letter; pick the one that fits best)

| Class | Meaning |
|---|---|
| A | Wrong fact: a figure, date, status, owner, round or count that is false against its source |
| B | Left on a cited page: a fact that stands on a page the report already cites was not taken; includes "not disclosed" or "not known" where the cited page gives it |
| C | Missing from outside: an obvious company, event, deal or figure is absent, and it is on no page the report cites |
| D | Chart: a chart or series does not measure the niche's question, is stale, starts or ends in a misleading place, lacks a mark it needs, or a needed chart is absent |
| E | Misread: a true figure framed or read wrongly (a part year read as a fall, a first value called a peak, half of a fact told, a share misdescribed, a wrong comparison) |
| F | Contradiction: two lines of the report, or a line and its own cited source, disagree; two figures for one thing with no explanation |
| G | Repetition: the same fact told more than once |
| H | Prose: stilted or machine-made wording, figures spelled in words, long blocks, filler sentences, badly named references |
| I | No synthesis: the facts are there but are not put together (no unit economics in one place, no size of the market, deals not compared, no reason given for a move, no "so what"); the reader would have to build it |
| J | Structure: an entry in the wrong section (a non-event in the year's list, a plan in the money table), a wrong lead sentence, an ordering fault |
| K | Forbidden: a held grid's figure, a projection drawn as data, a report mill, pitchbook, a storage trend, a recommendation |
| L | Scope: the niche's definition or scope is wrong or loose |
| M | Open questions generic or not the market's real ones |
| N | Other |

When a fault has two sides (for example a missing price that makes a question unanswerable), choose by its root: the
fact was absent (B or C) rather than the synthesis that could not be made without it.

## When done

Check that the file parses as JSON (`C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe -c "import json,sys;
json.load(open(sys.argv[1], encoding='utf-8'))" PATH`). Then answer with five lines at most: the number of verdicts
recorded, the scores in order, and the two fault classes that came up most in the LAST try.
