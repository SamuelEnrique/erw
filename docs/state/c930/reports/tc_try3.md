Written in chain 930 (lab-desktop window 2) by an agent of this session from Thesis Builder's writer packet and primary pages read on 15 December 2026 (Way 2), not by the tool's writer.

# Time to connect new power plants to the grid
Run c930-tc-try3 | geography United States | built 2026-12-15T13:00:17Z | 38 sources cited

## Scope and definitions
Definition: The time a new power plant takes from its request to connect to the transmission grid until it begins commercial operation, and the processes, rules and tools that set that time. [S121]
In scope:
- Requests by generation projects to connect to the transmission grid, the queues and studies they pass through, and the months from request to commercial operation. [S121]
- Grid operators' interconnection processes and the orders of the Federal Energy Regulatory Commission (FERC) and the Public Utility Commission of Texas that approve or change them. [S19, S15, S109, S12]
- Paths for generation that serves a large load nearby or on site, which FERC and the Electric Reliability Council of Texas (ERCOT) have set or asked for. [S103, S106]
- Software that automates interconnection studies or screens points of interconnection. [S22, S117, S119, S120]
- The law of 3 December 2026 where it directs interconnection rules. [S101]
Out of scope:
- Large loads' own connection (datacenters' requests): a neighbouring queue, named here only where a rule also studies or connects generation.
- Transmission lines' planning, building and loans (the California Independent System Operator's 2025-2026 transmission plan, Wyoming Intertie, AEP Texas): a neighbouring market, and no page read measures their effect on a plant's wait.
- Makers of grid-enhancing technologies such as dynamic line ratings: section 2109 of the law requires such technologies in covered transmission projects, but no page read ties them to connecting new plants.
- Single plants' construction and court rulings (SunZia, Empire Wind, Revolution Wind): they concern building a plant, not the process that connects it.
- Distribution-connected and behind-the-meter projects: Berkeley Lab's queue data leave them out.
- What large loads pay for their service (section 2107 of the law): a question of rates for loads, not of when plants connect.

Sub-segments:
- Grid operators' interconnection processes: queues, cycle or cluster studies and fast tracks that grid operators run and FERC approves. [S108, S109, S15, S7]
- Paths for generation serving large loads: interconnection services and studies for plants co-located with, electrically close to, or built on site by a large load. [S103, S106]
- Interconnection study software: tools that automate study steps, review applications or show where a plant can connect and at what cost. [S22, S117, S118, S120]
Terms:
- Interconnection request: a generation project's request to connect to the transmission grid; Berkeley Lab's data count only these, not load requests. [S121]
- Network upgrades: modifications or additions to transmission facilities that are integrated with and support the overall transmission system, needed to connect a plant. [S103]
- Co-located load: end-use load physically connected to an existing or planned generating facility on the interconnection customer's side of its point of interconnection. [S103]
- Electrically proximate large load: a large load so electrically close to a plant's requested point of interconnection that the two affect the grid about as if they sat at one substation, for example no more than two substations apart (FERC's order to the California Independent System Operator). [S103]
- First-ready, first-served: PJM Interconnection's rule that studies projects by readiness, requiring up-front financial commitments and proof of site control, in place of first-come, first-served. [S107]
- Show-cause order: FERC's order directing a grid operator to show why its tariff is still just and reasonable, or to say what changes would remedy the concerns. [S103]
- Batch Zero: ERCOT's one-time, transitional study of the reliability impacts of large loads of 75 MW or more seeking to connect. [S105]
- Withdrawal-Limited Private Use Network (WLPUN): ERCOT's path for large customers that build their own on-site generation, which lets that generation offset the transmission capacity they need. [S106]

## Trends

### 1. Power plants' median wait from request to operation eased from its peak
Fact: Power plants (generation projects, not loads) that began operating in the United States in 2025 had waited a median of 60.8 months from interconnection request to operation, 1.9 months (3%) less than in 2024, whose 62.7 months is the highest value held, and 14.8 months (32%) more than in 2020. [E1]
Chart: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (month), 22 values, 2004-01-01 to 2025-01-01; series id erw:interconnection_durations_summary|lbnl_durations:us|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2004-01-01: 30.12; 2005-01-01: 17.67; 2006-01-01: 22.52; 2007-01-01: 25.56; 2008-01-01: 21.76; 2009-01-01: 31.08; 2010-01-01: 33.51; 2011-01-01: 35.35; 2012-01-01: 31.47; 2013-01-01: 35.79; 2014-01-01: 45.71; 2015-01-01: 37.81; 2016-01-01: 43.99; 2017-01-01: 39.88; 2018-01-01: 41.87; 2019-01-01: 46.48; 2020-01-01: 46.06; 2021-01-01: 49.97; 2022-01-01: 55.16; 2023-01-01: 55.75; 2024-01-01: 62.71; 2025-01-01: 60.82

### 2. Capacity entering interconnection queues edged up, above five years earlier
Fact: Requests for 549,988 MW entered US interconnection queues in 2025, 13,256 MW (2.5%) more than in 2024 and 169,978 MW (44.7%) more than in 2020. Berkeley Lab counts requests by generation and storage projects to connect to the transmission grid, and leaves out load requests and distribution-connected or behind-the-meter projects. [E2, S121]
Chart: MW of requests entering the interconnection queue in the year, United States, all technologies (MW), 29 values, 1997-01-01 to 2025-01-01; series id erw:interconnection_queue_summary|queue:us:all|mw_entered
Source: Berkeley Lab, via ERW table interconnection_queue_summary, retrieved 2 October 2026.
Values (period: value): 1997-01-01: 8749; 1998-01-01: 29495; 1999-01-01: 107994; 2000-01-01: 127609.6; 2001-01-01: 167088.3; 2002-01-01: 59975.2; 2003-01-01: 61268.1; 2004-01-01: 59250.3; 2005-01-01: 90219; 2006-01-01: 161426.8; 2007-01-01: 274075.7; 2008-01-01: 264242.7; 2009-01-01: 108776.4; 2010-01-01: 120003.5; 2011-01-01: 125510; 2012-01-01: 90313.8; 2013-01-01: 84706.7; 2014-01-01: 126945.1; 2015-01-01: 148623; 2016-01-01: 213252.5; 2017-01-01: 244175.8; 2018-01-01: 319132.3; 2019-01-01: 364265; 2020-01-01: 380010.3; 2021-01-01: 577744.2; 2022-01-01: 681952.5; 2023-01-01: 861011.3; 2024-01-01: 536732.3; 2025-01-01: 549988.1

### 3. ERCOT plants' median wait to operation lengthened in the latest year
Fact: Power plants that began operating in ERCOT in 2025 had waited a median of 48.1 months from interconnection request to operation, 4.6 months (10.6%) more than in 2024 and 10.3 months (27.2%) more than in 2020. The US median, which Berkeley Lab takes from every region with data rather than from ERCOT's plants alone, was 60.8 months for plants that began operating in 2025 and 46.1 months in 2020, against ERCOT's 48.1 and 37.8. [E3, E1, S121]
Chart: median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), ERCOT (month), 14 values, 2012-01-01 to 2025-01-01; series id erw:interconnection_durations_summary|lbnl_durations:ercot|median_months
Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 10 December 2026.
Values (period: value): 2012-01-01: 39.91; 2013-01-01: 32.82; 2014-01-01: 38.95; 2015-01-01: 42.9; 2016-01-01: 46.22; 2017-01-01: 40.41; 2018-01-01: 52.41; 2019-01-01: 37.76; 2020-01-01: 37.78; 2021-01-01: 44.4; 2022-01-01: 46.45; 2023-01-01: 45.53; 2024-01-01: 43.46; 2025-01-01: 48.05

## Capital
ThinkLabs AI, a maker of grid study software, raised a USD 28 million Series A led by Energy Impact Partners in March 2026. Enverus bought Pearl Street Technologies, a maker of interconnection study software, in March 2025, and its release gives no price. [S119, S117]
| Date | Company | Round | Amount | Investors | Sources |
|---|---|---|---|---|---|
| 2026-03-31 | ThinkLabs AI | Series A | 28 million USD | Energy Impact Partners (lead), NVentures, Edison International, GE Vernova, Powerhouse Ventures, Active Impact Investments, Blackhorn Ventures, Amplify Capital and a North American investor-owned utility the article does not name | S119 |
| 2025-03-13 | Pearl Street Technologies | Acquisition by Enverus | not disclosed | Enverus | S117 |

## Policy
The law enacted on 3 December 2026 requires FERC, within 18 months, to issue a rule requiring each transmission organization to run a consolidated interconnection and regional transmission planning process, a law firm's summary of the act states. [S101]
- 2026-12-03 Congress and the President: Bipartisan American Affordability and Jobs Act (BAAJA) of 2026 | why: orders FERC rules on consolidated studies, queue automation, grid-enhancing technologies and study data | https://www.congress.gov/crs-product/R49506
- 2026-06-18 FERC: Items E-7 through E-12: RTO/ISO Show Cause Orders | why: makes each grid operator justify or change its rules for plants serving nearby large loads | https://www.ferc.gov/sites/default/files/2026-06/E-7%20to%20E-12%20SCO%20Presentation%20-%20June%20CM.pdf
- 2026-06-18 Public Utility Commission of Texas: PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users | why: sets ERCOT's batch study of big loads, with a path for loads building on-site generation | https://www.ercot.com/files/docs/2026/06/18/ERCOT-Trending-Topic-New-Batch-Connection-Process-for-Large-Electricity-Users.pdf
- 2026-03-13 FERC: FERC approves SPP's groundbreaking transmission planning proposal | why: joins Southwest Power Pool's generator interconnection studies and long-term transmission planning in one process | https://www.spp.org/news-list/ferc-approves-spp-s-groundbreaking-transmission-planning-proposal/
- 2026-01-14 FERC: Southwest Power Pool, Inc., 194 FERC ¶ 61,031 (SPP HILL Order) | why: gives plants dedicated to one large load in SPP their own interconnection service and study | https://www.ferc.gov/news-events/news/ferc-act-large-load-interconnection-docket-june-2026

## Risks
| Risk | How | Not known | Sources |
|---|---|---|---|
| The law of 3 December 2026 may change the rules the grid operators filed in answer to FERC's June 2026 orders | A law firm's reading of the act expects "a delay in FERC action on the pending filings and continued uncertainty", with successive rounds of tariff and market rule changes | Whether FERC holds some of the operators' mid-November 2026 answers in abeyance or accepts them and revisits them later | S101 |
| ERCOT's Batch Zero study has no completion date since the pause | ERCOT's Planning Guide Revision Request 145 required the study by 9 April 2027; ERCOT told its board in September 2026 that the verification would have a "TBD" impact on the timeline, and large loads using the on-site generation path are studied in it | The study's new completion date | S104, S105, S106 |
| Most capacity that asks to connect never operates | Only 13% of the capacity that requested interconnection from 2000 to 2020 had reached commercial operation by the end of 2025, and 75% had withdrawn, Berkeley Lab finds | The share of capacity requested since 2021 that reaches operation | S121 |
| The Midcontinent Independent System Operator's reform of its legacy queue is not complete | FERC approved the plan with an effective date of 19 October 2026, but some details await FERC decisions in other pending dockets | FERC's decisions in those dockets | S19 |

Open questions:
- Will faster interconnection studies shorten the wait to operation, or only the study? Berkeley Lab's median runs from request to commercial operation, well past the study, while PJM expects its AI review tool HyperQ to reduce study times and is evaluating it through Cycle 1, and ThinkLabs AI says its platform compresses a month-long grid study into under three minutes; no page measures either against the time to operation. [S121, S107, S119]
- Will plants built to serve a nearby large load connect faster than other plants, and who pays for the upgrades they still need? The operators' answers to FERC's June 2026 orders, which also cover cost shifting among transmission customers, are before FERC, and no page read gives the time such a plant takes to connect. [S102, S101]
- How much of the capacity now asking to connect will reach operation under the new readiness rules? High withdrawals and relatively fewer new requests cut the active queue's volume by 10% in 2025, Berkeley Lab says, and PJM's first-ready, first-served cycle and the law's single-decision-point study with nonrefundable security and withdrawal penalties aim to deter speculative requests, but Berkeley Lab's durations stop at plants that began operating in 2025, before those rules' first cycles. [S121, S107, S101]
- Will consolidated planning, which studies new plants together with long-term transmission needs, shorten the wait? SPP's Consolidated Planning Process took effect on 1 March 2026 and section 2106 of the law requires such a process of every transmission organization, but no page read gives a plant's wait under SPP's process. [S109, S101]

## Companies
The companies are the grid operators that run interconnection processes (PJM Interconnection, the Midcontinent Independent System Operator, Southwest Power Pool, ERCOT and the California Independent System Operator) and the makers of software or engineering tools for interconnection studies and siting (Tapestry, GridUnity, Pearl Street Technologies with its owner Enverus, ThinkLabs AI, Nira Energy and Electric Power Engineers). [S108, S113, S114, S115, S117, S119, S120, S122]
| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |
|---|---|---|---|---|---|---|---|
| PJM Interconnection, L.L.C. | | Private | Grid operator | Connects new generation in the PJM region through cycles of its reformed process; a limited liability, nonstock company incorporated in Delaware that operates independently from its members, its 2025 financial report says | not applicable | 2026-08-03 | S108, S110 |
| Midcontinent Independent System Operator, Inc. (MISO) | | Nonprofit | Grid operator | Runs the Expedited Resource Addition Study, a temporary fast-track generator interconnection process; a member-based non-profit organization | not applicable | 2026-01-22 | S7, S111 |
| Southwest Power Pool, Inc. (SPP) | | Nonprofit | Grid operator | Regional transmission organization whose board approved the Consolidated Planning Process in August 2025; a nonprofit corporation mandated by FERC as a regional transmission organization | not applicable | 2026-03-16 | S109, S112 |
| Electric Reliability Council of Texas, Inc. (ERCOT) | | Nonprofit | Grid operator | Studies and approves the connection of generation and large loads to the grid it runs in Texas, under the oversight of the Public Utility Commission of Texas; a membership-based 501(c)(4) nonprofit corporation | not applicable | 2026-12-10 | S10, S105, S113 |
| California Independent System Operator Corporation (CAISO) | | Nonprofit | Grid operator | Runs generator interconnection for its region, with GridUnity's software in use, a GridUnity case study of November 2024 says; a nonprofit public benefit corporation, its 2025 financial statements say | not applicable | 2026-06-18 | S103, S115, S123 |
| Tapestry | | Subsidiary | Interconnection study software | X's moonshot for the electric grid (X is a division of Google LLC); its HyperQ tool helps PJM review applications to Cycle 1 | not applicable | 2026-11-11 | S114, S22, S107 |
| GridUnity | | Not stated | Interconnection software | Software that streamlines interconnection; ISO New England selected it in December 2025 and Southwest Power Pool in February 2024 for interconnection work | not disclosed | 2025-12-11 | S115 |
| Pearl Street Technologies | | Subsidiary | Interconnection study software | Part of Enverus since March 2025; its SUGAR power flow engine and Interconnect product automate parts of interconnection studies for grid operators, utilities and developers | not applicable | 2025-03-13 | S116, S117 |
| Enverus | | Not stated | Energy software company | Owns Pearl Street Technologies' interconnection study software, which it bought in March 2025 | not disclosed | 2025-03-13 | S117 |
| ThinkLabs AI | | Private | Grid study software | Makes AI digital twins and agents for utilities and grid operators, including automated interconnection studies | Series A, USD 28 million, March 2026, led by Energy Impact Partners | 2026-03-31 | S118, S119 |
| Nira Energy | | Not stated | Interconnection data software | Helps renewable developers find the most profitable interconnection points on the grid | not disclosed | 2026 | S120 |
| Electric Power Engineers | | Not stated | Engineering firm | A global advisory and engineering firm based in Austin, Texas; maker of FAST, a study platform built for SPP's processes | not disclosed | 2026-10-21 | S122 |

## Timing
Stage: not clear from the sources. Connecting plants through queues is long-established work at scale: at the end of 2025 about 8,200 projects were actively seeking interconnection in the United States, and 549 GW of capacity held a draft or executed interconnection agreement without yet operating. The reformed processes are each at their first round: PJM's first reformed Cycle, SPP's first Consolidated Planning Process window and ERCOT's Batch Zero, the first batch study of large loads by a US grid operator, ERCOT says. [S121, S108, S109, S106]
Evidence:
- SPP planned to publish its first Generalized Rate for Interconnection Development-Contribution, a standardized rate for contributions to system upgrades, in the fall of 2026. [S109]
- Electric Power Engineers and SPP released the first version of FAST, an automation and AI platform for planning, economic, interconnection and operational studies, on 21 October 2026. [S122]
The last twelve months:
- 2026-12-03: President Donald Trump signed the Bipartisan American Affordability and Jobs Act, which directs FERC to require a consolidated interconnection and regional transmission planning process with a single-decision-point study, nonrefundable security, withdrawal penalties and published planned interconnection locations (section 2106), to have grid-enhancing technologies deployed in covered transmission projects where benefits exceed costs (section 2109), to start a rulemaking on computing technologies such as artificial intelligence to expedite generator interconnection studies (section 2110), and to set grid-data duties with a reference specification for automated interconnection studies (section 2111). [S20, S21, S101]
- 2026-11-20: FERC approved the Midcontinent Independent System Operator's plan for clearing its legacy interconnection queue, which lets developers withdraw nonviable projects without penalty and limits restudies in the last study phase to a single restudy. [S19]
- 2026-11-11: Tapestry completed the first deployment of its HyperQ AI platform for the review of PJM Interconnection's Cycle 1, the first cycle of PJM's reformed process, whose application window closed on 27 April 2026 and whose accepted projects PJM announced on 3 August 2026. [S22, S107, S108]
- 2026-06-18: FERC issued six show-cause orders, one to each grid operator it regulates (PJM, SPP, the New York Independent System Operator, MISO, the California Independent System Operator and ISO New England), after the Energy Secretary's advance notice of proposed rulemaking of October 2025 on large loads, finding that their tariffs appear to lack, among five areas of reform, a generator interconnection study process or service for plants serving an electrically proximate large load or a large co-located load; the same day it ruled on rehearing and compliance on co-located load in PJM, and each operator filed its answer in mid-November 2026. [S102, S103, S9, S13, S101]
- 2026-06-18: The Public Utility Commission of Texas approved ERCOT's Planning Guide Revision Request 145, which sets the Batch Zero study for large loads of 75 MW or more; after Governor Greg Abbott's letter of 3 August 2026 asked for a verification and audit of all datacenters in ERCOT's interconnection process, ERCOT paused the Batch Zero study and approvals to energize datacenters and virtual currency mining facilities of 75 MW or more, and on 10 December 2026 it filed its verification and audit report. [S12, S106, S104, S105]
- 2026-06-09: FERC approved PJM Interconnection's proposal for an expedited interconnection track, a separate, time-limited process for certain resources. [S15]
- 2026-05: ERCOT reported tracking 452 GW of generation interconnection requests and 438 GW of large load interconnection requests. [S10]
- 2026-04-16: FERC accepted in part PJM Interconnection's compliance filing clarifying that parts of its generator interconnection process apply to interconnection customers seeking to serve co-located load. [S9]
- 2026-03-13: FERC approved Southwest Power Pool's Consolidated Planning Process, which ends SPP's separate handling of generator interconnection requests and of its annual Integrated Transmission Plan. [S109]
- 2026-01-22: FERC upheld its approvals of temporary fast-track generator interconnection processes for the Midcontinent Independent System Operator and Southwest Power Pool. [S7]
- 2026-01-14: FERC accepted Southwest Power Pool's High Impact Large Load study process and its High Impact Large Load Generation Assessment, an interconnection service and process for plants identified for, and limited to, serving such a load. [S2, S103]
- 2025-12-18: FERC found PJM Interconnection's tariff unjust and unreasonable for lacking clear terms for interconnection customers serving co-located load, directed compliance filings, set a paper hearing and granted in part a complaint. [S1, S9]

## References
- E1 (erw): ERW table interconnection_durations_summary
- E2 (erw): ERW table interconnection_queue_summary
- E3 (erw): ERW table interconnection_durations_summary
- S1 (web): 193 FERC ¶ 61,217 UNITED STATES OF AMERICA https://www.ferc.gov/sites/default/files/2025-12/E-1%20EL25-49-000.pdf
- S2 (web): FERC to Act on Large Load Interconnection Docket by June 2026 https://www.ferc.gov/news-events/news/ferc-act-large-load-interconnection-docket-june-2026
- S7 (web): FERC upholds MISO, SPP fast-track generator reviews https://www.utilitydive.com/news/ferc-miso-spp-fast-track-generator-eras/810343/
- S9 (web): 195 FERC ¶ 61,211 UNITED STATES OF AMERICA https://www.ferc.gov/sites/default/files/2026-06/EL26-67-000.pdf
- S10 (web): PUBLIC Item 8: Interconnection and Grid Analysis Update Jeff Billo Vice https://www.ercot.com/files/docs/2026/05/24/8-Interconnection-and-Grid-Analysis-Update.pdf
- S12 (web): ~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-07-20 11:38:56 AM https://interchange.puc.texas.gov/Documents/58317_18_1666954.PDF
- S13 (web): 195 FERC ¶ 61,209 UNITED STATES OF AMERICA https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf
- S15 (web): FERC approves PJM fast-track review for ‘shovel-ready’ power projects https://www.utilitydive.com/news/ferc-pjm-fast-track-expedited-interconnection-eit/822479/
- S19 (web): FERC approves MISO plan to speed legacy interconnection study process https://www.utilitydive.com/news/ferc-miso-interconnection-queue-study/875449/
- S20 (web): Trump signs BAAJA into law: BESS, renewables, oil, and gas industries all claim victory https://www.energy-storage.news/trump-signs-baaja-into-law-bess-renewables-oil-and-gas-industries-all-claim-victory/
- S21 (web): Bipartisan American Affordability and Jobs Act (BAAJA) of 2026: Summary of All Sections https://www.congress.gov/crs-product/R49506
- S22 (web): Google-backed Tapestry completes deployment of HyperQ AI platform for PJM's Cycle 1 interconnection review - DCD https://www.datacenterdynamics.com/en/news/google-backed-tapestry-completes-deployment-of-hyperq-ai-platform-for-pjms-cycle-1-interconnection-review/
- S101 (web, read 15 December 2026): Changing goal posts: What BAAJA means for pending RTO/ISO large load filings in response to FERC's show cause proceedings https://www.ashurstperkinscoie.com/en/insights/what-baaja-means-for-pending-rto-iso-large-load-filings/
- S102 (web, read 15 December 2026): Items E-7 through E-12: RTO/ISO Show Cause Orders https://www.ferc.gov/sites/default/files/2026-06/E-7%20to%20E-12%20SCO%20Presentation%20-%20June%20CM.pdf
- S103 (web, read 15 December 2026): 195 FERC ¶ 61,214 UNITED STATES OF AMERICA, California Independent System Operator Corporation, Docket No. EL26-71-000, Order Instituting Proceeding Under Section 206 of the Federal Power Act (Issued June 18, 2026) https://www.ferc.gov/sites/default/files/2026-06/EL26-71-000.pdf
- S104 (web, read 15 December 2026): Item 14: Batch Zero Update https://www.ercot.com/files/docs/2026/09/11/14-Batch-Zero-Update.pdf
- S105 (web, read 15 December 2026): Batch Zero Eligibility Verification and Audit Report, December 10, 2026 https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf
- S106 (web, read 15 December 2026): ERCOT Trending Topics: ERCOT's New Batch Connection Process for Large Electricity Users https://www.ercot.com/files/docs/2026/06/18/ERCOT-Trending-Topic-New-Batch-Connection-Process-for-Large-Electricity-Users.pdf
- S107 (web, read 15 December 2026): Over 800 New Generation Projects Seek To Connect Under PJM's Reformed Process https://www.pjm.com/-/media/DotCom/about-pjm/newsroom/2026-releases/20260429-over-800-new-generation-projects-seek-to-connect-under-pjms-reformed-process.pdf
- S108 (web, read 15 December 2026): Over 700 New Generation Projects Accepted Into First Cycle of Reformed Interconnection Process https://www.pjm.com/-/media/DotCom/about-pjm/newsroom/2026-releases/20260803-over-700-new-generation-projects-accepted-into-first-cycle-of-reformed-interconnection-process.pdf
- S109 (web, read 15 December 2026): FERC approves SPP's groundbreaking transmission planning proposal https://www.spp.org/news-list/ferc-approves-spp-s-groundbreaking-transmission-planning-proposal/
- S110 (web, read 15 December 2026): PJM 2025 Financial Report https://services.pjm.com/annualreport2025/assets/PJM_2025_Financial-Report.pdf
- S111 (web, read 15 December 2026): Midcontinent Independent System Operator https://en.wikipedia.org/wiki/Midcontinent_Independent_System_Operator
- S112 (web, read 15 December 2026): About Us - Southwest Power Pool https://www.spp.org/about-us/
- S113 (web, read 15 December 2026): About ERCOT https://www.ercot.com/about
- S114 (web, read 15 December 2026): Tapestry - A Google X Moonshot https://x.company/projects/tapestry/
- S115 (web, read 15 December 2026): Resources https://www.gridunity.com/resources
- S116 (web, read 15 December 2026): Interconnection Backlog Software | Pearl Street Technologies https://www.pearlstreettechnologies.com/
- S117 (web, read 15 December 2026): Undo the queue: Enverus acquires Pearl Street Technologies to solve for a more reliable, resilient grid https://www.prnewswire.com/news-releases/undo-the-queue-enverus-acquires-pearl-street-technologies-to-solve-for-a-more-reliable-resilient-grid-302401156.html
- S118 (web, read 15 December 2026): ThinkLabs: AI that Powers the World https://www.thinklabs.ai/
- S119 (web, read 15 December 2026): Nvidia-backed ThinkLabs AI raises $28 million to tackle a growing power grid crunch https://venturebeat.com/infrastructure/nvidia-backed-thinklabs-ai-raises-usd28-million-to-tackle-a-growing-power
- S120 (web, read 15 December 2026): Nira https://www.niraenergy.com/news
- S121 (web, read 15 December 2026): Queued Up: 2026 Edition, Characteristics of Power Plants Seeking Transmission Interconnection As of the End of 2025 https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics
- S122 (web, read 15 December 2026): Electric Power Engineers and SPP Collaborate on First Release of FAST to Advance Transmission Planning at Scale https://www.spp.org/news-list/electric-power-engineers-and-spp-collaborate-on-first-release-of-fast-to-advance-transmission-planning-at-scale/
- S123 (web, read 15 December 2026): California Independent System Operator Corporation Financial Statements December 31, 2025 and 2024 https://www.caiso.com/documents/audited-financial-report-2025.pdf
