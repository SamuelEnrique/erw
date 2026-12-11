# What the year was missing, and why: every verdict of 10 December, read before any run of chain 875

Chain 875, step 1 (session 17200, lab-desktop window 2, 11 December 2026). No model was called for this file.

**What was read.** Samuel's line names eighteen verdicts: they are chain 825's (three niches, three tries, two fresh readers a try, in `docs/state/c825/reports/`), and chain 845 put them in one table before it built the stage (`docs/state/c845/missing_year.md`: 39 leads, four causes). Since then chain 845 ran eight more tries with the stage in place, and their sixteen verdicts (`docs/state/c845/reports/*_verdict_*.md`) are the ones that say what the stage itself still missed. All thirty-four were read; the tables below are the sixteen, since the eighteen are tabled already. Each line of a table is a reader's statement, written here as a thing to search for. None goes into a report from this file.

**The count column** is the number of the niche's verdicts of chain 845 whose text names the lead at all (as missing, as wrong or as present), read by `runs/c875/count_leads.py`.

**How "where it was lost" was found** (`runs/c875/classify_missing.py`, no model, no request): each lead was looked for in the stage's store of that niche (its events, its fresh reader's leads, what it left out, the 71 to 80 pages it read and kept), in the last try's saved report (its list of the last twelve months and every other section), and in the last try's assembly log, which says why each line was cut.

## The scores

| Niche | Tries of 10 December | Scores (reader A and B) | Stopped |
|---|---|---|---|
| Nuclear restarts and uprates | 1 to 6 | 4 and 4; 6 and 6; 5 and 4; 6 and 6; 6 and 6; 6 and 7 | after try 6, its third failure in chain 845 |
| Datacenter time to power | 1 to 5 | 5 and 4; 5 and 5; 4 and 4; 5 and 5; 4 and 4 | try 6 held for want of a current ERCOT large-load table |
| Storage where curtailment is rising | 1 to 6 | 3 and 3; 4 and 4; 5 and 3; 5 and 5; 5 and 5; 5 and 5 | after try 6 |

(Each verdict's own first line, read by `runs/c875/count_leads.py`. Tries 1 to 3 are chain 825's, 4 to 6 chain 845's.)

No reader of the thirty-four found a wrong company status, a wrong round amount or a wrong loan amount in the last tries. What held every report under 7 was, in the readers' words, the year's events and the pages.

## Why the year was still missing after the stage: five causes

| Cause | Seen in | What it cost | Where it is mended in this chain |
|---|---|---|---|
| **A. Found, stored, then cut at assembly.** The writer's scope check read a company's own financing as outside the niche. | Holtec's offering, filed, postponed and withdrawn (both readers of nuclear tries 4, 5 and 6; Holtec operates the Palisades restart); Emerald AI's round (datacenter try 5, both: "blocks showing"); Alphabet's purchase of Intersect Power | the one event every nuclear reader named; the largest round of the datacenter year | the scope check may not cut a stored event of a company that has a row, or of a plant the scope names (`run.py`) |
| **B. Found, stored, never taken into the list.** A line of the second rank dated by its month was never added (only a line with its day was), and the writer's list stopped at twelve. | the NRC's draft environmental assessment for Duane Arnold (stored three times, in Policy and not in the list); Walmart and Constellation at Dresden with its uprate; Brookfield and Bloom Energy's USD 25 billion | events the report's own Policy and Capital name | a month-dated line of the first or second rank is added when a cited passage holds that month; one event stored on three lines is one line (`events.py`, `run.py`) |
| **C. On a page the stage read, with no event drawn from it.** The stage asked the search for passages; it never read the pages it had kept for the events they hold. | the NRC's chilled work environment finding at Palisades (ans.org, 15 October 2026, held); PSEG's Salem uprate (six pages held); FERC's waiver for Crane; the Licensing Board's denial on Duane Arnold; the NRC's own page of expected uprate applications; ERCOT's PGRR 145 and NPRR 1325; the ratepayer pledge | four of the six events reader A of nuclear try 6 named | a pass that reads the primary pages the stage holds, passage by passage, for the dated events they state (`events.py --from-pages`) |
| **D. Never asked for.** The fresh reader that named leads was shown the gathered list first, so it asked only for what the list's neighbours suggested. | TAR's USD 120 million round; the Texas commission's rule 25.194; VoltaGrid's equity; Base Electron's filing to list; the call to restart Indian Point (asked, not kept); the tax credits for added capacity (asked, not found) | the year's second-largest datacenter round; the rule that governs the wait in Texas | the fresh reader is shown the niche and the twelve months only, never the list, and every lead it names is searched for: held, found on a primary page, or written down as not found (`events.py --blind-check`) |
| **E. A weak page carried a figure a primary page holds.** | the NRC's count of expected uprate applications from environmentenergyleader.com (both readers of nuclear tries 5 and 6: stale, the NRC's page of 2 December gives 32 applications and 2,422 MWe); the count of 172 uprates from MIT Technology Review; Berkeley Lab's figures from a Substack; a Form D read through a broker's roundup | one "should be mended" fault in every nuclear verdict since try 4 | the pages pass (C) reads the agency's page itself; a figure on a page that is not primary is not carried where the stage holds a primary page on the same subject |

## Nuclear restarts and uprates: what the six readers of tries 4 to 6 named, and where it was lost

| Lead | A reader's words (to be searched for) | Verdicts that mention it, of 6 | Where it was lost |
|---|---|---:|---|
| N1 | Holtec's offering: the S-1 of 10 July, postponed 17 September, withdrawn (Form RW) about 25 September 2026 | 6 | stored three times (February, 17 September, September), cut at assembly by the scope check ("a corporate financing event ... not specifically about uprates or restarts"); cause A |
| N2 | Palisades fuel loading began 30 August 2026; the reports gave September | 4 | in the list, dated 1 September: the stage took the day of the page that told it; the date check is mended (`--redate`) but World Nuclear News gives no earlier day |
| N3 | The NRC's chilled work environment finding at Palisades, 13 to 15 October 2026 | 3 | on three pages the stage read (ans.org article 8490 among them), no event drawn; it stood in Risks; cause C |
| N4 | PSEG's Salem uprate, about 200 MW, on its third-quarter call of 2 November 2026 | 4 | on six pages the stage read, no event drawn; cause C. Corrected at 21:05 UTC: those pages name Salem only as Constellation's owned output and in lists of plants; no page the stage read told of the uprate, so the cause is D (never asked), not C |
| N5 | FERC's waiver for Crane, 1 June 2026 | 3 | on one page read, no event drawn; cause C |
| N6 | The NRC's draft (June) and final (18 September 2026) environmental assessment for Crane | 3 | in the list in try 6 |
| N7 | The NRC's draft environmental assessment for Duane Arnold, 30 July to 4 August 2026 | 5 | stored three times; one cut for its date, the others never added (second rank, a month or a duplicate); stood in Policy; cause B |
| N8 | The Licensing Board's denial of a hearing on Duane Arnold, 24 September 2026 | 1 | on one page read, no event drawn; cause C. Corrected at 21:05 UTC: the page held is the Federal Register's rule on contested hearings, which names a Licensing Board only as the default presiding officer; no page the stage read told of the denial, so the cause is D, not C |
| N9 | UPRISE, launched 12 to 13 March 2026, and DOE's fact sheet of 27 October 2026 (about 4.7 GW identified) | 6 | the launch in the list since try 5; the fact sheet on nine pages read, no event drawn; cause C |
| N10 | Alva Energy's launch and Series A, 12 February 2026, in the year's list | 6 | in the list since try 6 (from its Capital row) |
| N11 | The NRC's renewal of Diablo Canyon's licences, 2 April 2026 | 2 | stored, cut at assembly by the scope (renewals are out of scope in try 6's own lines; no reader of try 6 named it) |
| N12 | Walmart and Constellation at Dresden, a 30 MW uprate, 23 June 2026 | 2 | stored (June, second rank, no day), never added; cause B |
| N13 | The call to restart Indian Point, March 2026 | 1 | asked by the stage's reader, answered, not kept; cause D |
| N14 | Georgia Power and Google, about 96 MW of uprates at Hatch and Vogtle, September 2026 | 5 | in the list; Georgia Power has no company row |
| N15 | DOE's conditional commitment of up to USD 4.2 billion to Vistra, 5 October 2026 | 6 | in the list since try 5 |
| N16 | The NRC's expected uprate applications from its own page (2 December 2026), not a trade page | 4 | the agency's page among those read; the figure taken from environmentenergyleader.com; cause E |
| N17 | The tax credits for added or restarted capacity (45Y, 48E, 45U) | 1 | asked twice, not found on a primary page; not an event of the twelve months |
| N18 | The NRC's review-time goals for uprates | 2 | on seven pages read; a standing rule, not an event of the twelve months |

Not events, wanted by every reader since try 4: a trend in megawatts (the NRC's approved list carries MWt for every approval, and its own printed total is 24,089 MWt and 8,030 MWe against the 24,146 the warehouse's rows sum to: row for window 1 of 10 December); the cost per kW the report's own events imply; the vendors (Westinghouse, Framatome, GE Vernova) and the buyers. Reader A of try 6 also failed one trend sentence ("99 at the end of 2015, 5 fewer than a decade earlier", where the series begins in 2007) and the fleet's capacity factor drawn as a trend of the niche.

## Datacenter time to power: what the four readers of tries 4 and 5 named, and where it was lost

| Lead | A reader's words (to be searched for) | Verdicts that mention it, of 4 | Where it was lost |
|---|---|---:|---|
| D1 | Governor Abbott's directive of 3 August 2026: an audit of the datacenters in ERCOT's queue, approvals paused | 4 | in the list since try 5 (it stood in Risks in try 4) |
| D2 | The Bipartisan American Affordability and Jobs Act, signed 3 December 2026 | 4 | in the list since try 5 |
| D3 | The Texas environmental agency's permit pause of 21 September 2026, and its lifting about 13 to 17 November | 2 | the pause in the list; the lifting stored at the second rank and told in no line of try 5; cause B |
| D4 | Emerald AI's Series A, USD 150 million, 25 August 2026 | 4 | on a page read and in the references; the company cut by the scope check ("grid flexibility software"); cause A |
| D5 | TAR's Series A, USD 120 million, September 2026 | 2 | never asked for; cause D |
| D6 | Prometheus Hyperscale: In-Q-Tel's investment of 24 March 2026; the Form D of September, 95 investors, none named | 4 | in the list as a venture round led by In-Q-Tel, from a broker's roundup that credits PitchBook; cause E (the roundup is blocked since 22:00 UTC 10 December) |
| D7 | The Texas commission's rule 25.194, in force 8 October 2026 | 2 | never asked for; cause D |
| D8 | The grid operators' answers to FERC on large loads, 16 November 2026 (six filed, not five) | 3 | in the list since try 5, with five |
| D9 | ERCOT's conditional classifications of September 2026 (Batch Zero) | 4 | in the list |
| D10 | ERCOT's PGRR 145 and NPRR 1325, in force 11 July 2026 | 1 | on four pages read, no event drawn; cause C |
| D11 | SPP's large-load service: FERC's acceptance in June, SPP's filing of 20 November 2026 | 2 | the June acceptance in the list; the filing not |
| D12 | Brookfield and Bloom Energy, USD 5 billion to USD 25 billion, 30 June 2026 | 4 | stored as an April line of the third rank, never added; cause B |
| D13 | Applied Digital and Base Electron, 4 October 2026; Base Electron's confidential filing to list, 9 October | 4 | never asked for; the company row cut for want of a status; cause D |
| D14 | The technology companies' ratepayer pledge of March 2026; the White House and governors' statement of January | 2 | on five pages read, no event drawn; cause C |
| D15 | Caterpillar and the Monarch campus, January 2026 | 4 | found, cut by the stage's date check (its page gave October) |
| D16 | VoltaGrid's USD 1 billion of equity, 12 May 2026 | 3 | never asked for; cause D |
| D17 | Alphabet's purchase of Intersect Power (22 December 2025, closed 10 March 2026) | 1 | stored at the first rank, cut at assembly by the scope check; cause A |
| D18 | ERCOT's report to the commission of 10 December and the commission's meeting of 17 December 2026 | 2 | on four pages read, no event drawn; cause C |

Not events, wanted by every reader: one measure of the wait itself (months from a large load's request to energization); a series that does not stop on 19 June 2026 (`ercot_large_load_status`: row for window 1 of 10 December, not yet mended on this machine's copy); the on-site generation suppliers (GE Vernova, Caterpillar, VoltaGrid, Williams) beside the software startups.

## Storage where curtailment is rising (six readers of tries 4 to 6, stopped)

Not run in this chain. What its readers named, for the record: Tesla and the large owners absent (all six); the record spring 2026 curtailment in California, the Section 301 tariff and the foreign-entity rules of 1 January 2026, the Extended Day-Ahead Market's launch of 1 May 2026, ESS Tech's Chapter 7 of 13 November 2026, Alphabet's purchase of Intersect Power (causes B and D); a developer's blog for the definition of curtailment and a vendor's blog for an ERCOT figure (cause E); and no ERCOT curtailment series in the warehouse at all.

## What this says

- **The stage did its first job**: after it, no reader found a missing event among the year's largest agreements, loans or rules that the store did not hold (nuclear: Meta and Vistra, Amazon and Calvert Cliffs, Google and Constellation, both DOE commitments, UPRISE, Crane's assessments; datacenter: the governor's directive, the permit pause, the federal act, FERC's answers).
- **What it did not do**: carry everything it found into the list (causes A and B), read the pages it already held (cause C), or let a reader who had not seen the list say what was missing (cause D). Those are this chain's mends, in that order.
- **What no event stage mends**: a trend in megawatts, the cost per kW, and a current series for the datacenter wait. They are written here so that a whole year is not taken for a cleared report.
