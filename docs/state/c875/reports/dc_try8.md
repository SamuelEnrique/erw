# datacenter time to power
Run 20261211T231018Z-7aed9e | geography US | built 2026-12-11T23:10:19Z | 92 sources cited

## Scope and definitions
Definition: Datacenter time to power is the elapsed time from a site being identified or secured to firm, energized electrical capacity at the target load. It is driven by interconnection queue progression, transmission upgrade timelines, utility service agreement execution and local permitting. [S154, S155, S203]
In scope:
- Grid interconnection studies, approvals and energization of large loads [S154, S203, S158]
- Transmission upgrades and substation construction needed to serve a datacenter [S154, S158]
- Equipment procurement that gates energization, such as large power transformers and generators [S158, S159]
- Onsite generation (fuel cells, reciprocating engines, turbines) used to energize a datacenter without waiting for the grid [S159, S174]
Out of scope:
- Construction of the datacenter shell and IT fit-out: It runs on its own schedule, 18 to 24 months from groundbreaking to a commissioned facility in most US markets, separate from the wait for electrical capacity.
- Interconnection of power plants that do not serve a datacenter: The Berkeley Lab series counts generation projects, a neighbouring subject; it is used here only as a comparison for how long connection takes.
- Datacenter demand and market-size forecasts: They describe how much load is coming, not how long it takes to energize.
Sub-segments:
- Grid-connected service: A utility or grid operator studies the load, plans upgrades and signs a service or interconnection agreement before the datacenter draws power from the grid. [S154, S203]
- Behind-the-meter generation: Generation on the customer's side of the meter, off-grid or islanded, that supplies the datacenter directly instead of waiting for a grid connection. [S159, S167, S174]
- Co-located generation: A datacenter sited at an existing power plant and served from it; the grid operator's rules decide how it is treated. [S3, S10]
- Flexible load: A datacenter that agrees to reduce its demand when the grid needs it, so that it can connect sooner. [S106, S107]
Terms:
- Interconnection queue: The list of projects waiting for study and approval to connect to the grid. [S165]
- Batch Zero: The first group of large-load requests that ERCOT studies together under its batch process. [S62, S55]
- Approval to Energize: ERCOT's approval allowing an approved large load to begin drawing power. [S220]
- Behind the meter: Generation on the customer's side of the meter, which can run off-grid. [S167]
- Show cause order: A Federal Energy Regulatory Commission order directing a grid operator to justify its existing tariff or propose changes. [S63, S65]

## Trends

### 1. Approved large loads' summed individual peaks rose across ERCOT reports
Fact: ERCOT's approved large loads, counted as the sum of each approved load's own highest hour in the month, totaled 5,115 MW in the report of 17 November 2026, up 47% from 3,489 MW on 28 May 2025. The series begins in 2025. [S220, E1]
Chart: ERCOT's approved large loads' own monthly peaks added together, as ERCOT reported them on each date (MW), 17 values, 2025-05-28 to 2026-11-17; series id erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 11 December 2026.
Values (period: value): 2025-05-28: 3489; 2025-07-30: 3820; 2025-08-27: 3694; 2025-10-17: 4126; 2025-11-19: 4185; 2026-01-21: 3977; 2026-02-25: 3998; 2026-03-13: 3883; 2026-03-26: 4004; 2026-04-24: 4008; 2026-05-21: 3900; 2026-06-19: 3900; 2026-07-16: 3966; 2026-08-17: 4370; 2026-09-16: 4316; 2026-10-16: 4132; 2026-11-17: 5115

### 2. ERCOT: approved large loads' combined highest hour rose, then eased from its peak
Fact: ERCOT's approved large loads at their highest hour together reached 3,675 MW in the report of 19 June 2026, up 7% from 3,441 MW on 28 May 2025. The series begins in 2025. That is 4% below the highest value of 3,846 MW, reported on 25 February 2026. [S164, S165, E2]
Chart: ERCOT's approved large loads at their highest hour together (MW), 12 values, 2025-05-28 to 2026-06-19; series id erw:ercot_large_load_status|ercot:large_load|observed_simultaneous_peak_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 11 December 2026.
Values (period: value): 2025-05-28: 3441; 2025-07-30: 3632; 2025-08-27: 3733; 2025-10-17: 3800; 2025-11-19: 3795; 2026-01-21: 3765; 2026-02-25: 3846; 2026-03-13: 3801; 2026-03-26: 3522; 2026-04-24: 3701; 2026-05-21: 3701; 2026-06-19: 3675

## Capital
Among the public money found are the loan guarantees of USD 26.5 billion for Georgia Power and Alabama Power for generation and transmission, in February 2026. [S104, S105, S113, S114, S117, S137, S138, S21, S23, S24, S40, S47, S51, S53, S90, S91, S94]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| 2026-12-10 | Giga Energy | Series B, equity and debt financing | 465 million USD | CIV (equity lead), with Spark Capital | S137, S138 |
| 2026-09-10 | TAR | Series A | 120 million USD | Spark Capital | S105 |
| 2026-05-14 | GridCARE | Series A | 64 million USD | Sutter Hill Ventures and John Doerr | S53 |
| 2026-05-12 | VoltaGrid | Primary raise and secondary purchase | 1 billion USD | Blackstone Tactical Opportunities and Halliburton | S51 |
| 2026-03-31 | ThinkLabs AI | Series A | 28 million USD | Energy Impact Partners LP, with NVentures and Edison International | S40 |
| 2026-02-19 | Heron Power | Series B | 140 million USD | not disclosed | S21 |
| 2026-02 | Georgia Power and Alabama Power | Loan guarantees for generation and transmission | 26.5 billion USD | Department of Energy's Office of Energy Dominance | S23, S24 |

## Policy
On 18 June 2026 the Federal Energy Regulatory Commission issued show cause orders to PJM, MISO, SPP, CAISO, ISO New England and NYISO, directing each to justify or reform its rules for connecting datacenters and other large loads.
- 2026-06-18 PUCT: PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users | why: Texas regulator sets a new ERCOT process for handling grid connection requests from data centers and other large loads. | https://ftp.puc.texas.gov/public/puct-info/agency/resources/pubs/news/2026/PUCT-Approves-New-ERCOT-Process-to-Manage-Electricity-Requests-from-Data-Centers-Large-Power-Users.pdf
- 2026-09-24 DOE: Energy Department Announces Speed to Power Investments Across 26 States to Lower Electricity Costs and Improve Grid Reliability | why: DOE funds speed-to-power projects in 26 states to bring new electricity supply online faster. | https://www.energy.gov/articles/energy-department-announces-speed-power-investments-across-26-states-lower-electricity
- 2026-11-16 Federal Energy Regulatory Commission: Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections | https://www.ferc.gov/cost-transparency-customer-protection

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| Texas audit and approval pause | ERCOT paused approvals to energize datacenters of 75 MW or greater, and as of December 2026 the pause was still in force, which delays energization in the largest large-load queue. | When the Public Utility Commission of Texas acts on ERCOT's 10 December 2026 verification report at its 17 December open meeting. | S147, S148, S150 |
| Large-load interconnection rules still being reformed | Five grid operators filed proposals on 13 and 16 November 2026 in response to Federal Energy Regulatory Commission show cause orders; the final tariffs shape cost allocation and speed. | How the Federal Energy Regulatory Commission rules on the filed proposals. | S122, S123, S151 |
| State permit pauses and local opposition | Oregon's governor ordered a pause on pollution permits for new or expanding datacenters on 14 October 2026, and opponents blocked or delayed at least 75 projects worth about USD 130 billion from January through March 2026. | Whether Oregon lifts its pause. | S112, S29 |
| Cost assignment to datacenters | The Bipartisan American Affordability and Jobs Act of 2026 (signed 3 December 2026) states that datacenter owners should bear the full cost of service and infrastructure built for them, and the Virginia State Corporation Commission ordered Dominion Energy to assign transmission costs to datacenters. | The content of the Federal Energy Regulatory Commission's proposed transmission pricing rule, due by 3 March 2027. | S128, S249, S248, S88 |
| Equipment lead times | Substation transformer lead times now exceed 160 weeks, which gates energization independent of queue position. | Whether lead times shorten as manufacturers add capacity. | S183 |

Open questions:
- How many of the large-load requests in ERCOT's queue will reach energization? ERCOT's verification of 10 December 2026 found 234 Batch Zero large loads qualified and 18 disqualified, but it covers only that batch, while the queue was 474 GW at the end of July 2026. [S147, S152]
- When will ERCOT lift its pause on approvals to energize datacenters of 75 MW or more? The pause was still in force in December 2026, and ERCOT was to discuss its reports with the Public Utility Commission of Texas at the 17 December open meeting. [S147, S148, S150]
- What will the Federal Energy Regulatory Commission require of grid operators after their large-load filings? Five grid operators filed proposals on 13 and 16 November 2026 in response to the June show cause orders, and the Commission has not yet ruled on them. [S122, S123, S151]
- Will Texas pass new datacenter protections when the Legislature meets in January? Governor-elect Gina Hinojosa called for a datacenter moratorium until the Legislature passes new protections, and the Texas Commission on Environmental Quality had resumed permit review on 17 November 2026. [S145, S86]

## Companies
, a utility group (Southern Company), onsite and behind-the-meter power suppliers (Bloom Energy, VoltaGrid and TAR), datacenter developers (Applied Digital, Giga Energy and Prometheus Hyperscale) and grid and load software startups (GridCARE and ThinkLabs AI). [S105, S114, S137, S138, S171, S182, S188, S196, S202, S24, S286, S289, S292, S40, S41, S44, S51, S52, S53, S8, S90, S91, S92]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| Southern Company (Georgia Power, Alabama Power) | SO | Public | Utility | Utility subsidiaries that received a USD 26.5 billion federal loan package for generation and transmission serving datacenter load. | not applicable | 2026-02-25 | S24, S171 |
| Bloom Energy | BE | Public | Fuel cell maker | Supplies solid oxide fuel cells for onsite datacenter power, with Oracle agreeing to procure up to 2.8 GW. | not applicable | 2026-04-14 | S44, S196 |
| Applied Digital | APLD | Public | Datacenter developer | Signed a power purchase agreement with Base Electron for a gas-fired plant next to its Polaris Forge 3 campus. | not applicable | 2026-10-04 | S182, S188 |
| Giga Energy |  | Private | Modular datacenter developer | Powered land and modular AI datacenter developer delivering turnkey datacenters across the US. | Series B, USD 465 million, December 2026, equity led by CIV | 2026-12-10 | S137, S138 |
| VoltaGrid |  | Private | Behind-the-meter power generation | Behind-the-meter power generation company for datacenters; agreed to acquire its manufacturing partner Propell. | USD 1 billion, May 2026, from Blackstone Tactical Opportunities and Halliburton | 2026-05-12 | S51 |
| TAR |  | Private | Off-grid power systems | Builds off-grid power systems for AI datacenters. | Series A, USD 120 million, September 2026, led by Spark Capital | 2026-09-10 | S105 |
| GridCARE |  | Private | Grid capacity software | AI startup expediting the route to market for datacenters seeking a grid connection. | Series A, USD 64 million, May 2026, led by Sutter Hill Ventures and John Doerr | 2026-05-14 | S52, S292, S53 |
| ThinkLabs AI |  | Private | Grid study software | AI-powered grid intelligence company spun out of GE Vernova, compressing grid studies. | Series A, USD 28 million, March 2026, led by Energy Impact Partners | 2026-03-31 | S40, S41 |
| Prometheus Hyperscale |  | Private | Datacenter and power developer | Wyoming datacenter and energy developer; dropped its Casper-area project in October 2026 and continues in southwestern Wyoming. | not disclosed | 2026-10 | S289, S286 |

## Timing
Stage: not clear from the sources. ERCOT had cleared 9,456 MW of large loads to energize, with 5,115 MW observed as the sum of approved loads' own October peaks, and its approvals to energize have been paused since August 2026 and were still paused in December 2026. GE Vernova's gas turbine order backlog ended the second quarter of 2026 at 116 GW, up from 100 GW in the first quarter, with about 20% from datacenter customers. [S142, S147, S148, S220, S3, S43, S44, S67]
Evidence:
- Grid-connected service is deploying but throttled: ERCOT had cleared 9,456 MW to energize, with 5,115 MW observed as the sum of approved loads' own October peaks, and ERCOT's approvals to energize have been paused since August 2026 and were still paused in December 2026. [S220, S147, S148]
- Behind-the-meter supply is at early commercial scale: Oracle plans to procure up to 2.8 gigawatts of Bloom Energy fuel cells, with an initial 1.2 gigawatts already contracted, and Microsoft signed a deal with Chevron for up to 2.67GW of behind-the-meter power in Pecos, Texas. [S43, S44, S67]
- Equipment supply sets the pace: GE Vernova's gas turbine order backlog ended the second quarter of 2026 at 116 GW, up from 100 GW in the first quarter, with about 20% from datacenter customers. [S142]
- Co-located generation is at the rule-making stage: FERC ordered PJM Interconnection on 18 December 2025 to develop colocation rules. [S3]
The last twelve months:
- 2026-12-10: Giga Energy secured USD 465 million in financing to deliver turnkey AI datacenters across the US, with an equity round led by CIV. [S137, S138]
- 2026-12-10: ERCOT's Batch Zero Verification concluded that 234 Large Loads conditionally classified in the Batch Zero Process are qualified for inclusion and 18 are disqualified. [S147]
- 2026-12-03: The Bipartisan American Affordability and Jobs Act of 2026 was signed as Public Law 119-155, with Section 2107 on datacenter power queue position, Section 2106 on consolidated interconnection and regional transmission planning, and Section 2110 on computing technologies to speed interconnection studies. [S128]
- 2026-11-17: Texas Commission on Environmental Quality resumed reviewing data center permits, ending the pause Governor Greg Abbott ordered in his September 21 letter, after notice that ERCOT had finished gathering information on community impacts. [S86]
- 2026-11-16: Five grid operators filed proposals on November 13 and 16 responding to Federal Energy Regulatory Commission show cause orders, seeking to accelerate large-load energization without shifting costs of new infrastructure to existing customers. [S122, S123, S151]
- 2026-10-14: Oregon Governor Tina Kotek ordered the state's environmental regulators to pause air and water pollution permits for new or expanding data centers, effectively pausing development in Oregon. [S112]
- 2026-09-21: Texas Governor Greg Abbott ordered the Texas Commission on Environmental Quality to stop issuing new permits for data centers. [S109, S86, S100]
- 2026-09-18: The Public Utility Commission of Texas adopted new Texas Administrative Code on Large Load Interconnection Standards, with changes to the text proposed as published in the Texas Register. [S153]
- 2026-09-10: TAR, which builds off-grid power systems for AI data centers, announced a USD 120 million Series A led by Spark Capital at a USD 1 billion valuation. [S105]
- 2026-09: SB Energy Inc., a data center firm backed by SoftBank Group Corp., filed for a US initial public offering to fund AI infrastructure. [S98, S99]
- 2026-08-03: Texas Governor Greg Abbott announced a moratorium on approval of data centers until regulatory agencies audit proposed data centers seeking connection to the state's electric grid. [S84, S85, S86, S80, S81]
- 2026-08: The Virginia State Corporation Commission ordered Dominion Energy to develop a policy to directly assign transmission infrastructure costs to data centers, factoring in a new high-load GS5 rate class. [S88]
- 2026-07-29: PJM Interconnection filed two plans with the Federal Energy Regulatory Commission, including a reliability backstop procurement process to match supplies with data center power needs unmet by long-term contracting. [S78]
- 2026-07: Brookfield expanded its partnership with Bloom Energy to support fuel cell deployment across AI data centers, raising its investment from USD 5 billion to USD 25 billion. [S141]
- 2026-06-22: Microsoft revealed plans for a 2GW data center campus in Pecos, Texas, and signed an energy supply deal with Chevron to supply up to 2.67GW of power behind the meter. [S67]
- 2026-06-18: The Federal Energy Regulatory Commission issued show cause orders to PJM, MISO, SPP, CAISO, ISO New England and NYISO, directing them to justify or reform rules for connecting datacenters and other large loads. [S63, S64, S65, S61]
- 2026-06-18: The Public Utility Commission of Texas approved rules for the state's grid operator to begin reviewing an initial set of large load interconnection requests, known as Batch Zero. [S62]
- 2026-06: ERCOT Board of Directors adopted NPRR1325 and PGRR145, the Batch Zero process for large load interconnections, with an effective date of July 11. [S55]
- 2026-05-14: GridCARE raised USD 64 million in its Series A funding round, led by Sutter Hill Ventures. [S52, S53]
- 2026-05-12: VoltaGrid raised USD 1 billion from Blackstone Tactical Opportunities and Halliburton, comprising a USD 775 million primary raise and USD 225 million secondary purchase, and signed a deal to acquire Propell Energy Technology. [S51]
- 2026-04-16: The Federal Energy Regulatory Commission issued an order in its Interconnection of Large Loads to the Interstate Transmission System docket stating it intends to act on the docket by the end of June 2026. [S45]
- 2026-03-31: ThinkLabs AI: Series A, USD 28 million, led by Energy Impact Partners LP, with NVentures and Edison International. [S40]
- 2026-02-25: The Department of Energy's Office of Energy Dominance closed loan guarantees totaling USD 26.5 billion to Georgia Power and Alabama Power. [S23, S24, S25, S26]
- 2026-02-19: Transformer developer Heron Power closed its Series B round, raising USD 140 million co-led by the American Dynamism Fund and Breakthrough Energy Ventures, to build a 40 GW US manufacturing facility. [S21]
- 2026-01-16: The Trump administration and a group of governors asked the PJM Interconnection to hold a one-time "emergency" auction to provide data centers with power from new power plants. [S139, S140]
- 2025-12-22: Google announced it is set to acquire Intersect Power, a US-based datacenter and energy infrastructure developer, for USD 4.75 billion. [S4, S5, S6, S7]
- 2025-12-18: The Federal Energy Regulatory Commission ordered the PJM Interconnection to develop rules for colocating data centers and other large loads at power plants. [S3]
- 2025-12: Hut 8 Corp. signed a 15-year, USD 7.0 billion lease with Fluidstack for 245 megawatts of IT capacity at its River Bend data center campus in Louisiana. [S1]

## References
- E1 (erw): ERW table ercot_large_load_status 
- E2 (erw): ERW table ercot_large_load_status 
- S1 (web): Hut 8 Signs 15-Year, 245 MW AI Data Center Lease ... https://www.sec.gov/Archives/edgar/data/1964789/000110465925122052/hut-20251217xex99d1.htm
- S3 (web): FERC orders PJM to craft large load colocation rules https://www.utilitydive.com/news/ferc-pjm-colocation-data-center/808368/
- S4 (web): Google to buy Intersect Power for $4.75bn, gains 'several gigawatts' of energy and data center projects - DCD https://www.datacenterdynamics.com/en/news/google-to-acquire-intersect-power-for-475bn/
- S5 (web): Power generation dealmaking pivots in 2025, setting the tone for 2026 https://www.power-eng.com/business/power-generation-dealmaking-pivots-in-2025-setting-the-tone-for-2026/
- S6 (web): Alphabet to acquire data center and energy infrastructure company Intersect https://www.cnbc.com/2025/12/22/alphabet-to-acquire-intersect.html
- S7 (web): Alphabet Inc. (GOOGL) Acquires Intersection of $4.75 Billion, Here’s What You Need to Know https://finance.yahoo.com/news/alphabet-inc-googl-acquires-intersection-164205576.html
- S8 (web): sec.gov: d20785d8k.htm https://www.sec.gov/Archives/edgar/data/1692819/000119312526008508/d20785d8k.htm
- S10 (web): US Power-Grid Plan Aims to Accelerate Data-Center Connections - Bloomberg https://www.bloomberg.com/news/articles/2026-01-20/us-power-grid-plan-aims-to-accelerate-data-center-connections
- S21 (web): Heron Power raises $140m in Series B funding to support build out of 40GW US manufacturing facility - DCD https://www.datacenterdynamics.com/en/news/heron-power-raises-140m-in-series-b-funding-to-support-build-out-of-40gw-us-manufacturing-facility/
- S23 (web): DOE’s behemoth loan deal shields ratepayers from data center costs https://www.latitudemedia.com/news/does-behemoth-loan-deal-shields-ratepayers-from-data-center-costs/
- S24 (web): Powering America’s AI Future, Data Center Resource Hub https://www.energy.gov/powering-americas-ai-future-data-center-resource-hub
- S25 (web): DOE loans Southern $26.5B for 5 GW of new gas, other grid investments https://www.utilitydive.com/news/doe-loans-southern-co-265b-for-gid-investment-including-5-gw-new-gas/813080/
- S26 (web): US Closes $26.5 Billion Loan for Southern Co. Utilities in Georgia, Alabama - Bloomberg https://www.bloomberg.com/news/articles/2026-02-25/us-closes-26-5-billion-in-financing-for-southern-co-utilities
- S29 (web): Data center hate is snowballing, and construction setbacks in the first three months of 2026 have already exceeded last year’s, report finds https://fortune.com/2026/06/16/data-center-opposition-construction-delays-blocks-report/
- S40 (web): ThinkLabs AI Closes $28 M Series A Led by Energy Impact Partners, Backed by NVentures and Edison International https://finance.yahoo.com/sectors/energy/articles/thinklabs-ai-closes-28-m-100000063.html
- S41 (web): Grid startup ThinkLabs AI in $28M Series A round led by EIP, with the VC arms of Nvidia and Edison https://www.axios.com/pro/climate-deals/2026/03/31/thinklabs-ai-series-a
- S43 (web): Bull of the Day: Bloom Energy (BE) https://finance.yahoo.com/markets/stocks/articles/bull-day-bloom-energy-092000692.html
- S44 (web): Oracle expands fuel cell supply deal with Bloom Energy to 2.8GW - DCD https://www.datacenterdynamics.com/en/news/oracle-expands-fuel-cell-supply-deal-with-bloom-energy-to-28gw/
- S45 (web): FERC Sets June Deadline to Rewrite Large-Load Grid Rules for AI-Era Power Demand https://www.powermag.com/ferc-sets-june-deadline-to-rewrite-large-load-grid-rules-for-ai-era-power-demand/
- S47 (web): Oracle secures necessary funding for Michigan data center - DCD https://www.datacenterdynamics.com/en/news/or/
- S51 (web): VoltaGrid raises $1bn from Blackstone and Halliburton to expand power system offering for data centers - DCD https://www.datacenterdynamics.com/en/news/voltagrid-raises-1bn-from-blackstone-and-halliburton-to-expand-power-system-offering-for-data-centers/
- S52 (web): GridCARE raises $64m in Series A funding round - DCD https://www.datacenterdynamics.com/en/news/gridcare-raises-64m-in-series-a-funding-round/
- S53 (web): GridCARE Raises $64 Million Series A from Leading AI and Energy Investors to Create a New Category: Power Acceleration for AI https://finance.yahoo.com/sectors/energy/articles/gridcare-raises-64-million-series-110000185.html
- S55 (web): ercot.com: ERCOT Monthly June 2026 FINAL https://www.ercot.com/files/docs/2026/07/10/ERCOT-Monthly-June-2026-FINAL.pdf
- S61 (web): 6 takeaways from FERC’s data center interconnection decision https://www.utilitydive.com/news/ferc-doe-data-center-interconnection/823360/
- S62 (web): Texas, facing 438 GW queue, approves initial large-load interconnection process https://www.utilitydive.com/news/texas-facing-438-gw-queue-approves-initial-large-load-interconnection-pro/823367/
- S63 (web): AI data centers just got a government-mandated fast lane to the grid https://techcrunch.com/2026/06/18/ai-data-centers-just-got-a-government-mandated-fast-lane-to-the-grid/
- S64 (web): FERC Launches Aggressive Targeted Action to Speed Large Load Integration https://www.ferc.gov/news-events/news/ferc-launches-aggressive-targeted-action-speed-large-load-integration
- S65 (web): FERC orders US grid operators to justify or reform how data centers connect to the grid - DCD https://www.datacenterdynamics.com/en/news/ferc-orders-us-grid-operators-to-justify-or-reform-how-data-centers-connect-to-the-grid/
- S67 (web): Microsoft plans 2GW data center campus in Pecos, Texas - DCD https://www.datacenterdynamics.com/en/news/microsoft-plans-2gw-data-center-campus-in-pecos-texas/
- S78 (web): PJM files two plans with FERC in attempt to close data center power gap - report - DCD https://www.datacenterdynamics.com/en/news/pjm-files-two-plans-with-ferc-in-attempt-to-close-data-center-power-gap-report/
- S80 (web): interchange.puc.texas.gov: 59142 52 1675838 https://interchange.puc.texas.gov/Documents/59142_52_1675838.PDF
- S81 (web): powermag.com: the power interview how is rising scrutiny changing the way data centers secure power https://www.powermag.com/the-power-interview-how-is-rising-scrutiny-changing-the-way-data-centers-secure-power/
- S84 (web): New Texas data center projects frozen until state audits them https://www.texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/
- S85 (web): ercot.com: 14 Batch Zero Update https://www.ercot.com/files/docs/2026/09/11/14-Batch-Zero-Update.pdf
- S86 (web): texastribune.org: tceq environmental data center permits resume https://www.texastribune.org/2026/11/17/tceq-environmental-data-center-permits-resume/
- S88 (web): SCC orders Dominion to develop tariff to assign more transmission costs to data centers https://finance.yahoo.com/energy/articles/scc-orders-dominion-develop-tariff-092405257.html
- S90 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://www.businesswire.com/news/home/20260825127649/en/Emerald-AI-Raises-$150-Million-Series-A-at-$1.05-Billion-Valuation-to-Scale-Power-Flexible-AI-Data-Centers
- S91 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://finance.yahoo.com/technology/ai/articles/emerald-ai-raises-150-million-131500249.html
- S92 (web): Constellation and Amazon Announce 20-Year Power Purchase Agreement Adding 190 Megawatts of Nuclear Capacity at Calvert Cliffs https://www.constellationenergy.com/news/2026/09/constellation-and-amazon-announce-20-year-power-purchase-agreement-at-calvert-cliffs.html
- S94 (web): finance.yahoo.com: constellation reports third quarter 2026 114900702 https://finance.yahoo.com/energy/articles/constellation-reports-third-quarter-2026-114900702.html
- S98 (web): SoftBank’s Data Center and Power Firm SB Energy Files for IPO - Bloomberg https://www.bloomberg.com/news/articles/2026-09-01/softbank-backed-sb-energy-files-for-ipo-to-tap-ai-power-thirst
- S99 (web): SoftBank’s Data Center and Power Firm SB Energy Files for IPO - Bloomberg https://www.bloomberg.com/news/articles/2026-09-01/softbank-backed-sb-energy-files-for-ipo-to-tap-ai-power-thirst?srnd=homepage-americas
- S100 (web): Texas Gov. Abbott orders data center permit halt weeks after issuing moratorium https://www.cnbc.com/2026/09/21/texas-governor-abbott-ai-data-center-permits.html
- S104 (web): Energy Department Closes $1.9 Billion Loan to Restart Duane Arnold Nuclear Plant https://www.energy.gov/articles/energy-department-closes-19-billion-loan-restart-duane-arnold-nuclear-plant
- S105 (web): TAR Raises $120 Million Series A at a $1 Billion Valuation Led by Spark Capital to Build Off-Grid Power for AI https://finance.yahoo.com/energy/articles/tar-raises-120-million-series-150000273.html
- S106 (web): Google, Nvidia, and Emerald AI found the AI Energy Management Alliance to support demand response capabilities within the data center sector - DCD https://www.datacenterdynamics.com/en/news/google-nvidia-and-emerald-ai-found-the-ai-energy-management-alliance-to-support-demand-response-capabilities-within-the-data-center-sector/
- S107 (web): Google, Nvidia and Emerald AI launch flexible data center power coalition https://www.axios.com/2026/09/16/tech-giants-launch-flexible-power-coalition-data-centers
- S109 (web): Texas pauses environmental permit approval for data centers https://www.texastribune.org/2026/09/21/texas-data-center-moratorium-water-energy/
- S112 (web): Oregon Governor Tina Kotek asks state environmental regulator to pause permits, introducing de facto data center moratorium - DCD https://www.datacenterdynamics.com/en/news/oregon-govenor-tina-kotek-asks-state-environmental-regulator-to-pause-permits-introducing-de-facto-data-center-moratorium/
- S113 (web): Data centers may benefit from massive rural utility loan, US official says https://ca.finance.yahoo.com/news/data-centers-may-benefit-massive-152555175.html
- S114 (web): Energy Department Announces $5 Billion Loan to Boost Nuclear Power and Help Lower Costs in Illinois, Maryland, and Pennsylvania https://www.energy.gov/articles/energy-department-announces-5-billion-loan-boost-nuclear-power-and-help-lower-costs
- S117 (web): DOE Offers Constellation Up to $5B Loan for 1.1 GW of Nuclear Uprates at Eight Plants https://www.powermag.com/doe-offers-constellation-up-to-5b-loan-for-1-1-gw-of-nuclear-uprates-at-eight-plants/
- S122 (web): Cost Transparency and Customer Protection Initiatives in FERC's June 2026 Show Cause Orders for Large Load Interconnections https://www.ferc.gov/cost-transparency-customer-protection
- S123 (web): Five Grid Operators Respond to FERC With Distinct Plans for Large-Load Integration https://www.powermag.com/five-grid-operators-respond-to-ferc-with-distinct-plans-for-large-load-integration/
- S128 (web): powermag.com: data center power under baaja queue position is only the beginning https://www.powermag.com/data-center-power-under-baaja-queue-position-is-only-the-beginning/
- S137 (web): Giga Energy raises $465m to scale manufacturing of factory built AI data center portfolio - DCD https://www.datacenterdynamics.com/en/news/giga-energy-raises-465m-to-scale-manufacturing-of-factory-built-ai-data-center-portfolio/
- S138 (web): Modular Data Center Startup Giga Energy Raises $465 Million - Bloomberg https://www.bloomberg.com/news/articles/2026-12-09/modular-data-center-startup-giga-energy-raises-465-million
- S139 (web): Trump administration pushes PJM to hold ‘emergency’ auction to supply data centers https://www.utilitydive.com/news/trump-governors-pjm-emergency-auction-data-centers/809853/
- S140 (web): White House, states plunge into power market politics - E&E News by POLITICO https://www.eenews.net/articles/white-house-states-plunge-into-power-market-politics/
- S141 (web): Brookfield expands partnership with Bloom Energy to support fuel cell deployment across AI data centers - DCD https://www.datacenterdynamics.com/en/news/brookfield-expands-partnership-with-bloom-energy-to-support-fuel-cell-deployment-across-ai-data-centers/
- S142 (web): GE Vernova gas turbine backlog climbs to 116 GW https://www.utilitydive.com/news/ge-vernova-gas-turbine-backlog-climbs-to-116-gw/826039/
- S145 (web): Under Hinojosa, Texas data center approvals could stay paused https://www.texastribune.org/2026/11/04/data-center-texas-pause-gina-hinojosa-governor-policies/
- S147 (web): Batch Zero Eligibility Verification and Audit Report https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf
- S148 (web): Why Hut 8, Galaxy Digital, Cipher Digital could be part of ERCOT’s first fully approved Batch Zero loads https://finance.yahoo.com/video/why-hut-8-galaxy-digital-225705087.html
- S150 (web): ERCOT Publishes Data Center State and Community Impact Report and Batch Zero Eligibility Verification Report https://www.ercot.com/news/release/12102026-ercot-publishes-data
- S151 (web): Grid operators file closely watched large load interconnection reforms at FERC https://www.utilitydive.com/news/pjm-rto-large-load-interconnection-ferc-show-cause/874872/
- S152 (web): © Aurora Energy Research Ltd. https://www.ercot.com/files/docs/2026/09/10/Curtailment-Mitigation-for-PCLRs-Modeling-the-Effects-of-Front-of-Meter-Netting_LLWG.pdf
- S153 (web): ~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-09-18 01:19:42 PM https://interchange.puc.texas.gov/Documents/58481_218_1684654.PDF
- S154 (web): Data Center Time to Power: How Campuses Speed AI Deployment https://www.hanwhadatacenters.com/blog/data-center-time-to-power-how-campuses-speed-ai-deployment/
- S155 (web): Time to Power: The New Variable in Data Center Growth https://www.datacenterenergy.com/news/time-to-power-the-new-variable-in-data-center-growth
- S158 (web): How Long Does It Take to Power a Data Center? - Electrical Contractor Magazine https://www.ecmag.com/magazine/articles/article-detail/how-long-does-it-take-to-power-a-data-center
- S159 (web): How Data Centers Are Powered: 90 Days to 7 Years https://gr1d.us/insights/how-data-centers-are-powered
- S164 (web): Why Are Data Centers Waiting Years for a Grid Connection? https://www.spencer-ogden.com/insights/why-are-data-centers-waiting-years-for-a-grid-connection
- S165 (web): The Interconnection Queue Continues to Be a Barrier to US Economic Competitiveness - RMI https://rmi.org/resources/interconnection-reform-ai-data-centers-generator-queues/
- S167 (web): FERC Data Center Orders Accelerate Grid Connection - AAF https://www.americanactionforum.org/insight/ferc-data-center-orders-accelerate-grid-connection/
- S171 (web): DOE loan financing for AI data centers · Compute Law Blog https://computelaw.blog/deals/doe-loan-financing-ai-data-centers/
- S174 (web): Onsite gas turbines, reciprocating engines to power Meta data center https://www.power-eng.com/onsite-power/onsite-gas-turbines-reciprocating-engines-to-power-meta-data-center/
- S182 (web): Applied Digital Corp. - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001144879/000114487926000059/apld-20260831.htm
- S183 (web): Why AI Data Center Projects Face Years of Delays After Approval https://www.datacenterknowledge.com/energy-power-supply/why-ai-data-center-projects-face-years-of-delays-after-approval
- S188 (web): Applied Digital: Funding, Investors & Team (Oct 2026) https://fundediq.co/applied-digital-applieddigital-com-funding/
- S196 (web): Bloom Energy signs $5bn partnership with Brookfield to deploy fuel cell tech at AI data centers - DCD https://www.datacenterdynamics.com/en/news/bloom-energy-signs-5bn-partnership-with-brookfield-to-deploy-fuel-cell-tech-across-ai-data-centers/
- S202 (web): Vistra vs. Constellation vs. Talen Energy: Which Nuclear-Heavy Stock Is the Better AI-Power Bet? https://finance.yahoo.com/energy/articles/vistra-vs-constellation-vs-talen-012500911.html
- S203 (web): Why utilities are accelerating data center interconnection| Eaton https://www.eaton.com/us/en-us/markets/utilities/load-growth/surging-data-center-demand/accelerating-data-center-grid-interconnection.html
- S220 (web): ERCOT Large Load Interconnection Queue, 2026 https://www.aixenergy.io/ercot-large-load-interconnection-queue/
- S248 (web): BAAJA Explained: What the 2026 Permitting Law Changes for Energy Projects and Data Centers https://www.environmentenergyleader.com/articles/45628-baaja-explained
- S249 (web): Bipartisan American Affordability and Jobs Act of 2026: Key Data Center, Power, and Grid Implications https://natlawreview.com/article/bipartisan-american-affordability-and-jobs-act-2026-key-data-center-power-and-grid
- S286 (web): Wyoming Data Center Investment Tracker https://savrn.com/data-center-capital-atlas/wyoming
- S289 (web): Prometheus cancels data center proposal near Casper - WyoFile https://wyofile.com/prometheus-cancels-data-center-proposal-near-casper/
- S292 (web): GridCARE Valuation 2026 , $350M · Stock Status, Investors https://quantlogix.ai/private-company/gridcare
