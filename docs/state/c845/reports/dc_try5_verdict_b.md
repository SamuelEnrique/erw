# Verdict b: datacenter time to power (run 20261210T214840Z-9503d0), read 10 December 2026

NOT YET. Score 4 out of 10 for "I would forward this to a partner".

How this was checked. The session's web search budget ran out after five searches (GridCARE, ThinkLabs, Prometheus Hyperscale, TAR, Emerald AI). Everything after that was checked by opening pages directly: the report's own cited pages and pages the five searches had found, about thirty page reads. Pages that refused the reader: datacenterdynamics.com (every DCD page, 403), ferc.gov (403), emp.lbl.gov (403), ercot.com (no answer), investors.nrg.com (403). What I could not verify today is marked "could not verify" below; where I rely on memory I say so.

## 1. The seven bar lines

| # | Bar line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | pass (narrow) | Time to power, three sub-segments, a sourced large-load threshold; but the definition is "a utility" delivering "grid capacity" while the scope then includes on-site power, and two out-of-scope lines are padding. |
| 2 | Every trend: real number, chart from a real series, source | fail | Two of four trends have no chart; the two charts are two near-identical measures of one ERCOT table, both stopping on 19 June 2026; Trend 1's title and "highest value" sentence are wrong against the page the Fact cites; Trend 3 is a neighbouring subject from an unsigned Substack. |
| 3 | Companies right, true status, latest round | fail | TAR's latest round is wrong (a USD 120 million Series A of September 2026 exists); the Prometheus Hyperscale row calls a 95-investor Form D placement an "Early stage VC" round led by In-Q-Tel with no primary source; Emerald AI's USD 150 million Series A, in the report's own references, has no row. |
| 4 | What changed in the last twelve months | fail | The events listed are real and mostly dated right, but the list leaves Texas environmental permits stopped (they resumed about 13 November), omits the governor's defeat on 3 November and the two largest venture rounds of the year, and says five grid operators answered FERC when six did. |
| 5 | Open questions named | pass | Six questions, five of them specific and dated (Batch Zero, the BAAJA rule, the show cause responses, fuel cell speed, capacity on schedule). The largest one is missing (see fault 5). |
| 6 | Neutral | pass | States and compares; no winner picked, nothing recommended. |
| 7 | None of the forbidden things | fail | A trend title about storage; filler sentences; a round label and investor that trace to a roundup built on PitchBook and Crunchbase. No report mill, no pitchbook.com link, no held-grid price found. |

## 2. Faults, most serious first

### F1. TAR's latest round is wrong, and the round is missing from Capital (blocks showing)
Report: "TAR | | Private | On-site power infrastructure developer | ... | Seed, USD 27 million | | S147" (no date, no lead, no row in the Capital table, no line in the last twelve months).
True: TAR (Austin, Texas) announced a USD 120 million Series A led by Spark Capital, which put in USD 100 million (Latitude Media, 14 September 2026, https://www.latitudemedia.com/news/tar-aims-to-build-off-grid-power-for-data-centers-in-just-six-months/). The USD 27 million seed was announced on 15 June 2026 (search results across several outlets; DCD's page, the report's S147, refused my reader). Other coverage puts the Series A at about a USD 1 billion valuation (not confirmed on a page I could open).
So the "latest round" is one round behind, the seed has no month, and neither round is in Capital or in the timeline.
Part at fault: search (the capital search stopped at the seed article), and checks (a "Latest round" with no date and no investor should not pass; a private company with a round should have a Capital row).

### F2. Emerald AI is in the references and nowhere in the report (blocks showing)
Report: the Companies sentence cites S162, S183 and S196; S183 and S196 are both titled "Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers"; S162 is Fortune's "Emerald AI and Nvidia aim to offer a fast pass for data center grid connects". Emerald AI has no company row, no Capital row and no timeline line. S162 is instead listed as a source on the ThinkLabs row.
True: Emerald AI raised a USD 150 million Series A at a USD 1.05 billion valuation, announced 25 August 2026, co-led by Energize Capital and DCVC, with NVIDIA, Siemens, RWE and In-Q-Tel named as backers (SiliconANGLE 25 August 2026; Cooley and Gunderson client notes of the same date; The Next Web). It sells exactly this niche: flexible datacenter load as a faster route to a grid connection.
Effect: the Capital table shows three rounds (about USD 122 million together) and misses the two largest venture rounds of the year in the niche (USD 150 million and USD 120 million). For a venture reader this is the table that matters most.
Part at fault: writer and checks (search found the sources; the assembly dropped the company; no check asks "is every company named in a cited funding headline either a row or explained").

### F3. Prometheus Hyperscale: a Form D placement dressed as a venture round led by In-Q-Tel (blocks showing)
Report: "2026-09 | Prometheus Hyperscale | Early stage VC, exempt private placement | 30,336,526 USD | In-Q-Tel | S176, S214, S174", and in the timeline "Prometheus Hyperscale: Early stage VC, exempt private placement, USD 30,336,526, led by In-Q-Tel."
True: the Form D (read at https://formds.com/issuers/prometheus-hyperscale) was filed 9 September 2026: USD 30,336,526 of equity sold out of a USD 34.8 million offering, first sale 30 June 2026, 95 investors, no investor named, related persons Marc Chennault, Bernard Looney, Trevor Neilson, Trenton Thornock, Matthew Wiener. The amount is right. "Early stage VC" and "In-Q-Tel" come only from S214, Castle Placement's monthly roundup, which says its information is "derived from a variety of sources including Bloomberg, Company Websites, Crunchbase, PitchBook and other news outlets" and does not warrant it. No press release, no In-Q-Tel announcement, nothing on the company's own page I read. Ninety-five investors in an exempt placement is not a venture round "led by" one firm, and "led by" is the report's own word: even S214 only says "from In-Q-Tel". In-Q-Tel is a confirmed backer of Emerald AI (F2), so a mix-up upstream is possible; I could not settle it.
Also: the date "2026-09" is the filing month; the first sale was 30 June 2026. S174 is a dealroom database page and S176 is a third-party mirror of the filing, not sec.gov.
Part at fault: checks (an investor named only by an aggregator that credits PitchBook and Crunchbase must not be printed as lead; "led by" must be in a source), and search (use the SEC filing itself).

### F4. Trend 1 is out of date against the page its own Fact cites (blocks showing)
Report: title "ERCOT's approved large loads' own monthly peaks added together rose in the report of 19 June 2026"; Fact "... was 3,900 MW on 19 June 2026 ... It is 7% below its highest value, 4,185 MW on 19 November 2025. [S154, E1]"; values end "2026-05-21: 3900; 2026-06-19: 3900".
Wrong in three ways.
(a) The value did not rise in the report of 19 June: it is 3,900, the same as 21 May, and below November 2025. What rose is the 13-month comparison with May 2025.
(b) S154 itself (https://www.aixenergy.io/ercot-large-load-interconnection-queue/, read today) says "ERCOT observed a non-simultaneous monthly peak of 5,115 MW in October", defined the same way ("sums each load's own monthly maximum"), from ERCOT's Monthly Operational Overview for October 2026. So the series' highest value is no longer 4,185 MW, and a report built on 10 December presents a June figure as the current state.
(c) Both charted series stop on 19 June 2026, before every large event the report describes (the 3 August freeze, the Batch Zero pause). A reader cannot see from the charts whether the freeze changed anything.
The arithmetic on the listed values is right (12%, 7%, 7%, 4%).
Part at fault: checks (a "highest value" sentence on a series whose last point is nearly six months old needs a staleness guard; a title's verb must hold for the named date), and the series refresh behind the tool.

### F5. Texas is left in the wrong state, and the fact that most decides it is absent (blocks showing)
Report: Policy and timeline: "Texas Governor Greg Abbott ordered the Texas Commission on Environmental Quality on 21 September 2026 to stop issuing new datacenter permits." Risks: "Texas froze new grid approvals on 3 August 2026 ... Not known: ... when interconnection approvals resume." Nothing later for Texas, although S71, "Texas officials resume environmental permits for data centers", is cited on the Risks row.
True (Texas Tribune, 17 November 2026, the report's own S71): the commission "has resumed its normal permit review process" after notice from the governor's office on the Friday before (13 November); on 5 November ERCOT reported replies from 93% of 465 projects; "in a staggering upset on Nov. 3, Abbott lost his reelection to Democrat Gina Hinojosa", "who on the campaign trail vowed to keep data center approvals paused until legislators pass new state laws"; ERCOT reports its full findings to the commission on 10 December and the open meeting is 17 December.
So the reader is told permits are stopped when they resumed four weeks ago, and is not told that the governor who ordered the freeze lost, nor that his successor has promised to keep it until new law. That is the first thing a partner would ask about Texas.
One more thing the report misses for this niche: the 3 August article (S59) says the directive "pauses the approval of new data centers seeking connection to the ERCOT grid" and that datacenters with on-site generation can bypass it. The Policy bullet calls it "a moratorium on approval of data centers", the Risks row "froze new grid approvals": two descriptions of one thing, and the on-site exemption, which is the report's own second sub-segment, is not drawn.
Part at fault: writer (it held S71 and did not use it), checks (a "pause" event needs a look for its end; a source titled "resume" cited beside a sentence that says "stop"), search (the election result).

### F6. Trend 4 understates the Texas queue against the report's own sources (should be mended, close to blocking)
Report: title "Pending large-load requests in ERCOT are on the scale of its peak load"; Fact "In ERCOT, 198 GW of large load applied for interconnection in the first quarter of 2026, with 86 GW of new load requests under review. [S85]"; no chart.
True: S85 is a vendor blog (Ascend Analytics, 5 May 2026); it says the 86 GW, not the 198 GW, is "roughly equal to the current size of ERCOT's peak load". ERCOT's own count was more than 438 GW in June (Utility Dive, 22 June 2026, the report's S34, whose title says "facing 438 GW queue") and over 474 GW across more than 1,800 projects, "more than five times the grid's record peak demand", on 3 August (Texas Tribune, the report's S59). S154 gives 530 pending requests totalling 420.5 GW and 80 approved totalling 37.1 GW as of 18 June, and 9,456 MW approved to energize as of October.
So the title is wrong for the figure the Fact leads with, the figure is seven months old and from a vendor, and the reference list carries a different number for the same thing in a headline. The striking true comparison (about 9.5 GW approved to energize, about 5 GW observed, against 420 to 474 GW asked for) is available in cited pages and not made.
Part at fault: search (take the operator's figure, the latest), writer (title), checks (two figures for one quantity across the file).

### F7. Trend 3 is not this niche, is about storage, and rests on an unsigned Substack (should be mended)
Report: "### 3. Generation and storage seeking a grid connection remains large. Fact: Lawrence Berkeley National Laboratory's Queued Up 2026 Edition, with data through the end of 2025, counts about 2,060 gigawatts of generation and storage actively seeking interconnection. [S134]. Chart: none".
Wrong: the generator queue is the supply side, a neighbouring subject to large-load time to power; the title names storage (bar line 7); S134 is a Substack post of 30 July 2026 with no named author, quoted nearly word for word, not the laboratory; there is no chart; "remains large" says nothing. From memory the previous edition counted about 2,300 GW at the end of 2024, so the real news in the figure would be a fall, which the title hides. I could not open emp.lbl.gov to confirm the 2026 figure.
Part at fault: search (primary source), checks (storage in a title; a trend with no series should be dropped, not printed with "Chart: none").

### F8. Bar line 2 as a whole: half the trends have no chart, the other half are one table twice (should be mended)
Report: Trends 3 and 4 each carry "Chart: none (No real series that measures this trend was found in the warehouse or at the EIA, so it is not drawn.)". Trends 1 and 2 are "observed_nonsimultaneous_peak_mw" and "observed_simultaneous_peak_mw" of the same table, the same twelve dates, within a few hundred MW of each other.
A partner sees one idea charted twice and two bare numbers. The printed apology is machine talk a partner would wince at.
Part at fault: writer and checks (two series of one table that move together are one trend; a trend without a series is not a trend under the bar).

### F9. "Five grid operators" is stale: all six filed (should be mended)
Report, three times (Risks, open questions, timeline): "Five grid operators filed proposals on 13 and 16 November 2026".
True: ISO New England filed 13 November; CAISO, MISO, NYISO and PJM filed 16 November; SPP filed 20 November under a later deadline (POWER, 19 November 2026, updated 23 November, the report's own S70). The report also never says the answers were first due 17 August and were extended (Orrick, the report's S165).
Part at fault: search or cache (S70 was read before its update), checks (six ordered, five answered, with no word on the sixth).

### F10. A dangling "withdrawn fuel-cell redesign" (should be mended)
Report, Risks, "Not known": "Whether the withdrawn fuel-cell redesign has been refiled and approved."
Nothing in the report introduces a redesign or a withdrawal. S81 (read) says nothing of one; S80 and S99 as far as I could read do not either. The reader cannot tell which project is meant.
Part at fault: writer (a "Not known" that refers to something the "How" cell never states), checks.

### F11. Fuel cells: "about 90 days" stated flat in the scope, 16 to 18 months in the Risks (should be mended)
Report, sub-segments: "time to power runs about 90 days for fuel cells to 36-84 months for heavy-duty turbines or a transmission-level grid connection. [S80, S97]". Risks: "Bloom Energy fuel cells were marketed with 90-day deployment, but 50+ MW installations now take 16-18 months by current industry estimates."
Two figures for one thing; the open question admits it, the scope does not. S81 (a Substack by Christopher Johnson, 3 February 2026) credits the 16 to 18 months to a CPS Energy speaker and adds that 90 days "was never realistic at scale". The range in the scope also runs from fuel cells to "a transmission-level grid connection", which is not behind-the-meter generation at all.
Part at fault: writer (the scope should carry the range with both ends attributed), checks (two figures for one quantity).

### F12. Company rows that say nothing, wrong sources on rows, stray references (should be mended)
- "Georgia Power and Alabama Power | | Subsidiary | Utilities | Subsidiaries of Southern Co. | [no funding round in a cited source] | 2026-02-26": the role cell restates the status and gives no role in the niche; two companies in one row; a funding-round note on regulated utility subsidiaries is noise.
- Tapestry's only source is S160, "GridCARE raises $13.5m to reduce grid connection timelines for data centers".
- ThinkLabs's sources include S162 (a Fortune article on Emerald AI) and S3 (pv magazine on solar PPAs).
- Bloom Energy's row states the USD 25 billion expansion but cites S123, the USD 5 billion article.
- The Companies sentence carries 34 citations in one bracket, sorted as text ("S10, S100, S106 ... S3, S39 ... S96"), among them S277, "Tesla Stock Chart , NASDAQ:TSLA Stock Price , TradingView", and S143, "Battery Energy Storage: The Companies Behind AI Data Center Power". Tesla is not in the table.
- Applied Digital and Base Electron carry a whole risk row and an open question, and S108 and S117 are cited in the Companies sentence, yet Applied Digital (Nasdaq: APLD) has no company row.
- Public rows leave "Latest round" empty while subsidiaries get "[no funding round in a cited source]"; TAR and Caterpillar have no "As of".
Part at fault: writer (row assembly, source attachment), checks (a role cell must say what the company does in the niche; a reference must support a sentence).

### F13. Policy section pads and repeats (should be mended)
- The 18 June FERC orders are told three times in Policy (the opening paragraph; "2026-06-18 Federal Energy Regulatory Commission: ... issued show cause orders ..."; "2026-06 Federal Energy Regulatory Commission: ... found that major grid operators' rules for large load interconnections appeared to be inadequate."), and the last two again as separate lines in the timeline. The "2026-06" line is the same orders of 18 June (Utility Dive, 22 June 2026).
- "2026-11-16 Federal Energy Regulatory Commission: Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections" is a page title with no statement of what happened.
- "2026-12-03 Bipartisan American Affordability and Jobs Act of 2026: The Bipartisan American Affordability and Jobs Act of 2026 was signed on 3 December 2026 as Public Law 119-155." names the Act twice and says nothing of what it does; the content (a proposed datacenter transmission pricing rule within 90 days, a final rule a year later, a ratepayer floor, state powers, a consolidated interconnection and planning process) is in the cited pages and only partly in Risks.
- The DOE item of 24 September is a USD 1.9 billion grid grant round for 31 transmission and grid projects (energy.gov); its "why" ("connecting new electricity supply faster") stretches it toward the niche.
- The bullets are in no order (18 June, 24 September, 3 December, 16 November, 14 October, 21 September, 3 August, July, 18 June, June).
The section helps where it dates things; as written about a third of it is repetition.
Part at fault: writer (de-duplication across sources of one event, ordering), checks (a bullet whose text is only a headline).

### F14. Filler and machine-made lines (bar line 7; minor to should be mended)
Quoted:
- "Generation and storage seeking a grid connection remains large"
- "Subsidiaries of Southern Co."
- "Pauses lengthen the time from site to energized load."
- "Co-location: Building a power plant next to a datacenter." (the sub-segment three lines above already says "A power plant built next to a datacenter")
- "Time to power: The end-to-end duration for a utility to plan, approve and deliver grid capacity to a new large load." (the Definition, said again)
- "why: Texas regulator approves an ERCOT procedure for handling grid connection requests from data centers and other large loads." (restates its own title)
- "Funding for semiconductor fabs under the CHIPS Act: It supports chip manufacturing, not the delivery of electric capacity to a datacenter." (nobody would have put it in scope)
- "Chart: none (No real series that measures this trend was found in the warehouse or at the EIA, so it is not drawn.)" (twice)
- "Stage: being installed." (a duration is not installed; the label means nothing here)
- "ERCOT's approved large loads' own monthly peaks added together rose in the report of 19 June 2026" (stilted, and wrong, F4)
- Risk title "Gas supply and financing contingencies for on-site power": the row says nothing about gas supply, and omits that the plant's builder targets operation in 2030 (S127), which is the time-to-power fact of that deal.
Part at fault: writer.

### F15. Sources a careful investor would not trust (should be mended)
Carrying facts in the text: an unsigned Substack for the LBNL figure (S134) and for an ERCOT fact (S156); a Substack for the fuel cell timing (S81); gr1d.us (S80); abacusnews.com and coradvisors.net for the "50% to 60%" and "30-50%" estimates in the first open question (S109, S151); savrn.com (S113); megawatthorizon.com (S101); theboldnews.com (S99, a general news index); transurfing-volatility.com (S96, on the Caterpillar row); insidedeeptech.com (S144); reslink.org (S130); inkfreenews.com (S139); technotrenz.com (S211); castleplacement.com, dealroom and app.edgar.tools for a capital row (F3). The niche's Definition rests on two vendors' marketing pages (Eaton S131, Hanwha Data Centers S75). The good sources are there too (FERC, the Texas commission, energy.gov, SEC filings, company releases, Utility Dive, POWER, the Texas Tribune, Latitude Media) and should carry the facts.
Part at fault: search (ranking of sources), checks (a domain floor for a figure in a Fact, a Risk or a question).

### F16. Smaller points (minor)
- GridCARE: the company's release is dated 14 May 2026 (Business Wire); the report's date is 15 May. Bloomberg and others say Sutter Hill led with John Doerr taking part; the company says both led. The report follows the company. Acceptable.
- Constellation is called "Nuclear power producer"; its own page gives 55 GW across nuclear, gas and other plants after Calpine. Not wrong, but thin.
- "Large load" as FERC proposed it (50 MW, 69 kV, no co-location) is right (Orrick), but the report does not say that ERCOT's Batch Zero uses 75 MW (Utility Dive), so two thresholds are in play and only one is given.
- The timeline carries the same FERC event twice and prints the capital rows in a different form from the Capital table ("from ... (leads)" against "led by").

## 3. Company and capital rows

Capital
- Prometheus Hyperscale, 2026-09, "Early stage VC, exempt private placement", USD 30,336,526, In-Q-Tel: wrong as labelled. Amount right (Form D filed 9 September 2026, first sale 30 June 2026, 95 investors, USD 34.8 million offering). Round name and investor unsupported by any primary source (F3).
- GridCARE, 2026-05-15, Series A, USD 64 million, Sutter Hill Ventures and John Doerr: right (Business Wire 14 May 2026; SiliconANGLE 15 May 2026; total raised USD 77.5 million per Bloomberg).
- ThinkLabs, 2026-03-31, Series A, USD 28 million, Energy Impact Partners: right (GlobeNewswire, 31 March 2026; NVentures and Edison International took part).
- Missing: Emerald AI, Series A, USD 150 million, 25 August 2026, Energize Capital and DCVC; TAR, seed USD 27 million, 15 June 2026, and Series A USD 120 million, 14 September 2026, Spark Capital.

Companies
- GridCARE, private, Series A USD 64 million May 2026: right.
- ThinkLabs, private, Series A USD 28 million March 2026: right.
- Prometheus Hyperscale, private: status right; round wrong as labelled (F3). Its Conduit Power partnership is of 3 September 2025 and names Texas only (company page); S248 says it left the Casper, Wyoming project, so "campuses in Wyoming and Texas" is could not verify.
- Tapestry, "Subsidiary", Google X project: right (x.company: "X, a division of Google LLC"; PJM listed as partner). No round: right. Wrong source on the row.
- TAR, private, "Seed, USD 27 million": wrong. Latest round is the USD 120 million Series A led by Spark Capital, September 2026 (F1).
- Constellation Energy, CEG, public: right (Nasdaq: CEG; conditional DOE commitment of up to USD 5 billion for nuclear uprates, 27 October 2026, company page). Amazon at Calvert Cliffs and Google 3.6 GW: could not verify (not opened; DCD refused).
- Vistra, VST, public: status right (NYSE). Meta 20-year agreements: right from memory (January 2026), not re-read. New Era agreement through Luminant: could not verify (DCD refused).
- Talen Energy, TLN, public: right from memory (Nasdaq; Amazon, up to 1,920 MW through 2042, announced June 2025), not re-read today.
- NRG Energy, NRG, public: status right (NYSE). The 295 MW agreement with an option to 1 GW: could not verify (DCD and NRG's investor site refused). From memory NRG announced 295 MW of Texas datacenter agreements in August 2025 and enlarged them later that year, so "As of 2026-11" is doubtful.
- Bloom Energy, BE, public: right (NYSE; "Brookfield and Bloom Energy Expand AI Infrastructure Partnership to $25 Billion", 30 June 2026, Bloom's newsroom).
- Georgia Power and Alabama Power, subsidiaries of Southern Co.: status right (Southern Company, NYSE: SO); the row gives no role (F12). The federal loan behind it (S141) was not opened.
- Caterpillar, CAT, public: right (NYSE; 2 GW of G3516 gas generator sets for American Intelligence and Power Corp.'s Monarch Compute Campus, announced late January 2026, POWER 2 March 2026).

Events checked: FERC order to PJM on co-location, 18 December 2025: right (Utility Dive). FERC order of 16 April 2026 setting an end-of-June date: right (POWER). FERC show cause orders to six operators, 18 June 2026: right (Utility Dive, TechCrunch, Orrick). Texas commission approves Batch Zero rules, 18 June 2026: right (Utility Dive). Abbott's audit and pause, 3 August 2026: right (Texas Tribune). Abbott's letter to the environmental commission, 21 September 2026: right, but ended about 13 November (Texas Tribune). DOE grants, 24 September 2026: right (energy.gov). BAAJA signed 3 December 2026, Public Law 119-155, rule within 90 days and final rule a year later: right (POWER 7 December; National Law Review 8 December). Applied Digital and Base Electron, financial close by 31 March 2027: right (American Buildout, 8 October 2026). ERCOT's 80 approved requests as of 18 June 2026: right (S154, which adds 37.1 GW). Batch Zero report due 10 December and the 9 April 2027 date: consistent with S154 and the Texas Tribune; ERCOT's own slide could not be opened. Oregon's order of 14 October 2026 and PJM's two July filings: could not verify (DCD refused).

## 4. What a principal would still want (three lines)
- The whole venture field in one table: Emerald AI and TAR beside GridCARE and ThinkLabs, each with date, amount and lead, and who is absent on the equipment side (turbine and transformer makers, private bridge-power suppliers), since the scope names turbines and transformers and no maker of either has a row.
- One measured statement of the gap: asked for (420 to 474 GW in ERCOT), approved (37.1 GW), approved to energize (about 9.5 GW), observed (about 5 GW in October 2026), with dates, in place of two look-alike charts that stop in June.
- Texas as it stands today: who governs from January, what the governor-elect has said, what ERCOT filed on 10 December and what the 17 December meeting decides, and that on-site generation sits outside the pause.

## 5. What is strong (three lines), so a mend does not break it
- The policy and timeline dates I could check are right, and most rest on regulators, filings and the established trade press; the BAAJA deadlines and the show cause history are told correctly.
- The Risks table's "Not known" column and the dated open questions (10 December 2026, 3 March 2027, 31 March 2027) are specific and usable; the fuel cell question sets two sourced figures side by side without choosing.
- The two ERCOT series are real, the arithmetic on them is exact, the series ids and values are printed, and the report never recommends or picks a winner.
