# Verdict on dc_try6.md (datacenter time to power, run 20261211T221707Z-17e716)

NOT YET, 4/10

Judged on 11 December 2026 by a second reader who had not seen how the report was made. Web search was available and used: 36 searches and a few page reads, none on pitchbook.com or crunchbase.com.

## 1. The seven bar lines

| # | Bar line | Pass or fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | The definition, in and out of scope and four sub-segments are clear. Two small faults: the definition says "a utility needs" while behind-the-meter supply is in scope, and the out-of-scope line cites "a construction guide" with no source. |
| 2 | Every trend has a real number, a chart from a real series, its source | Fail | Neither trend measures time to power for a load. Trend 1 measures how much large load is energized and dates October's peak "17 November". Trend 2 measures power plants, and its Fact adds an "average ... nearly five years" figure that contradicts its own median values. |
| 3 | Companies right, true status, latest round | Fail | Every status is right, and all six venture rounds are right on amount, month and lead. Three capital rows are wrong: Georgia Power and Alabama Power show "not disclosed" when DOE published USD 22.4 and 4.1 billion, and Giga Energy's USD 465 million is called an equity round when USD 310 million of it is debt. |
| 4 | What changed in the last twelve months | Pass, narrowly | The events listed are real and almost all dated right. Missing: the Texas governor's race and the governor-elect's moratorium pledge, ERCOT's still-paused energizations and its December moves, the PUCT's standard large load agreement, FERC's PJM co-location order of 18 December 2025, and Alphabet buying Intersect. Two events are listed twice. |
| 5 | Open questions named | Pass | All three are real questions for this market (the ERCOT audit, FERC's rulings, how much planned capacity energizes). But the first is days from an answer (reports due 10 December, PUCT meeting 17 December), and the larger Texas unknown, the new governor, is not asked. |
| 6 | Neutral | Pass | It never picks a winner or recommends. Some of its sources are stock-picking pieces (fault 13), but the report's own wording stays neutral. |
| 7 | None of the forbidden items | Fail | No projection drawn as data, no market-report mill, no pitchbook, no battery or storage trend or title, no figure of a held grid. But one Policy line is a raw file name: "2026-08 Greg Abbott: interchange.puc.texas.gov: 59142 52 1675838". Two lead sentences only restate their tables. |

## 2. Faults, most serious first

1. **Neither trend measures the niche.**
   - The report says: "### 1. Approved large loads' summed monthly peaks in Texas rose over the period" and "### 2. Median request-to-operation time for new power plants lengthened over the decade".
   - What is wrong: the niche is the wait for a large load to be energized. Trend 1 counts how many megawatts of approved large load ran in a month, which is volume, not time. Trend 2 is generator interconnection, which the report itself labels "power plants, not loads": a neighbouring subject. A principal sees two charts and no figure for how long a datacenter waits for power.
   - Part at fault: search (choosing the series) and checks (the relevance check should reject a series that does not measure the niche's own quantity).
   - Severity: blocks showing.

2. **Trend 2's Fact contains a figure that is not in its values and contradicts them.**
   - The report says: "In 2024, the average time from initial interconnection request to commercial operation had risen to nearly five years, compared to under two years in 2008."
   - What is wrong: the listed values give a 2024 median of 62.71 months, which is 5.2 years, more than five. This sentence is a different statistic (an average) from a different publisher (RMI, S134), placed inside the Fact of a Berkeley Lab median series. A reader gets two figures for one thing.
   - Part at fault: checks (every figure in a Fact must match a listed value) and writer.
   - Severity: blocks showing.

3. **Trend 1 is dated by when ERCOT published, not by the month it measured, and the report contradicts itself.**
   - The report says, in Trend 1: "was 5,115 MW on 17 November 2026, up from 3,489 MW on 28 May 2025". In Timing it says: "with a non-simultaneous monthly peak of 5,115 MW in October".
   - What is true: ERCOT's Monthly Operational Overview for October 2026, published 17 November 2026, gives 9,456 MW approved to energize and 5,115 MW as October's non-simultaneous peak (https://www.ercot.com/files/docs/2026/11/17/ERCOT-Monthly-Operational-Overview-October-2026.pdf, seen through search). The series' dates are publication dates of different documents: there are two points in March 2026 and none for the December 2025 overview. The Fact also cites S189 (aixenergy.io) beside the ERCOT table.
   - Part at fault: the series builder and checks (an observation needs its observed period), and writer.
   - Severity: should be mended. It would block showing if Trend 1 were kept.

4. **Georgia Power and Alabama Power capital rows are wrong.**
   - The report says: "Georgia Power | Loan guarantee, one of two recipients of a USD 26.5 billion package | not disclosed", and the same for Alabama Power.
   - What is true: DOE published the split as USD 22.4 billion to Georgia Power and about USD 4.1 billion to Alabama Power, closed 25 February 2026. Sources: the energy.gov fact sheet (https://www.energy.gov/articles/energy-department-lowering-electricity-costs-georgia-and-alabama), Southern Company's release, and Utility Dive (https://www.utilitydive.com/news/doe-loans-southern-co-265b-for-gid-investment-including-5-gw-new-gas/813080/). DOE calls them loans.
   - Part at fault: search and writer (amount extraction), and checks (a row should not say "not disclosed" when its own source, S19, is DOE's hub).
   - Severity: should be mended.

5. **The Giga Energy round is misdescribed, and its row cites an unrelated source.**
   - The report says, in Capital: "Giga Energy | Financing, equity round | 465 million USD | CIV". In Companies: "Financing, USD 465 million, December 2026, led by CIV". The Companies row's sources include S8.
   - What is true: on 9 December 2026 Giga raised USD 465 million, made up of USD 155 million in equity led by CIV and USD 310 million in debt. Bloomberg, citing an unnamed source, reported it as a Series B at a USD 1.93 billion valuation (https://blockspace.media/insight/giga-energy-series-b-financing/ and DCD S104, through search). S8 is "DayOne Data Centers Announces Over US$2.0 Billion Series C Financing" and has nothing to do with Giga.
   - Part at fault: writer (equity and debt merged), and checks (whether the source supports the row).
   - Severity: should be mended.

6. **The Texas events that matter most since November are missing.**
   - What is missing:
     - Governor Greg Abbott lost the 3 November 2026 election. Governor-elect Gina Hinojosa, who takes office 19 January 2027, has pledged a moratorium on all data center approvals until the Legislature acts (https://texastribune.org/2026/11/04/data-center-texas-pause-gina-hinojosa-governor-policies/; DCD).
     - ERCOT's 3 August pause on energization approvals for loads of 75 MW or more was still in place at the end of November. Foley's alert of 3 December 2026 says only the TCEQ half of the freeze was lifted (https://www.foley.com/insights/publications/2026/12/texas-large-loads-only-half-the-freeze-was-lifted-and-the-new-standard-interconnection-agreement-is-open-for-comment/).
     - PUCT staff proposed a Standard Large Load Interconnection Agreement (Project 59999) on 5 November, with comments due 14 December.
     - The PUCT meets on 17 December to take up ERCOT's 10 December reports.
     - On 3 December ERCOT asked to resume energization for nine data centers of about 5 GW combined peak. Only one source reports this (Blockspace, 8 December).
   - Why it matters: the report's Texas risk and its first open question are written as if Abbott's audit were the only Texas unknown.
   - Part at fault: search (the sweep of the most recent weeks).
   - Severity: should be mended, high.

7. **Two events inside the window are missing.**
   - FERC's order of 18 December 2025 directed PJM to create transmission services for co-located large loads, within 60 days, and to revise its behind-the-meter netting rules (https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2025/20251218-el25-49-000.pdf; Morgan Lewis). The report cites the Utility Dive story on it (S3) only to define co-location.
   - On 22 December 2025 Alphabet agreed to buy Intersect for USD 4.75 billion plus debt, in order to co-locate datacenters with generation (https://techcrunch.com/2025/12/22/alphabet-to-buy-intersect-power-to-bypass-energy-grid-bottlenecks). This is the co-located sub-segment's largest deal.
   - Part at fault: search (the start of the window).
   - Severity: should be mended.

8. **A risk row's example does not fit its risk.**
   - The report says: "Onsite generation projects depend on financing that is not yet closed. | Constellation's USD 5 billion Department of Energy commitment is conditional on due diligence and definitive documents."
   - What is true: the commitment funds roughly 1.1 GW of uprates at eight grid-connected nuclear plants in Illinois, Maryland and Pennsylvania (https://www.energy.gov/articles/energy-department-announces-5-billion-loan-boost-nuclear-power-and-help-lower-costs; POWER). That is not onsite generation. The row's sources S151 and S169 (Applied Digital's financing) are cited but not used in its text, and the "Not known" cell is empty.
   - Part at fault: writer, and checks (a risk's text must match its sources).
   - Severity: should be mended.

9. **The end of the Oregon pause is called unknown when it is stated.**
   - The report says: "Not known: When Oregon's permit pause ends."
   - What is true: Governor Kotek's letter of 9 October 2026 holds the DEQ permits until 1 July 2027 (https://www.opb.org/article/2026/10/13/oregon-data-centers-technology-amazon-tina-kotek/; Ballard Spahr). The letter is dated 9 October; the report's "2026-10" is right.
   - Part at fault: search and writer.
   - Severity: should be mended.

10. **The Policy section is padded and partly machine-made.**
    - The report says: "2026-08 Greg Abbott: interchange.puc.texas.gov: 59142 52 1675838 | https://interchange.puc.texas.gov/Documents/59142_52_1675838.PDF".
    - What is wrong:
      - This line is a file name posing as a title, with no "why".
      - The section mostly repeats "The last twelve months" word for word (BAAJA, TCEQ, Oregon, both Abbott items).
      - It is out of date order (06-18, 09-24, 12-03, 11-17, 11-16, 10, 09-21, 08-03, 08, 08).
      - Its DOE line says the 26-state investments "bring new electricity supply online faster". They are the SPARK selections: 31 reconductoring and advanced transmission projects with USD 1.9 billion federal (energy.gov, 24 September 2026). They add transmission capacity, not supply.
    - As it stands the section pads more than it helps.
    - Part at fault: writer (titles, dedupe, ordering), and checks (bar 7 filler test).
    - Severity: should be mended.

11. **Events are listed twice in the timeline.**
    - The report says "2026-06: The Federal Energy Regulatory Commission found that major grid operators' rules for large load interconnections appeared to be inadequate". That is the same action as the 2026-06-18 show cause entry.
    - It also says "2026-08: Governor Greg Abbott directed the Public Utility Commission of Texas and ERCOT to complete a verification and audit". That is the same 3 August directive as the 2026-08-03 entry.
    - VoltaGrid, Giga, Constellation and Southern appear three times each across Capital, Companies and the timeline.
    - Part at fault: writer (dedupe).
    - Severity: minor.

12. **Several citations do not support the row they sit on.**
    - S8 (DayOne) is on the Giga row.
    - S17 ("Ormat deepens its data center power play with Google deal") is on the Emerald AI row and the flexible-load evidence.
    - S22 (Meta's Hyperion gas plants in Louisiana) is on the ERCOT audit open question.
    - S10 (the Calpine closing) is on the Calvert Cliffs row.
    - S203, S209 and S275 (Prometheus Hyperscale) are cited in the Companies lead sentence, but there is no Prometheus row.
    - Part at fault: checks (whether each source supports its claim).
    - Severity: should be mended.

13. **Some sources are ones a careful investor would not trust.**
    - Stock-promotion and stock-picking pieces carry company rows:
      - S24 "Bull of the Day: Bloom Energy (BE)" (Zacks)
      - S171 "Which Nuclear-Heavy Stock Is the Better AI-Power Bet?"
      - S63
    - Bloom's own release of April 2026 is the primary source for the Oracle 2.8 GW.
    - Vendor marketing pages define the niche:
      - S123 (Hanwha)
      - S124
      - S128 (gr1d.us)
      - S172 (Eaton)
    - A land seller's blog is the source for the permits scope line: S192 (smartlandenergy.com).
    - Unknown blogs carry facts:
      - S168 (pacificsoftwareventures.com)
      - S169 (americanbuildout.com)
      - S155 (savrn.com)
      - S189 (aixenergy.io)
    - S209 is a third-party EDGAR mirror, not sec.gov.
    - Part at fault: search (the source filter).
    - Severity: should be mended.

14. **Generator lead times are in scope but absent, and so are the companies that make the generators.**
    - The report says: "Lead times for large power transformers and generators".
    - What is missing: only a transformer figure (160 weeks) appears. Gas turbine slots are the behind-the-meter sub-segment's binding constraint. GE Vernova reports slots largely committed through about 2030, about three years' lead time on new heavy-duty orders, and 116 GW of backlog plus reservations at Q2 2026 (Utility Dive; POWER Engineering).
    - Missing companies:
      - GE Vernova (NYSE: GEV)
      - Siemens Energy
      - Caterpillar's Solar Turbines (which supplies the Microsoft and Chevron Pecos plant the report cites)
      - Intersect, now Alphabet's
    - This is a weakness, not a failure.
    - Part at fault: search.
    - Severity: should be mended.

15. **Smaller facts are off.**
    - Heron Power announced on 18 February 2026 (GlobeNewswire), not 19 February.
    - USDA announced the Oglethorpe loan on 14 to 15 October 2026 (GPB, 15 October), not 16 October.
    - Brookfield and NextEra's "up to 4.6 GW of dedicated new power generation" is up to 2 GW of gas and up to 2.6 GW of battery storage (Brookfield and NextEra releases, 29 July 2026). The Paducah site is in Big Rivers' territory, a MISO member, but the 4.6 GW is the project's figure, not the grid's.
    - Part at fault: writer.
    - Severity: minor.

16. **Some sentences only restate.**
    - The report says: "The companies are power producers, electric utilities, a fuel cell maker, datacenter developers, ..." That repeats the Kind column.
    - The Capital lead paragraph repeats four rows of the table below it.
    - The Companies table leans on nuclear supply contracts (Calvert Cliffs, Meta and Vistra, Talen and AWS) that are grid-connected supply deals, not faster energization. Constellation itself says Calvert Cliffs is not behind the meter.
    - Part at fault: writer.
    - Severity: minor.

## 3. Company and capital rows

Companies:
- **Constellation Energy:** right. Public, Nasdaq: CEG. Amazon 20-year PPA for 690 MW including a roughly 190 MW uprate, announced 30 September 2026 (constellationenergy.com). DOE conditional commitment of up to USD 5 billion, 27 October 2026 (energy.gov).
- **Vistra Corp.:** right. Public, NYSE: VST. Meta 20-year PPAs of 2,609 MW, 9 January 2026 (investor.vistracorp.com). Luminant and New Era 20-year PPA for 200 to 207 MW, announced 21 September 2026 (SEC 8-K exhibit).
- **Talen Energy:** right on status. Public, Nasdaq: TLN. Revised front-of-meter PPA through 2042 confirmed. That the transition took place in April 2026 could not be verified; it was scheduled for the spring 2026 refueling outage.
- **Bloom Energy:** right. Public, NYSE: BE. Oracle up to 2.8 GW under a master services agreement, April 2026, with 1.2 GW initially contracted. NTT DATA 900 MW, 5 November 2026 (bloomenergy.com, nttdata.com).
- **Applied Digital:** right. Public, Nasdaq: APLD. 15-year PPA with Base Electron for a planned gas plant at Center, North Dakota, for Polaris Forge 3, reported October 2026. The "about 10 percent" holding could not be verified.
- **Georgia Power:** status right (Southern Co. subsidiary). Amount wrong: USD 22.4 billion, not "not disclosed".
- **Alabama Power:** status right (Southern Co. subsidiary). Amount wrong: about USD 4.1 billion, not "not disclosed".
- **Giga Energy:** private, right. Round partly wrong: USD 465 million is USD 155 million equity led by CIV plus USD 310 million debt, 9 December 2026, reported as a Series B.
- **VoltaGrid:** right. Private. USD 1 billion (775 primary, 225 secondary) from Blackstone and Halliburton, May 2026 (blackstone.com; Bloomberg, 11 May). Bloomberg reported a valuation above USD 10 billion.
- **TAR:** right. Private. USD 120 million Series A led by Spark Capital, about 10 September 2026, at about USD 1 billion valuation (thenextweb.com; Latitude Media).
- **Emerald AI:** right. Private. USD 150 million Series A co-led by Energize Capital and DCVC, 25 August 2026, at USD 1.05 billion (businesswire S117; Cooley).
- **GridCARE:** right. Private. USD 64 million Series A, 14 May 2026, led by Sutter Hill Ventures. The company's release names John Doerr as co-lead; some press calls him a participant (businesswire; Bloomberg).
- **ThinkLabs AI:** right. Private. USD 28 million Series A led by Energy Impact Partners, 31 March 2026 (GlobeNewswire).
- **Heron Power:** right. Private. USD 140 million Series B co-led by a16z American Dynamism and Breakthrough Energy Ventures; solid-state transformers. The date is 18 February 2026, not 19 (GlobeNewswire; TechCrunch).

Capital:
- **2026-12 Giga Energy:** wrong. The round is not USD 465 million of equity; equity was USD 155 million.
- **2026-10-27 Constellation Energy:** right.
- **2026-10-16 Oglethorpe Power:** right on amount, lender and "largest ever". The date is 14 to 15 October.
- **2026-09-10 TAR:** right.
- **2026-08-25 Emerald AI:** right.
- **2026-05-14 GridCARE:** right.
- **2026-05 VoltaGrid:** right.
- **2026-03-31 ThinkLabs AI:** right.
- **2026-02-19 Heron Power:** right. The date is 18 February.
- **2026-02 Georgia Power:** wrong. The amount, USD 22.4 billion, was disclosed.
- **2026-02 Alabama Power:** wrong. The amount, about USD 4.1 billion, was disclosed.

## 4. What a principal would still want

- One series that measures the niche itself: months from a large-load request to energization in ERCOT, or utility-quoted waits by region. Beside it, the behind-the-meter alternative's months and equipment lead times (turbines, fuel cells, transformers).
- What the change of Texas governor and the 10 and 17 December ERCOT and PUCT decisions mean for projects already in Batch Zero.
- Who supplies the bottleneck equipment, and who has bought turbine slots, so that the behind-the-meter sub-segment can be judged.

## 5. What is strong, to keep through a mend

- The venture rows are accurate and current. Six of six startups have the right round, amount, month and lead, from the companies' own releases.
- The federal and Texas policy events are real and dated from primary or established sources: FERC, ERCOT, PUCT, energy.gov and the Texas Tribune. The risk table's "How" and "Not known" columns make the risks usable.
- The scope is honest: sub-segments are named, and Trend 2 labels its series "power plants, not loads" instead of passing it off as load data.
