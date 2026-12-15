# The model-extracted tables, read by hand on 14 December 2026: faults by class, before and after a mend

Energy Research Warehouse (ERW), chain 910, sessions 23001 to 23003, the code machine. Three readers, one a table, each a subagent of this chain's session: no model API was called, no web request was made, no table was changed. Each row was read against the text the warehouse itself stores for it (a story's title and summary; a filing's title, abstract and, where this machine holds it, its printed text), with no outside knowledge.

| Table | Rows in today's table | Rows read | The full read | The grades | The counts |
|---|---:|---:|---|---|---|
| `energy_deals` | 590 | 106, the same 106 the audit of 6 November read | [`deals_106.md`](extraction-read-2026-12-14/deals_106.md) | [`deals_106.csv`](extraction-read-2026-12-14/deals_106.csv) | [`deals_106_tally.txt`](extraction-read-2026-12-14/deals_106_tally.txt) |
| `policy_actions` | 2,230 | 60, none of them among the 240 rows of the three earlier audits | [`policy_60.md`](extraction-read-2026-12-14/policy_60.md) | [`policy_60.csv`](extraction-read-2026-12-14/policy_60.csv) | [`policy_60_tally.txt`](extraction-read-2026-12-14/policy_60_tally.txt) |
| `datacenter_facilities` (its rows from `datacenter_projects`, 195) | 462 | 60, the same 60 the audit of 6 November read, and 30 newer rows beside them | [`facilities_60.md`](extraction-read-2026-12-14/facilities_60.md) | [`facilities_60.csv`](extraction-read-2026-12-14/facilities_60.csv) | [`facilities_60_tally.txt`](extraction-read-2026-12-14/facilities_60_tally.txt) |

Every count below is printed from those CSVs by a script (`runs/c910/deals_reread_tally.py`, `policy_tally.py`, `facilities_tally.py`).

## Read these first

- **The two news trackers have not been extracted since 13 November 2026.** `energy_deals` and `datacenter_projects` carry 13 November as their last run in the register (`warehouse/metadata/coverage.csv`). In `policy_actions` the newest `scored_at` is 12 November 2026 and 232 rows are unscored.
- **The mends of November did not reach the stored rows.** The rules written after the audit of 6 November (sessions 2236 to 2288) are checks a new extraction passes. They were never run over the rows already stored. All 106 deals and all 60 facilities read today are the same extraction the audit read, so on those rows almost no class fell: deals 86 fault marks then, 89 today (82 with the first readers' calls kept); facilities 30 clean rows then, 31 today.
- **Where the mended extractor did write, the classes it aimed at fell.** On the 30 facility rows written on 12 and 13 November: not a facility 0, state missed 0, status missed 0, two places in one row 0, against 4, 4, 10 and 3 in the 60 older rows.
- **In `policy_actions` a model fills three columns only** (`significance`, `sector`, `why`; `warehouse/policy/score.py`). The instrument, the status, the dates, the figure and the docket ids are written rules with no model (`warehouse/policy/fields.py`). Most of that table's faults are a rule's, and code can mend them.
- **"After a mend" below is a trial, not a table.** Each mend was run in memory or on a copy and its effect counted. Nothing was applied: this machine holds no data lock, and rewriting stored rows is the data machine's work under a ruling. The three patches are on `wip/c910-extraction` (`2c53ebb29`), each with its test; the readers' trial counts were confirmed from the branch (`docs/state/c910/extraction_patches.md` on that branch). Landing the policy patch changes `policy_actions` at the connector's next daily run; landing the deals function changes nothing until a caller is written.
- **One reader a table.** The audit of 6 November had three readers. Where today's reader graded the same stored value differently, the row is marked and the count is given both ways.

## 1. `energy_deals`: the 106 again

All 106 are present today: none folded, none removed. All 106 are `fields_version` upgraded, extracted on or before 5 November 2026.

| Class | 6 November | Today, before a mend | After the two-field patch (trial) | After every rule today's code holds (trial) |
|---|---:|---:|---:|---:|
| Place missed | 17 | 16 | 16 | 12 |
| Status missed | 14 | 15 | 5 | 5 |
| Not a deal | 12 | 13 | 13 | 11 |
| Kind wrong, or no word for it | 11 | 9 | 3 | 3 |
| A party a description | 7 | 6 | 6 | 5 |
| AI-power tag wrong | 6 | 6 | 6 | 0 |
| A party wrong | 4 | 6 | 6 | 6 |
| USD wrong (another thing's sum) | 2 | 5 | 5 | 3 |
| MW missed | 3 | 3 | 3 | 3 |
| Confidence too low | 3 | 3 | 3 | 3 |
| USD missed | 2 | 2 | 2 | 1 |
| Price wrong, term missed, status unsupported, a party missed, confidence too high | 1 each | 1 each | 1 each | 1 each |
| **Fault marks in all** | **86** | **89** | **73** | **57** |
| Rows clean on every field | 45 | 43 | not recounted | not recounted |

- **Today against 6 November.** Kind fell from 11 to 9 through the `kind` column added in session 2232. The classes that rose (not a deal, status missed, a party wrong, USD wrong) rose by this reader's calls on unchanged values, eight rows in all; with the first readers' calls kept the marks are 82.
- **The two-field patch** is a function, `fields.reread(row, evidence, text)`, that gives a stored row its evidence sentences and its stories' words and reads two fields again, kind and stage. On the 106 it changes 13 rows, removes 6 kind faults and 10 status faults, and changes no other value; a second pass changes nothing. Its effect on the other 423 upgraded rows has not been read.
- **Every rule** (the last column) is a dry run of all the model-free rules today's code holds. It removes 32 marks and also changes 4 values the reader graded right (D005, D033, D082, D105). So the AI rule, the country rule and the rules that drop a row need their changes read before use, and dropping a row is a ruling.
- **What no rule removes:** 11 of the 13 rows that are not deals (plans, pledges, seekings, a permission), 12 places, MW missed 3, term 1, price 1, and five wrong names in `other_parties`, which no check reads. Those change only with a new extraction, a model run on the data machine at the owner's spend.

## 2. `policy_actions`: 60 rows

Sampled in proportion to each source, two at least: the Federal Register 49, NRC releases 5, DOE releases 2, CPUC 2, PUCT 2; 50 scored and 10 unscored; 29 June to 14 December 2026.

| Class | Whose field | Before a mend | After the patch (trial) | The audits of 6 November, each before its own fixes |
|---|---|---:|---:|---|
| The instrument | a rule | 13 of 60 | 4 | 14 of 80; 9 of 80; 6 of 80 |
| The status | a rule | 12 of 60 | 3 | 80 of 80 (no status field then); 0; 2 of 80 |
| A stated date wrong or not held | a rule | 8 of the 39 rows with a step | 4 | 61 of 80; 13 of 60; 9 of 52 |
| A stated figure not held | a rule | 4 of the 18 rows with a figure | 3 | 17 of 80; 2 of 12; 2 of 15 |
| A docket id's form (new class) | a rule | 4 of the 47 rows with one | 0 | not counted |
| An evidence span's form (new class) | a rule | 10 of the 44 rows with a span | 8 | not counted |
| The place | the connector's rule | 6 of 60 | 6 | 6 of 80; 0; 0 |
| Out of scope, not marked | a rule | 2 of 60 | 2 | 4 of 80; 1 of 80; 2 of 80 |
| A row never derived (new class) | a rule | 1 of 60 | 1 | not counted |
| The sector "policy" where the text names one | the model | 4 of the 50 scored | 4 | 16 of 80 |
| Significance above its band | the model | 2 of the 50 scored | 2 | 2 of 80 |
| A word the row's text does not hold (new class) | the model, the connector | 3 of 60 | 3 | not counted |
| Rows clean on every field | | 25 of 60 | not recounted | |

- **The evidence spans hold.** Of 100 spans, 53 could be checked against text and all 53 stand in it word for word. 44 could not be checked: the row keeps no text that could hold them.
- **The patch** changes `warehouse/policy/fields.py` only. Tried in memory on all 2,230 rows it changes the instrument on 93, the status on 87 and the docket ids on 39, and adds a date on 35 with none lost. Every changed row was read in the trial's output.
- **Found beside the sample:** 24 of the table's 2,230 rows, all of the Bureau of Land Management or the Interior Department, carry no derived field, no read time and no score. The cause was not found.
- **What the patch does not reach:** the place (the connector's rules, described and not tried), the model's sector and significance (a rescoring), and a date or figure past the first paragraph on the 43 rows whose printed text is not on this machine, where a miss could not be judged at all.

## 3. `datacenter_facilities`: the 60 again, and 30 newer rows

All 60 of the 6 November sample are present, each as its own row, extracted on or before 5 November. The rule's fill (rows first seen since) took none, so the reader read the 32 rows the mended extractor wrote on 12 and 13 November beside them; 30 could be read (two rest on a story no longer in `news_stories`).

| Class | The 60, 6 November | The 60, today | The 30 rows written after the mends | The 60 after the word rules (trial) |
|---|---:|---:|---:|---:|
| Not a facility | 5 | 4 | 0 | 4 |
| Operator missed or wrong | 5 | 5 | 1 | 5 |
| Site missed or wrong | 1 | 1 | 3 | 1 |
| State missed or wrong | 5 | 4 | 0 | 1 |
| Status missed | 9 | 10 | 0 | 8 |
| Status wrong | 3 | 3 | 3 | 3 |
| Power source missed or wrong | 2 | 1 | 1 | 0 |
| Timeline missed or wrong | 2 | 2 | not graded | 2 |
| MW basis unstated | 14 | 14 | not graded | 14 |
| Confidence too low | 6 | 6 | 2 | 6 |
| A country the words name, none stored (no rubric column) | not counted | 26 | not graded | 7 |
| Join wrong (new column) | no column | 0 | not graded | 0 |
| Rows clean on every rubric field | 30 | 31 | 19 | not recounted |

- **The last column** is the reader's read-only trial of the rules a new extraction passes (`facility_country`, `facility_state`, `status_from_words`, `power_from_words`), run over the 60 stored rows: a country filled on 19, a state on 3, a status on 2, a power source on 1. The state, status and power source cells were checked row by row against the grades (`runs/c910/facilities_wordrules.out`); the country cell takes each of the 19 to be one of the 26. A filled value was not graded for being right.
- **Status wrong did not fall:** 3 of 30 on the new rows. Two are what the word rule itself reads ("trees were cleared" stored as permitted; "plans global backbone expansion" stored as announced). A one-line patch narrows the first.
- **New on the new rows:** site missed, 3 of 30; cause not traced.
- **Lost between two tables.** The extractor now stores a stated country on 16 project rows; all 16 have an empty `country` in `datacenter_facilities`, the table the page reads (`warehouse/derived/datacenter_facilities.py` sets the country from the US state alone).
- **The join** of news rows to operators' site lists and queue positions: nothing to judge in the 60. The table's only two joined rows are outside the sample; both were read and both are supported by their stories.

## 4. What this says, in four lines

- A figure from `energy_deals` or `datacenter_facilities` rests on rows of which about four in ten (deals: 43 of 106 clean) to five in ten (facilities: 31 of 60) are clean on every field, and of which about one in eight deals is not a deal (13 of 106).
- The rules that would mend a third of the deals' marks exist in the code and have not been run over the stored rows.
- `policy_actions` is in better state on what a model wrote (42 of the 50 scored rows clean on the model's three fields) than on what its rules wrote (31 of 60 clean on the rule fields), and a patch to one file removes most of the rule faults seen.
- No table was mended today. Each mend is a patch with its trial; applying one to stored rows is for the data machine, and three of them wait on a ruling.

## 5. For Samuel's ruling

1. Whether the stored rows extracted before the mends are passed through today's model-free rules (deals: kind and stage only, 16 marks of 89 on the sample; or every rule, 32 of 89 with 4 right values changed).
2. Whether the 163 older facility rows get the word rules for country, state, status and power source.
3. Whether a new extraction of the older rows is run (a model run on the data machine; it is the only mend for a row that is not a deal or not a facility).
4. In `policy_actions`: whether a loan closed or announced is an award; whether a PCAST meeting and the NRC's medical rules are out of scope; whether the 232 unscored rows and the sector faults get a rescoring.
5. Whether the page's table carries a stated country that is not the United States (it changes what the page counts as "no country").
