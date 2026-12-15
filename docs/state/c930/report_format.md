# Thesis Builder's report format, as a reader is given it (chain 930)

The form `runs/c905/dump.py` prints a stored report in, section by section, in this order. The tool fills each
section from its calls' answers (the packet's calls A to D) and makes the chart blocks in code. Markdown, plain.

```
# <niche>
Run <run id> | geography <geography> | built <YYYY-MM-DDTHH:MM:SSZ> | <n> sources cited

## Scope and definitions
Definition: <one sentence> [S#]
In scope:
- <item> [S#, ...]
Out of scope:
- <neighbouring subject>: <why it is left out>
Sub-segments:
- <name>: <what it is> [S#]
Terms:
- <term>: <meaning> [S#]

## Trends

### 1. <title: at most twelve words, sentence case, no figure, in the direction its values show>
Fact: <two sentences at most: the latest value, the change from a year earlier (a month against the same month a year
earlier), one longer change (five or ten years, else since the highest value); the second sentence only when a cited
passage says what it means for the niche, with its number> [E#, S#]
<the chart block of this trend, copied as the packet gives it: the Chart line, the Source line, the Values line>

### 2. ...

## Capital
<two sentences: the largest public money when the rows hold any; the largest private rounds or financings, each with
its amount and month> [S#]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| YYYY-MM-DD | <recipient> | <the source's own name of the round or financing> | <one figure and its scale, then the currency> | <who pays, as the cited page names them, else "not disclosed"> | S# |

## Policy
<one sentence on the policy that bears on the niche, as one page states it>
- <YYYY-MM-DD> <agency>: <title> | why: <at most sixteen words, what it does and to whom> | <address>

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| <risk> | <how it breaks the thesis, sized as its own source sizes it> | <the one thing still open today a reader could look up> | S# |

Open questions:
- <question> <one sentence on why it is open> [S#]

## Companies
<one sentence: who the companies are and what kinds they fall into> [S#]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| <name> | <ticker or empty> | Public / Private / Subsidiary / State-owned / Government / Nonprofit / Not stated | <what it is in the niche> | <one line on what it does there; a Subsidiary's names its owner> | <a private company's latest round as the sources give it; "not applicable" for a listed one; "not disclosed" when no source gives one> | YYYY-MM-DD | S# |

## Timing
Stage: <still in pilots | deploying at scale | not clear from the sources>. <two sentences of evidence> [S#]
Evidence:
- <sentence> [S#]
The last twelve months:
- <YYYY-MM-DD or YYYY-MM>: <one sentence, newest first> [S#]

## References
- E# (erw): ERW table <table>
- S# (web): <title> <address>
```

Ids: each `S#` is a numbered source of the packet's call A material (the same number), each `E#` a drawn series in the
order of the trends (E1 for trend 1's series, E2 for trend 2's, ...). A sentence never names an id in its words: ids go
in the brackets and the Sources columns only. The References list every id the report cites, and only those.
