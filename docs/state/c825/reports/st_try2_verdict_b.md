NOT YET, 4/10

Verdict on runs/c825/reports/st_try2.md (battery storage where curtailment is rising, US; run 20261210T103950Z-10e841). Judged 10 December 2026 by the second agent, under the brief of 6 December (runs/c805/judge6_brief.md), with "the last twelve months" read as December 2025 to December 2026, and with batteries allowed back into niches and questions since 10 December. Web search was available. I ran 26 searches and fetched 2 pages.

## 1. The seven bar lines

| # | Bar line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | fail (weak) | "Where curtailment is rising" is never turned into a rule (no grids or regions named), so the in-scope list covers almost every US grid battery. Two of the three sub-segments are one company's product each (zinc is Eos, iron-air is Form). |
| 2 | Every trend: real number, real series, source | pass | All three Facts match the listed values (747%, 86%, 15%, 58% all check). The series are real CAISO and EIA data that bear on the niche, and none is a projection. Faults: Trend 1 picks an off-season month, and Trend 2 adds a second figure for the same quantity. |
| 3 | Companies right, true status, latest round | pass (weak) | All five statuses are right. The two Form and Liminal rounds are right. The DOE row is stale: the grant was awarded in January 2025, so it is no longer a "provisional selection". The table is thin: Tesla (Megapack) is missing, and so is every CAISO or ERCOT developer except a newly formed Liminal. |
| 4 | Last twelve months stated, real, the ones that matter | fail | The events are real and dated right, but four or five of the eight are outside the niche. The report's own scope excludes recycling, yet Redwood is listed. Stryten is lead-acid, Antora is industrial heat, ONE is a SPAC and Pratt County is one local permit. ERCOT RTC+B, CAISO EDAM, Treasury's FEOC Notice 2026-15 and Google's purchase of Intersect are all missing. |
| 5 | Open questions real, not generic | pass (weak) | The questions on duration, revenue, FEOC and moratoriums are real. The listings question (InoBat, a Slovak firm, and ONE) is off-niche. The niche's central question is missing: does the battery build actually lower curtailment, when CAISO curtailment set records with 17 GW of batteries on the grid? |
| 6 | Neutral | pass | It states and compares. Nowhere does it pick a winner or recommend. |
| 7 | None of the banned items | fail (minor) | There is no projection drawn as data, no pitchbook, no classic market-size seller and no held-grid price. It does contain a filler company row and a Policy item that pads (both quoted below). One reference title carries a New York (NYISO-area) storage figure. |

## 2. Faults, most serious first

1. "In 2025 the US added a record ~28 GW / 57 GWh of new storage capacity, with 16 GW at utility scale alone. [S36]"
   - What is wrong: the 28 GW figure is wrong, and it is a headline figure. It mixes two publishers' numbers, and a GW total far above 16 GW utility plus about 2.7 GW residential is impossible.
   - What is true: Wood Mackenzie and ACP give 18.9 GW and about 51 GWh, with utility scale at 16 GW and 47.3 GWh (pv-magazine-usa.com, 24 March 2026, "U.S. energy storage installations reach record 18.9 GW in 2025"). SEIA and Benchmark give 57.6 GWh (seia.org, "United States installs 58 GWh of new energy storage in 2025").
   - Source: S36 is a personal PDF on sabanakman.com.
   - At fault: search (a personal PDF chosen over the publisher) and checks (no test that a GW figure agrees with its own GWh and utility-scale parts).
   - Severity: blocks showing. A partner who knows the 18.9 GW number stops trusting the page here.

2. The last twelve months: "2026-10-06: Stryten Energy LLC completed its acquisition of C&D Technologies and Trojan Battery Company", "2026-07: Antora Energy closed USD 550 million in Series C", "2026-01-28: Redwood Materials raised a USD 425 million Series E", "2026-05: The Pratt County Commission in Kansas approved a special-use permit for a roughly 20-acre battery storage facility", "2026-11-16: Our Next Energy Inc. and Wen Acquisition Corp announced a definitive business combination agreement"
   - What is wrong: all of these are real, but they are not the events of this niche.
     - Stryten is lead-acid and AGM for vehicles, forklifts and telecom (mmh.com, "Stryten Energy completes acquisition of C&D Trojan").
     - Antora makes carbon-block thermal batteries that supply industrial heat (energy-storage.news, "Antora Energy closes US$550 million Series C to scale US thermal battery deployment").
     - Redwood is a recycler, and the report's own scope says "Battery materials mining and recycling: ... they do not store curtailed energy". That is a direct contradiction.
     - ONE makes LFP cells for defense, rail and grid. Its deal closes in the first half of 2027 (techcrunch.com, 16 November 2026).
     - The Pratt County permit is a single 20-acre local approval.
   - The ONE item is also made the "latest event" that sets the Timing stage, and it is printed twice word for word.
   - What a principal expects and does not find:
     - ERCOT's real-time co-optimization with batteries (RTC+B) went live on 5 December 2025 (ercot.com news release 12052025). ERCOT called it the largest real-time market change since 2010, and it changed how every ERCOT battery earns.
     - CAISO's Extended Day-Ahead Market launched with PacifiCorp on 1 May 2026 (caiso.com, "EDAM is live"). It bears directly on CAISO's ability to export midday surplus instead of curtailing it.
     - Treasury and IRS Notice 2026-15 of 12 February 2026, the interim FEOC material-assistance guidance for 48E storage (irs.gov newsroom IR-2026-23). The report's FEOC question cites two vendor blogs instead of this notice.
     - Alphabet bought Intersect Power for USD 4.75 billion: announced 22 December 2025, closed 10 March 2026, with solar-plus-storage in California and Texas (axios.com, 22 December 2025; clearygottlieb.com).
     - CAISO's record curtailment months: April 2026 at 1,460,005 MWh and May at 1.449 TWh, up 221% year on year (CAISO Key Statistics for April and May 2026). These are in the chart but not among the dated events.
     - Also expected: the Section 301 tariff on Chinese non-EV lithium-ion batteries rose to 25% on 1 January 2026.
   - At fault: search (it took battery-funding headlines in general) and checks (no test that an event's company fits the report's own scope, or the out-of-scope list).
   - Severity: blocks showing.

3. Sources a careful investor would not trust carry real weight:
   - S31 is research.mental-momentum.ai, an AI-generated page titled "How Is Grid Battery Storage Changing in 2024". It defines the main sub-segment and supports an open question.
   - S33 is quickmarketpitch.com, a seller of pitch templates. It defines the iron-air sub-segment.
   - S57 and S59 are exa.ai "exapedia", AI-generated pages. They are cited on capital rows.
   - S52, the energystartups.org list "Top 110 Energy Storage startups", is the only source for Fluence, a public company.
   - S13 (tycorunenergy.com) and S2 (deyeess.com) are vendor blogs. S2 is cited in the definition.
   - S103 is citizenportal.ai, generated local news.
   - S113 (getobedio.com) and S46 and S49 (supply-shop blogs) are cited for FEOC rules that the IRS published.
   - S55 is a substack, and it is the only source for "48 GW / 128 GWh of operating battery storage as of April 2026". I could not verify that figure, and the ERW's own EIA series would give it.
   - At fault: search (no preference for publishers, filings and the established press over generated pages and vendor blogs).
   - Severity: should be mended. The number of these alone would make a partner wince.

4. "Proposed grant (provisional selection), first large commercial-scale iron-air battery manufacturing line in West Virginia | 150 million USD | US Department of Energy | S7" (2024-09)
   - What is wrong: the status is stale.
   - What is true: DOE's grant record DEMS0000120 lists the USD 150 million as awarded in January 2025, ongoing as of June 2025 (highergov.com/grant/DEMS0000120). The January 2025 IWG West Virginia factsheet lists it as funding (energycommunities.gov).
   - The capital lead paragraph opens on this 2024 item.
   - At fault: search (it relied on one trade article about the provisional list) and checks (no later-status pass for public money, as there is for companies).
   - Severity: should be mended.

5. "Will battery revenues cover costs for developers in Texas and elsewhere? Revenues in Texas crashed in 2024 and 2025, and projects that penciled at USD 192 per kW in revenue in 2023 now face USD 55 per kW with higher battery costs. [S37, S3]"
   - What is wrong: placed next to the Texas sentence, the USD 192 and USD 55 read as ERCOT figures. They are not.
   - What is true: S37 (ess-news.com, 19 December 2025) gives them as the national view of one company's CEO (Cleanview), with battery costs of USD 100 and USD 130 per kWh. The Texas sentence is a separate claim.
   - At fault: writer (two claims joined into one implied figure). Checks should test that the place a figure is tied to matches its source sentence.
   - Severity: should be mended.

6. "A cited page (amperon.co) writes: "As of mid-2026, CAISO's capacity has grown to 17,023 MW, further increasing its coverage relative to grid size , still roughly 33% of its system peak.""
   - What is wrong: this gives a second figure for the quantity the chart already measures. EIA gives 16,843 MW in June and 17,111 MW in July. There is also a stray space before the comma.
   - Also in Trend 2: "It stood at the same level as its highest value, 17,266 MW in September 2026, with no change since then." This is stilted.
   - At fault: writer (the quote adds nothing the series lacks) and checks (two figures for one thing).
   - Severity: should be mended.

7. "Fluence Energy | FLNC | Public | Energy storage technology and services provider | Makes energy storage technology solutions and services."
   - What is wrong: the role is filler that restates the kind, and it is sourced to a list of startups.
   - What it leaves out: the Siemens and AES lineage, and its fiscal Q4 2026 (released 23 November 2026), with GAAP gross margin of minus 5.0% on liquidated damages from project delays, record orders of USD 3.5 billion and an interim CEO (stockanalysis.com press release "Fluence Energy, Inc. Reports 2026 Financial Results"; 247wallst.com Q4 2026). That is the most material fact about a top US integrator this year.
   - At fault: search and writer.
   - Severity: should be mended.

8. Policy: "2026-10-19 FERC: Moraga Storage, LLC ... v. ISO New England Inc.; Notice on Comment Periods"
   - What is wrong: it is real (FERC docket EL26-112, filed 30 September 2026, per ferc.gov pending complaints). But it is a procedural notice in ISO-NE, a grid with little curtailment and one the ERW holds. It is the Policy section's only dated item, so the section pads.
   - The 48E sentence is right: storage keeps the full credit for construction begun through 2033, then 75%, 50% and zero. But it has no source tag.
   - Missing: RTC+B, EDAM, Notice 2026-15, CAISO's storage market rules and the Section 301 tariff step.
   - At fault: search (the policy feed found by keyword) and checks (a policy item should name a grid or rule in the niche's regions).
   - Severity: should be mended.

9. Trend 1 Fact: "192,592 MWh in November 2026, up 747% from 22,747 MWh in November 2025"
   - What is wrong: the arithmetic is right, but the comparison is an off-season month, and 747% overstates the change a reader cares about.
   - What is true: CAISO reports the record spring as up 98% year on year in April and 221% in May for wind and solar combined (CAISO Key Statistics, April and May 2026).
   - A principal would want the annual total, or the spring against the spring before.
   - At fault: writer (choice of comparison) and checks (prefer a seasonally like-for-like or annual comparison for a seasonal series).
   - Severity: should be mended.

10. The niche is not tied to where curtailment is rising.
    - The definition and in-scope list never name CAISO, ERCOT or SPP. Only one of the three trends is about curtailment, and there is no ERCOT curtailment series, though the Risks section leans on "ERCOT and the Southwest Power Pool now report" longer curtailment windows.
    - "Zinc-based battery energy storage systems for utility-scale and microgrid use [S15]" as an in-scope line is one company's 10-K turned into a category.
    - At fault: writer (scope built from the company list) and search (no ERCOT curtailment series drawn).
    - Severity: should be mended.

11. Repetition and machine marks:
    - The moratorium sentence ("About one-fifth of the 101 towns and villages in the Adirondack Park passed moratoriums ... Coxsackie, New York ...") appears in both Risks and Open questions. So does the short-duration point.
    - The ONE event appears twice word for word. Form's Series G appears three times and Liminal's USD 200 million three times.
    - "The latest event, in 16 November 2026:" is ungrammatical.
    - "Among the private round is Form Energy's Series G ..." is stilted.
    - The New York moratorium examples sit outside the grids where curtailment is rising.
    - At fault: writer.
    - Severity: minor, but together they read as machine-made.

12. Fire risk: "19 US BESS sites were affected by fires between 2020 and 2025".
    - What is wrong: it comes from an April 2025 PDF (S24), so "2025" can cover at most a few months. The "Not known" cell is empty. The January 2025 fire at Moss Landing, the largest BESS fire, in CAISO, the niche's own grid, is not named.
    - I could not verify the 19 count.
    - At fault: writer and checks (an empty cell in a required column).
    - Severity: minor.

13. A held-grid figure in a reference title: S109, "... and New York Has 576 MW Built Against a 6 GW Goal".
    - What is wrong: it is a New York state storage figure. It is not in the body.
    - At fault: checks (reference titles are not screened).
    - Severity: minor.

## 3. Company and capital rows

Companies:
- Form Energy, Private, iron-air, IPO banks reported: right. It is privately held. Axios Pro reported on 17 June 2026 that it chose JPMorgan and Jefferies, and I found no S-1 or listing as of today.
- Liminal Energy, Private, USD 200 million from NGP, January 2026: right. Bloomberg reported it on 15 January 2026, and Liminal announced it from Golden, CO, on 20 January as capital commitments from NGP. The founders are former UBS Asset Management executives. "Growth equity" is the report's label; the company says capital commitment.
- Eos Energy Enterprises, EOSE, Public: right. It trades on Nasdaq and reported Q3 2026 on 5 November 2026 (finviz.com and greenstocknews.com, nasdaq/eose). The Turtle Creek plant is real, but its main lines are now at Thorn Hill.
- Fluence Energy, FLNC, Public: right on status (Nasdaq, fiscal 2026 results of 23 November 2026). The role is filler (fault 7).
- Energy Vault, NRGV, Public, Jupiter Power 100 MW / 200 MWh in ERCOT: right. It is on the NYSE, with its Q3 2026 8-K filed 10 November 2026 (sec.gov). The agreement is from June 2025 (businesswire.com, 4 June 2025).

Capital:
- 2026-08-12 Form Energy Series G, USD 750 million, T. Rowe Price lead, new investors Sequoia, Janus Henderson, Franklin Templeton and PEAK6: right (techcrunch.com, 12 August 2026; energy-storage.news).
- 2026-01 Liminal Energy, USD 200 million, NGP: right (Bloomberg, 15 January 2026; privateequitywire.co.uk). It is labelled growth equity; the sources say capital commitment.
- 2024-09 Form Energy, USD 150 million, DOE: wrong in status. The amount is right, but it was awarded in January 2025 (highergov.com DEMS0000120), not "proposed (provisional selection)".

Timeline rounds named outside the tables:
- Base Power: right. Series D of USD 1 billion at USD 13 billion post-money, 3 August 2026, led by Ribbit, Addition, Valor and JPMorgan SIG (businesswire.com, 3 August 2026). It is residential, behind the meter, and outside the stated scope.
- Antora: right on amount, date and co-leads (businesswire.com, 30 July 2026). It is a thermal battery, outside the niche.
- Redwood: right on amount, date and the new investor Google (techcrunch.com, 28 January 2026). The round was led by Eclipse and NVentures in October 2025, which the report omits. It is outside the stated scope.
- InoBat and Cartesian Growth Corporation II: real. The agreement was signed 24 July 2026, with closing expected in late 2026 under ticker INBT. I found no closing or shareholder vote yet.
- Stryten and C&D Trojan: the completion is real (mmh.com). I could not verify the date of 6 October.

Missing obvious company: Tesla Energy (Megapack), the largest US utility-scale battery supplier. Leaving it out is a weakness, not a failure. Developers active in CAISO and ERCOT are also absent, among them Jupiter Power, Plus Power, Intersect (now Alphabet) and Arevon.

## 4. What a principal would still want

- Whether batteries are absorbing curtailment at all: curtailment against battery MW in CAISO, battery charging in curtailed hours, and an ERCOT curtailment series beside the ERCOT fleet chart.
- Revenue per kW-year in ERCOT and CAISO over time, with the market-design changes that move it (RTC+B, EDAM). The niche lives or dies on that.
- Who builds and supplies in the two grids: Tesla, the integrators' margins, and the developers with projects in curtailed zones.

## 5. What is strong (keep it)

- The three trend charts come from real CAISO and EIA series through the ERW, with every Fact's arithmetic correct and no projection drawn.
- Every company status is right, and the Form and Liminal capital rows are accurate with leads named. The Form row's care on the IPO ("which the company has not publicly endorsed") is right.
- The tone is neutral throughout, and the revenue, FEOC (55% for 2026 starts is correct) and moratorium questions are real questions of this market.
