# datacenter time to power
Run 20261210T093630Z-85afbc | geography US | built 2026-12-10T09:36:31Z | 67 sources cited

## Scope and definitions
Definition: Time to power is the end-to-end duration for a utility to plan, approve and deliver electrical grid capacity to a new large load, from the first interconnection request to full energization. It is driven by interconnection queue progression, transmission upgrade timelines, utility service agreement execution and local permitting. [S59, S2]
In scope:
- Interconnection queue progression, utility load studies and service agreements [S2, S6]
- Transmission upgrade planning, substation construction and final energization [S1, S6]
- Equipment procurement that gates energization, such as large power transformers and generators [S6, S7, S38]
- Local permitting and state and federal rules on large-load connection [S2, S42, S58]
- Onsite and behind-the-meter generation used to energize a datacenter without waiting for the grid [S1, S7, S8]
Out of scope:
- Construction of the datacenter shell and IT fit-out: It is the building clock, not the power-delivery clock; a shell typically takes 18 to 24 months from groundbreaking to commissioning.
- Funding for chip and memory fabrication plants: It supports the datacenter's equipment supply, not delivery of electrical capacity to the site.
Sub-segments:
- Grid-only interconnection: A datacenter waits for the utility or grid operator to study, approve and build its connection; queues run five to seven years in major markets. [S1, S13]
- Behind-the-meter and co-located generation: Onsite gas engines, turbines and fuel cells, or plants beside the campus, supply power while or instead of waiting for the grid. [S7, S8, S73]
- Battery storage at the datacenter: Battery systems are used behind the meter to support faster connection. [S71, S72, S75]
Terms:
- Large load: A single-site customer drawing a large amount of power. [S19, S58, S97]
- Approval to energize: ERCOT's clearance for an approved large load to begin drawing power. [S83, S85]
- Behind-the-meter: Power generated onsite and not delivered through the public grid connection. [S7, S25]
- Batch study: ERCOT's grouped review of large-load interconnection requests, set by PGRR 145 and NPRR 1325. [S83]
- Interconnection queue: The list of generation, storage or load requests waiting for study and approval to connect to the grid. [S13, S12]

## Trends

### 1. Median wait for power projects to start operating has lengthened over a decade
Fact: Generation projects that began operating in 2025 waited a median of 60.8 months from interconnection request to operation, 3% (1.9 months) less than the 62.7 months for projects that began operating in 2024. The median was 32% (14.8 months) higher than the 46.1 months in 2020 and 61% (23.0 months) higher than the 37.8 months in 2015. [S13, S61, E1]
Chart: median months from interconnection request to operation, projects that began operating in the year (Berkeley Lab), United States (month), 22 values, 2004-01-01 to 2025-01-01; series id erw:interconnection_durations_summary|lbnl_durations:us|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2004-01-01: 30.12; 2005-01-01: 17.67; 2006-01-01: 22.52; 2007-01-01: 25.56; 2008-01-01: 21.76; 2009-01-01: 31.08; 2010-01-01: 33.51; 2011-01-01: 35.35; 2012-01-01: 31.47; 2013-01-01: 35.79; 2014-01-01: 45.71; 2015-01-01: 37.81; 2016-01-01: 43.99; 2017-01-01: 39.88; 2018-01-01: 41.87; 2019-01-01: 46.48; 2020-01-01: 46.06; 2021-01-01: 49.97; 2022-01-01: 55.16; 2023-01-01: 55.75; 2024-01-01: 62.71; 2025-01-01: 60.82

### 2. Large loads with ERCOT's approval to energize fell in the report of 19 June 2026
Fact: Large loads with ERCOT's approval to energize: 8,927 MW in the report of 19 June 2026, against 6,874 in the report of 28 May 2025. The figure was 1% (135 MW) below its highest value of 9,062 MW, in the report dated 21 May 2026. [S83, S85, S84, E2]
Chart: large loads with ERCOT's approval to energize (MW), 12 values, 2025-05-28 to 2026-06-19; series id erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 8 December 2026.
Values (period: value): 2025-05-28: 6874; 2025-07-30: 7150; 2025-08-27: 7502; 2025-10-17: 7502; 2025-11-19: 7502; 2026-01-21: 8786; 2026-02-25: 8876; 2026-03-13: 9042; 2026-03-26: 9042; 2026-04-24: 9042; 2026-05-21: 9062; 2026-06-19: 8927

### 3. Summed monthly peaks of ERCOT's approved large loads sit well below approvals
Fact: ERCOT's approved large loads' own monthly peaks added together: 3,900 MW in the report of 19 June 2026, against 3,489 in the report of 28 May 2025. Of the 9,456 MW approved to energize, ERCOT observed a non-simultaneous monthly peak of 5,115 MW in October. [S83, E3]
Chart: ERCOT's approved large loads' own monthly peaks added together (MW), 12 values, 2025-05-28 to 2026-06-19; series id erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 8 December 2026.
Values (period: value): 2025-05-28: 3489; 2025-07-30: 3820; 2025-08-27: 3694; 2025-10-17: 4126; 2025-11-19: 4185; 2026-01-21: 3977; 2026-02-25: 3998; 2026-03-13: 3883; 2026-03-26: 4004; 2026-04-24: 4008; 2026-05-21: 3900; 2026-06-19: 3900

## Capital
The largest public money in the rows is a loan package of USD 26.5 billion for generation and transmission to Georgia Power and Alabama Power, Southern Company subsidiaries, in February 2026. The largest private rounds are a Series A of USD 150 million for Emerald AI in August 2026 and a Series A of USD 64 million for GridCARE in May 2026. [S102, S116, S123, S126, S133, S138, S139, S21, S69, S91, S92]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| 2026-02 | Georgia Power and Alabama Power (Southern Company subsidiaries) | Loan package for generation and transmission | 26.5 billion USD | Office of Energy Dominance Financing (U.S. Department of Energy) | S69, S21 |
| 2026-08 | Emerald AI | Series A | 150 million USD | Energize Capital and DCVC (co-leads) | S116 |
| 2026-05 | GridCARE | Series A | 64 million USD | Sutter Hill Ventures and John Doerr (leads), National Grid Partners, Future Energy Ventures | S102, S91 |
| 2026-09 | Prometheus Hyperscale | Exempt private placement (Form D) | 30.3 million USD | [not disclosed] | S138, S139, S133 |
| 2026-03 | ThinkLabs | Series A | 28 million USD | Energy Impact Partners | S123, S126 |
| 2026-03 | Emerald AI | Strategic funding round | 25 million USD | Energy Impact Partners (lead), NVentures | S92 |

## Policy
On 18 June 2026 the Federal Energy Regulatory Commission issued six show cause orders, one to each regional grid operator it regulates, requiring each to show that its large-load interconnection tariff is just and reasonable or propose fixes.
- 2026-06-18 PUCT: PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users | why: Sets a new ERCOT procedure for handling grid connection requests from data centers and other large loads. | https://ftp.puc.texas.gov/public/puct-info/agency/resources/pubs/news/2026/PUCT-Approves-New-ERCOT-Process-to-Manage-Electricity-Requests-from-Data-Centers-Large-Power-Users.pdf
- 2026-09-24 DOE: Energy Department Announces Speed to Power Investments Across 26 States to Lower Electricity Costs and Improve Grid Reliability | why: DOE funds grid projects in 26 states aimed at connecting new electricity supply and load faster. | https://www.energy.gov/articles/energy-department-announces-speed-power-investments-across-26-states-lower-electricity

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| ERCOT interconnection approvals remain paused during the Texas audit. | Large-load approvals in the largest datacenter queue stay frozen while ERCOT verifies projects. |  | S41, S42 |
| FERC's large-load show cause orders to the six regional grid operators are unresolved. | Large-load connection rules differ by region until FERC acts on the responses; five operators filed by 16 November 2026 and SPP's was due 20 November. | How FERC rules on the filed responses. | S58, S95 |
| Transformer and substation equipment lead times exceed 160 weeks. | Utility upgrades needed for energization wait on equipment regardless of queue position. | Whether lead times shorten in 2027; check manufacturer backlog disclosures. | S38, S63, S9 |
| Fuel cell delivery has taken longer than the early marketing claim. | Fuel cells were marketed at about 90 days, but 50+ MW installations now take 16-18 months, which narrows the speed advantage over the grid. | Actual delivery times on Bloom Energy's 2026 orders. | S7, S8 |
| Gas supply and air permits for behind-the-meter campuses do not match what is ordered. | Energy Transfer contracted 150 MMcf/d to the Nexus Hubbard campus, enough for about 750 MW. |  | S27 |
| Planned datacenter capacity may not arrive on schedule. | A 29 September 2026 report cited said only 50% to 60% of planned U.S. datacenter capacity was likely to come online within two years, so queue and permit demand may be overstated. | How much of the capacity scheduled for 2026 enters service. | S37, S86 |

Open questions:
- What uniform large-load rules will follow the Federal Energy Regulatory Commission's show cause orders? Responses were due from the grid operators in November 2026, and the orders do not prescribe uniform tariff requirements. [S95, S58]
- How fast can fuel cells be delivered at campus scale? Fuel cells were marketed at about 90 days, while current industry estimates for 50+ MW installations are 16 to 18 months. [S7, S8]

## Companies
The companies are power producers such as Talen Energy, Vistra, Constellation Energy and NRG Energy, the utility Portland General Electric, fuel cell makers, battery storage suppliers, datacenter developers with dedicated or bridge generation, and software startups working on grid connection and grid studies. [S100, S101, S102, S116, S123, S133, S138, S139, S26, S33, S34, S4, S48, S49, S51, S57, S72, S91, S92, S93]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| Talen Energy | TLN | Public | Power producer, grid-connected supply | Supplies Amazon Web Services under a revised power purchase agreement of up to 1,920 MW through 2042; the move to the revised agreement occurred in April 2026. |  | 2026-04 | S34, S57 |
| Constellation Energy | CEG | Public | Power producer, grid-connected supply | Holds long-term power purchase agreements with hyperscalers. |  | 2025 | S26 |
| NRG Energy | NRG | Public | Power producer, grid-connected supply | Holds long-term power purchase agreements with hyperscalers. |  | 2025 | S26 |
| Portland General Electric | POR | Public | Utility, grid-connected service | Executed five contracts with datacenter customers for 430 MW in 2025 and the first part of 2026. |  | 2026 | S33 |
| Bloom Energy | BE | Public | Fuel cell maker, behind-the-meter generation | Supplies solid oxide fuel cells for datacenters; Brookfield and Bloom expanded their power partnership from USD 5 billion to USD 25 billion on 30 June 2026. |  | 2026-06 | S49, S51 |
| FuelCell Energy | FCEL | Public | Fuel cell maker, behind-the-meter generation | Signed its first Capacity Reservation Agreement. |  | 2026-09 | S48 |
| GridCARE |  | Private | Grid capacity software, interconnection | AI startup working to shorten the route to market for datacenters seeking a grid connection; a Stanford Sustainability Accelerator spinout. | Series A, USD 64 million, May 2026, led by Sutter Hill Ventures and John Doerr | 2026-05 | S91, S93, S102 |
| Emerald AI |  | Private | Grid flexibility software for datacenters | AI datacenter grid flexibility technology company offering a faster path to grid connection. | Series A, USD 150 million, August 2026, co-led by Energize Capital and DCVC | 2026-08 | S116, S92, S4 |
| ThinkLabs |  | Private | Grid study software | Uses AI to compress power grid studies from years to minutes. | Series A, USD 28 million, March 2026, led by Energy Impact Partners | 2026-03 | S92, S123, S4 |
| Prometheus Hyperscale |  | Private | Datacenter developer with bridge power | Partnered with Conduit Power on 3 September 2025 for hybrid bridge and back-up power at datacenters co-located at ENGIE carbon-free energy facilities in Texas. | USD 30.3 million, September 2026, exempt private placement | 2026-09 | S100, S133, S138, S139 |
| Conduit Power |  | Private | Distributed gas and battery generation | Specializes in distributed natural gas and battery generation; backed by Grey Rock Investment Partners. | [not disclosed] | 2025-09 | S101, S100 |
| Fluence | FLNC | Public | Battery storage supplier | Booked its first behind-the-meter datacenter order, worth about USD 300 million, in the quarter ended 30 June 2026. |  | 2026-07 | S72 |
| Tesla | TSLA | Public | Battery storage supplier | Supplies Megapack storage at scale. |  | 2026 | S72 |

## Timing
Stage: deploying. ERCOT reported 40 energized large-load requests. [S10, S25, S5, S83, S85]
Evidence:
- ERCOT reported 40 energized large-load requests. [S83]
- Datacenter leaders expected about 30% of sites to use onsite power as a primary source alongside the grid by 2030, 2.3 times more than seven months earlier. [S25, S13, S28]
- Grid connection is the constraint: ERCOT's approved loads have drawn under 4 gigawatts at one time against about 9 gigawatts cleared, and queues run several years. [S85, S5]
The last twelve months:
- 2026-12-03: The Bipartisan American Affordability and Jobs Act was signed into law on 3 December 2026, with provisions that make datacenter interconnection faster and more predictable. [S149]
- 2026-12: Vistra, Diamondback Energy and Helix Digital Infrastructure announced on 2 December 2026 a joint venture under a signed 15-year power purchase agreement for an unnamed frontier AI laboratory. [S35, S20, S91]
- 2026-09-21: Governor Greg Abbott ordered the Texas Commission on Environmental Quality on 21 September 2026 to halt all permit issuance for datacenter projects. [S151, S88]
- 2026-09: Prometheus Hyperscale: Exempt private placement (Form D), USD 30.3 million. [S138, S139, S133]
- 2026-08: Emerald AI raised USD 150 million in a Series A round co-led by Energize Capital and DCVC. [S116]
- 2026-06-18: The Federal Energy Regulatory Commission issued six Section 206 show cause orders on 18 June 2026, one each to PJM, MISO, SPP, CAISO, ISO-NE and NYISO, on large-load interconnection. [S58, S17]
- 2026-05: GridCARE: Series A, USD 64 million, led by Sutter Hill Ventures and John Doerr (leads), National Grid Partners, Future Energy Ventures. [S102, S91]
- 2026-03: ThinkLabs: Series A, USD 28 million, led by Energy Impact Partners. [S123, S126]
- 2026-02: Georgia Power and Alabama Power (Southern Company subsidiaries): Loan package for generation and transmission, USD 26.5 billion from the U.S. Department of Energy. [S69, S21]

## References
- E1 (erw): ERW table interconnection_durations_summary 
- E2 (erw): ERW table ercot_large_load_status 
- E3 (erw): ERW table ercot_large_load_status 
- S1 (web): Data Center Time to Power: How Campuses Speed AI Deployment https://www.hanwhadatacenters.com/blog/data-center-time-to-power-how-campuses-speed-ai-deployment/
- S2 (web): Data Center Time-to-Power: From Site to Energization https://gpuleaseindex.com/time-to-power/data-center-time-to-power
- S4 (web): How Long It Takes to Power a Data Center in 2026: U.S. Market-by-Market Guide https://www.constructionowners.com/insights/how-long-it-actually-takes-to-power-a-data-center-in-2026-a-u-s-market-by-market-reality-check
- S5 (web): What Is Time to Power? Why It Decides Data-Centre Sites https://www.sitepower.ai/answers/what-is-time-to-power
- S6 (web): How Long Does It Take to Power a Data Center? - Electrical Contractor Magazine https://www.ecmag.com/magazine/articles/article-detail/how-long-does-it-take-to-power-a-data-center
- S7 (web): How Data Centers Are Powered: 90 Days to 7 Years https://gr1d.us/insights/how-data-centers-are-powered
- S8 (web): The $350 Million Shortcut: Why Data Centers Are Ditching the Grid Instead of Waiting 7 Years for Power https://avanzaenergy.substack.com/p/data-centers-are-killing-the-grid
- S9 (web): U.S. Data Center Power Demand Expected to Climb to 41 GW in 2026: Goldman Sachs https://www.publicpower.org/periodical/article/us-data-center-power-demand-expected-climb-41-gw-2026-goldman-sachs
- S10 (web): 50 GW of data centers online at end of 2025, with MISO seeing strongest growth: FERC https://www.utilitydive.com/news/data-centers-miso-ferc-market-report/815831/
- S12 (web): Can US Interconnection Queues Survive Data Center-Driven Load Growth? https://www.ascendanalytics.com/blog/large-load-interconnection-queues-data-center-grid-access
- S13 (web): Data Center Power Demand and Grid Queues by Region https://commercialbuildersandcontractors.com/data-center-power-interconnection/
- S17 (web): FERC Data Center Orders Accelerate Grid Connection - AAF https://www.americanactionforum.org/insight/ferc-data-center-orders-accelerate-grid-connection/
- S19 (web): FERC RM26-4 Is Now Law. Here Is What Data Center Developers Need to Do. https://build.inc/insights/ferc-rm26-4-large-load-interconnection-data-centers
- S20 (web): Overbuilt Infrastructure, Underexamined Risk: Financing the Data Center Boom https://taylorhudak.substack.com/p/overbuilt-infrastructure-underexamined
- S21 (web): DOE loan financing for AI data centers · Compute Law Blog https://computelaw.blog/deals/doe-loan-financing-ai-data-centers/
- S25 (web): Onsite gas turbines, reciprocating engines to power Meta data center https://www.power-eng.com/onsite-power/onsite-gas-turbines-reciprocating-engines-to-power-meta-data-center/
- S26 (web): Data center developers turn to distributed behind-the-meter power https://www.spglobal.com/market-intelligence/en/news-insights/articles/2025/10/data-center-developers-turn-to-distributed-behind-the-meter-power-94174247
- S27 (web): What is So Hard About Behind-The-Meter Power For Datacenters? Part 1 - The Bold News https://theboldnews.com/what-is-so-hard-about-behind-the-meter-power-for-datacenters-part-1/
- S28 (web): Engine Power Plants Surge as Data Centers Drive Unprecedented Demand https://www.powermag.com/engine-power-plants-surge-as-data-centers-drive-unprecedented-demand/
- S33 (web): PORTLAND GENERAL ELECTRIC CO /OR/ - Form 8-K - FY2026 https://www.sec.gov/Archives/edgar/data/0000784977/000119312526052759/por-ex99_1.htm
- S34 (web): Talen Energy Corp - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001622536/000162253626000036/tln-20260331.htm
- S35 (web): 022 https://frmpwr.substack.com/p/022-the-bridge-to-the-grid
- S36 (web): Applied Digital Corp. - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001144879/000114487926000059/apld-20260831.htm
- S37 (web): Data Center Interconnection Barriers Tested https://www.abacusnews.com/data-center-interconnection-barriers/
- S38 (web): Why AI Data Center Projects Face Years of Delays After Approval https://www.datacenterknowledge.com/energy-power-supply/why-ai-data-center-projects-face-years-of-delays-after-approval
- S41 (web): Data Center Delay Tracker Update: September 7, 2026 · SAVRN https://savrn.com/blog/data-center-delay-tracker-update-2026-09-07
- S42 (web): The rules and risks are changing for Texas data centers - Lexology https://www.lexology.com/library/detail.aspx?g=ef68347a-6f2c-4b0f-b0c1-61642d806efd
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
- S69 (web): Powering America’s AI Future, Data Center Resource Hub https://www.energy.gov/powering-americas-ai-future-data-center-resource-hub
- S71 (web): How BTM battery storage is providing an edge in the race for power https://energizecapital.substack.com/p/how-btm-battery-storage-is-providing
- S72 (web): Battery Energy Storage: The Companies Behind AI Data Center Power https://measuredai.substack.com/p/battery-energy-storage-ai-data-center
- S73 (web): Behind-the-Meter Generation for AI Data Centers: A Full Guide When Utility Interconnection Queues Stretch Years https://www.insidedeeptech.com/behind-the-meter-generation-ai-data-centers-full-guide/
- S75 (web): Data centers can tap batteries, microgrids for faster interconnection: NEMA https://www.utilitydive.com/news/data-centers-can-tap-batteries-microgrids-for-faster-interconnection-nema/811850/
- S83 (web): ERCOT Large Load Interconnection Queue, 2026 https://www.aixenergy.io/ercot-large-load-interconnection-queue/
- S84 (web): Texas Data Center Power: Queue, Pause and SB 6 - LoadAtlas https://theloadatlas.com/
- S85 (web): ERCOT Data Center Queue and Energized Capacity https://www.globaldatacenterhub.com/p/data-center-queue-energized-capacity
- S86 (web): Data Center Power Capacity 2026: The Real Bottleneck Behind the AI Boom - Core Insights Review https://www.coradvisors.net/2026/09/data-center-power-capacity-2026.html
- S88 (web): Texas Freezes Data Center Permits: Time-to-Power Is Now Political https://smartlandenergy.com/texas-data-center-permit-freeze-what-it-means-for-time-to-power/
- S91 (web): GridCARE raises $64m in Series A funding round - DCD https://www.datacenterdynamics.com/en/news/gridcare-raises-64m-in-series-a-funding-round/
- S92 (web): Emerald AI and Nvidia aim to offer a fast pass for data center grid connects, partnering with power producers and raising new funds https://fortune.com/2026/03/31/emerald-ai-nvidia-fast-pass-data-center-grid-connects/
- S93 (web): GridCare raises $64M to speed up AI data center projects - SiliconANGLE https://siliconangle.com/2026/05/15/gridcare-raises-64m-speed-ai-data-center-projects/
- S95 (web): FERC Show Cause Orders Signal Broad Reform to Large Load Interconnection Policies https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies
- S97 (web): PUCT adopts the SB 6 large load interconnection rule, requires $50,000 per megawatt of security and drops the interconnection fee · Texas AI Docket https://texasaidocket.com/item/tx-2026-0187/
- S100 (web): Prometheus Hyperscale and Conduit Power Form Partnership to Accelerate Speed-to-Market for AI Data Centers in Texas https://www.prometheushyperscale.com/news/prometheus-hyperscale-and-conduit-power-partnership
- S101 (web): Hybrid Power for AI Data Centers https://www.indexbox.io/blog/prometheus-conduit-partner-on-hybrid-power-for-texas-ai-data-centers/
- S102 (web): GridCARE Raises $64 Million Series A from Leading AI and Energy Investors to Create a New Category: Power Acceleration for AI https://www.businesswire.com/news/home/20260514546216/en/GridCARE-Raises-$64-Million-Series-A-from-Leading-AI-and-Energy-Investors-to-Create-a-New-Category-Power-Acceleration-for-AI
- S116 (web): Data Center Power Solutions Startup Emerald AI Raises $150 Million at Unicorn Valuation - ESG Today https://www.esgtoday.com/data-center-power-solutions-startup-emerald-ai-raises-150-million-at-unicorn-valuation/
- S123 (web): ThinkLabs AI Closes $28 M Series A Led by Energy Impact Partners, Backed by NVentures and Edison International https://finance.yahoo.com/sectors/energy/articles/thinklabs-ai-closes-28-m-100000063.html
- S126 (web): ThinkLabs AI Closes $28 M Series A Led by Energy Impact Partners, Backed by NVentures and Edison International https://www.vcaonline.com/news/2026033114/thinklabs-ai-closes-28-m-series-a-led-by-energy-impact-partners-backed-by-nventures-and-edison-international/
- S133 (web): Prometheus Hyperscale Valuation & Funding History https://www.caplight.com/company/prometheushyperscale
- S138 (web): Prometheus Hyperscale https://globaldealflow.com/companies/prometheus-hyperscale-aa04e405b81d
- S139 (web): Form D · Prometheus Hyperscale https://app.edgar.tools/filing/2145894/0002145894-26-000002/formd
- S149 (web): Why Data Centers are Going Behind the Meter • Bipartisan Policy Center https://bipartisanpolicy.org/explainer/why-data-centers-are-going-behind-the-meter/
- S151 (web): Governor Abbott Orders TCEQ to Pause All Permit Issuance for Data Center Projects https://www.bracewell.com/resources/governor-abbott-orders-tceq-to-pause-all-permit-issuance-for-data-center-projects/
- S153 (web): Updated: Texas Data Center Critical Dates and Procedures Following the 2026 Elections - Gibson Dunn https://www.gibsondunn.com/texas-data-center-critical-dates-and-procedures-following-the-2026-elections/
