# datacenter time to power
Run 20261210T095215Z-d26cfb | geography US | built 2026-12-10T09:52:17Z | 67 sources cited

## Scope and definitions
Definition: Time to power is the elapsed duration from site commitment to firm, energized electrical capacity sufficient to operate a datacenter at target load. It runs through interconnection queue progression, transmission upgrades, utility service agreements and local permitting. [S2, S59]
In scope:
- Grid interconnection approval, transmission upgrades, substation construction and final energization for a datacenter [S1]
- Utility load studies, utility equipment procurement and regulatory approvals [S6]
- Behind-the-meter and co-located generation used to reach power faster than a grid connection (fuel cells, reciprocating engines, aeroderivatives) [S7, S8, S17]
- Large power transformer and substation equipment lead times [S6, S38]
Out of scope:
- Datacenter shell construction and IT fit-out: It is a separate build timeline of 18 to 24 months from groundbreaking to a commissioned facility, not the wait for electrical capacity.
- Power distribution inside the datacenter: It sits behind the point where the facility receives its supply, so it is not part of the wait for energization.
- Semiconductor fabrication funding: CHIPS Act funding for fabs serves the datacenter industry but does not deliver electrical capacity to a site.
Sub-segments:
- Grid-connected interconnection: Utility or grid-operator study, approval and energization of a new large load through the transmission system. [S1, S59]
- Behind-the-meter and co-located generation: On-site gas turbines, reciprocating engines and fuel cells that supply the datacenter without waiting for a grid connection. [S7, S8, S17]
- Customer-funded utility infrastructure: Datacenters pay the full cost of grid upgrades tied to their own interconnection. [S18, S151]
Terms:
- Time to power: The end-to-end duration for a utility to plan, approve and deliver grid capacity to a new large load, from interconnection request to energization. [S59, S2]
- Large load: A single-site commercial or industrial customer. FERC proposed a peak demand of at least 50 MW at 69 kV or above, outside a co-location arrangement; thresholds vary by grid operator. [S58, S19]
- Interconnection queue: The list of projects waiting for studies and approval to connect to the grid; many wait years and a share drop out. [S15]
- Behind-the-meter generation: Power generation at the site, used by the facility without passing through the public grid. [S17]
- Batch study: ERCOT's process of studying large loads in groups, set by PGRR 145 and NPRR 1325. [S83]

## Trends

### 1. Median wait from request to operation for power plants lengthened over ten years
Fact: Generation projects that began operating in 2025 waited a median 61 months from interconnection request to operation, against 63 months in 2024 and 46 months in 2020. Across ten years the median wait is 23 months longer than the 2015 value of 38 months; these are power plants in the US, not datacenter loads. [S13, S61, E1]
Chart: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (month), 22 values, 2004-01-01 to 2025-01-01; series id erw:interconnection_durations_summary|lbnl_durations:us|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2004-01-01: 30.12; 2005-01-01: 17.67; 2006-01-01: 22.52; 2007-01-01: 25.56; 2008-01-01: 21.76; 2009-01-01: 31.08; 2010-01-01: 33.51; 2011-01-01: 35.35; 2012-01-01: 31.47; 2013-01-01: 35.79; 2014-01-01: 45.71; 2015-01-01: 37.81; 2016-01-01: 43.99; 2017-01-01: 39.88; 2018-01-01: 41.87; 2019-01-01: 46.48; 2020-01-01: 46.06; 2021-01-01: 49.97; 2022-01-01: 55.16; 2023-01-01: 55.75; 2024-01-01: 62.71; 2025-01-01: 60.82

### 2. Annual requests entering the interconnection queue, with the queue stock near 2,061 GW
Fact: Generation and storage requests entering US interconnection queues, all technologies, totaled 549,988 MW in 2025, 2.5% more than in 2024 and 44.7% more than in 2020. Entries peaked at 861,011 MW in 2023, and at the end of 2025 2,061 GW of generation and storage was seeking interconnection in the US, 10% less than a year earlier. [S13, E2]
Chart: MW of requests entering the interconnection queue in the year, United States, all technologies (MW), 29 values, 1997-01-01 to 2025-01-01; series id erw:interconnection_queue_summary|queue:us:all|mw_entered
Source: Berkeley Lab, via ERW table interconnection_queue_summary, retrieved 2 October 2026.
Values (period: value): 1997-01-01: 8749; 1998-01-01: 29495; 1999-01-01: 107994; 2000-01-01: 127609.6; 2001-01-01: 167088.3; 2002-01-01: 59975.2; 2003-01-01: 61268.1; 2004-01-01: 59250.3; 2005-01-01: 90219; 2006-01-01: 161426.8; 2007-01-01: 274075.7; 2008-01-01: 264242.7; 2009-01-01: 108776.4; 2010-01-01: 120003.5; 2011-01-01: 125510; 2012-01-01: 90313.8; 2013-01-01: 84706.7; 2014-01-01: 126945.1; 2015-01-01: 148623; 2016-01-01: 213252.5; 2017-01-01: 244175.8; 2018-01-01: 319132.3; 2019-01-01: 364265; 2020-01-01: 380010.3; 2021-01-01: 577744.2; 2022-01-01: 681952.5; 2023-01-01: 861011.3; 2024-01-01: 536732.3; 2025-01-01: 549988.1

### 3. Large loads approved to energize in ERCOT grew over the past year
Fact: Large loads with ERCOT's approval to energize totaled 8,927 MW on 19 June 2026, up 29.9% from 6,874 MW on 28 May 2025. [S83, S85, S84, E3]
Chart: large loads with ERCOT's approval to energize (MW), 12 values, 2025-05-28 to 2026-06-19; series id erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 8 December 2026.
Values (period: value): 2025-05-28: 6874; 2025-07-30: 7150; 2025-08-27: 7502; 2025-10-17: 7502; 2025-11-19: 7502; 2026-01-21: 8786; 2026-02-25: 8876; 2026-03-13: 9042; 2026-03-26: 9042; 2026-04-24: 9042; 2026-05-21: 9062; 2026-06-19: 8927

### 4. ERCOT approved large loads' combined peak draw rose slightly but stays well below approvals
Fact: ERCOT's approved large loads reached 3,675 MW at their highest hour together on 19 June 2026, up 6.8% from 3,441 MW on 28 May 2025 and 4.4% below the 3,846 MW high of 25 February 2026. About 9 gigawatts has clearance to switch on, while the most these facilities have ever drawn at one time is under 4 gigawatts. [S85, E4]
Chart: ERCOT's approved large loads at their highest hour together (MW), 12 values, 2025-05-28 to 2026-06-19; series id erw:ercot_large_load_status|ercot:large_load|observed_simultaneous_peak_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 8 December 2026.
Values (period: value): 2025-05-28: 3441; 2025-07-30: 3632; 2025-08-27: 3733; 2025-10-17: 3800; 2025-11-19: 3795; 2026-01-21: 3765; 2026-02-25: 3846; 2026-03-13: 3801; 2026-03-26: 3522; 2026-04-24: 3701; 2026-05-21: 3701; 2026-06-19: 3675

## Capital
The largest public money is a loan package of USD 26.5 billion for generation and transmission to Georgia Power and Alabama Power in February 2026. The largest private rounds are Emerald AI's Series A of USD 150 million in August 2026 and GridCARE's Series A of USD 64 million in May 2026. [S102, S104, S105, S108, S123, S131, S21, S69, S91, S92]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| 2026-05 | GridCARE | Series A | 64 million USD | Sutter Hill Ventures and John Doerr (leads); National Grid Partners, Future Energy Ventures, Emerson Collective, Stanford University and existing investors | S102, S91 |
| 2026-08-25 | Emerald AI | Series A | 150 million USD | Energize Capital and DCVC | S123, S131 |
| 2026-03 | Emerald AI | Strategic funding round | 25 million USD | Energy Impact Partners (lead); NVentures, Eaton, GE Vernova, Radical Ventures, Salesforce, Samsung, Siemens, IQT | S92 |
| 2026-03 | ThinkLabs AI | Series A | 28 million USD | Energy Impact Partners (lead); NVentures, Edison International and existing investors | S104 |
| 2026-09-09 | Prometheus Hyperscale | Exempt private placement (Form D) | 30.3 million USD | [not disclosed] | S105, S108 |
| 2026-02 | Georgia Power and Alabama Power | Loan package for generation and transmission | 26.5 billion USD | Office of Energy Dominance Financing, U.S. Department of Energy | S69, S21 |

## Policy
The Bipartisan American Affordability and Jobs Act, signed on 3 December 2026, directs the Federal Energy Regulatory Commission to revise transmission pricing so datacenters pay the incremental cost of the upgrades they need, and requires a proposed rule by 3 March 2027.
- 2026-06-18 PUCT: PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users | why: Sets a new ERCOT procedure for handling grid connection requests from data centers and other large loads. | https://ftp.puc.texas.gov/public/puct-info/agency/resources/pubs/news/2026/PUCT-Approves-New-ERCOT-Process-to-Manage-Electricity-Requests-from-Data-Centers-Large-Power-Users.pdf
- 2026-09-24 DOE: Energy Department Announces Speed to Power Investments Across 26 States to Lower Electricity Costs and Improve Grid Reliability | why: DOE funds speed-to-power projects in 26 states to bring new electricity capacity online faster. | https://www.energy.gov/articles/energy-department-announces-speed-power-investments-across-26-states-lower-electricity

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| Texas interconnection approvals paused pending the ERCOT verification and audit | Governor Abbott directed on 3 August 2026 that approvals wait for a verification and audit. | What the ERCOT verification report finds, and when interconnection approvals resume. | S41, S83, S42 |
| FERC show cause orders to six grid operators are unresolved | The Federal Energy Regulatory Commission ordered PJM, MISO, SPP, CAISO, ISO-NE and NYISO on 18 June 2026 to show their large-load tariffs are just and reasonable or propose fixes. Tariff terms and cost rules for large loads stay open until the Commission acts. | How the Commission rules on the grid operators' filings. | S58, S95 |
| New federal cost rule for datacenter transmission | The Bipartisan American Affordability and Jobs Act, signed 3 December 2026, directs the Federal Energy Regulatory Commission to revise transmission pricing so datacenters pay embedded costs and the incremental costs of upgrades they need. Section 2107 states datacenter owners should bear the full cost of the service and infrastructure they require. This changes project cost for grid-connected datacenters. | The terms of the Commission's proposed rule, due by 3 March 2027, with a final rule within one year after that. | S151, S152, S155 |
| Equipment lead times | Substation transformer lead times were about 140 weeks in 2023, about 150 weeks in 2025 and now exceed 160 weeks. Utility upgrade and substation construction cannot finish before the equipment arrives, whatever the queue position. | Whether manufacturer lead times for substation transformers fall below 160 weeks in the next published survey. | S38, S63 |
| Planned datacenter capacity may not arrive on time | A report cited on 29 September 2026 found only 50% to 60% of planned US datacenter capacity was likely to come online within two years, owing to regulatory, permitting, labor and equipment limits. Delay lengthens the time to power the niche addresses. |  | S37, S39 |
| Dedicated generation depends on financing and gas supply | At another campus, Energy Transfer contracted 150 MMcf/d, enough for about 750 MW of engines ordered. | Whether Base Electron reaches financial close by 31 March 2027. | S36, S55, S27, S29 |
| Behind-the-meter delivery slower than marketed | Bloom Energy fuel cells once marketed with 90-day deployment now take 16 to 18 months for delivery, installation and commissioning of 50+ MW installations according to industry estimates. A shortcut that takes longer than advertised narrows its advantage over grid connection. | Delivered timelines for completed fuel cell installations at campus scale, available from project announcements. | S8, S7 |

Open questions:
- How much of the planned datacenter capacity will come online on schedule? One report found only 50% to 60% of planned US capacity likely to arrive within two years, and other forecasts put 30% to 50% of planned 2026 capacity at risk of delay. [S37, S80]
- Will the Base Electron gas plant in North Dakota reach financial close? The power purchase agreement lets Base Electron terminate if financial close has not occurred by 31 March 2027. [S36, S55, S29]
- What tariff changes will the six regional grid operators make to the Federal Energy Regulatory Commission's show cause orders? The Commission has not prescribed uniform tariff requirements, and five operators had filed responses by 16 November 2026, with the Southwest Power Pool's due 20 November. [S58, S95]
- Do fuel cells deliver the 90-day timeline once marketed, or the 16 to 18 months now reported? One source gives about 90 days for fuel cells while another reports 16 to 18 months for delivery, installation and commissioning of 50+ MW installations. [S7, S8]

## Companies
The companies are grid-connection and grid-study software developers (GridCARE, Emerald AI, ThinkLabs AI), datacenter developers and bridge power providers (Prometheus Hyperscale, Conduit Power, Applied Digital), power producers (Base Electron, Vistra, Talen Energy, Constellation Energy, NRG Energy), fuel cell makers (Bloom Energy, FuelCell Energy) and utilities (Portland General Electric, Georgia Power and Alabama Power). [S100, S101, S102, S104, S105, S123, S131, S21, S23, S26, S33, S34, S36, S45, S48, S49, S51, S54, S57, S69, S70, S90, S91, S92]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| GridCARE |  | Private | Grid-connection software developer | AI startup that speeds the route to market for datacenters seeking a grid connection, through its Energize platform. | Series A, USD 64 million, May 2026, led by Sutter Hill Ventures and John Doerr | 2026-05 | S91, S90, S102 |
| Emerald AI |  | Private | Datacenter grid-flexibility software developer | Builds technology that turns datacenters into flexible assets for the power grid, aimed at faster grid connection. | Series A, USD 150 million, August 2026, co-led by Energize Capital and DCVC | 2026-08-25 | S123, S92, S131 |
| ThinkLabs AI |  | Private | Grid-study software developer | AI-powered grid intelligence company that compresses power grid studies from years to minutes. | Series A, USD 28 million, March 2026, led by Energy Impact Partners | 2026-03 | S92, S104 |
| Prometheus Hyperscale |  | Private | Datacenter developer with bridge power | Partnered with Conduit Power on hybrid bridge and back-up power for datacenters co-located at ENGIE carbon-free facilities in Texas. | Early Stage VC, USD 30.3 million, September 2026 | 2026-09-09 | S100, S105 |
| Conduit Power |  | Private | Bridge and distributed power provider | Specializes in distributed natural gas and battery generation; backed by Grey Rock Investment Partners. | [not disclosed] | 2025-09 | S100, S101 |
| Applied Digital | APLD | Public | Datacenter campus developer | Develops datacenter campuses with dedicated generation; signed the Base Electron power purchase agreement on 4 October 2026 and proposed USD 1.49 billion of senior secured notes on 7 December 2026. |  | 2026-12-07 | S36, S45, S54 |
| Talen Energy | TLN | Public | Power producer | Supplies up to 1,920 MW to Amazon Web Services through 2042 under a revised power purchase agreement, in a front-of-the-meter model. |  | 2026-04 | S34, S57 |
| Constellation Energy | CEG | Public | Power producer | Holds long-term power purchase agreements with hyperscalers. |  | 2025-10 | S26 |
| NRG Energy | NRG | Public | Power producer | Holds long-term power purchase agreements with hyperscalers. |  | 2025-10 | S26 |
| Bloom Energy | BE | Public | Fuel cell maker | Supplies solid oxide fuel cells for onsite datacenter power; Brookfield expanded its financing partnership with Bloom from USD 5 billion to USD 25 billion on 30 June 2026. |  | 2026-06-30 | S49, S51, S23 |
| FuelCell Energy | FCEL | Public | Fuel cell maker | Signed its first Capacity Reservation Agreement. |  | 2026-09 | S48 |
| Portland General Electric | POR | Public | Utility | Executed five contracts with datacenter customers for 430 MW in 2025 and early 2026. |  | 2026 | S33 |
| Georgia Power and Alabama Power |  | Subsidiary | Utility | Subsidiaries of Southern Company; recipients of a USD 26.5 billion federal loan package financing generation and transmission as datacenter load grows in Georgia. | [not disclosed] | 2026-02 | S69, S70, S21 |

## Timing
Stage: deploying. ERCOT reported 40 energized large-load requests. About 50 GW of datacenter capacity was operating in the United States at the end of 2025, according to the Federal Energy Regulatory Commission. [S10, S63, S73, S83]
Evidence:
- ERCOT reported 40 energized large-load requests. [S83]
- About 50 GW of datacenter capacity was operating in the United States at the end of 2025, according to the Federal Energy Regulatory Commission. [S10]
- Bridge gensets and temporary power are deploying in 2026 to 2027, while large co-located gas plants reach a final investment decision in 2026 to 2027, with first power often 2028 or later. [S73, S9, S68]
The last twelve months:
- 2026-12-03: The Bipartisan American Affordability and Jobs Act was signed into law, with provisions to make datacenter grid connection easier and to charge datacenters for the transmission upgrades they need. [S111, S151, S152]
- 2026-09-09: Prometheus Hyperscale: Exempt private placement (Form D), USD 30.3 million. [S105, S108]
- 2026-08-25: Emerald AI raised USD 150 million in a Series A at a USD 1.05 billion valuation, co-led by Energize Capital and DCVC. [S123]
- 2026-08-03: Governor Abbott directed on 3 August 2026 that approvals wait for a verification and audit. [S41, S83, S42]
- 2026-06-18: The Federal Energy Regulatory Commission issued six show cause orders, one to each regional grid operator, on large-load interconnection. [S58, S17]
- 2026-05: GridCARE raised a USD 64 million Series A led by Sutter Hill Ventures and John Doerr. [S102, S114]
- 2026-03: ThinkLabs AI: Series A, USD 28 million, led by Energy Impact Partners (lead); NVentures, Edison International and existing investors. [S104]
- 2026-02: Georgia Power and Alabama Power: Loan package for generation and transmission, USD 26.5 billion from the U.S. Department of Energy. [S69, S21]

## References
- E1 (erw): ERW table interconnection_durations_summary 
- E2 (erw): ERW table interconnection_queue_summary 
- E3 (erw): ERW table ercot_large_load_status 
- E4 (erw): ERW table ercot_large_load_status 
- S1 (web): Data Center Time to Power: How Campuses Speed AI Deployment https://www.hanwhadatacenters.com/blog/data-center-time-to-power-how-campuses-speed-ai-deployment/
- S2 (web): Data Center Time-to-Power: From Site to Energization https://gpuleaseindex.com/time-to-power/data-center-time-to-power
- S6 (web): How Long Does It Take to Power a Data Center? - Electrical Contractor Magazine https://www.ecmag.com/magazine/articles/article-detail/how-long-does-it-take-to-power-a-data-center
- S7 (web): How Data Centers Are Powered: 90 Days to 7 Years https://gr1d.us/insights/how-data-centers-are-powered
- S8 (web): The $350 Million Shortcut: Why Data Centers Are Ditching the Grid Instead of Waiting 7 Years for Power https://avanzaenergy.substack.com/p/data-centers-are-killing-the-grid
- S9 (web): U.S. Data Center Power Demand Expected to Climb to 41 GW in 2026: Goldman Sachs https://www.publicpower.org/periodical/article/us-data-center-power-demand-expected-climb-41-gw-2026-goldman-sachs
- S10 (web): 50 GW of data centers online at end of 2025, with MISO seeing strongest growth: FERC https://www.utilitydive.com/news/data-centers-miso-ferc-market-report/815831/
- S13 (web): Data Center Power Demand and Grid Queues by Region https://commercialbuildersandcontractors.com/data-center-power-interconnection/
- S15 (web): The Interconnection Queue Continues to Be a Barrier to US Economic Competitiveness - RMI https://rmi.org/resources/interconnection-reform-ai-data-centers-generator-queues/
- S17 (web): FERC Data Center Orders Accelerate Grid Connection - AAF https://www.americanactionforum.org/insight/ferc-data-center-orders-accelerate-grid-connection/
- S18 (web): US Grids Get 60 Days to Fix AI Data Center Power [2026] https://tech-insider.org/ferc-grid-order-ai-data-center-power-2026/
- S19 (web): FERC RM26-4 Is Now Law. Here Is What Data Center Developers Need to Do. https://build.inc/insights/ferc-rm26-4-large-load-interconnection-data-centers
- S21 (web): DOE loan financing for AI data centers · Compute Law Blog https://computelaw.blog/deals/doe-loan-financing-ai-data-centers/
- S23 (web): What is So Hard About Behind-The-Meter Power For Datacenters? Part 1 https://newsletter.semianalysis.com/p/what-is-so-hard-about-behind-the
- S26 (web): Data center developers turn to distributed behind-the-meter power https://www.spglobal.com/market-intelligence/en/news-insights/articles/2025/10/data-center-developers-turn-to-distributed-behind-the-meter-power-94174247
- S27 (web): What is So Hard About Behind-The-Meter Power For Datacenters? Part 1 - The Bold News https://theboldnews.com/what-is-so-hard-about-behind-the-meter-power-for-datacenters-part-1/
- S29 (web): MISO and PJM Interconnection Queue Delays for Data Centers · Megawatt Horizon https://megawatthorizon.com/posts/miso-and-pjm-interconnection-queue-delays-for-data-centers
- S33 (web): PORTLAND GENERAL ELECTRIC CO /OR/ - Form 8-K - FY2026 https://www.sec.gov/Archives/edgar/data/0000784977/000119312526052759/por-ex99_1.htm
- S34 (web): Talen Energy Corp - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001622536/000162253626000036/tln-20260331.htm
- S35 (web): 022 https://frmpwr.substack.com/p/022-the-bridge-to-the-grid
- S36 (web): Applied Digital Corp. - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001144879/000114487926000059/apld-20260831.htm
- S37 (web): Data Center Interconnection Barriers Tested https://www.abacusnews.com/data-center-interconnection-barriers/
- S38 (web): Why AI Data Center Projects Face Years of Delays After Approval https://www.datacenterknowledge.com/energy-power-supply/why-ai-data-center-projects-face-years-of-delays-after-approval
- S39 (web): The Data Center Supply Chain Crisis, 2024–2026 https://savrn.com/research/data-center-supply-chain-crisis
- S41 (web): Data Center Delay Tracker Update: September 7, 2026 · SAVRN https://savrn.com/blog/data-center-delay-tracker-update-2026-09-07
- S42 (web): The rules and risks are changing for Texas data centers - Lexology https://www.lexology.com/library/detail.aspx?g=ef68347a-6f2c-4b0f-b0c1-61642d806efd
- S45 (web): Applied Digital Announces Proposed Offering of $1.49 Billion of Senior Secured Notes to Fund a data center at Delta Forge 1 https://www.globenewswire.com/news-release/2026/12/07/3416756/0/en/applied-digital-announces-proposed-offering-of-1-49-billion-of-senior-secured-notes-to-fund-a-data-center-at-delta-forge-1.html
- S48 (web): FUELCELL ENERGY INC - Form 8-K - FY2026 https://www.sec.gov/Archives/edgar/data/0000886128/000110465926104498/fcel-20260902xex99d1.htm
- S49 (web): Fuel Cells as a Data Center Asset https://energychangemakers.com/fuel-cells-gain-ground-in-data-centers/
- S51 (web): Bloom Energy signs $5bn partnership with Brookfield to deploy fuel cell tech at AI data centers - DCD https://www.datacenterdynamics.com/en/news/bloom-energy-signs-5bn-partnership-with-brookfield-to-deploy-fuel-cell-tech-across-ai-data-centers/
- S54 (web): Applied Digital, Base Electron 1,200 MW Deal: CRE Read https://pacificsoftwareventures.com/newsroom/applied-digital-base-electron-1200-mw-power-agreement-data-center-commercial-real-estate
- S55 (web): Applied Digital’s 1.2 GW North Dakota Power Deal Faces Financing Test https://americanbuildout.com/applied-digitals-1-2-gw-north-dakota-power-deal-faces-financing-test/
- S57 (web): Vistra vs. Constellation vs. Talen Energy: Which Nuclear-Heavy Stock Is the Better AI-Power Bet? https://finance.yahoo.com/energy/articles/vistra-vs-constellation-vs-talen-012500911.html
- S58 (web): FERC Interconnection Queue Reform 2026: EPC Guide https://www.reslink.org/blogs/ferc-interconnection-reform/
- S59 (web): Why utilities are accelerating data center interconnection| Eaton https://www.eaton.com/us/en-us/markets/utilities/load-growth/surging-data-center-demand/accelerating-data-center-grid-interconnection.html
- S61 (web): Interconnection queues: why data center grid power takes years https://secondwatt.com/resources/interconnection-queue-data-centers
- S63 (web): U.S. Data Center Infrastructure: The Binding Constraint (Mid-2026) https://www.globaldatacenterhub.com/p/us-data-center-infrastructure-the
- S68 (web): DOE Announces $17.5B Nuclear Power Loans, For Data Center-Created Demand https://www.inkfreenews.com/2026/06/24/doe-announces-17-5b-nuclear-power-loans-for-data-center-created-demand/
- S69 (web): Powering America’s AI Future, Data Center Resource Hub https://www.energy.gov/powering-americas-ai-future-data-center-resource-hub
- S70 (web): Georgia Power gets largest federal energy loan to aid data center expansion https://www.ajc.com/business/2026/02/georgia-power-gets-largest-federal-energy-loan-to-aid-data-center-expansion/
- S73 (web): Behind-the-Meter Generation for AI Data Centers: A Full Guide When Utility Interconnection Queues Stretch Years https://www.insidedeeptech.com/behind-the-meter-generation-ai-data-centers-full-guide/
- S80 (web): Data Center Power Infrastructure: Why Electricity, Not Chips, Is the 2026 Bottleneck - Core Insights Review https://www.coradvisors.net/2026/08/data-center-power-infrastructure.html
- S83 (web): ERCOT Large Load Interconnection Queue, 2026 https://www.aixenergy.io/ercot-large-load-interconnection-queue/
- S84 (web): Texas Data Center Power: Queue, Pause and SB 6 - LoadAtlas https://theloadatlas.com/
- S85 (web): ERCOT Data Center Queue and Energized Capacity https://www.globaldatacenterhub.com/p/data-center-queue-energized-capacity
- S90 (web): GridCARE Raises $64 Million to Squeeze More Power out of Grids - ESG Today https://www.esgtoday.com/gridcare-raises-64-million-to-squeeze-more-power-out-of-grids/
- S91 (web): GridCARE raises $64m in Series A funding round - DCD https://www.datacenterdynamics.com/en/news/gridcare-raises-64m-in-series-a-funding-round/
- S92 (web): Emerald AI and Nvidia aim to offer a fast pass for data center grid connects, partnering with power producers and raising new funds https://fortune.com/2026/03/31/emerald-ai-nvidia-fast-pass-data-center-grid-connects/
- S95 (web): FERC Show Cause Orders Signal Broad Reform to Large Load Interconnection Policies https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies
- S100 (web): Prometheus Hyperscale and Conduit Power Form Partnership to Accelerate Speed-to-Market for AI Data Centers in Texas https://www.prometheushyperscale.com/news/prometheus-hyperscale-and-conduit-power-partnership
- S101 (web): Hybrid Power for AI Data Centers https://www.indexbox.io/blog/prometheus-conduit-partner-on-hybrid-power-for-texas-ai-data-centers/
- S102 (web): GridCARE Raises $64 Million Series A from Leading AI and Energy Investors to Create a New Category: Power Acceleration for AI https://www.businesswire.com/news/home/20260514546216/en/GridCARE-Raises-$64-Million-Series-A-from-Leading-AI-and-Energy-Investors-to-Create-a-New-Category-Power-Acceleration-for-AI
- S104 (web): ThinkLabs AI Closes $28M Series A https://www.thesaasnews.com/news/thinklabs-ai-closes-28m-series-a/
- S105 (web): Prometheus Hyperscale Valuation & Funding History https://www.caplight.com/company/prometheushyperscale
- S108 (web): Form D · Prometheus Hyperscale https://app.edgar.tools/filing/2145894/0002145894-26-000002/formd
- S111 (web): Why Data Centers are Going Behind the Meter • Bipartisan Policy Center https://bipartisanpolicy.org/explainer/why-data-centers-are-going-behind-the-meter/
- S113 (web): Updated: Texas Data Center Critical Dates and Procedures Following the 2026 Elections - Gibson Dunn https://www.gibsondunn.com/texas-data-center-critical-dates-and-procedures-following-the-2026-elections/
- S114 (web): GridCARE Raises $64 Million Series A from Leading AI and Energy Investors to Create a New Category: Power Acceleration for AI https://finance.yahoo.com/sectors/energy/articles/gridcare-raises-64-million-series-110000185.html
- S123 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://finance.yahoo.com/technology/ai/articles/emerald-ai-raises-150-million-131500249.html
- S131 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://www.morningstar.com/news/business-wire/20260825127649/emerald-ai-raises-150-million-series-a-at-105-billion-valuation-to-scale-power-flexible-ai-data-centers
- S151 (web): Guide to the Impacts of the Bipartisan American Affordability and Jobs Act of 2026 - Earthjustice https://earthjustice.org/feature/bipartisan-american-affordability-and-jobs-act-2026-impact-guide
- S152 (web): BAAJA Explained: What the 2026 Permitting Law Changes for Energy Projects and Data Centers https://www.environmentenergyleader.com/articles/45628-baaja-explained
- S155 (web): Bipartisan American Affordability and Jobs Act of 2026: Key Data Center, Power, and Grid Implications https://natlawreview.com/article/bipartisan-american-affordability-and-jobs-act-2026-key-data-center-power-and-grid
