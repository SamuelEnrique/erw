# datacenter time to power
Run 20261210T100705Z-a7c1c1 | geography US | built 2026-12-10T10:07:06Z | 66 sources cited

## Scope and definitions
Definition: Time to power is the elapsed duration from site commitment to firm, energized electrical capacity sufficient to operate a datacenter at target load. It is driven by interconnection queue progression, transmission upgrade timelines, utility service agreement execution and local permitting. [S2, S59]
In scope:
- Grid interconnection approval, utility load studies and transmission upgrade planning for a new large load [S1, S6, S59]
- Substation and line construction, and final energization [S1, S6]
- Utility equipment procurement that gates energization, such as large power transformers and generators [S6, S7, S38]
- Behind-the-meter and co-located generation used to reach power faster than a grid connection [S7, S8, S25, S100]
- Rules on how large loads connect and who pays for upgrades, including permit pauses [S17, S42, S88, S117]
Out of scope:
- Datacenter shell construction and IT fit-out: This is the building's own construction, a separate activity from delivering electrical capacity to it.
- Power distribution inside the datacenter facility: Time to power ends at energized capacity delivered to the site, so internal distribution is a different scope.
- Semiconductor fabrication funding such as CHIPS Act awards: It supports the chips a datacenter runs, not the delivery of electricity to the site.
Sub-segments:
- Grid-connected interconnection: Utility or grid-operator queue-based studies, agreements and upgrades that bring a datacenter onto the transmission or distribution grid. [S1, S5, S59]
- Behind-the-meter generation: On-site gas turbines, reciprocating engines, fuel cells and batteries that supply a datacenter outside the grid queue. [S7, S8, S24, S73]
- Co-located and hybrid supply: Bridge or backup power and generation placed next to a datacenter, alone or combined with a grid connection. [S100, S35, S17]
Terms:
- Time to power: The end-to-end duration for a utility to plan, approve and deliver electrical grid capacity to a new large load, from interconnection request to full energization. [S59, S2]
- Behind-the-meter: Generation on the customer's side of the meter, off the public grid or supplementing it. [S25, S78]
- Approval to Energize: ERCOT's approval for a large load to begin drawing power. [S83]
- Interconnection queue: The list of generation and storage requests waiting for study and connection; LBNL counts it in gigawatts of power plants, not of loads. [S13, S63]

## Trends

### 1. Approved-to-energize large loads in ERCOT rose over the past year
Fact: Large loads with the approval of the Electric Reliability Council of Texas (ERCOT) to energize totaled 8,927 MW on 19 June 2026, 30% more than the 6,874 MW on 28 May 2025. The total was 1% below its highest value of 9,062 MW on 21 May 2026. [S83, S85, S84, E3]
Chart: large loads with ERCOT's approval to energize (MW), 12 values, 2025-05-28 to 2026-06-19; series id erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 8 December 2026.
Values (period: value): 2025-05-28: 6874; 2025-07-30: 7150; 2025-08-27: 7502; 2025-10-17: 7502; 2025-11-19: 7502; 2026-01-21: 8786; 2026-02-25: 8876; 2026-03-13: 9042; 2026-03-26: 9042; 2026-04-24: 9042; 2026-05-21: 9062; 2026-06-19: 8927

### 2. Summed monthly peaks of approved large loads rose over the year
Fact: The sum of each ERCOT-approved large load's own highest hour in the month, which is what ERCOT believes is operational, was 3,900 MW on 19 June 2026, 12% more than the 3,489 MW on 28 May 2025. The sum was 7% below its highest value of 4,185 MW on 19 November 2025. [S83, E4]
Chart: ERCOT's approved large loads' own monthly peaks added together (MW), 12 values, 2025-05-28 to 2026-06-19; series id erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw
Source: ERCOT, via ERW table ercot_large_load_status, retrieved 8 December 2026.
Values (period: value): 2025-05-28: 3489; 2025-07-30: 3820; 2025-08-27: 3694; 2025-10-17: 4126; 2025-11-19: 4185; 2026-01-21: 3977; 2026-02-25: 3998; 2026-03-13: 3883; 2026-03-26: 4004; 2026-04-24: 4008; 2026-05-21: 3900; 2026-06-19: 3900

### 3. Combined draw of approved large loads stays well below approvals
Fact: About 9 gigawatts of ERCOT large load has clearance to switch on, and the most electricity these facilities have ever drawn at one time is under 4 gigawatts. [S85]
Chart: none (No real series that measures this trend was found in the warehouse or at the EIA, so it is not drawn.)

## Capital
Among the public money found are a loan package of USD 26.5 billion for generation and transmission to Georgia Power and Alabama Power, subsidiaries of Southern Company, in February 2026. Among the private rounds found are Emerald AI's Series A of USD 150 million in August 2026 and GridCARE's Series A of USD 64 million in May 2026. [S101, S103, S112, S113, S132, S134, S145, S21, S69, S92]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| 2026-02 | Georgia Power and Alabama Power (Southern Company subsidiaries) | Loan package for generation and transmission | 26.5 billion USD | US Department of Energy (Office of Energy Dominance Financing) | S69, S21 |
| 2026-08 | Emerald AI | Series A | 150 million USD | Energize Capital and DCVC | S113, S132 |
| 2026-05 | GridCARE | Series A | 64 million USD | Sutter Hill Ventures and John Doerr (leads), with National Grid Partners, Future Energy Ventures, Emerson Collective, Stanford University | S112, S101 |
| 2026-03 | ThinkLabs | Series A | 28 million USD | Energy Impact Partners (lead), with NVentures and Edison International | S134, S103 |
| 2026-03 | Emerald AI | Strategic funding round | 25 million USD | Energy Impact Partners (lead), with NVentures, Eaton, GE Vernova, Radical Ventures, Salesforce, Samsung, Siemens and IQT | S92 |

## Policy
The Bipartisan American Affordability and Jobs Act of 2026, signed on 3 December 2026, requires the Federal Energy Regulatory Commission within 90 days to revise its transmission pricing policy so that eligible datacenter customers pay embedded transmission costs plus a reasonable assessment of incremental costs.
- 2026-06-18 PUCT: PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users | why: Sets a Texas grid operator process for handling interconnection requests from data centers and other large loads. | https://ftp.puc.texas.gov/public/puct-info/agency/resources/pubs/news/2026/PUCT-Approves-New-ERCOT-Process-to-Manage-Electricity-Requests-from-Data-Centers-Large-Power-Users.pdf
- 2026-09-24 DOE: Energy Department Announces Speed to Power Investments Across 26 States to Lower Electricity Costs and Improve Grid Reliability | why: Funds projects in 26 states intended to connect new power supply to the grid faster. | https://www.energy.gov/articles/energy-department-announces-speed-power-investments-across-26-states-lower-electricity

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| Texas permit and interconnection pause | Interconnection approvals in ERCOT remain paused during the audit, and the Batch Zero study will miss its April 2027 target, which lengthens time to power in the largest large-load queue. |  | S41, S83, S9 |
| Transformer and equipment lead times | Substation transformer lead times now exceed 160 weeks, which gates energization regardless of queue position. | Whether lead times shorten in 2027; not disclosed. | S38, S63, S9 |
| Planned capacity may not arrive on time | Goldman Sachs Research estimates only 60% of next year's scheduled capacity will arrive on time, so delays outlast fast-power solutions. | How much of the 2026 capacity slips to 2027 or later. | S63, S86, S9 |
| Financing of dedicated generation | The Base Electron power purchase agreement can be terminated if financial close has not occurred by 31 March 2027. | Whether financial close occurs by 31 March 2027. | S36, S55, S29 |
| New federal cost rules for datacenters | The Bipartisan American Affordability and Jobs Act of 2026, signed 3 December 2026, requires datacenters to pay full incremental interconnection cost with financial assurances, which raises upfront cost for developers. | The content of FERC's proposed rule, due by 3 March 2027. | S115, S116, S117 |

Open questions:
- How will the six regional grid operators' responses to the Federal Energy Regulatory Commission's show cause orders change large-load tariffs? Five filed by 16 November 2026 and SPP's was due 20 November, and the Commission has not prescribed uniform tariff requirements. [S58, S95]
- Will Base Electron's 1,200 MW North Dakota plant reach financial close by 31 March 2027? The power purchase agreement lets Base Electron terminate if financial close has not occurred by that date. [S36, S55]
- How much of the large-load queue is real demand rather than speculative requests? ERCOT's pending requests far exceed the roughly 9 gigawatts cleared and the under 4 gigawatts ever drawn at one time, and stricter readiness criteria are only now being applied. [S83, S85, S81]
- How fast can behind-the-meter fuel cells actually be delivered at campus scale? Fuel cells were marketed at about 90 days, while more recent estimates give 16-18 months for 50+ MW installations, and gas supply and air permits remain unresolved at some sites. [S7, S8, S27]

## Companies
The companies include grid and datacenter software startups (GridCARE, Emerald AI, ThinkLabs), datacenter developers (Prometheus Hyperscale, Applied Digital), power producers (Talen Energy, Vistra, Constellation Energy, Base Electron), a fuel cell maker (Bloom Energy) and utilities (Southern Company, Portland General Electric). [S100, S101, S103, S104, S112, S113, S132, S134, S145, S21, S26, S33, S34, S49, S51, S54, S56, S57, S70, S91, S92]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| GridCARE |  | Private | Grid capacity software for datacenter connection | AI startup that expedites the route to market for datacenters seeking a grid connection. | Series A, USD 64 million, May 2026, led by Sutter Hill Ventures and John Doerr | 2026-05 | S91, S112, S101 |
| Emerald AI |  | Private | Datacenter grid flexibility software | Company turning datacenters into flexible assets for the power grid. | Series A, USD 150 million, August 2026, co-led by Energize Capital and DCVC | 2026-08 | S113, S132 |
| ThinkLabs |  | Private | Grid study software | AI-powered grid intelligence company that compresses power grid studies from years to minutes. | Series A, USD 28 million, March 2026, led by Energy Impact Partners | 2026-03 | S92, S103, S134 |
| Prometheus Hyperscale |  | Private | Datacenter developer with bridge power | Houston developer; partnered with Conduit Power on hybrid bridge and back-up power for datacenters co-located at ENGIE facilities in Texas. | USD 30.34 million, September 2026, from In-Q-Tel | 2026-09 | S100, S104, S145 |
| Talen Energy | TLN | Public | Power producer | Supplies Amazon Web Services under a revised power purchase agreement of up to 1,920 MW through 2042. |  | 2026-04 | S34, S57 |
| Constellation Energy | CEG | Public | Power producer | Has long-term power purchase agreements with hyperscalers. |  | 2025-10 | S26 |
| Bloom Energy | BE | Public | Fuel cell maker | Supplies solid oxide fuel cells for onsite datacenter power; Brookfield partnership expanded from USD 5 billion to USD 25 billion. |  | 2026-06-30 | S49, S51 |
| Base Electron |  | Private | Independent power producer | Independent power producer developing dedicated generation for Applied Digital campuses; Applied Digital receives 10% of its equity. | [not disclosed] | 2026-10-04 | S54, S56 |
| Southern Company | SO | Public | Utility | Subsidiaries Georgia Power and Alabama Power received a USD 26.5 billion Department of Energy loan package for generation and transmission. |  | 2026-02 | S21, S70 |
| Portland General Electric | POR | Public | Utility | Executed five contracts with datacenter customers for 430 MW. |  | 2026 | S33 |

## Timing
Stage: deploying. About 9 gigawatts of ERCOT large load has clearance to switch on, and the most these facilities have drawn at one time is under 4 gigawatts. Fuel cells, reciprocating engines and aeroderivatives reach power in 12 to 24 months or less, against 36 to 84 months for heavy-duty turbines or a transmission-level grid connection. [S107, S110, S28, S40, S41, S7, S83, S85]
Evidence:
- About 9 gigawatts of ERCOT large load has clearance to switch on, and the most these facilities have drawn at one time is under 4 gigawatts, so energization is under way at a fraction of approvals. [S85, S83]
- Behind-the-meter supply is in commercial deployment: fuel cells, reciprocating engines and aeroderivatives reach power in 12 to 24 months or less, against 36 to 84 months for heavy-duty turbines or a transmission-level grid connection. [S7, S28]
- Large power transformer lead times went from about 50 weeks in 2021 to about 120 weeks in 2024, and substation-class units now exceed 160 weeks, which throttles grid-side energization. [S7, S38]
- Amazon Web Services claims it cut the time to build and get datacenter capacity online from 30 months to 12 months. [S107]
The last twelve months:
- 2026-12-03: President Donald Trump signed the Bipartisan American Affordability and Jobs Act of 2026 into law. [S156]
- 2026-12: Amazon Web Services said it reduced its time to build and get datacenter capacity online from 30 months to 12 months, announced at AWS Re:Invent 2026. [S107]
- 2026-10-08: Texas PUCT Rule 25.194 took effect, requiring large loads to post financial security of USD 50,000 per MW of requested peak demand before ERCOT includes them in an interconnection study. [S42, S97]
- 2026-09-21: Governor Greg Abbott ordered the Texas Commission on Environmental Quality to stop issuing permits to datacenter projects. [S110, S88]
- 2026-08-25: Emerald AI announced a USD 150 million Series A at a USD 1.05 billion valuation, co-led by Energize Capital and DCVC. [S113, S102]
- 2026-06-18: The Federal Energy Regulatory Commission issued six Section 206 show cause orders, one each to PJM, MISO, SPP, CAISO, ISO-NE and NYISO, on large-load interconnection. [S58, S17]
- 2026-05: GridCARE: Series A, USD 64 million, led by Sutter Hill Ventures and John Doerr (leads), with National Grid Partners, Future Energy Ventures, Emerson Collective, Stanford University. [S112, S101]
- 2026-03: ThinkLabs: Series A, USD 28 million, led by Energy Impact Partners (lead), with NVentures and Edison International. [S134, S103]
- 2026-02: Georgia Power and Alabama Power (Southern Company subsidiaries): Loan package for generation and transmission, USD 26.5 billion from the U.S. Department of Energy. [S69, S21]

## References
- E3 (erw): ERW table ercot_large_load_status 
- E4 (erw): ERW table ercot_large_load_status 
- S1 (web): Data Center Time to Power: How Campuses Speed AI Deployment https://www.hanwhadatacenters.com/blog/data-center-time-to-power-how-campuses-speed-ai-deployment/
- S2 (web): Data Center Time-to-Power: From Site to Energization https://gpuleaseindex.com/time-to-power/data-center-time-to-power
- S5 (web): What Is Time to Power? Why It Decides Data-Centre Sites https://www.sitepower.ai/answers/what-is-time-to-power
- S6 (web): How Long Does It Take to Power a Data Center? - Electrical Contractor Magazine https://www.ecmag.com/magazine/articles/article-detail/how-long-does-it-take-to-power-a-data-center
- S7 (web): How Data Centers Are Powered: 90 Days to 7 Years https://gr1d.us/insights/how-data-centers-are-powered
- S8 (web): The $350 Million Shortcut: Why Data Centers Are Ditching the Grid Instead of Waiting 7 Years for Power https://avanzaenergy.substack.com/p/data-centers-are-killing-the-grid
- S9 (web): U.S. Data Center Power Demand Expected to Climb to 41 GW in 2026: Goldman Sachs https://www.publicpower.org/periodical/article/us-data-center-power-demand-expected-climb-41-gw-2026-goldman-sachs
- S13 (web): Data Center Power Demand and Grid Queues by Region https://commercialbuildersandcontractors.com/data-center-power-interconnection/
- S17 (web): FERC Data Center Orders Accelerate Grid Connection - AAF https://www.americanactionforum.org/insight/ferc-data-center-orders-accelerate-grid-connection/
- S19 (web): FERC RM26-4 Is Now Law. Here Is What Data Center Developers Need to Do. https://build.inc/insights/ferc-rm26-4-large-load-interconnection-data-centers
- S21 (web): DOE loan financing for AI data centers · Compute Law Blog https://computelaw.blog/deals/doe-loan-financing-ai-data-centers/
- S24 (web): Datacenter Power Supply Pt 1 https://transurfing-volatility.com/datacenter-power-supply-pt1/
- S25 (web): Onsite gas turbines, reciprocating engines to power Meta data center https://www.power-eng.com/onsite-power/onsite-gas-turbines-reciprocating-engines-to-power-meta-data-center/
- S26 (web): Data center developers turn to distributed behind-the-meter power https://www.spglobal.com/market-intelligence/en/news-insights/articles/2025/10/data-center-developers-turn-to-distributed-behind-the-meter-power-94174247
- S27 (web): What is So Hard About Behind-The-Meter Power For Datacenters? Part 1 - The Bold News https://theboldnews.com/what-is-so-hard-about-behind-the-meter-power-for-datacenters-part-1/
- S28 (web): Engine Power Plants Surge as Data Centers Drive Unprecedented Demand https://www.powermag.com/engine-power-plants-surge-as-data-centers-drive-unprecedented-demand/
- S29 (web): MISO and PJM Interconnection Queue Delays for Data Centers · Megawatt Horizon https://megawatthorizon.com/posts/miso-and-pjm-interconnection-queue-delays-for-data-centers
- S33 (web): PORTLAND GENERAL ELECTRIC CO /OR/ - Form 8-K - FY2026 https://www.sec.gov/Archives/edgar/data/0000784977/000119312526052759/por-ex99_1.htm
- S34 (web): Talen Energy Corp - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001622536/000162253626000036/tln-20260331.htm
- S35 (web): 022 https://frmpwr.substack.com/p/022-the-bridge-to-the-grid
- S36 (web): Applied Digital Corp. - Form 10-Q - FY2026 https://www.sec.gov/Archives/edgar/data/0001144879/000114487926000059/apld-20260831.htm
- S38 (web): Why AI Data Center Projects Face Years of Delays After Approval https://www.datacenterknowledge.com/energy-power-supply/why-ai-data-center-projects-face-years-of-delays-after-approval
- S40 (web): Texas Pauses Certain Data Center Approvals Amid Grid, Water, and Community Concerns https://www.globalelr.com/2026/10/texas-pauses-certain-data-center-approvals-amid-grid-water-and-community-concerns/
- S41 (web): Data Center Delay Tracker Update: September 7, 2026 · SAVRN https://savrn.com/blog/data-center-delay-tracker-update-2026-09-07
- S42 (web): The rules and risks are changing for Texas data centers - Lexology https://www.lexology.com/library/detail.aspx?g=ef68347a-6f2c-4b0f-b0c1-61642d806efd
- S49 (web): Fuel Cells as a Data Center Asset https://energychangemakers.com/fuel-cells-gain-ground-in-data-centers/
- S51 (web): Bloom Energy signs $5bn partnership with Brookfield to deploy fuel cell tech at AI data centers - DCD https://www.datacenterdynamics.com/en/news/bloom-energy-signs-5bn-partnership-with-brookfield-to-deploy-fuel-cell-tech-across-ai-data-centers/
- S54 (web): Applied Digital, Base Electron 1,200 MW Deal: CRE Read https://pacificsoftwareventures.com/newsroom/applied-digital-base-electron-1200-mw-power-agreement-data-center-commercial-real-estate
- S55 (web): Applied Digital’s 1.2 GW North Dakota Power Deal Faces Financing Test https://americanbuildout.com/applied-digitals-1-2-gw-north-dakota-power-deal-faces-financing-test/
- S56 (web): Applied Digital backs $2.4B Base Electron project https://www.stocktitan.net/sec-filings/APLD/8-k-applied-digital-corp-reports-material-event-d1b4a03ba210.html
- S57 (web): Vistra vs. Constellation vs. Talen Energy: Which Nuclear-Heavy Stock Is the Better AI-Power Bet? https://finance.yahoo.com/energy/articles/vistra-vs-constellation-vs-talen-012500911.html
- S58 (web): FERC Interconnection Queue Reform 2026: EPC Guide https://www.reslink.org/blogs/ferc-interconnection-reform/
- S59 (web): Why utilities are accelerating data center interconnection| Eaton https://www.eaton.com/us/en-us/markets/utilities/load-growth/surging-data-center-demand/accelerating-data-center-grid-interconnection.html
- S63 (web): U.S. Data Center Infrastructure: The Binding Constraint (Mid-2026) https://www.globaldatacenterhub.com/p/us-data-center-infrastructure-the
- S69 (web): Powering America’s AI Future, Data Center Resource Hub https://www.energy.gov/powering-americas-ai-future-data-center-resource-hub
- S70 (web): Georgia Power gets largest federal energy loan to aid data center expansion https://www.ajc.com/business/2026/02/georgia-power-gets-largest-federal-energy-loan-to-aid-data-center-expansion/
- S73 (web): Behind-the-Meter Generation for AI Data Centers: A Full Guide When Utility Interconnection Queues Stretch Years https://www.insidedeeptech.com/behind-the-meter-generation-ai-data-centers-full-guide/
- S78 (web): Solving interconnection bottlenecks with data center load flexibility https://www.renewableenergyworld.com/power-grid/solving-interconnection-bottlenecks-with-data-center-load-flexibility/
- S81 (web): A Phased Development Framework Enabling Islanded Operation of Sustainable AI Data Centers With Onsite Grid-Following and Grid-Forming Energy Architectures https://arxiv.org/pdf/2607.17391
- S83 (web): ERCOT Large Load Interconnection Queue, 2026 https://www.aixenergy.io/ercot-large-load-interconnection-queue/
- S84 (web): Texas Data Center Power: Queue, Pause and SB 6 - LoadAtlas https://theloadatlas.com/
- S85 (web): ERCOT Data Center Queue and Energized Capacity https://www.globaldatacenterhub.com/p/data-center-queue-energized-capacity
- S86 (web): Data Center Power Capacity 2026: The Real Bottleneck Behind the AI Boom - Core Insights Review https://www.coradvisors.net/2026/09/data-center-power-capacity-2026.html
- S88 (web): Texas Freezes Data Center Permits: Time-to-Power Is Now Political https://smartlandenergy.com/texas-data-center-permit-freeze-what-it-means-for-time-to-power/
- S91 (web): GridCARE raises $64m in Series A funding round - DCD https://www.datacenterdynamics.com/en/news/gridcare-raises-64m-in-series-a-funding-round/
- S92 (web): Emerald AI and Nvidia aim to offer a fast pass for data center grid connects, partnering with power producers and raising new funds https://fortune.com/2026/03/31/emerald-ai-nvidia-fast-pass-data-center-grid-connects/
- S95 (web): FERC Show Cause Orders Signal Broad Reform to Large Load Interconnection Policies https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies
- S97 (web): PUCT adopts the SB 6 large load interconnection rule, requires $50,000 per megawatt of security and drops the interconnection fee · Texas AI Docket https://texasaidocket.com/item/tx-2026-0187/
- S100 (web): Prometheus Hyperscale and Conduit Power Form Partnership to Accelerate Speed-to-Market for AI Data Centers in Texas https://www.prometheushyperscale.com/news/prometheus-hyperscale-and-conduit-power-partnership
- S101 (web): GridCARE Raises $64 Million Series A from Leading AI and Energy Investors to Create a New Category: Power Acceleration for AI https://www.businesswire.com/news/home/20260514546216/en/GridCARE-Raises-$64-Million-Series-A-from-Leading-AI-and-Energy-Investors-to-Create-a-New-Category-Power-Acceleration-for-AI
- S102 (web): Data Center Power Solutions Startup Emerald AI Raises $150 Million at Unicorn Valuation - ESG Today https://www.esgtoday.com/data-center-power-solutions-startup-emerald-ai-raises-150-million-at-unicorn-valuation/
- S103 (web): ThinkLabs AI Closes $28M Series A https://www.thesaasnews.com/news/thinklabs-ai-closes-28m-series-a/
- S104 (web): Prometheus Hyperscale company information, funding & investors https://app.dealroom.co/companies/prometheus_hyperscale
- S107 (web): AWS reduces data center development timeline to 12 months - DCD https://www.datacenterdynamics.com/en/news/aws-reduces-data-center-development-timeline-to-12-months/
- S110 (web): Governor Abbott Orders TCEQ to Pause All Permit Issuance for Data Center Projects https://www.bracewell.com/resources/governor-abbott-orders-tceq-to-pause-all-permit-issuance-for-data-center-projects/
- S112 (web): GridCARE Raises $64 Million Series A from Leading AI and Energy Investors to Create a New Category: Power Acceleration for AI https://finance.yahoo.com/sectors/energy/articles/gridcare-raises-64-million-series-110000185.html
- S113 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://finance.yahoo.com/technology/ai/articles/emerald-ai-raises-150-million-131500249.html
- S115 (web): Guide to the Impacts of the Bipartisan American Affordability and Jobs Act of 2026 - Earthjustice https://earthjustice.org/feature/bipartisan-american-affordability-and-jobs-act-2026-impact-guide
- S116 (web): BAAJA Explained: What the 2026 Permitting Law Changes for Energy Projects and Data Centers https://www.environmentenergyleader.com/articles/45628-baaja-explained
- S117 (web): Bipartisan American Affordability and Jobs Act of 2026: Key Data Center, Power, and Grid Implications https://natlawreview.com/article/bipartisan-american-affordability-and-jobs-act-2026-key-data-center-power-and-grid
- S132 (web): Emerald AI Raises $150 Million Series A at $1.05 Billion Valuation to Scale Power-Flexible AI Data Centers https://www.morningstar.com/news/business-wire/20260825127649/emerald-ai-raises-150-million-series-a-at-105-billion-valuation-to-scale-power-flexible-ai-data-centers
- S134 (web): ThinkLabs secures $28-million USD Series A to help power grids manage data centre demand https://betakit.com/thinklabs-secures-28-million-usd-series-a-to-help-power-grids-manage-data-centre-demand/
- S145 (web): Top 10 Infrastructure Capital Raises and Investors in the U.S. - September 1st - 30th, 2026 https://castleplacement.com/top-10-infrastructure-capital-raises-and-investors-in-the-u-s-september-1st-30th-2026/
- S156 (web): Permitting Reform Law Establishes New Framework for Data Center Development https://www.akingump.com/en/insights/alerts/permitting-reform-law-establishes-new-framework-for-data-center-development
