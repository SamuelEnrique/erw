NOT YET, 5/10

Verdict on docs/state/c875/reports/dc_try7.md (datacenter time to power, run 20261211T224859Z-fb187d). Second reader A, 11 December 2026. Web search was available and used (about 30 searches and page reads). No pitchbook.com or crunchbase.com.

## The seven bar lines

| # | Bar line | Pass or fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass, narrowly | Scope, in and out of scope and the four sub-segments are clear and useful, but the report gives two different definitions of time to power (F8). |
| 2 | Every trend: real number, real series, source | Fail | All three charts measure the generator queue (the report's own label: "power plants, not loads"), not a datacenter's wait for power; trend 1's title says "lengthened" while its Fact says the latest year fell 3.0%. Figures equal the listed values. |
| 3 | Companies right, status and latest round | Pass | All 11 company rows and all 7 capital rows check out; no listed company is given a venture round. Weaknesses: no turbine maker, no Alphabet/Intersect, Giga Energy cited but dropped. |
| 4 | Last twelve months stated | Pass, with faults | Events are real and current to 10 December, but four pairs of twin lines, several press dates instead of event dates, and two events a principal would expect are missing (Alphabet/Intersect; PUCT's adoption of the SB 6 interconnection rule). |
| 5 | Open questions named | Pass | Three specific, dated questions that are the real ones in Texas and at FERC; two of three are Texas, and the turbine and equipment question is absent. |
| 6 | Neutral | Pass | States and compares; no winner, no recommendation. |
| 7 | None of the forbidden items | Fail | No mill, no pitchbook, no storage title, no projection drawn as data; but filler sentences appear ("Stage: not clear from the sources.", the Companies intro that restates the table, a Policy line that is only a page title). One borderline held-grid figure for a ruling (F12). |

## Faults, most serious first

**F1. The trends chart a neighbouring subject, not this niche.** Blocks showing.
- Words: "### 1. Median wait from request to operation for power plants lengthened"; "generation projects (power plants, not loads)"; "### 2. Median wait for ERCOT power plants to connect lengthened"; "### 3. Requested capacity entering US interconnection queues edged up from the prior year" with "all technologies".
- What is wrong: every chart is the Berkeley Lab generator interconnection series. The report defines the niche as a datacenter's wait for energized load service, and its in-scope list names "interconnection requests and queue progression for new large loads", not generator queues. No trend charts a load series. The only on-niche number in the section (ERCOT large-load requests) is a side clause, not charted, and is itself faulty (F3). A partner reading "Trends" learns what Queued Up already told him about power plants, and nothing about how long a datacenter waits.
- What is true: an on-niche, allowed series exists. ERCOT reports its large-load interconnection queue to its board and to the Legislature every month or two: about 410 GW after Q1 2026, about 438 GW at the 1 to 2 June board, about 474 GW at the 29 July Senate hearing (https://www.ercot.com/files/docs/2026/07/29/ERCOT-Senate-July-29-Panel-1-Assessing-The-Grid.pdf; Texas Tribune, 3 August 2026). Batch Zero verification, 10 December: 234 of 252 loads qualified, 155,555 MW of 166,798 MW (https://www.ercot.com/news/release/12102026-ercot-publishes-data).
- Part of the tool: search (series choice) and checks (a relevance check should refuse a series the tool itself labels "not loads" for a load niche).

**F2. Trend 1's headline contradicts its own Fact; trend 3's hides the collapse.** Should be mended (with F1, blocks).
- Words: "Median wait from request to operation for power plants lengthened" against "60.8 months, down 3.0% from 62.7 months in 2024".
- What is wrong: the latest move is a shortening. The arithmetic is right (60.82 / 62.71 = minus 3.0%; 60.82 / 46.06 = plus 32.0%), the headline is not. Trend 3 says "edged up" (plus 2.5% on 2024), but its own listed values show 2025's 549,988 MW is 36% below 2023's 861,011 MW; the title hides the largest change in the series.
- Part: writer; checks (title direction against the latest change and against the series peak).

**F3. The ERCOT large-load figure is stale, weakly sourced, conflicts with the report's own source, and appears twice.** Should be mended.
- Words: "As of 18 June 2026 the Electric Reliability Council of Texas reported 530 pending large-load requests totaling 420.5 GW." (in trend 3 and again under Timing).
- What is wrong: it comes from aixenergy.io (S218), not from ERCOT. The report's own S62, Utility Dive of the same day, is headed "Texas, facing 438 GW queue", and ERCOT's 1 to 2 June board update said about 438 GW: two figures for one thing. In a December report it is six months old; ERCOT told the Texas Senate about 474 GW on 29 July, and the 10 December verification gives 155,555 MW qualified. I found no ERCOT page with 530 requests or 420.5 GW.
- Part: search (take the publisher's own latest figure), checks (conflicting figures, staleness, repetition).

**F4. Twin lines in the timeline, and a Policy section that mostly repeats it.** Should be mended; a partner would wince.
- Twins (each pair is one event):
  - "2026-08-03: Texas Governor Greg Abbott announced a moratorium on approval of data centers until regulatory agencies audit ..." and "2026-08: Governor Greg Abbott directed the Public Utility Commission of Texas and ERCOT to complete a verification and audit ..." (one letter of 3 August, per Texas Tribune and TPR).
  - "2026-06-18: The Federal Energy Regulatory Commission issued show cause orders ..." and "2026-06: The Federal Energy Regulatory Commission found that major grid operators' rules for large load interconnections appeared to be inadequate." (the same six orders).
  - "2026-01: Vistra Corp. entered into 20-year power purchase agreements with Meta Platforms ..." and "2026-01: Meta unveiled nuclear power deals with Vistra, TerraPower and Oklo ..." (one announcement of 9 January).
  - "2026-09-21: ... the commission resumed reviewing datacenter permits on 17 November 2026." and "2026-11-17: Texas Commission on Environmental Quality resumed reviewing data center permits ...".
- Policy: seven of its ten lines repeat timeline lines nearly word for word, out of date order. "2026-11 Federal Energy Regulatory Commission: Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections" is a page title with no "why". The intro, "includes Section 2107 on datacenter power queue position, Section 2106 ... and Section 2110 ...", names sections without saying what any of them does, which is the one thing a principal needs from it. The DOE Speed to Power line omits its size (USD 1.9 billion federal, 31 projects, https://www.energy.gov/articles/energy-department-announces-speed-power-investments-across-26-states-lower-electricity).
- Part: checks (the twin-line merge missed all four pairs), writer (Policy).

**F5. Events a principal would expect are missing; a forecast stands in for one.** Should be mended.
- Alphabet agreed on 22 December 2025 to buy Intersect for USD 4.75 billion, explicitly to build generation beside its datacenters without waiting on utilities, first site co-located in Haskell County, Texas (https://www.axios.com/2025/12/22/google-alphabet-data-center-intersect-power-deal). It is inside the window and is the defining self-build deal of the behind-the-meter sub-segment.
- The PUCT adopted the SB 6 large-load interconnection standards rule in September 2026 (Utility Dive, 21 September 2026, https://utilitydive.com/news/texas-puc-adopts-data-center-interconnection-rules/830899): non-refundable fee dropped, flat USD 100,000 study fee, 24-month energization window. The tool found it (S229 is cited under Terms) but lists instead "2026-12: Public Utility Commission of Texas Staff will present a recommended adoption order ... at an open meeting in December 2026", a forecast taken from a 22 September filing receipt, not an event.
- Gas turbine slots: GE Vernova reports slot reservations running into 2030 and 2031 and about three-year lead times on heavy-duty turbines (https://www.power-eng.com/gas/turbines/data-centers-drive-record-surge-in-ge-vernova-power-equipment-orders-as-turbine-slots-tighten-through-2030/). This is the binding constraint of the onsite generation sub-segment; the equipment risk names transformers only.
- Part: search (Intersect, turbines), writer (PUCT rule found but not used).

**F6. Citation dumps and broken references.** Should be mended.
- Words: "Among the public money found are USD 26.5 billion in Department of Energy loan guarantees ... [S104, S105, S113, S114, S117, S137, S138, S21, S23, S24, S26, S40, S47, S51, S53, S90, S91, S94]".
- What is wrong: S105 is TAR's Series A, S21 Heron's Series B, S90 and S91 Emerald AI, S137 and S138 Giga Energy: none supports the sentence. The Companies intro cites 22 sources the same way. S47's link is cut off ("https://www.datacenterdynamics.com/en/news/or/"); S149's title is garbled ("~* TEX>~ PUBL~ 4 Filing Receipt ..."); S12 (Constellation's 4.4 GW PJM divestiture) is cited for the Calpine close; several titles are bare file names ("sec.gov: d20785d8k.htm").
- Part: checks (citation support, link validity, title cleaning).

**F7. The capital table drops rounds whose sources it cites.** Should be mended.
- Giga Energy, Series B, USD 465 million (USD 155 million equity led by CIV, USD 310 million debt), 9 December 2026 (https://blockspace.media/insight/giga-energy-series-b-financing/); S137 and S138 are cited, no row. Constellation's conditional DOE loan commitment of up to USD 5 billion, 27 October 2026 (https://www.constellationenergy.com/news/2026/10/constellation-secures-conditional-doe-loan-commitment-of-up-to-5-billion-to-expand-nuclear-output.html) is in the company row only. Giga's fit to the niche is arguable (modular datacenters and power equipment), but citing it and leaving it out is inconsistent.
- Part: writer.

**F8. Two definitions of the niche.** Should be mended.
- Words: "Time to power is the elapsed duration from site commitment to firm, energized electrical capacity ... It runs from grid interconnection approval through ..." and, under Terms, "Time to power: The end-to-end duration for a utility to plan, approve and deliver grid capacity to a new large load."
- What is wrong: the start point differs (site commitment, then interconnection approval) within one paragraph, and the Terms version is utility-only, excluding the onsite generation the report puts in scope. The definition rests on vendor marketing pages (Hanwha, Eaton, gr1d.us).
- Part: writer; search (sources).

**F9. Filler and thin cells.** Minor each; together they fail bar line 7.
- "Stage: not clear from the sources." (opens Timing and says nothing usable).
- "The companies are nuclear and other power producers (Constellation Energy and Vistra), onsite power suppliers ..." (restates the table below it).
- Risk row "Equipment lead times and financing of onsite power | Substation transformer lead times exceed 160 weeks. | (blank)": the title promises financing and the cell gives none, the "Not known" cell is empty, and 160 weeks is sourced to an Applied Digital 10-Q and americanbuildout.com.
- "Chip and semiconductor manufacturing funding: Federal chip-fab grants finance computing hardware ..." (no reader would think it in scope).
- "Among the public money found are" (stilted).
- Part: writer; checks (empty cell).

**F10. Article dates used as event dates.** Minor.
- Oregon "2026-10-14": the governor's letter is dated 9 October and was made public 13 October (https://www.opb.org/article/2026/10/13/oregon-data-centers-technology-amazon-tina-kotek/; Ballard Spahr alert).
- TCEQ "2026-11-17": it resumed on 16 November after a 13 November notice (https://www.scrippsnews.com/science-and-tech/artificial-intelligence/texas-regulators-are-resuming-environmental-permits-for-data-centers).
- Brookfield and Bloom "2026-07": announced 30 June 2026.
- Heron Power "2026-02-19": announced 18 February 2026 (GlobeNewswire, TechCrunch).
- Hinojosa "2026-11-04": election day was 3 November 2026; 4 November is the article's date (https://www.ksat.com/news/texas/2026/11/04/gina-hinojosa-won-the-governors-race-what-happens-to-texas-data-centers-now/).
- Part: search and writer (take the event's date, not the article's); checks.

**F11. Sources a careful investor would not lean on.** Should be mended where they carry a figure.
- Spencer Ogden, a recruitment firm's blog (S162), is cited for trend 1 and 2 Facts and carries the JLL claim second-hand; aixenergy.io (S218) carries the ERCOT queue; americanbuildout.com (S198), dcmap.us (S275), gr1d.us (S157); a Zacks "Bull of the Day" stock piece (S43) for Bloom's role; a Yahoo Finance video (S148) for the energization pause. No syndicated market-size mill.
- Part: search.

**F12. Borderline held-grid figure, for a ruling.** Minor.
- Words: "In Northern Virginia, the world's largest datacenter market, the wait for a grid connection rises to seven years, according to the 2026 JLL Global Data Center Outlook." Northern Virginia is PJM territory. It is JLL's estimate of a utility wait, not PJM data, so I read it as allowed, but the owner should rule. Not verified; carried only by the recruiter blog. The reference title "Constellation to Sell 4.4 GW of PJM Gas Power Assets" is the same kind of case.
- Part: checks.

**F13. Small wording faults.** Minor.
- Bloom: "raising its investment from USD 5 billion to USD 25 billion": it is a project-financing commitment for Bloom deployments, not an investment in Bloom (POWER, Data Center Knowledge).
- "Department of Energy Office of Energy Dominance": the office is the Office of Energy Dominance Financing.
- Applied Digital row omits that Base Electron is a related party: Applied Digital owned about 10% and it is owned and managed by Applied Digital officers and directors (10-Q, https://www.sec.gov/Archives/edgar/data/0001144879/000114487926000059/apld-20260831.htm).
- Vistra "supplies power to New Era Energy & Digital": the 20-year PPA of 21 September 2026 starts delivery in Q3 2027.
- Heron's lead given as "American Dynamism Fund" without naming Andreessen Horowitz.
- Double full stop around the closing quote mark after the Hinojosa quote ("at the table."."); "datacenter" and "data center" both used.
- Part: writer.

## Company and capital rows

Company rows:
- Constellation Energy, CEG, Public: right (Nasdaq; Calpine closed 7 January 2026; conditional DOE commitment of up to USD 5 billion, 27 October 2026; Amazon Calvert Cliffs 20-year PPA of 30 September 2026, 690 MW including a 190 MW uprate). Exchange from my knowledge, not re-read.
- Vistra, VST, Public: right (NYSE; Meta 20-year PPAs January 2026; Luminant PPA with New Era of 21 September 2026, delivery from Q3 2027).
- Bloom Energy, BE, Public: right (NYSE; Oracle up to 2.8 GW; Brookfield financing to USD 25 billion, 30 June 2026). NTT DATA not checked.
- Applied Digital, APLD, Public: right (Nasdaq; 10-Q: PPA with Base Electron on 4 October 2026 for about 1,200 MW of gas generation in Center, North Dakota, for Polaris Forge 3); related party not stated.
- Georgia Power and Alabama Power, Subsidiary: right (subsidiaries of Southern Co., NYSE: SO; DOE loan closed 25 February 2026, about USD 22.4 billion and 4.1 billion).
- GridCARE, Private, Series A USD 64 million, May 2026, Sutter Hill and John Doerr: right (Business Wire 14 May 2026 names both as leads).
- Emerald AI, Private, Series A USD 150 million, August 2026, co-led by Energize Capital and DCVC: right (25 August 2026, USD 1.05 billion valuation).
- ThinkLabs AI, Private, Series A USD 28 million, March 2026, led by Energy Impact Partners: right (GlobeNewswire 31 March 2026; GE Vernova spinout).
- TAR, Private, Series A USD 120 million, September 2026, Spark Capital: right (10 September 2026, about USD 1 billion post-money).
- VoltaGrid, Private, USD 1 billion, May 2026, Blackstone Tactical Opportunities and Halliburton: right (Blackstone release; 775 million primary, 225 million secondary; Propell acquisition).
- Heron Power, Private, Series B USD 140 million, February 2026, co-led by a16z American Dynamism and Breakthrough Energy Ventures: right (announced 18 February, not 19).

Capital rows:
- 2026-09-10 TAR, Series A, USD 120 million, Spark Capital: right.
- 2026-08-25 Emerald AI, Series A, USD 150 million, Energize Capital and DCVC: right.
- 2026-05-14 GridCARE, Series A, USD 64 million, Sutter Hill and John Doerr: right.
- 2026-05-12 VoltaGrid, USD 1 billion, Blackstone Tactical Opportunities and Halliburton: right (month and terms; coverage dates it 11 to 12 May).
- 2026-03-31 ThinkLabs AI, Series A, USD 28 million, Energy Impact Partners: right.
- 2026-02-19 Heron Power, Series B, USD 140 million: right, but the date is 18 February.
- 2026-02 Georgia Power and Alabama Power, USD 26.5 billion DOE loan: right (closed 25 February 2026, https://www.energy.gov/edf/southern-company); office name shortened.

Timeline lines not re-checked here: Hut 8 and Fluidstack (December 2025), Bloomberg's 5.99 GW under construction, PJM's 29 July filing, FERC's 16 April order, Microsoft Pecos date. Checked and right: ERCOT 10 December verification, BAAJA signed 3 December (public law number not confirmed), Hinojosa's win and her moratorium pledge (date one day late, F10), five operators' filings on 13 and 16 November, FERC's six show cause orders of 18 June, Abbott's 3 August letter and September TCEQ halt, Denton's 90-day moratorium of 1 December, Virginia SCC order of early August, Meta and Entergy's seven plants of 27 March, DOE Speed to Power of 24 September, Constellation and Calpine of 7 January.

## What a principal would still want

- An on-niche measure of the wait itself, charted from real series: ERCOT's large-load queue over time, request-to-energization times, transformer and turbine lead times.
- What BAAJA Section 2107 actually does to queue position, and how much load is held behind the Texas energization pause (155.6 GW qualified on 10 December).
- The self-build side with its makers and costs: turbine and engine suppliers (GE Vernova, Siemens Energy, Caterpillar), and hyperscaler power deals (Alphabet and Intersect, Chevron and Microsoft).

## What is strong (keep it through the mend)

- Every company and capital row is right, with status, amount, month and lead; private and public are kept apart, and no listed company is given a round.
- The last-twelve-months list is current to the day (10 December ERCOT verification, 3 December BAAJA, 1 December Denton) and the three open questions are specific, dated and checkable.
- The voice is neutral throughout, each trend's arithmetic equals its listed values exactly, and each chart label says honestly what it measures.
