# Verdict b: tc_t4b.md, "Time to connect new power plants to the grid"

**NOT YET. Score 5 out of 10.**

How it was checked: web search was refused (shared allowance spent), so I opened pages directly on 21 December 2026: company newsrooms, the Berkeley Lab slides, the enrolled bill, FERC, PJM, SPP, ERCOT and DOE documents, and Utility Dive. A later round that a company does not list in its own newsroom could have escaped me. The score is not lowered for that.

The dates and amounts are unusually clean. It fails on three things a principal would catch: a Berkeley Lab sentence quoted for the wrong interval, a headline "eased" trend whose sample changed under it, and the omission of the one section of the new law that matters most to a third of the companies listed.

## The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Request to operation, with clear exclusions. But GridCARE, a datacenter connection company, leads the Capital section although datacenter connection is ruled out of scope. |
| 2. Trends: real number, series, source | Fail | All four series are real, on the niche, and every figure equals the values listed. Trend 3 quotes a sentence about a different interval. Trends 1 to 3 hide that the grids in the sample change from year to year. |
| 3. Companies and rounds | Pass, with gaps | No status or round found wrong. TS Conductor's best-known backers are missing, and GridUnity is absent. |
| 4. Last twelve months | Fail | The events given are real and rightly dated. Missing: the grid-enhancing technology mandate in the December law, FERC's approval of MISO's queue plan (20 November 2026), and PJM's 16 November 2026 filing to put loads and generators in one yearly queue. |
| 5. Open questions | Pass | Specific and mostly the real ones. One rests on a doubtful statement about SPP's rate. |
| 6. Neutral | Pass | No winner picked, nothing recommended. |
| 7. Forbidden items | Pass, two weak sentences | No projection drawn as data, no report mill, no pitchbook.com, no battery or storage trend, no held-grid price or figure. Filler quoted in fault 9. |

## Faults, most serious first

### 1. A quotation attached to the wrong measure (blocks showing)
- Words, Trend 3: "A cited page (eta-publications.lbl.gov) writes: 'The median duration for projects 20 MW or ... larger hovers around 30 months across the four larger project groups analyzed .'"
- Wrong: Trend 3 is agreement to operation. In the slides that sentence stands on the page about **request to agreement**, by project size, for agreements signed since 2010. It seems to confirm the 30.8 months only because the two numbers are close.
- True: https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf, slide 46, "step change in IR to IA duration between small and large generator interconnection procedures".
- It also reads as machine output: "A cited page (host name) writes", a stray ellipsis, a space before the full stop.
- Part at fault: checks (a quotation matched on number and words, not on the interval measured), then writer.

### 2. "Eased" and "slightly below its longest" may be a change of sample, and the report does not say so (blocks showing)
- Words: Trend 3 title "Projects' wait from agreement to operation eased from its longest"; Trend 1 "1.9 months less than in 2024".
- True, from the sample tables in the same slides:
  - Agreement to operation: MISO goes from 36 projects in 2024 to **0** in 2025, SPP from 27 to 50. The 2025 sample is about 142 projects, and Berkeley Lab writes "Limited data were available".
  - Request to operation: MISO from 45 to **0**, SPP from 56 to 139, ERCOT from 95 to 74.
  - Request to agreement: PJM has **0** projects in 2023, 2024 and 2025, so "the longest measured" leaves out the largest US grid.
- Berkeley Lab itself says the request to operation median "declined slightly", so the figures are right. But a 2 to 3 month fall while one large grid leaves the sample is not evidence of easing, and an investor would be embarrassed to repeat it.
- The report carries a sample caveat only on Trend 2 (ERCOT's share), and not the PJM gap.
- Part at fault: writer (it had the page), and checks (no test for a sample that changes under a year on year claim).

### 3. The law's mandate for grid-enhancing technology is missing (blocks showing)
- The report describes sections 2106, 2110 and 2111 of the December 2026 law and skips **section 2109**, "Grid-enhancing advanced transmission technologies", which sits directly before 2110 in the bill it cites (S7).
- True (https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm): public utilities must evaluate dynamic line rating, advanced power flow control, topology optimization and high-performance conductors, and use them in covered projects when benefits exceed costs. Their costs are presumed prudent. FERC must issue the order or rule within one year and set a penalty, including a lower return on equity, for not deploying.
- This is the demand driver for LineVision, Heimdall Power, Smart Wires and TS Conductor, a whole sub-segment here. Section 2102 (reconductoring in existing rights-of-way, with a categorical exclusion) is also unmentioned.
- For a venture reader this is the most valuable policy fact in the niche.
- Part at fault: search (the bill was mined for "interconnection" only), and checks (no test that each sub-segment has its policy covered).

### 4. Two large queue events of the last two months are missing (should be mended)
- 20 November 2026: FERC approved MISO's plan to speed its 2022 study cycle, with one restudy only and a changed penalty-free exit. https://www.utilitydive.com/news/ferc-miso-interconnection-queue-study/875449/
- 16 November 2026: PJM, answering a June FERC order, proposed one annual queue for large loads and generators together. An opponent's article says the first cycle would not finish until 2029. https://www.utilitydive.com/news/the-mid-atlantic-needs-energy-solutions-pjms-proposed-mega-queue-would-in/875835/
- The report cites the June 2026 FERC orders themselves (S44, S68) but only as a source for older facts. It never says what they are: proceedings on large load connection that led to the PJM filing. Its Risk 5, on loads competing with plants, uses Texas only.
- The pending court challenge to the MISO and SPP fast tracks is also missing. It is in the cited Utility Dive article (S53).
- Part at fault: search.

### 5. The Capital section leads with a company outside the scope (should be mended)
- Words: "The largest equity round below with its amount stated is GridCARE's: Series A, USD 64 million in May 2026." Scope: "Out of scope: Connection of datacenters and other large loads".
- GridCARE's own announcement (S43) speaks of "power acceleration" for AI factories. The report's own row says "for new datacenters". The biggest equity figure is therefore not money for this niche.
- Its company row is also the longest in the table, mostly the company's pitch. Stanford University is a named investor, which a Stanford committee will notice.
- Part at fault: checks (scope test on capital and company rows), writer.

### 6. Two statements about 2008 that clash (should be mended)
- Trend 3: "The series drawn has no value for 2008 or 2009." Timing: "a median of 31 months from agreement to operation, against 21 months in 2008, Berkeley Lab found."
- Berkeley Lab does print 21 months for 2008, but the chart shows 20.76 for 2007 and nothing for 2008. The reader is left with a source and a chart that disagree and no explanation.
- Part at fault: checks (one figure against another inside the report).

### 7. SPP's rate (should be mended)
- Words, open question 3: "the Southwest Power Pool's standard rate for upgrades has applied only since March 2026."
- SPP's release (S48) says the process is effective 1 March 2026, but that the first rate would be published "this fall". The process has applied since March; a rate did not yet exist then.
- Part at fault: writer.

### 8. The new law is told again and again (should be mended)
- Section 2106 (planned locations, fixed fee per megawatt, single decision point, 18 months) appears in the Policy opening, twice under the same date in the last twelve months, in a risk, in an open question and in Timing. The two "2026-12-03" entries repeat each other almost line for line.
- The room would have held section 2109, MISO and PJM.
- Part at fault: checks (repetition across sections).

### 9. Filler and entries in the wrong place (minor)
- "Stage: its parts stand at different stages." Says nothing.
- "2026-06: Larger plants wait longer: among US projects that began operating since 2010 ..." is a finding about fifteen years, not a change of the last twelve months.
- "Berkeley Lab found" closes four bullets in a row.
- The operators' description "Grid operator that studies ..." is repeated in five rows, and "no round applies (a nonprofit)" is a column with nothing in it for them.
- Part at fault: writer.

### 10. Two totals for 2025 requests (minor)
- Trend 4 gives 549,988 MW; Timing gives "About 600 GW". The 50 GW of estimated storage is explained only in Timing. A line in Trend 4 would do.
- Part at fault: writer.

### 11. AEP Texas's 41 GW (minor)
- Words: "with agreements signed for up to 41 GW by 2030". AEP says "letters of agreement ... supporting up to 41 gigawatts of **potential** new load additions". The report's wording is firmer than the source.
- Part at fault: writer.

### 12. Every trend is one publisher and one annual report (minor as a fault, large as a limit)
- All four charts are Berkeley Lab and end in 2025. Nothing charts upgrade cost, fast-track volumes or the use of grid equipment. The slides also hold fast-track capacity by operator, but those are held grids, so words would need care.
- Part at fault: search.

## Capital rows

| Row | Mark |
|---|---|
| Grid United, 17 Nov 2026, up to USD 2.8 billion, conditional | Right (energy.gov). Grid United has no company row. |
| LineVision, 17 Sep 2026, Series D, up to USD 37.5 million | Right (linevisioninc.com) |
| AEP Texas, 8 Jul 2026, up to USD 3.26 billion | Right (aep.com, energy.gov) |
| Piq Energy, 8 Jul 2026, seed, USD 5 million, Active Impact lead | Right (piqenergy.com for amount and date, CLAI Ventures for the lead) |
| PowerGEM, 14 May 2026, General Atlantic BeyondNetZero | Right (ta.com) |
| Telos Energy, bought by PowerGEM | Right as announced 14 May 2026; the release says "recent acquisition", so the closing day is not given |
| GridCARE, May 2026, USD 64 million Series A | Right; the title of the cited page says led by Sutter Hill **and John Doerr**, its text names Sutter Hill as lead. Out of scope, see fault 5. |
| ThinkLabs AI, 31 Mar 2026, USD 28 million Series A | Right (thinklabs.ai) |

## Company rows

| Company | Mark |
|---|---|
| PJM | Right: first cycle and tool evaluation match its release |
| MISO | Could not verify independently (its site is not to be requested); consistent with FERC's documents |
| SPP | Right on approval date; see fault 7 on the rate |
| ERCOT | Right: the 1 MW threshold is in its filing with the Texas commission |
| CAISO | Right: 301 active projects, in its FERC filing of 5 June 2026 |
| Tapestry | Right: "Google X's moonshot", "Google's Tapestry" in PJM's release |
| AEP Texas | Right: subsidiary of American Electric Power (Nasdaq: AEP). The parent's listing could be stated. |
| Pattern Energy | Right: private, owners as stated since 9 June 2025 |
| Avangrid | Right: wholly Iberdrola's since 23 December 2024; line in operation 16 January 2026 |
| Pearl Street Technologies | Right: part of Enverus |
| Enverus | Right: "a Blackstone company" (release of 4 March 2026) |
| Siemens AG | Right: Xetra, SIE |
| GE Vernova | Right: NYSE, GEV (the exchange is not named in the row, while Siemens' is) |
| PowerGEM | Right |
| ThinkLabs AI | Right; could say it came out of GE Vernova, also listed here (Forbes headline on its news page) |
| Piq Energy | Right; the row leaves out that Active Impact led |
| Nira Energy | Right: May 2025, Energize Capital, amount not disclosed |
| Paces | Right: Series A, USD 11 million, July 2024; no later round on its news page |
| GridCARE | Right on round; outside the scope |
| Electric Power Engineers | Right: Berkshire Partners, 7 January 2025 |
| GridStrong | Right: seed, USD 10 million, 17 September 2025 |
| LineVision | Right |
| Heimdall Power | Right: Series B, USD 25 million, July 2024; no later round on its page |
| Smart Wires | Right: USD 65 million, 29 January 2025; its later press list would not load |
| TS Conductor | Round right, row thin. Its own news page lists Breakthrough Energy Ventures and a NextEra Energy subsidiary beside National Grid Partners in 2021, and Axios calling the 2024 round a Series B. The row names only National Grid Partners and "funding round", and misses the USD 134 million South Carolina plant opened in May 2026. |
| Splight | Right: SAFE, USD 12.4 million, 26 August 2025 |

Missing and obvious: **GridUnity**, whose product is the interconnection life cycle for grid operators, utilities and developers (gridunity.com). Advanced conductor maker CTC Global is a lesser gap.

## What a principal would still want

1. Who must buy, and by when: section 2109's one-year rule and penalty, set against the four equipment companies.
2. What a delay or an upgrade costs a developer. There is no figure for upgrade cost per project or per kW anywhere, though cost is why projects withdraw.
3. How the software companies differ: who sells to operators, who to developers, who has a contract with which operator.

## What is strong, and should not be broken

1. Rounds, dates, amounts and owners: every one I could open was right, including hard ones (Pattern's owners, conditional against closed federal loans, eight approved AEP projects).
2. The split of the wait into request to agreement (45 months) and agreement to operation (31 months), with the point that faster studies do not touch the second. That is the real insight here.
3. Risks each have a "not known" column that says something specific, and policy entries link to the primary document.
