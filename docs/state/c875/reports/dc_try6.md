# datacenter time to power
Run 20261211T221707Z-17e716 | geography US | built 2026-12-11T22:17:08Z | 79 sources cited

## Scope and definitions
Definition: Time to power is the end-to-end duration a utility needs to plan, approve and deliver grid capacity to a new large load, from the first interconnection request to full energization. [S172, S124]
In scope:
- Utility load studies, transmission upgrade planning, utility equipment procurement, line and substation construction and regulatory approvals [S127]
- Grid interconnection queues and large load interconnection rules set by regulators and grid operators [S123, S38, S37]
- Onsite and behind-the-meter generation used to energize a datacenter without waiting for the grid [S128, S41]
- Lead times for large power transformers and generators [S127, S152]
- State permits that gate a datacenter and its power plant [S192, S76]
Out of scope:
- Construction of the datacenter shell and IT fit-out: This is a separate activity from energization; a modern shell takes 18 to 24 months from groundbreaking to a commissioned facility, per a construction guide, and is counted apart from power delivery.
- Chips, servers and compute demand for AI: These are the demand side of the datacenter, not the delivery of electric capacity to it.
- Wholesale power prices and market design outside large load interconnection: These are neighbouring subjects; this sheet covers the wait for capacity, not the price of energy.
Sub-segments:
- Grid-connected interconnection: A datacenter seeks utility or grid operator approval, studies and upgrades to draw power from the transmission or distribution system. [S123, S134]
- Behind-the-meter generation: Generation such as fuel cells, reciprocating engines and turbines built at or next to the datacenter, supplying it without passing through the public grid. [S128, S41]
- Co-located generation: A datacenter or other large load sited at an existing power plant and served from it. [S3, S7]
- Flexible load: A datacenter that agrees to reduce its demand when the grid needs it, in exchange for faster connection. [S70, S71]
Terms:
- Batch Zero: The Electric Reliability Council of Texas process for reviewing an initial set of large load interconnection requests together. [S37, S32]
- Show cause order: An order under section 206 of the Federal Power Act that directs a grid operator to justify its existing rules or reform them. [S40, S39]
- Co-location: Locating datacenters and other large loads at power plants and serving them from the plant. [S3]

## Trends

### 1. Approved large loads' summed monthly peaks in Texas rose over the period
Fact: The sum of each approved large load's own highest hour in the month in the Electric Reliability Council of Texas (ERCOT) region was 5,115 MW on 17 November 2026, up from 3,489 MW on 28 May 2025, a rise of 47%. The series begins in 2025. [S189, E1]
Chart: ERCOT's approved large loads' own monthly peaks added together (MW), 17 values, 2025-05-28 to 2026-11-17; series id erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 11 December 2026.
Values (period: value): 2025-05-28: 3489; 2025-07-30: 3820; 2025-08-27: 3694; 2025-10-17: 4126; 2025-11-19: 4185; 2026-01-21: 3977; 2026-02-25: 3998; 2026-03-13: 3883; 2026-03-26: 4004; 2026-04-24: 4008; 2026-05-21: 3900; 2026-06-19: 3900; 2026-07-16: 3966; 2026-08-17: 4370; 2026-09-16: 4316; 2026-10-16: 4132; 2026-11-17: 5115

### 2. Median request-to-operation time for new power plants lengthened over the decade
Fact: The median time from interconnection request to operation for generation projects (power plants, not loads) that began operating in 2025 was 60.8 months in the United States, 3% below 2024 and 32% above 2020. In 2024, the average time from initial interconnection request to commercial operation had risen to nearly five years, compared to under two years in 2008. [S134, E2]
Chart: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (month), 22 values, 2004-01-01 to 2025-01-01; series id erw:interconnection_durations_summary|lbnl_durations:us|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2004-01-01: 30.12; 2005-01-01: 17.67; 2006-01-01: 22.52; 2007-01-01: 25.56; 2008-01-01: 21.76; 2009-01-01: 31.08; 2010-01-01: 33.51; 2011-01-01: 35.35; 2012-01-01: 31.47; 2013-01-01: 35.79; 2014-01-01: 45.71; 2015-01-01: 37.81; 2016-01-01: 43.99; 2017-01-01: 39.88; 2018-01-01: 41.87; 2019-01-01: 46.48; 2020-01-01: 46.06; 2021-01-01: 49.97; 2022-01-01: 55.16; 2023-01-01: 55.75; 2024-01-01: 62.71; 2025-01-01: 60.82

## Capital
Among the public money in the rows is a conditional loan commitment to Constellation Energy for nuclear uprates and modernization of up to USD 5 billion in October 2026, and a USD 3.3 billion loan to Oglethorpe Power Corporation in October 2026 from the Rural Utilities Service. Among the private rounds found are VoltaGrid's USD 1 billion investment in May 2026 and Giga Energy's USD 465 million equity round in December 2026. [S102, S104, S109, S117, S118, S119, S120, S122, S18, S19, S29, S30, S61, S77, S78, S81]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| 2026-12 | Giga Energy | Financing, equity round | 465 million USD | CIV | S104 |
| 2026-10-27 | Constellation Energy | Conditional loan commitment for nuclear uprates and modernization | up to 5 billion USD | Department of Energy, Office of Energy Dominance Financing | S78, S61, S81 |
| 2026-10-16 | Oglethorpe Power Corporation | Loan, largest ever under the Rural Utilities Service | 3.3 billion USD | US Department of Agriculture | S77 |
| 2026-09-10 | TAR | Series A | 120 million USD | Spark Capital | S122 |
| 2026-08-25 | Emerald AI | Series A | 150 million USD | Energize Capital and DCVC | S117, S118 |
| 2026-05-14 | GridCARE | Series A | 64 million USD | Sutter Hill Ventures, John Doerr | S29, S30 |
| 2026-05 | VoltaGrid | Investment (USD 775 million primary raise, USD 225 million secondary purchase) | 1 billion USD | Blackstone Tactical Opportunities, Halliburton | S102 |
| 2026-03-31 | ThinkLabs AI | Series A | 28 million USD | Energy Impact Partners LP | S119, S120 |
| 2026-02-19 | Heron Power | Series B | 140 million USD | the American Dynamism Fund and Breakthrough Energy Ventures | S109 |
| 2026-02 | Georgia Power | Loan guarantee, one of two recipients of a USD 26.5 billion package | not disclosed | Department of Energy, Office of Energy Dominance Financing | S18, S19 |
| 2026-02 | Alabama Power | Loan guarantee, one of two recipients of a USD 26.5 billion package | not disclosed | Department of Energy, Office of Energy Dominance Financing | S18, S19 |

## Policy
On 18 June 2026 the Federal Energy Regulatory Commission issued show cause orders to PJM, MISO, SPP, CAISO, ISO New England and NYISO, directing each to justify or reform its rules for connecting datacenters and other large loads.
- 2026-06-18 PUCT: PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users | why: Texas regulator sets a new ERCOT process for handling grid connection requests from data centers and other large loads. | https://ftp.puc.texas.gov/public/puct-info/agency/resources/pubs/news/2026/PUCT-Approves-New-ERCOT-Process-to-Manage-Electricity-Requests-from-Data-Centers-Large-Power-Users.pdf
- 2026-09-24 DOE: Energy Department Announces Speed to Power Investments Across 26 States to Lower Electricity Costs and Improve Grid Reliability | why: DOE funds speed-to-power projects in 26 states to bring new electricity supply online faster. | https://www.energy.gov/articles/energy-department-announces-speed-power-investments-across-26-states-lower-electricity
- 2026-12-03 Bipartisan American Affordability and Jobs Act of 2026: The Bipartisan American Affordability and Jobs Act of 2026 was signed as Public Law 119-155, with Section 2107 on datacenter power queue position, Section 2106 on consolidated interconnection and regional transmission planning, and Section 2110 on computing technologies to speed interconnection studies. | https://www.powermag.com/data-center-power-under-baaja-queue-position-is-only-the-beginning/
- 2026-11-17 Texas Commission on Environmental Quality: Texas Commission on Environmental Quality resumed reviewing data center permits, ending the pause Governor Greg Abbott ordered in his September 21 letter, after notice that ERCOT had finished gathering information on community impacts. | https://www.texastribune.org/2026/11/17/tceq-environmental-data-center-permits-resume/
- 2026-11-16 Federal Energy Regulatory Commission: Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections | https://www.ferc.gov/cost-transparency-customer-protection
- 2026-10 Tina Kotek: Oregon Governor Tina Kotek ordered the state's environmental regulators to pause air and water pollution permits for new or expanding data centers, effectively pausing development in Oregon. | https://www.datacenterdynamics.com/en/news/oregon-govenor-tina-kotek-asks-state-environmental-regulator-to-pause-permits-introducing-de-facto-data-center-moratorium/
- 2026-09-21 Greg Abbott: Texas Governor Greg Abbott ordered the Texas Commission on Environmental Quality to stop issuing new permits for data centers. | https://www.texastribune.org/2026/09/21/texas-data-center-moratorium-water-energy/
- 2026-08-03 Texas: Texas Governor Greg Abbott announced a moratorium on approval of data centers until regulatory agencies audit proposed data centers seeking connection to the state's electric grid. | https://www.texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/
- 2026-08 Greg Abbott: interchange.puc.texas.gov: 59142 52 1675838 | https://interchange.puc.texas.gov/Documents/59142_52_1675838.PDF
- 2026-08 State Corporation Commission: The Virginia State Corporation Commission ordered Dominion Energy to develop a policy to directly assign transmission infrastructure costs to data centers, factoring in a new high-load GS5 rate class. | https://finance.yahoo.com/energy/articles/scc-orders-dominion-develop-tariff-092405257.html

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| FERC rulings on grid operators' large load interconnection plans are still pending. | Five grid operators filed proposals on 13 and 16 November 2026 answering the Federal Energy Regulatory Commission's show cause orders of 18 June 2026. If the rules FERC accepts are slow or shift costs onto developers, grid-connected time to power does not shorten. | When FERC acts on the five filings and whether it accepts them as filed. | S38, S86, S87 |
| Texas audit of datacenters in the ERCOT interconnection process. | Governor Greg Abbott ordered an audit on 3 August 2026 and a moratorium on approvals until it is done. The Texas Commission on Environmental Quality resumed datacenter permit review on 17 November 2026, but the audit sets which projects ERCOT studies next. | The result of the verification and audit report ERCOT said it would file on 10 December 2026. | S54, S56, S155, S51 |
| Cost allocation rules under the Bipartisan American Affordability and Jobs Act of 2026, signed 3 December 2026 as Public Law 119-155. | Section 2107 sets a policy that datacenter owners bear the full cost of service and require financial assurances before utilities build for them. Higher up-front cost could slow or cancel projects that rely on utility upgrades. |  | S89, S218 |
| State pauses and local opposition block the permits that gate a datacenter and its power plant. | Opponents blocked or delayed at least 75 projects worth about USD 130 billion from January through March 2026. Onsite generation does not avoid permits. | When Oregon's permit pause ends. | S76, S114 |
| Equipment lead times for substation transformers. | Substation transformer lead times now exceed 160 weeks, so utility upgrades needed to energize a datacenter can wait on equipment rather than on studies. | The next published transformer lead time survey figure. | S152 |
| Onsite generation projects depend on financing that is not yet closed. | Constellation's USD 5 billion Department of Energy commitment is conditional on due diligence and definitive documents. |  | S151, S169, S80 |

Open questions:
- What will the Electric Reliability Council of Texas verification and audit of datacenters find, and how long will approvals wait on it? ERCOT told the Public Utility Commission of Texas on 20 August 2026 that it aimed to file the report by 10 December 2026 and that verification would take several months but fewer than nine; no result is given. [S51, S155, S22]
- What rules will the Federal Energy Regulatory Commission adopt after the grid operators' responses to its show cause orders? Five grid operators filed proposals on 13 and 16 November 2026 to speed large-load energization without shifting new infrastructure costs to existing customers; no Commission decision on them is given. [S86, S87]
- How much planned datacenter capacity will reach operation given permitting, power and local opposition? CBRE reported capacity under construction fell to 5.99 gigawatts at the end of 2025 from 6.35 gigawatts at the end of 2024, and Data Center Watch counted at least 75 projects blocked or delayed from January through March 2026; no count of what finally energizes is given. [S116, S114]

## Companies
The companies are power producers, electric utilities, a fuel cell maker, datacenter developers, behind-the-meter and off-grid power providers, and software and equipment startups for flexible load, grid connection, grid studies and transformers. [S10, S102, S104, S109, S117, S118, S119, S120, S122, S149, S151, S168, S17, S171, S179, S19, S203, S209, S24, S27, S275, S29, S30, S59, S6, S63, S70, S78, S8, S98, S99]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| Constellation Energy | CEG | Public | Nuclear power producer | Signed a 20-year power purchase agreement with Amazon for Calvert Cliffs in Maryland, including an uprate of approximately 190 megawatts, and holds a conditional Department of Energy loan commitment of up to USD 5 billion for uprates. | not applicable | 2026-10-27 | S10, S59, S78 |
| Vistra Corp. | VST | Public | Power producer | Entered 20-year power purchase agreements with Meta Platforms in January 2026 for carbon-free power and capacity; its Luminant affiliate signed a 20-year agreement with New Era Energy & Digital for a Texas datacenter project. | not applicable | 2026-11-12 | S6, S63, S98 |
| Talen Energy | TLN | Public | Power producer | Supplies Amazon Web Services under a revised power purchase agreement, front-of-the-meter, through 2042; the transition to the revised agreement occurred in April 2026. | not applicable | 2026-04 | S149, S171 |
| Bloom Energy | BE | Public | Fuel cell maker | Supplies solid oxide fuel cells for onsite datacenter power: Oracle plans to procure up to 2.8 gigawatts under a master services agreement, and NTT DATA agreed in November 2026 to deploy 900 megawatts. | not applicable | 2026-11 | S24, S99, S27 |
| Applied Digital | APLD | Public | Datacenter developer with dedicated generation | Entered a power purchase agreement with Base Electron, an independent power producer it holds about 10 percent of, for a natural gas plant in Center, North Dakota to supply its Polaris Forge 3 campus. | not applicable | 2026-10-04 | S151, S168 |
| Georgia Power |  | Subsidiary | Electric utility | Subsidiary of Southern Co.; received Department of Energy loan guarantees to fund new generation and transmission upgrades as datacenters connect in Georgia. | not disclosed | 2026-02-26 | S19, S179 |
| Alabama Power |  | Subsidiary | Electric utility | Subsidiary of Southern Co.; received Department of Energy loan guarantees to fund new generation and transmission upgrades. | not disclosed | 2026-02-26 | S19, S179 |
| Giga Energy |  | Private | Powered land and modular datacenter developer | Develops powered land and modular AI datacenters and secured financing to deliver turnkey datacenters across the US. | Financing, USD 465 million, December 2026, led by CIV | 2026-12-10 | S104, S8 |
| VoltaGrid |  | Private | Behind-the-meter power generation company | Provides behind-the-meter power generation for datacenters and signed a deal to acquire Propell Energy Technology. | Investment (USD 775 million primary raise, USD 225 million secondary purchase), USD 1 billion, May 2026 | 2026-05-12 | S102 |
| TAR |  | Private | Off-grid power systems builder | Builds off-grid power systems for AI datacenters. | Series A, USD 120 million, September 2026, led by Spark Capital | 2026-09-10 | S122 |
| Emerald AI |  | Private | Flexible load software company | Turns datacenters into flexible assets for the power grid; launched the AI Energy Management Alliance with Google and Nvidia in September 2026. | Series A, USD 150 million, August 2026, co-led by Energize Capital and DCVC | 2026-09-17 | S117, S70, S17, S118 |
| GridCARE |  | Private | Grid connection software company | AI startup that expedites the route to market for datacenters seeking a grid connection; completed a demonstration project with Portland General Electric. | Series A, USD 64 million, May 2026, led by Sutter Hill Ventures and John Doerr | 2026-05-14 | S29, S30 |
| ThinkLabs AI |  | Private | Grid study software company | AI grid startup spun out of GE Vernova. | Series A, USD 28 million, March 2026, led by Energy Impact Partners LP | 2026-03-31 | S120, S119 |
| Heron Power |  | Private | Transformer developer | Develops transformers and is building a US manufacturing facility with its Series B proceeds. | Series B, USD 140 million, February 2026, co-led by the American Dynamism Fund and Breakthrough Energy Ventures | 2026-02-19 | S109 |

## Timing
Stage: deploying at scale. The Electric Reliability Council of Texas reported 9,456 MW approved to energize, with a non-simultaneous monthly peak of 5,115 MW in October. Texas gave conditional classification to 204 Batch Zero projects (66.4 GW) as base load and 158 projects (127.9 GW) as studied load. [S189, S41, S55, S70, S71]
Evidence:
- Behind-the-meter supply is being contracted at scale, including a deal for up to 2.67GW behind the meter for a 2GW datacenter campus in Pecos, Texas. [S41]
- Flexible datacenter load is the part still at its first projects: Google, Nvidia and Emerald AI launched the AI Energy Management Alliance in September 2026. [S70, S71, S17]
The last twelve months:
- 2026-12-03: The Bipartisan American Affordability and Jobs Act of 2026 was signed as Public Law 119-155, with Section 2107 on datacenter power queue position, Section 2106 on consolidated interconnection and regional transmission planning, and Section 2110 on computing technologies to speed interconnection studies. [S89]
- 2026-12: Giga Energy secured USD 465 million in financing to deliver turnkey AI datacenters across the US, with an equity round led by CIV. [S104]
- 2026-11-17: Texas Commission on Environmental Quality resumed reviewing data center permits, ending the pause Governor Greg Abbott ordered in his September 21 letter, after notice that ERCOT had finished gathering information on community impacts. [S56]
- 2026-11-16: Five grid operators filed proposals on November 13 and 16 responding to Federal Energy Regulatory Commission show cause orders, seeking to accelerate large-load energization without shifting costs of new infrastructure to existing customers. [S86, S87]
- 2026-10-27: The Department of Energy's Office of Energy Dominance Financing announced a conditional loan commitment of up to USD 5 billion for nuclear uprates and modernization across Constellation Energy's plants in Illinois, Maryland and Pennsylvania. [S78, S79, S80, S81]
- 2026-10: Oregon Governor Tina Kotek ordered the state's environmental regulators to pause air and water pollution permits for new or expanding data centers, effectively pausing development in Oregon. [S76]
- 2026-09-21: Texas Governor Greg Abbott ordered the Texas Commission on Environmental Quality to stop issuing new permits for data centers. [S73, S56]
- 2026-09: Constellation Energy and Amazon announced a 20-year power purchase agreement for Calvert Cliffs Clean Energy Center in Maryland, with Amazon receiving 690 megawatts including the uprate of approximately 190 megawatts. [S59, S62]
- 2026-08-03: Texas Governor Greg Abbott announced a moratorium on approval of data centers until regulatory agencies audit proposed data centers seeking connection to the state's electric grid. [S54, S55, S56]
- 2026-08: Governor Greg Abbott directed the Public Utility Commission of Texas and ERCOT to complete a verification and audit of all data centers advancing through the ERCOT interconnection process. [S51, S52]
- 2026-08: The Virginia State Corporation Commission ordered Dominion Energy to develop a policy to directly assign transmission infrastructure costs to data centers, factoring in a new high-load GS5 rate class. [S57]
- 2026-07: Brookfield and NextEra Energy unveiled plans to develop a USD 100 billion AI datacenter campus at the Department of Energy's Paducah Site, paired with up to 4.6 GW of dedicated new power generation. [S50]
- 2026-07: PJM Interconnection filed two plans with the Federal Energy Regulatory Commission, including a reliability backstop procurement process to match supplies with data center power needs unmet by long-term contracting. [S49]
- 2026-06-22: Microsoft revealed plans for a 2GW datacenter campus in Pecos, Texas, and signed an energy supply deal with Chevron to supply up to 2.67GW of power behind the meter. [S41]
- 2026-06-18: The Federal Energy Regulatory Commission issued show cause orders to PJM, MISO, SPP, CAISO, ISO New England and NYISO, directing them to justify or reform rules for connecting datacenters and other large loads. [S38, S39, S40]
- 2026-06: ERCOT Board of Directors adopted NPRR1325 and PGRR145, the Batch Zero process for large load interconnections, with an effective date of July 11. [S32]
- 2026-06: The Federal Energy Regulatory Commission found that major grid operators' rules for large load interconnections appeared to be inadequate. [S36]
- 2026-05: VoltaGrid raised USD 1 billion from Blackstone Tactical Opportunities and Halliburton, comprising a USD 775 million primary raise and USD 225 million secondary purchase, and signed a deal to acquire Propell Energy Technology. [S102]
- 2026-02: The Department of Energy's Office of Energy Dominance closed loan guarantees totaling USD 26.5 billion to Georgia Power and Alabama Power. [S18, S19]
- 2026-01: Constellation closed the Calpine acquisition, creating what it describes as the world's largest private-sector power producer. [S9, S10]

## References
- E1 (erw): ERW table ercot_large_load_status 
- E2 (erw): ERW table interconnection_durations_summary 
- S3 (web): FERC orders PJM to craft large load colocation rules https://www.utilitydive.com/news/ferc-pjm-colocation-data-center/808368/
- S6 (web): sec.gov: d20785d8k.htm https://www.sec.gov/Archives/edgar/data/1692819/000119312526008508/d20785d8k.htm
- S7 (web): US Power-Grid Plan Aims to Accelerate Data-Center Connections - Bloomberg https://www.bloomberg.com/news/articles/2026-01-20/us-power-grid-plan-aims-to-accelerate-data-center-connections
- S8 (web): DayOne Data Centers Announces Over US$2.0 Billion Series C Financing to Accelerate Global Digital Infrastructure Expansion https://finance.yahoo.com/news/dayone-data-centers-announces-over-112700853.html
- S9 (web): Constellation to Sell 4.4 GW of PJM Gas Power Assets to LS Power for $5B in Regulatory Divestiture https://www.powermag.com/constellation-to-sell-4-4-gw-of-pjm-gas-power-assets-to-ls-power-for-5b-in-regulatory-divestiture/
- S10 (web): Constellation Completes Calpine Transaction, Powering America's Clean Energy Future https://www.constellationenergy.com/news/2026/01/constellation-completes-calpine-transaction-powering-americas-clean-energy-future.html
- S17 (web): Ormat deepens its data center power play with Google deal https://www.latitudemedia.com/news/ormat-deepens-its-data-center-power-play-with-google-deal/
- S18 (web): DOE’s behemoth loan deal shields ratepayers from data center costs https://www.latitudemedia.com/news/does-behemoth-loan-deal-shields-ratepayers-from-data-center-costs/
- S19 (web): Powering America’s AI Future, Data Center Resource Hub https://www.energy.gov/powering-americas-ai-future-data-center-resource-hub
- S22 (web): Meta orders 10 gas-fired power plants for its Hyperion AI campus in rural Louisiana, more than triple the initial plans https://fortune.com/2026/03/27/meta-hyperion-10-gas-power-plants-louisiana-entergy/
- S24 (web): Bull of the Day: Bloom Energy (BE) https://finance.yahoo.com/markets/stocks/articles/bull-day-bloom-energy-092000692.html
- S27 (web): Oracle secures necessary funding for Michigan data center - DCD https://www.datacenterdynamics.com/en/news/or/
- S29 (web): GridCARE raises $64m in Series A funding round - DCD https://www.datacenterdynamics.com/en/news/gridcare-raises-64m-in-series-a-funding-round/
- S30 (web): GridCARE Raises $64 Million Series A from Leading AI and Energy Investors to Create a New Category: Power Acceleration for AI https://finance.yahoo.com/sectors/energy/articles/gridcare-raises-64-million-series-110000185.html
- S32 (web): ercot.com: ERCOT Monthly June 2026 FINAL https://www.ercot.com/files/docs/2026/07/10/ERCOT-Monthly-June-2026-FINAL.pdf
- S36 (web): 6 takeaways from FERC’s data center interconnection decision https://www.utilitydive.com/news/ferc-doe-data-center-interconnection/823360/
- S37 (web): Texas, facing 438 GW queue, approves initial large-load interconnection process https://www.utilitydive.com/news/texas-facing-438-gw-queue-approves-initial-large-load-interconnection-pro/823367/
- S38 (web): AI data centers just got a government-mandated fast lane to the grid https://techcrunch.com/2026/06/18/ai-data-centers-just-got-a-government-mandated-fast-lane-to-the-grid/
- S39 (web): FERC Launches Aggressive Targeted Action to Speed Large Load Integration https://www.ferc.gov/news-events/news/ferc-launches-aggressive-targeted-action-speed-large-load-integration
- S40 (web): FERC orders US grid operators to justify or reform how data centers connect to the grid - DCD https://www.datacenterdynamics.com/en/news/ferc-orders-us-grid-operators-to-justify-or-reform-how-data-centers-connect-to-the-grid/
- S41 (web): Microsoft plans 2GW data center campus in Pecos, Texas - DCD https://www.datacenterdynamics.com/en/news/microsoft-plans-2gw-data-center-campus-in-pecos-texas/
- S49 (web): PJM files two plans with FERC in attempt to close data center power gap - report - DCD https://www.datacenterdynamics.com/en/news/pjm-files-two-plans-with-ferc-in-attempt-to-close-data-center-power-gap-report/
- S50 (web): Brookfield, NextEra to Develop $100B Data Center Campus at DOE's Paducah Site, Paired With 4.6 GW of Dedicated Generation https://www.powermag.com/brookfield-nextera-to-develop-100b-data-center-campus-at-does-paducah-site-paired-with-4-6-gw-of-dedicated-generation/
- S51 (web): interchange.puc.texas.gov: 59142 52 1675838 https://interchange.puc.texas.gov/Documents/59142_52_1675838.PDF
- S52 (web): powermag.com: the power interview how is rising scrutiny changing the way data centers secure power https://www.powermag.com/the-power-interview-how-is-rising-scrutiny-changing-the-way-data-centers-secure-power/
- S54 (web): New Texas data center projects frozen until state audits them https://www.texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/
- S55 (web): ercot.com: 14 Batch Zero Update https://www.ercot.com/files/docs/2026/09/11/14-Batch-Zero-Update.pdf
- S56 (web): texastribune.org: tceq environmental data center permits resume https://www.texastribune.org/2026/11/17/tceq-environmental-data-center-permits-resume/
- S57 (web): SCC orders Dominion to develop tariff to assign more transmission costs to data centers https://finance.yahoo.com/energy/articles/scc-orders-dominion-develop-tariff-092405257.html
- S59 (web): Constellation and Amazon Announce 20-Year Power Purchase Agreement Adding 190 Megawatts of Nuclear Capacity at Calvert Cliffs https://www.constellationenergy.com/news/2026/09/constellation-and-amazon-announce-20-year-power-purchase-agreement-at-calvert-cliffs.html
- S61 (web): finance.yahoo.com: constellation reports third quarter 2026 114900702 https://finance.yahoo.com/energy/articles/constellation-reports-third-quarter-2026-114900702.html
- S62 (web): Constellation, Amazon agree nuclear-focused power purchase deal - World Nuclear News https://www.world-nuclear-news.org/articles/constellation-amazon-agree-nuclear-focused-power-purchase-deal
- S63 (web): Nuclear Power Is Back, But Only a Few Stocks Have Customers Signed https://finance.yahoo.com/energy/articles/nuclear-power-back-only-few-062000084.html
- S70 (web): Google, Nvidia, and Emerald AI found the AI Energy Management Alliance to support demand response capabilities within the data center sector - DCD https://www.datacenterdynamics.com/en/news/google-nvidia-and-emerald-ai-found-the-ai-energy-management-alliance-to-support-demand-response-capabilities-within-the-data-center-sector/
- S71 (web): Google, Nvidia and Emerald AI launch flexible data center power coalition https://www.axios.com/2026/09/16/tech-giants-launch-flexible-power-coalition-data-centers
- S73 (web): Texas pauses environmental permit approval for data centers https://www.texastribune.org/2026/09/21/texas-data-center-moratorium-water-energy/
- S76 (web): Oregon Governor Tina Kotek asks state environmental regulator to pause permits, introducing de facto data center moratorium - DCD https://www.datacenterdynamics.com/en/news/oregon-govenor-tina-kotek-asks-state-environmental-regulator-to-pause-permits-introducing-de-facto-data-center-moratorium/
- S77 (web): Data centers may benefit from massive rural utility loan, US official says https://ca.finance.yahoo.com/news/data-centers-may-benefit-massive-152555175.html
- S78 (web): Energy Department Announces $5 Billion Loan to Boost Nuclear Power and Help Lower Costs in Illinois, Maryland, and Pennsylvania https://www.energy.gov/articles/energy-department-announces-5-billion-loan-boost-nuclear-power-and-help-lower-costs
- S79 (web): Constellation Secures Conditional DOE Loan Commitment of up to $5 Billion to Expand Nuclear Output https://investors.constellationenergy.com/news-releases/news-release-details/constellation-secures-conditional-doe-loan-commitment-5-billion
- S80 (web): Constellation Secures Conditional DOE Loan Commitment of up to $5 Billion to Expand Nuclear Output https://www.constellationenergy.com/news/2026/10/constellation-secures-conditional-doe-loan-commitment-of-up-to-5-billion-to-expand-nuclear-output.html
- S81 (web): DOE Offers Constellation Up to $5B Loan for 1.1 GW of Nuclear Uprates at Eight Plants https://www.powermag.com/doe-offers-constellation-up-to-5b-loan-for-1-1-gw-of-nuclear-uprates-at-eight-plants/
- S86 (web): Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections https://www.ferc.gov/cost-transparency-customer-protection
- S87 (web): Five Grid Operators Respond to FERC With Distinct Plans for Large-Load Integration https://www.powermag.com/five-grid-operators-respond-to-ferc-with-distinct-plans-for-large-load-integration/
- S89 (web): powermag.com: data center power under baaja queue position is only the beginning https://www.powermag.com/data-center-power-under-baaja-queue-position-is-only-the-beginning/
- S98 (web): New Era Energy & Digital contracts up to 207 MW of power for Texas data center campus https://finance.yahoo.com/energy/articles/era-energy-digital-contracts-207-141800753.html
- S99 (web): Data Center Power Suppliers Post Backlog and Guidance Updates Alongside a Fuel Cell Deal https://finance.yahoo.com/news/data-center-power-suppliers-post-121100408.html
- S102 (web): VoltaGrid raises $1bn from Blackstone and Halliburton to expand power system offering for data centers - DCD https://www.datacenterdynamics.com/en/news/voltagrid-raises-1bn-from-blackstone-and-halliburton-to-expand-power-system-offering-for-data-centers/
- S104 (web): Giga Energy raises $465m to scale manufacturing of factory built AI data center portfolio - DCD https://www.datacenterdynamics.com/en/news/giga-energy-raises-465m-to-scale-manufacturing-of-factory-built-ai-data-center-portfolio/
- S109 (web): Heron Power raises $140m in Series B funding to support build out of 40GW US manufacturing facility - DCD https://www.datacenterdynamics.com/en/news/heron-power-raises-140m-in-series-b-funding-to-support-build-out-of-40gw-us-manufacturing-facility/
- S114 (web): Data center hate is snowballing, and construction setbacks in the first three months of 2026 have already exceeded last year’s, report finds https://fortune.com/2026/06/16/data-center-opposition-construction-delays-blocks-report/
- S116 (web): US Data Center Construction Drops as Permit, Power Delays Slow Projects - Bloomberg https://www.bloomberg.com/news/articles/2026-02-25/us-data-center-construction-fell-amid-permit-and-power-delays
- S117 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://www.businesswire.com/news/home/20260825127649/en/Emerald-AI-Raises-$150-Million-Series-A-at-$1.05-Billion-Valuation-to-Scale-Power-Flexible-AI-Data-Centers
- S118 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://finance.yahoo.com/technology/ai/articles/emerald-ai-raises-150-million-131500249.html
- S119 (web): ThinkLabs AI Closes $28 M Series A Led by Energy Impact Partners, Backed by NVentures and Edison International https://finance.yahoo.com/sectors/energy/articles/thinklabs-ai-closes-28-m-100000063.html
- S120 (web): Grid startup ThinkLabs AI in $28M Series A round led by EIP, with the VC arms of Nvidia and Edison https://www.axios.com/pro/climate-deals/2026/03/31/thinklabs-ai-series-a
- S122 (web): TAR Raises $120 Million Series A at a $1 Billion Valuation Led by Spark Capital to Build Off-Grid Power for AI https://finance.yahoo.com/energy/articles/tar-raises-120-million-series-150000273.html
- S123 (web): Data Center Time to Power: How Campuses Speed AI Deployment https://www.hanwhadatacenters.com/blog/data-center-time-to-power-how-campuses-speed-ai-deployment/
- S124 (web): Time to Power: The New Variable in Data Center Growth https://www.datacenterenergy.com/news/time-to-power-the-new-variable-in-data-center-growth
- S127 (web): How Long Does It Take to Power a Data Center? - Electrical Contractor Magazine https://www.ecmag.com/magazine/articles/article-detail/how-long-does-it-take-to-power-a-data-center
- S128 (web): How Data Centers Are Powered: 90 Days to 7 Years https://gr1d.us/insights/how-data-centers-are-powered
- S134 (web): The Interconnection Queue Continues to Be a Barrier to US Economic Competitiveness - RMI https://rmi.org/resources/interconnection-reform-ai-data-centers-generator-queues/
- S149 (web): Talen Energy Corp - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001622536/000162253626000036/tln-20260331.htm
- S151 (web): Applied Digital Corp. - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001144879/000114487926000059/apld-20260831.htm
- S152 (web): Why AI Data Center Projects Face Years of Delays After Approval https://www.datacenterknowledge.com/energy-power-supply/why-ai-data-center-projects-face-years-of-delays-after-approval
- S155 (web): Data Center Delay Tracker Update: September 7, 2026 · SAVRN https://savrn.com/blog/data-center-delay-tracker-update-2026-09-07
- S168 (web): Applied Digital, Base Electron 1,200 MW Deal: CRE Read https://pacificsoftwareventures.com/newsroom/applied-digital-base-electron-1200-mw-power-agreement-data-center-commercial-real-estate
- S169 (web): Applied Digital’s 1.2 GW North Dakota Power Deal Faces Financing Test https://americanbuildout.com/applied-digitals-1-2-gw-north-dakota-power-deal-faces-financing-test/
- S171 (web): Vistra vs. Constellation vs. Talen Energy: Which Nuclear-Heavy Stock Is the Better AI-Power Bet? https://finance.yahoo.com/energy/articles/vistra-vs-constellation-vs-talen-012500911.html
- S172 (web): Why utilities are accelerating data center interconnection| Eaton https://www.eaton.com/us/en-us/markets/utilities/load-growth/surging-data-center-demand/accelerating-data-center-grid-interconnection.html
- S179 (web): Georgia Power gets largest federal energy loan to aid data center expansion https://www.ajc.com/business/2026/02/georgia-power-gets-largest-federal-energy-loan-to-aid-data-center-expansion/
- S189 (web): ERCOT Large Load Interconnection Queue, 2026 https://www.aixenergy.io/ercot-large-load-interconnection-queue/
- S192 (web): Texas Freezes Data Center Permits: Time-to-Power Is Now Political https://smartlandenergy.com/texas-data-center-permit-freeze-what-it-means-for-time-to-power/
- S203 (web): Prometheus Hyperscale and Conduit Power Form Partnership to Accelerate Speed-to-Market for AI Data Centers in Texas https://www.prometheushyperscale.com/news/prometheus-hyperscale-and-conduit-power-partnership
- S209 (web): Form D · Prometheus Hyperscale https://app.edgar.tools/filing/2145894/0002145894-26-000002/formd
- S218 (web): Bipartisan American Affordability and Jobs Act of 2026: Key Data Center, Power, and Grid Implications https://natlawreview.com/article/bipartisan-american-affordability-and-jobs-act-2026-key-data-center-power-and-grid
- S275 (web): Prometheus Abruptly Drops Natrona Data Center Plan, Eyes New Wyoming Locations https://cowboystatedaily.com/2026/10/28/prometheus-abruptly-drops-natrona-data-center-project-eyes-new-wyoming-locations/
