# Verdict on ev_t6b.md, Public EV fast charging in the US (reader b)

**NOT YET. Score 6 of 10.** The facts mostly hold and no company status is wrong, but one risk is contradicted by the very filing it cites, and the Capital section's headline is contradicted by the report's own timeline.

How it was read: three web searches worked, then the shared search allowance was spent. The rest was checked on the publishers' own pages with read_page.py (about 60 pages opened: SEC filings, DOE, company newsrooms, Cox, Kempower, Congress). Most of the trade press (Electrek, TechCrunch, GeekWire, Charged EVs) could not be opened, so "no newer round found" below means none on the company's own pages, not that none exists.

## 1. The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | In and out of scope are clear, and Level 2, home, vehicle making and datacenter power are excluded with reasons. Strain: five of the 31 companies serve only fleets and the report says so itself. |
| 2. Trends: real number, chart, source | Pass, thin | Both facts match the values listed (17,206; 51,060; 1,185,400; 4,670,200 all recompute). Only two trends, both simple counts. Nothing on use, price or revenue, though the report holds those figures. |
| 3. Companies and capital right | Pass on status, fail on one capital statement | All statuses right where checked. No listed company is given a venture round. "The largest deal" is wrong by the report's own arithmetic, and Terawatt's "latest round" is not its latest. |
| 4. Last twelve months | Pass with gaps | The events checked are real and dated right. ChargePoint's 3 December 2026 result and California's December 2026 grid connection order are missing. Three entries are station counts, not events. |
| 5. Open questions | Pass | Real and specific. The best part of the report. |
| 6. Neutral | Pass on tone, weak on balance | No recommendation. The risk on charger makers shows only the evidence for one side. |
| 7. Nothing forbidden | Pass | No projection drawn as data, no market-report mill, no pitchbook, no battery trend, no held-grid figure. No pure filler sentence, but much repetition (fault 5). |

## 2. Faults, most serious first

**F1. A risk contradicted by its own source. Blocks showing. (Writer, checks)**
Words: "Charging companies buy fewer new chargers. | Makers with plants and staff sized for growth lose orders: Kempower's orders from North America fell 59% in the third quarter of 2026, to EUR 6.9 million, and ChargePoint cut its workforce by about 10% twice in 2026."
What is wrong: ChargePoint is offered as evidence of falling charger orders. The same 10-Q the row cites (S37) shows ChargePoint's charger hardware revenue (Networked Charging Systems) UP 11.8% in the quarter to 31 October 2026, to USD 63.0 million, and up 12.8% over nine months, with "a higher volume of products shipped". The earnings release the report cites for the ChargePoint company row (S10, 3 December 2026) leads with revenue up 14% to USD 121 million and the first positive adjusted EBITDA in the company's history. The report mentions none of this anywhere. The job cuts are true (146 people on 31 March, 127 on 29 July 2026), but they are not evidence of lost orders. An investor who follows CHPT will catch this in seconds, and will then doubt the rest.
Kempower's 59% is right (6.9 against 16.7).
Mend: when a company is used as evidence for a risk, the writer must read that company's own revenue or order line in the same filing; a check should refuse a "lose orders" claim supported only by a job cut.

**F2. The Capital headline contradicts the timeline. Blocks showing. (Writer, checks)**
Words: "The largest deal below with its amount stated in dollars is WattUp USA's: structured capital facility for a first phase of 100 sites, at least USD 130 million" and "The offer for EVgo is priced by the share, so its whole size is not compared here."
Against, in the timeline: "LS Power's offer for EVgo adds up to about two hundred and seventy million dollars".
What is wrong: the report computed the size (about USD 272 million, which recomputes) and then tells the reader it cannot be compared. The biggest transaction in the niche is demoted, and the headline goes to WattUp USA. That row rests only on WattUp's own press page: the lender is not named, the arranger is an adviser to business owners, and its Riverside site page shows no operating site near it, only "Under construction" and "Coming soon". The company row says most of this; the headline sentence says none of it. A partner would ask why the report leads with this deal.
The sentence before it is close to unreadable: "Leaving aside the companies that charge vehicle fleets and not the public (Terawatt Infrastructure, Mitra EV and L-Charge), the largest public commitment below with its amount stated in dollars, which was cut in the year, is EVgo's". Calling a facility cut from USD 1.248 billion to USD 750 million the "largest public commitment" of the year buries the news, which is the cut. The table row does state it.

**F3. The last twelve months miss what a principal expects. Should be mended. (Search, writer)**
- ChargePoint's first positive adjusted EBITDA, 3 December 2026 (S10, already cited). See F1.
- The California Public Utilities Commission's order, in the first days of December 2026, that the three big utilities offer "flexible service connections" as standard, reported by Canary Media on 9 December 2026 as speeding up EV charging hubs. (canarymedia.com/articles/electrification/california-flexible-service-connections-ev-charging)
- Behind that gap is a larger one: time and cost to get a grid connection is named in one sub-segment line and never treated as a risk, an open question or evidence.
- EVgo's total revenue fell 1% in the quarter (USD 91.4 million against 92.3 million) and its net loss widened 74% to USD 49.2 million, both on the first page of S19. The report gives only the charging network line, up USD 16.0 million. The operating loss is given, without the year-earlier figure (USD 34.1 million).
- EVgo's cut is given without the old range: 1,350 to 1,625 stalls and USD 400 to 430 million of revenue (S20, cited). "By about a fifth" is right (21% at the midpoints).

**F4. Two counts for one thing, not reconciled. Should be mended. (Writer, checks)**
- Public fast ports at the end of September 2026: 77,269 (Department of Energy) and 80,547 (Transportation Energy Institute), the first in the trends and timeline, the second in the timing evidence, with no word on why they differ by 3,278.
- EVgo: "5,360 ports in the Department of Energy's count" beside "4,020 public stalls" of its own. The difference is mostly the 1,390 eXtend stalls built for partners (S19 gives 5,530 stalls in all). The report does not explain it.
- The DOE network table (S3) counts charging ports of every level, and Tesla's row was last imported on 11 December 2026, not 21 December. The report calls them all the "count of 21 December 2026" and does not say that they are not fast ports only.
- Walmart is the odd one out: S3 is cited but its 1,381 ports, more than Rivian's 1,261, are not given.

**F5. Repetition and machine-made wording. Should be mended. (Writer, checks)**
- LS Power's offer is told five times: capital row, open question, company row, and two timeline entries with the same date, both repeating the special committee. One entry is enough.
- The 262,649 sales figure and its 39.5% fall appear in full in two timeline entries (12 October and 13 January), and the 39.5% again in the risks. The 77,269 count appears three times. The utility bill example appears twice nearly word for word. Alliance's write-down appears in the risks and in the timeline.
- Three "events" are not events: "The Department of Energy's station table counted 77,269", "counted 66,985", "counted 66,700".
- Numbers spelled out: "about five thousand one hundred ports", "a little over ten thousand ports", "about two hundred and seventy million dollars". No analyst writes this way.
- "Also an owner or a backer of IONNA" (General Motors). The IONNA row states plainly that GM is one of the eight joint venture partners. The hedge looks like a template.
- The reader must work out the most useful growth figure alone: public fast ports rose 23.5% in the year, from 66,700 to 82,392.

**F6. Terawatt's "latest round" is not the latest. Should be mended. (Checks)**
Words: "capital raise, more than USD 1 billion, September 2022". The capital table lists its June 2026 loan facility of up to USD 300 million. Other rows (Mitra EV, WattUp USA, SparkCharge) count debt as the latest round, so the column uses two rules. Say "latest equity" or use one rule.

**F7. An old number under a newer date, and an extreme case left without a yardstick. Should be mended. (Writer, checks)**
Words: "a charge at a 150 kW fast charger cost its operator USD 399.06 with four charges a month ... (20 August 2024)". The table is from a study by the National Association of State Energy Officials of October 2021; the August 2024 paper only reprints it. The text should name the study and its year. It should also place the average charger: by the report's own figures (50.3 million sessions, 80,547 ports, 92 days) the average port gives about 7 sessions a day, over 200 a month, far from the USD 399 case. As written, it frightens more than it informs.

**F8. Policy is long and partly off the niche. Minor. (Writer)**
Twelve items. Useful: the end of 30C, the end of NEVI's funded years, the clawbacks, the court ruling, Buy America. Padding for this reader: the rural energy grant rule (REAP), the House highway bill's CMAQ share, and the stopgap law told twice (12 December and inside the 19 May item). What the reader wants is one line: how much NEVI money is still unspent and who may take it.

**F9. Gravity's round. Minor. (Search)**
Words: "no round found on its own pages". True as worded, but press reports give a seed round led by GV, amount not disclosed (citybiz and FinSMEs, seen in search results; the pages could not be opened). The row already names GV as a backer.

**F10. Stale or trivial rows. Minor. (Checks)**
Costco's row is as of June 2025 and rests on one installation. The Francis Energy capital row records money for the upgrade of one station with no amount. It is a real event but not a financing an investor would list.

## 3. Company rows

| Company | Verdict |
|---|---|
| Tesla | Right (listed, TSLA; 44,604 ports, but last imported 11 December) |
| EVgo | Right (Nasdaq EVGO); port counts not reconciled (F4) |
| ChargePoint | Status right (NYSE CHPT); row omits the December results (F1) |
| Electrify America | Right (Volkswagen and Siemens; USD 450 million, June 2022, 2.45 billion after the money) |
| IONNA | Right (eight carmakers; over 220 locations) |
| Walmart | Right (100 stores, 20 states); port count missing |
| Revel | Right (part of Voltera since 30 June 2026) |
| Electric Era | Right (Form D: 8,879,990 of 15,000,000, first sale 8 August 2025) |
| Voltera | Right (EQT majority, GIP minority; 26 sites, 822 stalls) |
| LS Power | Right on the offer and the votes (56.81%); ownership by family and employees not checked |
| Kempower | Right (15% against 20% of orders) |
| BTC Power | Right (part of the E.ON group) |
| Alpitronic Americas | Right (USD 33.94 million, York County) |
| Rivian | Right (over 95% open to other makers) |
| bp pulse | Right as a subsidiary; no newer news could be read |
| Blink Energy | Right (Nasdaq BLNK, new name, 1-for-30 on 11 December 2026; 45,833, 2,069 and 6,582) |
| Mercedes-Benz High-Power Charging | Right (joint venture with MN8; more than 775 points) |
| Pilot | Status right; stall figures not checked line by line |
| General Motors | Status right; "an owner or a backer of IONNA" is a needless hedge (F5) |
| Costco | Status right; stale (F10) |
| SparkCharge | Right (USD 15.5 million Series A-1 and USD 15 million loan, May 2025) |
| L-Charge | Right (USD 10 million, 19 January 2026, Ultra Capital) |
| EV Realty | Right (Outpost, assets for a minority stake, November 2025; NGP USD 75 million, September 2025) |
| EcoG | Right (EUR 16 million Series B, 26 November 2025) |
| EnviroSpark | Right (Form D 3,013,128 of 11,500,000; Basalt USD 50 million, May 2024); the 2022 round not checked |
| Mitra EV | Right (USD 27 million, 3 February 2026) |
| WattUp USA | Matches its own page; the facility could not be verified independently |
| Francis Energy | Right (200 stations, 12 states; Alliance about 15.2%, carried at zero); the USD 30 million of 2024 not checked |
| Terawatt Infrastructure | Status right; latest round wrong or inconsistent (F6) |
| Gravity | Status right; seed round led by GV missing (F9) |
| Red E Charge | Status not contradicted; 1,500 locations right |

Missing names a principal may ask for: ABB E-mobility (charger maker), and the networks EVCS and Shell Recharge (1,583 and 684 ports in S3). A weakness, not a failure.

## 4. Capital rows

| Row | Verdict |
|---|---|
| EVgo, LS Power offer, 2 November 2026 | Right |
| Terawatt, up to USD 300 million, 24 June 2026 | Right (150 committed, 150 optional) |
| EnviroSpark, Form D, 26 March 2026 | Right |
| WattUp USA, at least USD 130 million, 12 March 2026 | Matches its press page; not independently verified, lender not named |
| Mitra EV, USD 27 million, 3 February 2026 | Right |
| L-Charge, USD 10 million, 19 January 2026 | Right |
| Francis Energy, GoodFinch, 14 January 2026 | Right, trivial |
| Revel into Voltera, 30 June 2026 | Right |
| EVgo loan guarantee cut to USD 750 million | Right (625 of borrowing and 125 of interest, from 1,050 and 193) |
| The sentence naming "the largest deal" | Wrong by the report's own arithmetic (F2) |

A small one seen in search results and not in the report: Bee Charged EV, USD 7 million, July 2026 (mobile fleet charging, so arguably out of scope).

## 5. What a principal would still want

- Unit economics in one place: revenue per stall, cost per stall, kWh a day, and what use is needed to cover cost.
- Who is gaining: ports by network today against a year ago, as a table or chart.
- Grid connection: how long, how much, and what California's order changes.

## 6. What is strong (do not break it)

- The EVgo evidence: revenue by line, the unused credits behind USD 8.6 million of the USD 16.0 million rise, and use per stall with and without carmaker credits. A partner would forward this alone.
- The open questions, each with the two figures that conflict.
- Company status discipline: private, subsidiary and joint venture rows are right, and "no round found" is said plainly.

## 7. What would take it to 8

1. Rewrite or drop the ChargePoint half of the charger maker risk, and put its 3 December result in the twelve months (F1).
2. Lead Capital with LS Power's offer at about USD 272 million and with the cut to EVgo's guarantee; state WattUp's unnamed lender wherever its deal is ranked (F2).
3. Merge the repeated entries, drop the three station counts posing as events, and use digits (F5).
4. Reconcile the two port counts in one line, and add the grid connection order (F3, F4).
