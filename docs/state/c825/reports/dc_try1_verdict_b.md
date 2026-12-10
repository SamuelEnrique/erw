NOT YET, 4/10

Verdict on runs/c825/reports/dc_try1.md (datacenter time to power, US, run 20261210T093630Z-85afbc). Judged on 10 December 2026; "the last twelve months" read as December 2025 to December 2026. Web search was available (about 25 searches and two page reads).

## 1. The seven bar lines

| # | Bar line | Pass / fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass, with weaknesses | The definition and in-scope list are good; but a battery sub-segment, a chip-fab out-of-scope line and an empty "Large load" term blur it. |
| 2 | Every trend: real number, real series, source | Fail | Trend 1 measures generator interconnection, not load; Trend 2's title says "fell" on a series six months stale; Trend 3's Fact has two figures for one thing that contradict its own series. |
| 3 | Companies right, status and rounds | Pass, narrowly | Every status and every round I could check is right; but roles are thin (NRG, Constellation, Tesla, FuelCell), Vistra is named but has no row, and obvious players are missing. |
| 4 | Last twelve months stated | Fail | The most important event, Abbott's 3 August 2026 order that paused ERCOT large-load approvals and Batch Zero, is missing from the list. The TCEQ freeze is given but not its lifting, and the new law is described from a source that predates it. |
| 5 | Open questions named | Fail, weak | Two questions, one of them narrow (fuel cell delivery). The real ones are missing: when Texas lifts the energization pause and what the audit removes from the queue, and whether curtailable or flexible connection becomes a standard product. |
| 6 | Neutral | Pass | It states and compares; it picks no winner. |
| 7 | None of the forbidden items | Fail | A battery storage sub-segment heading and two "Battery storage supplier" company rows; filler sentences; private-market data vendors (caplight, globaldealflow) and many low-grade blogs used as sources. No held-grid figure and no projection drawn as data were found. |

## 2. Faults, most serious first

1. "Of the 9,456 MW approved to energize, ERCOT observed a non-simultaneous monthly peak of 5,115 MW in October." (Trend 3 Fact)
   What is wrong: the same Fact and the chart give 3,900 MW of summed peaks and the Trend 2 series gives 8,927 MW approved. Two figures for one thing in a single paragraph. The October figures appear to come from a later ERCOT report that the ERW series does not hold, so the chart stops at 19 June 2026 while the web text runs to October. "October" also names no year. Timing then says "ERCOT's approved loads have drawn under 4 gigawatts at one time", which mislabels a sum of non-simultaneous peaks as a coincident draw and contradicts the 5,115 MW.
   Tool at fault: checks (a Fact figure absent from the listed values must be refused; a series whose latest value is older than a web figure in the same Fact must be flagged stale) and writer (it mixed the web figure into the series Fact).
   Severity: blocks showing.

2. "Large loads with ERCOT's approval to energize fell in the report of 19 June 2026" (Trend 2 title)
   What is wrong: the series rose 30% over the year (6,874 to 8,927 MW); the "fall" is 135 MW, 1.5% below a May peak. The title picks the noise and hides the signal. Worse, the series ends 19 June 2026, retrieved 8 December, so it misses everything after the 3 August pause, which is the story. The report's own Trend 3 text cites 9,456 MW approved, higher than any charted value, so the "fell" title is contradicted by the report itself.
   What is true: on 3 August 2026 Governor Abbott ordered PUCT and ERCOT to audit queued data centers; ERCOT paused Batch Zero and approvals to energize for loads of 75 MW or more (Troutman, 4 Aug 2026, troutman.com/insights/texas-hits-pause-on-data-center-grid-connections-amid-growing-oversight-push/; Seyfarth). As of 28 November no notice lifting the grid pause had been found (Foley, Dec 2026, "Texas Large Loads: Only Half the Freeze Was Lifted").
   Tool at fault: writer (title direction from the last step, not the year) and checks (a series whose latest value is more than 90 days before the run should be flagged or refused).
   Severity: blocks showing.

3. "Median wait for power projects to start operating has lengthened over a decade" (Trend 1) with "Generation projects that began operating in 2025 waited a median of 60.8 months"
   What is wrong: the series is Berkeley Lab's generator interconnection duration. The niche, by its own definition, is the time for a utility to deliver capacity to a new large load. Generator queue time is a neighbouring subject; a reader learns nothing about how long a datacenter waits. Also the title says "lengthened" while the latest year fell 3%.
   Tool at fault: search and checks (series selection should test that the series measures load connection, not generation; reject or demote neighbouring-subject series).
   Severity: blocks showing (with fault 1 and 2, no trend is both on-niche and current).

4. Last twelve months omits Abbott's 3 August 2026 audit order and the ERCOT approval pause.
   What is wrong: it is the single largest time-to-power event in the US's largest large-load queue this year. The report mentions the pause only in Risks, undated and with "Not known" left empty. It lists the 21 September TCEQ order but not that the TCEQ pause has since ended while the grid pause has not (Foley, December 2026). The PUCT's 18 June Batch Zero approval sits in Policy but not in the twelve-month list, and ERCOT's scale figure, more than 438,000 MW of large-load requests, about 89% datacenters (ERCOT release 18 June 2026; Utility Dive), appears nowhere.
   Tool at fault: search (did not find the August order as an event) and writer (twelve-month list built from capital rows rather than events).
   Severity: blocks showing.

5. "The Bipartisan American Affordability and Jobs Act was signed into law on 3 December 2026, with provisions that make datacenter interconnection faster and more predictable. [S149]"
   What is wrong: the date is right, but S149 is a Bipartisan Policy Center explainer on behind-the-meter power that cannot describe a law signed on 3 December. The law's headline datacenter provisions, as reported, are that no incremental cost of serving a datacenter may be recovered from other customers and that utilities must require financial assurances before building for one; several analyses say it does not remove interconnection constraints.
   What is true: signed 3 December 2026 after a 249 to 176 House vote and a 62 to 33 Senate vote (adn.com, 3 Dec 2026; datacenterdynamics.com on Senate passage; cointelegraph "Trump signs law making data centers pay their own grid costs").
   Tool at fault: checks (a claim's source must postdate the event it reports) and search (no primary or established-press source found).
   Severity: should be mended (blocks with the others).

6. Untrusted sources. Capital and company rows cite caplight.com (S133) and globaldealflow.com (S138), private-market data vendors of the pitchbook kind. The definition rests on gpuleaseindex.com and an Eaton marketing page; scope and sub-segments on a Hanwha marketing blog (S1), constructionowners.com (S4), commercialbuildersandcontractors.com (S13), sitepower.ai, secondwatt.com, gr1d.us; FERC facts on reslink.org's "EPC Guide" (S58) and build.inc's "FERC RM26-4 Is Now Law" (S19, a title that misstates what FERC did: it acted through six show cause orders); ERCOT figures through aixenergy.io and theloadatlas.com rather than ERCOT; a Substack titled "022" (S35) for the Vistra joint venture. A careful investor would distrust a third of the reference list.
   Tool at fault: search (source ranking should prefer the publisher, SEC, regulators and established press; block data vendors).
   Severity: should be mended.

7. "Battery storage at the datacenter: Battery systems are used behind the meter to support faster connection." (sub-segment), and the rows "Fluence | FLNC | Public | Battery storage supplier" and "Tesla | TSLA | Public | Battery storage supplier | Supplies Megapack storage at scale."
   What is wrong: a title about batteries or storage is barred. The Tesla row also says nothing about time to power.
   Tool at fault: checks (the battery and storage filter should cover sub-segment headings and company Kind labels, not only trends).
   Severity: should be mended.

8. Filler sentences, quoted:
   - "Large load: A single-site customer drawing a large amount of power." (no threshold; ERCOT uses 75 MW, the FERC ANOPR 20 MW)
   - "Holds long-term power purchase agreements with hyperscalers." (twice, Constellation and NRG, as of 2025)
   - "Supplies Megapack storage at scale."
   - "Signed its first Capacity Reservation Agreement." (FuelCell; omits that it is a 75 MW Texas datacenter project)
   - "Funding for chip and memory fabrication plants: It supports the datacenter's equipment supply, not delivery of electrical capacity to the site." (no reader would think it was in scope)
   - "Gas supply and air permits for behind-the-meter campuses do not match what is ordered." with a How ("Energy Transfer contracted 150 MMcf/d ... enough for about 750 MW") that shows no mismatch.
   Tool at fault: writer, and checks (a role line with no fact specific to the niche should be refused).
   Severity: should be mended.

9. NRG row: "Holds long-term power purchase agreements with hyperscalers." as of 2025.
   What is true: NRG's 2025 deals were retail agreements with datacenters (295 MW, 445 MW contracted by year end); its hyperscaler deal, a 1.2 GW Texas combined-cycle plant on terms aligned but not final, was reported in August 2026 (Utility Dive, "NRG nears 1.2 GW hyperscaler deal amid Texas data center pause"; power-eng.com). The row is stale and imprecise.
   Tool at fault: search (stale as-of) and writer.
   Severity: should be mended.

10. Repetition and machine-made phrasing. The twelve-month list repeats five Capital rows word for word, including "GridCARE: Series A, USD 64 million, led by Sutter Hill Ventures and John Doerr (leads), National Grid Partners, Future Energy Ventures", which says "led by ... (leads)" and folds participants into the leads. "Prometheus Hyperscale: Exempt private placement (Form D), USD 30.3 million" is a table row pasted as an event. A partner would wince.
    Tool at fault: writer.
    Severity: should be mended.

11. Companies lead names Vistra, but Vistra has no row, though it has the only December 2026 deal in the report (the Diamondback and Helix joint venture: 486 MW of modular gas for an unnamed frontier AI lab, about USD 2.3 billion, operations targeted Q4 2027, grid connection up to 800 MW as early as 2029 subject to ERCOT Batch Zero; worldoil.com, 2 Dec 2026). That last detail, a bridge to a later grid connection, is exactly the niche and is not in the report.
    Tool at fault: writer (lead and table built separately).
    Severity: minor.

12. Missing obvious companies: Intersect (Alphabet agreed to buy it on 22 December 2025 for USD 4.75 billion and closed on 10 March 2026, to build co-located power and datacenters; abc.xyz release, Cleary Gottlieb), gas turbine and engine makers that gate behind-the-meter speed (GE Vernova, Siemens Energy, Caterpillar), behind-the-meter developers (VoltaGrid, Williams for Meta's Ohio campuses, Crusoe), and transformer makers. None is fatal alone; the niche can be read without them, but Intersect's purchase is a twelve-month event a principal would expect.
    Tool at fault: search.
    Severity: should be mended.

13. Risk: "Fuel cells were marketed at about 90 days, but 50+ MW installations now take 16-18 months", repeated as an open question.
    What is wrong: the 16 to 18 months rests on gr1d.us and a Substack only. Bloom's own claim (Oracle, July 2025) is power for a whole datacenter within 90 days; no established source I found gives 16 to 18 months. The report presents a blog estimate as the industry figure.
    Tool at fault: checks (a claim contradicting a company's stated figure needs an established source).
    Severity: minor.

14. Prometheus Hyperscale row describes it by a September 2025 Texas bridge-power partnership. Its main business is in Wyoming (Evanston campus approved June 2026; it dropped its 1,250 MW Casper campus on 28 October 2026; datacenterdynamics, baxtel). The row is true but dated and off-centre.
    Tool at fault: search.
    Severity: minor.

15. Policy lead and Risks both restate the FERC show cause orders, and the twelve-month list restates them a third time. Policy has only two items and omits the Texas pauses, the SB 6 rule (S97 is cited only for a term) and the new federal law. Policy helps a little but is thin where it matters.
    Tool at fault: writer.
    Severity: minor.

No figure of a held grid was found (PJM, MISO, SPP, ISO-NE and NYISO are named only as recipients of the FERC orders; Talen's 1,920 MW is a contract quantity). No projection is drawn as a chart. The arithmetic of every listed Fact against its values is correct (Trend 1: 3%, 32%, 61%; Trend 2: 135 MW below the peak).

## 3. Company and capital rows

Capital:
- 2026-02 Georgia Power and Alabama Power, USD 26.5 billion DOE loan package (Office of Energy Dominance Financing): right. Closed 25 February 2026, about 22.4 and 4.1 billion, 16.7 GW of resources (energy.gov fact sheet; Bloomberg 25 Feb 2026).
- 2026-08 Emerald AI, Series A, USD 150 million, Energize Capital and DCVC co-leads: right (DCVC release; Cooley, 25 Aug 2026; USD 1.05 billion valuation).
- 2026-05 GridCARE, Series A, USD 64 million, Sutter Hill and John Doerr leads, National Grid Partners, Future Energy Ventures: right (Business Wire, 14/15 May 2026; Bloomberg 14 May 2026).
- 2026-09 Prometheus Hyperscale, Form D, USD 30.3 million: Form D right (EDGAR full-text search: Form D filed 9 September 2026, CIK 2145894); amount could not verify (edgar.tools refused the read). Sources cited for it include two data vendors.
- 2026-03 ThinkLabs, Series A, USD 28 million, Energy Impact Partners lead: right (GlobeNewswire, 31 Mar 2026; NVentures and Edison International also took part, omitted).
- 2026-03 Emerald AI, strategic round, USD 25 million, EIP lead, NVentures: right (Fortune, 31 Mar 2026; Axios Pro, 19 Feb 2026).

Companies:
- Talen Energy, TLN, public: right on status and on the 1,920 MW AWS agreement through 2042; the April 2026 move date could not verify independently (reporting placed the reconfiguration in the spring 2026 refuelling outage, consistent).
- Constellation Energy, CEG, public: right on status; role vague.
- NRG Energy, NRG, public: status right; role stale and imprecise (see fault 9).
- Portland General Electric, POR, public: right (8-K: five contracts, 430 MW, 2025 and early 2026).
- Bloom Energy, BE, public: right (Brookfield framework raised from USD 5 billion to 25 billion on 30 June 2026; Business Wire).
- FuelCell Energy, FCEL, public: right, but role empty of detail (first capacity reservation, a 75 MW Texas datacenter project).
- GridCARE, private: right.
- Emerald AI, private: right.
- ThinkLabs, private: right (GE Vernova spinout).
- Prometheus Hyperscale, private: right on status; round amount could not verify.
- Conduit Power, private: right (controlling stake held by Grey Rock since 2022). A USD 200 million equipment financing facility with Eldridge was announced in the window and is not shown.
- Fluence, FLNC, public: right (first large behind-the-meter datacenter order, about USD 300 million, fiscal Q3 2026), but a storage row (fault 7).
- Tesla, TSLA, public: right on status; role is filler and a storage row (fault 7).

## 4. What a principal would still want

- The Texas picture today: the size of ERCOT's large-load queue, the 3 August pause, what the audit is removing, and the 17 December Commission decision point.
- A real measure of load time to power: months from request to energization for large loads (ERCOT, a utility, or a sample), not generator queue time.
- The behind-the-meter bridge economics and its gating equipment: turbine and engine backlogs, and who supplies them.

## 5. What is strong (keep it)

- Capital is clean: every round is real, correctly dated, correctly led, and no listed company is given a venture round.
- The FERC show cause orders and their November compliance filings are dated right and framed as an open regulatory question, which is the right federal story.
- The scope list (queue, upgrades, equipment, permitting, onsite generation) and the sub-segment split between grid-only and behind-the-meter are a sound frame for this niche.
