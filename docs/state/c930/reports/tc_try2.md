Written in chain 930 (lab-desktop window 2) by an agent of this session from Thesis Builder's writer packet and primary pages read on 15 December 2026 (Way 2), not by the tool's writer.

# Time to connect new power plants to the grid
Run c930-tc-try2 | geography United States | built 2026-12-15T12:24:28Z | 25 sources cited

## Scope and definitions
Definition: The time a proposed power plant spends from its request to connect to the transmission grid (its interconnection request) to commercial operation, passing the impact studies grid operators require, and the capacity that enters, leaves and clears those interconnection queues. [S103]
In scope:
- Generation requests in United States interconnection queues, from request through studies and agreements to commercial operation [S103, E1, E2]
- Rules that change the pace of the queue: the Federal Energy Regulatory Commission's (FERC) Order 2023 reforms, expedited tracks and plans to clear a legacy queue, with penalty-free withdrawal [S103, S7, S15, S19]
- Interconnection terms for generators built to serve a large load at or near their point of interconnection [S1, S9, S13]
- Software and data that run, check or speed interconnection studies, for grid operators and for developers [S22, S105, S107, S108]
- Dynamic line ratings on existing transmission lines, sold as a way to find capacity on the present grid [S106]
Out of scope:
- Large loads' own interconnection (datacenters, crypto mining) where no generation is part of the request: a neighbouring queue; a load process is named here only where it carries provisions for the generation built with the load
- Transmission lines planned or financed for regional transfer or reliability, and the loans for them: they change what the grid carries, and no page read ties them to the time a plant waits in a queue
- Construction of single plants and the court rulings on it, offshore wind included: they set when a plant is built, not how long its request waits
- Loans and guarantees to build single plants: they pay for a plant, not for its place in the queue
- Distribution-connected and behind-the-meter projects: the queue data of Lawrence Berkeley National Laboratory (Berkeley Lab) leave them out
Sub-segments:
- Queue administration: grid operators and transmission providers that receive requests, run the impact studies, assign grid upgrades and sign agreements [S103, S111, S112]
- Expedited and legacy-queue processes: time-limited or one-time tracks that move selected requests ahead of, or out of, the standard cycle [S7, S15, S19]
- Generation for co-located or nearby large loads: interconnection service for generators sited to serve a large load [S9, S13]
- Study automation software: tools that grid operators and utilities use to run or review interconnection studies faster [S22, S105, S108]
- Developer screening and interconnection data: software that screens sites against grid, permitting and interconnection data before a request is filed [S107, S108]
- Line capacity tools: dynamic line ratings and grid data for existing transmission lines [S106]
Terms:
- Interconnection request (IR): a proposed plant's application to connect to the transmission grid, which places it in a grid operator's interconnection queue [S103]
- Commercial operation date (COD): the date a plant starts commercial operation; Berkeley Lab measures the wait from IR to COD [S103]
- Interconnection agreement (IA): the draft or executed agreement a project holds with its transmission provider before it reaches commercial operation [S103]
- Network upgrades: the grid upgrades an interconnection study identifies for a project, with the costs assigned to it [S103, S19]
- Surplus interconnection service: service a new generator may request at an existing point of interconnection when the existing interconnection customer there has made it available [S13]
- Co-located load: end-use customer load physically connected to an existing or planned generating facility on the interconnection customer's side of the point of interconnection [S9]
- Electrically proximate large load: a large load close enough to a generator's requested point of interconnection that the two affect the grid as if they were at the same substation [S9]
- Withdrawal: a request that leaves the queue before it reaches commercial operation [S103]

## Trends

### 1. Median wait from request to operation eased slightly from its peak
Fact: Generation projects that began operating in the United States in 2025 had waited a median of 60.8 months from interconnection request to operation, 1.9 months less than the 62.7 months of 2024, the highest value, and 14.8 months more than the 46.1 months of 2020. Berkeley Lab's 2026 edition puts the median duration from request to commercial operation at "over 5 years for projects built in 2025" in the regions with data. [E1, S103]
Chart: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (month), 22 values, 2004-01-01 to 2025-01-01; series id erw:interconnection_durations_summary|lbnl_durations:us|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2004-01-01: 30.12; 2005-01-01: 17.67; 2006-01-01: 22.52; 2007-01-01: 25.56; 2008-01-01: 21.76; 2009-01-01: 31.08; 2010-01-01: 33.51; 2011-01-01: 35.35; 2012-01-01: 31.47; 2013-01-01: 35.79; 2014-01-01: 45.71; 2015-01-01: 37.81; 2016-01-01: 43.99; 2017-01-01: 39.88; 2018-01-01: 41.87; 2019-01-01: 46.48; 2020-01-01: 46.06; 2021-01-01: 49.97; 2022-01-01: 55.16; 2023-01-01: 55.75; 2024-01-01: 62.71; 2025-01-01: 60.82

### 2. Capacity entering interconnection queues edged up, far below its peak
Fact: Interconnection requests from proposed power plants of all technologies brought 549,988 MW into United States queues in 2025, 13,256 MW more than in 2024 and 169,978 MW more than in 2020, and 311,023 MW less than in 2023, the highest year at 861,011 MW. Berkeley Lab's 2026 summary gives no count of 2025's new requests: it says high withdrawal rates "alongside relatively fewer new requests" cut the total active queue volume 10% from the prior year, and that of the capacity that requested interconnection from 2000 to 2020, 13% had reached commercial operation by the end of 2025 and 75% had been withdrawn. [E2, S103]
Chart: MW of requests entering the interconnection queue in the year, United States, all technologies (MW), 29 values, 1997-01-01 to 2025-01-01; series id erw:interconnection_queue_summary|queue:us:all|mw_entered
Source: Berkeley Lab, via ERW table interconnection_queue_summary, retrieved 2 October 2026.
Values (period: value): 1997-01-01: 8749; 1998-01-01: 29495; 1999-01-01: 107994; 2000-01-01: 127609.6; 2001-01-01: 167088.3; 2002-01-01: 59975.2; 2003-01-01: 61268.1; 2004-01-01: 59250.3; 2005-01-01: 90219; 2006-01-01: 161426.8; 2007-01-01: 274075.7; 2008-01-01: 264242.7; 2009-01-01: 108776.4; 2010-01-01: 120003.5; 2011-01-01: 125510; 2012-01-01: 90313.8; 2013-01-01: 84706.7; 2014-01-01: 126945.1; 2015-01-01: 148623; 2016-01-01: 213252.5; 2017-01-01: 244175.8; 2018-01-01: 319132.3; 2019-01-01: 364265; 2020-01-01: 380010.3; 2021-01-01: 577744.2; 2022-01-01: 681952.5; 2023-01-01: 861011.3; 2024-01-01: 536732.3; 2025-01-01: 549988.1

## Capital
LineVision announced a Series D of up to USD 37.5 million in September 2026, led by Centaurus Capital and New System Ventures, the largest of the rounds below. ThinkLabs AI, which sells interconnection study automation to utilities, closed a USD 28 million Series A in March 2026 led by Energy Impact Partners. [S104, S106]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| 2026-09-17 | LineVision | Series D | up to USD 37.5 million | Centaurus Capital and New System Ventures (leads), with National Grid Partners and other existing investors | S106 |
| 2026-03-31 | ThinkLabs AI | Series A | USD 28 million | Energy Impact Partners (lead), NVentures (Nvidia's venture capital arm), Edison International, GE Vernova, Powerhouse Ventures, Active Impact Investments, Blackhorn Ventures, Amplify Capital and an unnamed large North American investor-owned utility | S104 |
| 2024-07-24 | Paces | Series A | USD 11 million | Navitas Capital (lead), with Suffolk Technologies, MCJ Collective, Resolute Ventures, Soma Capital and Y Combinator | S107 |

## Policy
The Bipartisan American Affordability and Jobs Act, signed into law on 3 December 2026, requires FERC under its section 2110 to start a rulemaking that revises the pro forma Large Generator Interconnection Procedures so that transmission providers share and use queue management practices involving artificial intelligence, machine learning and automation, and to start and finish a follow-on rulemaking at least every four years. [S101]
- 2026-06-18 FERC: Order Instituting Proceeding Under Section 206 of the Federal Power Act, PJM Interconnection, L.L.C., Docket No. EL26-67-000 | why: Opens a show cause proceeding on PJM's tariff for large loads and generators sited beside them | https://www.ferc.gov/sites/default/files/2026-06/EL26-67-000.pdf
- 2026-06-18 FERC: Order on Rehearing, Clarification, Compliance Filing, and Paper Hearing, Docket No. EL25-49-002 et al. | why: Directs PJM and its transmission owners to file tariff revisions for service to co-located load | https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf
- 2025-12-18 FERC: Order on Show Cause Proceeding, Directing Compliance Filings, Establishing Paper Hearing, and Granting in Part and Denying in Part Complaint, Docket No. EL25-49-000 | why: Lets new generators serving co-located load in PJM request provisional or surplus interconnection service | https://www.ferc.gov/sites/default/files/2025-12/E-1%20EL25-49-000.pdf

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| The expedited tracks are time-limited | The Midcontinent Independent System Operator's (MISO) and the Southwest Power Pool's (SPP) expedited studies, which FERC upheld on 22 January 2026, are one-time processes, stopgaps while grid operators work on interconnection reforms, and PJM's expedited track, approved on 9 June 2026, is set to expire at the end of 2027 | Whether MISO, SPP or PJM extends or repeats its expedited track before it ends | S7, S15 |
| Large loads now share the stability study every new generator in Texas must pass | Since February 2026 the Electric Reliability Council of Texas's (ERCOT) quarterly stability assessment, which each new generator must pass 5 to 8 months before initial synchronization, also takes every large load; its workload has doubled since 2018, and ERCOT tracked about 438 GW of large load interconnection requests in June 2026 | Whether ERCOT moves the assessment from three-month to four-month cycles, as it has proposed | S10 |
| Terms for generators that serve large loads in PJM are not final | On 18 June 2026 FERC found that PJM's tariff appears unjust and unreasonable without provisions on the rates, terms and conditions for interconnection customers serving electrically proximate or co-located large load, and directed PJM and its transmission owners to show cause or propose changes; the outcome sets the terms on which such generators connect in PJM | Whether FERC has ruled on the responses filed in docket EL26-67-000, and from what date any new terms apply | S9 |

Open questions:
- Will the median wait to operation keep falling from its 2024 high for plants that begin operating in 2026? Berkeley Lab's latest edition stops at plants built in 2025, so the expedited tracks approved in 2026 are not yet reflected in its count. [E1, S103, S15]
- How much of the 1,312 GW of generation actively seeking interconnection at the end of 2025 will reach operation? Each of those requests is still active and will either reach commercial operation or withdraw as it completes its studies. [S103]
- Will the shift toward natural gas in the queue carry through to the plants that reach operation? Active natural gas capacity in queues rose 86% in 2025 to 253 GW while solar fell 19% to 773 GW and wind 19% to 220 GW, Berkeley Lab counted; these are requests, not plants built. [S103]
- Will faster automated studies shorten the time from request to operation, and not only the study? ThinkLabs AI's claim of interconnection studies returned in seconds instead of weeks is about study time, while Berkeley Lab measures the wait from interconnection request to commercial operation. [S105, S103]

## Companies
The companies are four grid operators that run interconnection queues, two makers of interconnection study software that sit inside larger groups, and three private, venture-backed companies selling study automation, site screening or line ratings. [S104, S106, S107, S108, S109, S111, S112]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| ERCOT (Electric Reliability Council of Texas) |  | Nonprofit | Grid operator | A membership-based 501(c)(4) nonprofit corporation overseen by the Public Utility Commission of Texas and the Texas Legislature; runs the Texas grid's interconnection processes for generators and for large loads | not applicable | 2026-12-10 | S10, S111, S113, S114 |
| Southwest Power Pool |  | Nonprofit | Grid operator | A nonprofit regional transmission organization; runs its region's generator interconnection queue, including an expedited study and, from January 2026, a generator interconnection service for plants serving a high impact large load | not applicable | 2026-01-22 | S7, S9, S112 |
| PJM Interconnection |  | Not stated | Grid operator | A neutral, regulated organization that directs the operation of power lines and generators; runs the generator interconnection queue whose co-location terms and expedited track FERC ruled on in 2025 and 2026 | not disclosed | 2026-06-18 | S9, S13, S15, S115 |
| Midcontinent Independent System Operator |  | Not stated | Grid operator | Runs the generator interconnection queue whose legacy cycle FERC let developers leave without penalty | not disclosed | 2026-11-20 | S7, S19 |
| Tapestry |  | Subsidiary | Interconnection review software | X's moonshot for the electric grid, X being a division of Google LLC; builds an AI-powered grid planning platform and lists PJM Interconnection among its partners | not applicable | 2026-12-15 | S109, S110 |
| Pearl Street Technologies |  | Subsidiary | Interconnection study software | Part of Enverus; its SUGAR software speeds modeling and simulation studies for transmission providers, and its Interconnect platform lets developers run interconnection studies on demand | not applicable | 2026-12-15 | S108 |
| ThinkLabs AI |  | Private | Study automation software | Builds AI for utilities' grid planning that runs interconnection studies and finds unused capacity already in the network | Series A, USD 28 million, March 2026, led by Energy Impact Partners | 2026-11-10 | S104, S105 |
| Paces |  | Private | Site and interconnection screening software | Consolidates and interprets spatial, zoning, permitting, interconnection and environmental data for renewable developers, industrial load and high-capacity connections | Series A, USD 11 million, July 2024, led by Navitas Capital | 2024-07-24 | S107 |
| LineVision |  | Private | Dynamic line ratings | Provides transmission grid intelligence, including a dynamic line ratings product for existing lines | Series D, up to USD 37.5 million, September 2026, led by Centaurus Capital and New System Ventures | 2026-09-17 | S106 |

## Timing
Stage: deploying at scale. Reformed queue rules are in use: Berkeley Lab's 2026 edition says FERC Order 2023 and various other reforms are being implemented. New generation keeps reaching the grid: ERCOT's latest quarterly stability assessment as of June 2026 included about 4.0 GW of new generation expected to energize in the fourth quarter of 2026. [S103, S10]
Evidence:
- About 8,200 projects were actively seeking grid interconnection in the United States at the end of 2025, Berkeley Lab counted. [S103]
- Every new generator on the ERCOT grid passes a stability assessment before it connects, a study ERCOT has required since 2018. [S10]
The last twelve months:
- 2026-12-03: The Bipartisan American Affordability and Jobs Act became law; under its section 2110, FERC must start, within one year of enactment, a rulemaking on bringing artificial intelligence, machine learning and other automation into the generator interconnection study process. [S101, S102]
- 2026-11-20: FERC approved MISO's plan to speed the study of its legacy interconnection queue, which gives developers a chance to withdraw nonviable projects without paying a penalty and limits restudies. [S19]
- 2026-11-11: Tapestry completed the first deployment of its HyperQ AI platform for PJM Interconnection's Cycle 1 interconnection review. [S22]
- 2026-06-18: FERC addressed the rehearing and clarification requests on its PJM co-location order, setting that order aside in part, and after its paper hearing set the rates, terms and conditions of the new transmission services for co-located load. [S13]
- 2026-06-18: The Public Utility Commission of Texas approved ERCOT's Batch Zero process, which groups large loads of 75 MW and greater into a single study and includes provisions for large customers that build their own onsite generation; on 10 December 2026 ERCOT said it had paused the Batch Zero study and would resume it in January. [S113, S114]
- 2026-06-09: FERC approved PJM Interconnection's proposal for an expedited interconnection track for new or uprated capacity resources backed by a pledge from a state's primary siting authority. [S15]
- 2026-06-01: ERCOT's board materials for its meeting of 1 and 2 June 2026 reported about 452 GW of generation interconnection requests. [S10]
- 2026-04-16: FERC accepted in part PJM's compliance filing clarifying that parts of its generator interconnection process apply to interconnection customers seeking to serve co-located load, and issued an order on its intent to act on the Secretary of Energy's advance notice of proposed rulemaking on the interconnection of large loads. [S9]
- 2026-01-22: FERC upheld its decisions approving MISO's Expedited Resource Addition Study and SPP's Expedited Resource Adequacy Study, fast-track generator interconnection processes. [S7]
- 2026-01-14: FERC accepted SPP's tariff revisions adding a high impact large load study process and the High Impact Large Load Generation Assessment, a generator interconnection service for plants that serve such a load. [S9]
- 2025-12-18: FERC found PJM's tariff unjust and unreasonable for lacking clear rates, terms and conditions for generators serving co-located load, directed compliance filings and set a paper hearing on new transmission services. [S13, S1]

## References
- E1 (erw): ERW table interconnection_durations_summary
- E2 (erw): ERW table interconnection_queue_summary
- S1 (web): 193 FERC ¶ 61,217 UNITED STATES OF AMERICA https://www.ferc.gov/sites/default/files/2025-12/E-1%20EL25-49-000.pdf
- S7 (web): FERC upholds MISO, SPP fast-track generator reviews https://www.utilitydive.com/news/ferc-miso-spp-fast-track-generator-eras/810343/
- S9 (web): 195 FERC ¶ 61,211 UNITED STATES OF AMERICA https://www.ferc.gov/sites/default/files/2026-06/EL26-67-000.pdf
- S10 (web): PUBLIC Item 8: Interconnection and Grid Analysis Update Jeff Billo Vice https://www.ercot.com/files/docs/2026/05/24/8-Interconnection-and-Grid-Analysis-Update.pdf
- S13 (web): 195 FERC ¶ 61,209 UNITED STATES OF AMERICA https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf
- S15 (web): FERC approves PJM fast-track review for ‘shovel-ready’ power projects https://www.utilitydive.com/news/ferc-pjm-fast-track-expedited-interconnection-eit/822479/
- S19 (web): FERC approves MISO plan to speed legacy interconnection study process https://www.utilitydive.com/news/ferc-miso-interconnection-queue-study/875449/
- S22 (web): Google-backed Tapestry completes deployment of HyperQ AI platform for PJM's Cycle 1 interconnection review - DCD https://www.datacenterdynamics.com/en/news/google-backed-tapestry-completes-deployment-of-hyperq-ai-platform-for-pjms-cycle-1-interconnection-review/
- S101 (web, read 15 December 2026): BAAJA Puts FERC on the Clock: New Mandates and Expanded Authority | Insights | Holland & Knight https://www.hklaw.com/en/insights/publications/2026/12/baaja-puts-ferc-on-the-clock
- S102 (web, read 15 December 2026): BAAJA Expands FERC Authority and Establishes New Regulatory Requirements https://www.morganlewis.com/blogs/powerandpipes/2026/12/baaja-expands-ferc-authority-and-establishes-new-regulatory-requirements
- S103 (web, read 15 December 2026): Queued Up: 2026 Edition, Characteristics of Power Plants Seeking Transmission Interconnection As of the End of 2025 https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics
- S104 (web, read 15 December 2026): Nvidia-backed ThinkLabs AI raises $28 million to tackle a growing power grid crunch | VentureBeat https://venturebeat.com/infrastructure/nvidia-backed-thinklabs-ai-raises-usd28-million-to-tackle-a-growing-power
- S105 (web, read 15 December 2026): ThinkLabs AI Expands Leadership Bench to Meet AI's Speed-to-Power Challenge https://www.prnewswire.com/news-releases/thinklabs-ai-expands-leadership-bench-to-meet-ais-speed-to-power-challenge-302933946.html
- S106 (web, read 15 December 2026): LineVision Secures Capital to Accelerate Global Deployment https://linevisioninc.com/news/linevision-secures-capital-to-accelerate-global-deployment
- S107 (web, read 15 December 2026): Paces Raises $11 Million to Accelerate Clean Energy Development https://www.paces.com/news/paces-raises-11-million-to-accelerate-clean-energy-development
- S108 (web, read 15 December 2026): Interconnection Backlog Software | Pearl Street Technologies https://www.pearlstreettechnologies.com/
- S109 (web, read 15 December 2026): Tapestry - A Google X Moonshot https://x.company/projects/tapestry/
- S110 (web, read 15 December 2026): Home - Google X https://x.company/
- S111 (web, read 15 December 2026): About ERCOT https://www.ercot.com/about
- S112 (web, read 15 December 2026): About Us - Southwest Power Pool https://www.spp.org/about-us/
- S113 (web, read 15 December 2026): PUCT Approves ERCOT's Batch Zero Process for Connecting Large Electricity Users While Protecting System Reliability for Texans https://www.ercot.com/news/release/06182026-puct-approves-ercots
- S114 (web, read 15 December 2026): ERCOT Publishes Data Center State and Community Impact Report and Batch Zero Eligibility Verification Report https://www.ercot.com/news/release/12102026-ercot-publishes-data
- S115 (web, read 15 December 2026): PJM Learning Center - Who is PJM? https://learn.pjm.com/who-is-pjm
