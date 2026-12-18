# The year lists' gaps, by niche (chain 950, session 28003)

Written by `warehouse/thesis/eval/year_lists.py --write`. Each list is `warehouse/thesis/lists/events/<key>.json`, in the events store's own form;
its schema and validator are `warehouse/thesis/year_list.py`. A gap is an event whose present state no held line gives: its own words leave it open,
or it was told once. A reader's line is a lead. Each niche's gaps are also `warehouse/thesis/lists/events/<key>_leads.txt`, a leads file for
`events.py --leads-file`. The niches come in the order of the work: LNG, the six with no events store, then the two that have one.

| Niche | Events | of them laws, rules, orders | With the page's passages | State: final | followed | Gaps: open | not known | Readers' leads | Left out |
|---|---|---|---|---|---|---|---|---|---|
| 01 US LNG export terminals (has an events store) | 40 | 20 | 28 | 27 | 1 | 12 | 0 | 11 | 6 |
| 02 Projects that leave the interconnection queue | 9 | 4 | 0 | 7 | 0 | 2 | 0 | 5 | 7 |
| 03 Public EV fast charging in the US | 19 | 7 | 0 | 13 | 0 | 5 | 1 | 19 | 9 |
| 04 Renewable natural gas for transport (D3 RINs) | 18 | 6 | 0 | 15 | 0 | 3 | 0 | 10 | 5 |
| 05 Geothermal power in the US | 22 | 8 | 0 | 22 | 0 | 0 | 0 | 20 | 7 |
| 08 US wood pellet production for export | 4 | 0 | 0 | 3 | 0 | 1 | 0 | 16 | 3 |
| 09 Uranium and enrichment for US reactors | 18 | 10 | 0 | 12 | 1 | 4 | 1 | 11 | 7 |
| 06 Time to connect new power plants to the grid (has an events store) | 25 | 14 | 16 | 20 | 1 | 4 | 0 | 4 | 12 |
| 07 Curtailed wind and solar power and where the surplus goes (has an events store) | 32 | 13 | 18 | 26 | 0 | 6 | 0 | 14 | 4 |
| **All nine** | **187** | **82** | **62** | **145** | **3** | **37** | **2** | **110** | **60** |

## 01 US LNG export terminals (`lng.json`)

**Left open by its own words, nothing held after it (12).**

- 2026-11-30 Cheniere Energy announced a positive final investment decision on: left open by its own words (final investment decision), and no later held line says what became of it
- 2026-10-20 The Federal Energy Regulatory Commission voted unanimously to propose: left open by its own words (to propose), and no later held line says what became of it
- 2026-06-03 Delfin Midstream reached a final investment decision on the: left open by its own words (final investment decision), and no later held line says what became of it
- 2026-05-15 Caturus announced a positive final investment decision for the: left open by its own words (final investment decision), and no later held line says what became of it
- 2026-03-13 Venture Global Inc. announced a final investment decision and: left open by its own words (final investment decision), and no later held line says what became of it
- 2026-03-04 QatarEnergy declared force majeure, forcing Asian buyers that import: left open by its own words (force majeure), and no later held line says what became of it
- 2026-02-03 Delfin pipeline ruptured about 650 feet north of the: left open by its own words (ruptured), and no later held line says what became of it
- 2026-01-27 XRG, owned by the Abu Dhabi National Oil Company: left open by its own words (will acquire), and no later held line says what became of it
- 2026-08-17 Venture Global CP2 LNG, LLC, Venture Global CP Express: left open by its own words (Scoping Period), and no later held line says what became of it
- 2026-08-03 Rio Grande LNG Train 6, LLC; Notice of Intent: left open by its own words (Notice of Intent), and no later held line says what became of it
- 2026-06-26 Rio Grande LNG Train 6, LLC; Application for Long-Term: left open by its own words (Application), and no later held line says what became of it
- 2026-03-18 An attack on the Ras Laffan LNG export facility: left open by its own words (attack), and no later held line says what became of it

**Followed by a later held line on the same matter, paired by rule and kept by a reader's pass of 18 December (not counted as a gap) (1).**

- 2026-08-03 Venture Global CP2 LNG, LLC; Application for Long-Term Authorization -> 2026-08-17 Venture Global CP2 LNG, LLC, Venture Global CP Express

**By hand, a reader's pass of 18 December (`by_hand.json`) (2).**

- not one matter: 2026-08-17 Venture Global CP2 LNG, LLC, Venture Global CP Express, LLC; Notice of Scoping Period -/-> 2026-08-25 The D.C. Circuit Court of Appeals rejected environmental groups' challenge (the notice opens the review of the proposed CP2 expansion; the court ruled on the authorization of the first CP2 terminal)
- not one matter: 2026-08-03 Venture Global CP2 LNG, LLC; Application for Long-Term Authorization -/-> 2026-08-25 The D.C. Circuit Court of Appeals rejected environmental groups' challenge (the application asks the Department of Energy for exports from the proposed expansion; the court ruled on the Commission's authorization of the first CP2 terminal)

**What a reader of the last judged try named as missing or told only to its start (leads) (11).**

- XRG's Rio Grande deal told only to its January announcement (lng_try5 a)
- Lake Charles suspension, QatarEnergy agreements and Plaquemines commercial operation missing from timeline (lng_try5 a)
- Texas LNG's RWE and Kiewit contracts missing (lng_try5 a)
- BP's award against Venture Global is missing (lng_try5 a)
- Cheniere Energy Partners row omits its own 30 November investment decision (lng_try5 a)
- Wanted: where Hormuz and Ras Laffan stand in December 2026 (lng_try5 a)
- FERC's blanket authorization proposal is absent from Policy (lng_try5 a)
- March 2026 called close to December 2025 on an outdated EIA estimate (lng_try5 a)
- Hormuz reopening, first Qatari transit and force majeure extension missing (lng_try5 b)
- QatarEnergy agreements, Plaquemines operation, Lake Charles and Galp ruling missing from timeline (lng_try5 b)
- FERC's blanket authorization proposal is absent from Policy (lng_try5 b)

**Left out of the list (6).**

- 2026-01-26 Regulation on phasing out Russian imports of both pipeline and liquified natural: no primary page among energy.ec.europa.eu (lng_try5)
- 2026-03-27 Argent LNG, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas: it cites no page (lng_try3)
- 2025-12-15 Plaquemines Expansion, LLC; Application for Long-Term Authorization To Export Liquefied Natural Gas: it cites no page (lng_try3)
- 2026-06-03 Delfin Midstream took a final investment decision on its first floating LNG: no primary page among www.offshore-mag.com (lng_try2)
- 2026-01-26 Russian gas imports: Council gives final greenlight to a stepwise ban (Council: no primary page among www.eeas.europa.eu (lng_try2)
- 2026-04-15 Corpus Christi Liquefaction, LLC; Corpus Christi Liquefaction Stage IV, LLC; and Cheniere: it cites no page (lng_try1)

## 02 Projects that leave the interconnection queue (`queue.json`)

**Left open by its own words, nothing held after it (2).**

- 2026-05 CAISO held the 2025 Reassessment and Cluster 15 restudy: left open by its own words (anticipated), and no later held line says what became of it
- 2026-04-15 The U.S. Department of Energy sent Congress a list: left open by its own words (plans to), and no later held line says what became of it

**By hand, a reader's pass of 18 December (`by_hand.json`) (1).**

- not one matter: 2026-05 CAISO held the 2025 Reassessment and Cluster 15 restudy report meetings -/-> 2026-10-01 CAISO began accepting completed applications for Cluster 16 (the later line is about Cluster 16; it does not say whether Cluster 15's facilities studies began)

**What a reader of the last judged try named as missing or told only to its start (leads) (5).**

- PJM's Cycle 01 removals are told as a mailing date, not as removals FERC upheld. (queue_try3 a)
- PJM's removals and FERC's Oklo ruling are told only as a notice date. (queue_try3 b)
- FERC's 2026 action on large-load interconnection is missing. (queue_try3 b)
- DOE's change of the grant program funding GridUnity is missing, though in source S110. (queue_try3 b)
- Trend 2 carries CAISO's June 2025 Cluster 15 fact. (queue_try3 b)

**Left out of the list (7).**

- 2026-08-03 PJM Interconnection sent withdrawal notices on the same day to every developer: it cites no page (queue_try3)
- 2026-09-24 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (queue_try3)
- 2026-07-08 Piq Energy, a San Francisco company whose software automates the power system: no primary page among claivc.substack.com, www.piqenergy.com (queue_try2)
- 2026-06-09 FERC accepted the Expedited Interconnection Track of PJM for generating facilities, finding: it cites no page (queue_try2)
- 2026-03-31 ThinkLabs AI, a maker of grid study software, closed a USD 28: no primary page among venturebeat.com (queue_try2)
- 2026-06-09 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (queue_try2)
- 2026-04-16 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (queue_try2)

## 03 Public EV fast charging in the US (`ev.json`)

**Left open by its own words, nothing held after it (5).**

- 2026-12-08 Electrify America said Volkswagen's 10-year, USD 2 billion investment: left open by its own words (planned), and no later held line says what became of it
- 2026-11-02 LS Power Equity Advisors, which holds about 56% of: left open by its own words (proposed), and no later held line says what became of it
- 2026-04-14 IONNA and Circle K agreed that IONNA will take: left open by its own words (will take over), and no later held line says what became of it
- 2026-02-12 Notice of Proposed Modification of the Waiver of Buy: left open by its own words (Notice of Proposed), and no later held line says what became of it
- 2026-01-29 The Washington State Department of Transportation proposed USD 12.16: left open by its own words (proposed), and no later held line says what became of it

**Told once, nothing held after it (1).**

- 2026-06-30 The last day on which a charging port could: told once, and no later held line says where it stands

**By hand, a reader's pass of 18 December (`by_hand.json`) (1).**

- one event: 2026-01-23 A federal court in Seattle entered judgment for 20 states = 2026-01-23 Order on Motion for Summary Judgement, State of Washington (one judgment of 23 January 2026 on the states' NEVI plans, told by a sentence and by the order's title)

**What a reader of the last judged try named as missing or told only to its start (leads) (19).**

- EVgo's third quarter told without the 29% rise in charging revenue (ev_try5 a)
- Tesla's Supercharger for Business passing 600 stalls missing (ev_try5 a)
- ChargePoint's first positive EBITDA quarter missing (ev_try5 a)
- Electrify America's shift to NACS missing (ev_try5 a)
- IONNA's milestones missing (ev_try5 a)
- IONNA and Circle K plan missing (ev_try5 a)
- LS Power's bid told without EVgo's share price (ev_try5 a)
- EV demand after the purchase credit ended missing (ev_try5 a)
- 30C credit described as live; the law that ended it not named (ev_try5 a)
- Federal status not checked after June 2026 (ev_try5 a)
- NEVI obligation figure is a year old (ev_try5 a)
- EVgo's 2026 outlook cut and its cause missing (ev_try5 b)
- The networks' shift to NACS missing (ev_try5 b)
- IONNA's J.D. Power ranking missing (ev_try5 b)
- Costco's own fast charging missing (ev_try5 b)
- Tesla's sales of Superchargers to others missing (ev_try5 b)
- End of the federal EV purchase credit in September 2025 missing (ev_try5 b)
- 30C credit described as live; the law that ended it not named (ev_try5 b)
- Other NEVI transfers of the 2026 act left out (ev_try5 b)

**Left out of the list (9).**

- 2026-11-18 Alpitronic Americas chose Fort Mill, South Carolina, for a USD 33.94 million: no primary page among www.sccommerce.com (ev_try4)
- 2026-01-23 The US District Court for the Western District of Washington entered judgment: no primary page among storage.courtlistener.com (ev_try4)
- 2026-01-23 Judgment in a Civil Case, State of Washington et al. v. U.S: no primary page among storage.courtlistener.com (ev_try4)
- 2026-05-26 Voltera and Revel agreed to combine their charging businesses under the Voltera: no primary page among www.ttnews.com (ev_try3)
- 2026-01-13 Kelley Blue Book estimated 234,000 EVs sold in the fourth quarter of: no primary page among www.coxautoinc.com (ev_try3)
- 2026-02 Consolidated Appropriations Act, 2026 (Public Law 119-75) (Congress): Moves USD 503,756,000 of: no primary page among www.everycrsreport.com (ev_try3)
- 2026-02 The Consolidated Appropriations Act, 2026 (Public Law 119-75) transferred USD 503,756,000 of: no primary page among www.everycrsreport.com (ev_try2)
- 2026-01 A federal district court entered a final judgment barring the administration from: no primary page among www.everycrsreport.com (ev_try2)
- 2025-12-16 A coalition of states sued the Department of Transportation over the pause: no primary page among www.everycrsreport.com (ev_try2)

## 04 Renewable natural gas for transport (D3 RINs) (`rng.json`)

**Left open by its own words, nothing held after it (3).**

- 2026-11-16 Montauk Renewables lowered its 2026 RNG revenue guidance to: left open by its own words (lowered its), and no later held line says what became of it
- 2026-10-20 OPAL Fuels said co-chief executive Jonathan Maurer will retire: left open by its own words (will retire), and no later held line says what became of it
- 2026-02-03 The Treasury Department and the IRS proposed regulations on: left open by its own words (proposed regulations), and no later held line says what became of it

**By hand, a reader's pass of 18 December (`by_hand.json`) (3).**

- one event: 2026-02-03 The Treasury Department and the IRS proposed regulations = 2026-02-04 Proposed regulations for the 45Z credit were published (one proposal of rules for the clean fuel production credit, told by the day it was proposed and by the day it was published)
- one event: 2026-06-12 DOE released the first version of 45ZCF-GREET = 2026-06 45ZCF-GREET (Rev. June 2026) (DOE) (one release of the 45ZCF-GREET model in June 2026, told by a sentence and by the model's title)
- one event: 2026-03-27 EPA announced its final Renewable Fuel Standard volumes for 2026 and 2027 = 2026-04-01 Renewable Fuel Standard (RFS) Program: Standards for 2026 and 2027 (one final rule, told by the day EPA announced it and by its title on the day the Federal Register published it; the sentence kept names both days)

**What a reader of the last judged try named as missing or told only to its start (leads) (10).**

- BerQ's PSI Fuels partnership of November 2026 is missing (rng_try5 a)
- Montauk's late filing and going concern warning are missing (rng_try5 a)
- The February 2026 proposed 45Z regulations are missing (rng_try5 a)
- DOE's June 2026 model release is missing (rng_try5 a)
- BerQ's row is dated September 2025 (rng_try5 a)
- BerQ's PSI Fuels partnership of November 2026 is missing (rng_try5 b)
- OPAL and GFL's two projects are missing (rng_try5 b)
- Clean Energy's raised outlook is missing (rng_try5 b)
- OPAL's undrawn preferred amount is out of date (rng_try5 b)
- CARB's August average quoted when later months were likely published (rng_try5 b)

**Left out of the list (5).**

- 2026-10-06 BerQ RNG acquired assets of Sevana Bioenergy, among them the Rialto Bioenergy: no primary page among www.berqrng.com (rng_try5)
- 2026-08 bp launched a process to market Archaea for potential sale: no primary page among www.bp.com (rng_try5)
- 2026-08 bp launched a process to market Archaea Energy for potential sale: no primary page among www.bp.com (rng_try4)
- 2026-08 California Bioenergy completed its purchase of Sevana Bioenergy's interest in South Dakota: no primary page among www.calbioenergy.com (rng_try3)
- 2026-05-29 The American Fuel & Petrochemical Manufacturers petitioned the U.S. Court of Appeals: no primary page among nationalaglawcenter.org (rng_try3)

## 05 Geothermal power in the US (`geo.json`)

**By hand, a reader's pass of 18 December (`by_hand.json`) (2).**

- one event: 2026-08-19 Utah's geothermal lease sale took = 2026-08-19 Record USD 24M in Winning Bids for Utah Geothermal Leases (one lease sale in Utah on 19 August 2026, told by a sentence and by a release's title)
- one event: 2026-09-21 The Department of Energy chose 21 projects for award negotiations = 2026-09-21 The Department of Energy announced more than USD 99 million for 21 geothermal projects (one selection of 21 geothermal projects on 21 September 2026, told in two sentences)

**What a reader of the last judged try named as missing or told only to its start (leads) (20).**

- Fervo's short report, share collapse and class action are missing (geo_try5 a)
- Fervo's August 2026 share fall is missing (geo_try5 a)
- XGS's DOE selection is not mentioned (geo_try5 a)
- Google's framework agreement is missing from the timeline (geo_try5 a)
- Constellation's Calpine purchase is missing from the timeline (geo_try5 a)
- Amazon's May 2026 geothermal procurement is missing (geo_try5 a)
- The December 2026 federal geothermal permitting law (H.R. 2347) is missing (geo_try5 a)
- Interior's April 2026 exclusion for geothermal exploration is missing (geo_try5 a)
- Tax credit paragraph does not say geothermal keeps 45Y and 48E through 2033 (geo_try5 a)
- Capacity factor chart ends before its title's 2026 claim (geo_try5 a)
- Ormat's row dated September 2026; closing still called expected (geo_try5 a)
- Fervo's short report, share collapse and class action are missing (geo_try5 b)
- The Cape Station well blowout is missing (geo_try5 b)
- Google and Fervo's framework is missing from the timeline (geo_try5 b)
- Ormat's USD 340 million Coso purchase is missing from the timeline (geo_try5 b)
- Ormat and Oriah's agreement is missing (geo_try5 b)
- Fervo's transmission agreement is missing (geo_try5 b)
- The December 2026 geothermal permitting law is missing (geo_try5 b)
- BLM's April 2026 exclusion for geothermal exploration is missing (geo_try5 b)
- Cape Station's permit figure is from the May prospectus (geo_try5 b)

**Left out of the list (7).**

- 2026-04-11 XGS Energy and CC Power, a joint powers authority of nine California: no primary page among www.xgsenergy.com (geo_try5)
- 2025-07-04 Public Law 119-21 (H.R. 1), sections 70512, 70513 and 70524 (US Congress): its date 2025-07-04 is outside the twelve months to 2026-12-18 (geo_try5)
- 2024-05-21 Applications of Nevada Power Company and Sierra Pacific Power Company d/b/a NV: its date 2024-05-21 is outside the twelve months to 2026-12-18 (geo_try5)
- 2025-05-07 S.B. 132 Electric Utility Amendments (2025 General Session) (Utah Legislature): Sets service: its date 2025-05-07 is outside the twelve months to 2026-12-18 (geo_try5)
- 2026-05-08 Zanskar signed a 20-year power purchase agreement to deliver 100 MW of: no primary page among zanskargeothermal.substack.com (geo_try4)
- 2026-05-08 Zanskar signed a 20-year, 100 MW power purchase agreement with NV Energy: no primary page among zanskargeothermal.substack.com (geo_try3)
- 2026-04-11 XGS Energy and California Community Power signed an agreement to develop 115: no primary page among www.xgsenergy.com (geo_try3)

## 08 US wood pellet production for export (`pellets.json`)

**Left open by its own words, nothing held after it (1).**

- 2026-02-26 Drax said future demand from Drax Power Station is: left open by its own words (paused), and no later held line says what became of it

**What a reader of the last judged try named as missing or told only to its start (leads) (16).**

- The twelve months hold only Drax events (pellets_try2 a)
- Ofgem's December 2026 audit of Drax is missing (pellets_try2 a)
- Drax's Canadian review and closure are missing (pellets_try2 a)
- Drax calling biomass a smaller part of the group is left out (pellets_try2 a)
- Lynemouth's contract is missing from the twelve months (pellets_try2 a)
- Enviva's Epes plant opening is missing from its row (pellets_try2 a)
- The EUDR start is missing from the twelve months (pellets_try2 a)
- EU's EUDR simplification review is missing (pellets_try2 a)
- Export price chart is four months old, and its title reverses on EIA's newest month (pellets_try2 a)
- Plant count title, down slightly, fails on the latest month (pellets_try2 a)
- Drax's segment change is missing though in source S114 (pellets_try2 b)
- Drax's paused Longview project is barely told (pellets_try2 b)
- EU's EUDR simplification review is missing (pellets_try2 b)
- Export price is stale; EIA's September 2026 figure reverses the title (pellets_try2 b)
- EUDR risk rests on an outdated Enviva filing (pellets_try2 b)
- Enviva's 2023 output and customers stand in for 2026 (pellets_try2 b)

**Left out of the list (3).**

- 2026-03-04 The UK National Contact Point for the Guidelines for Multinational Enterprises of: no primary page among www.gov.uk (pellets_try2)
- 2026-07-09 Lynemouth Power Station: signature of low-carbon dispatchable Contract for Difference (LCD CfD): no primary page among www.gov.uk (pellets_try2)
- 2025-12-19 Second EUDR amendment (European Union): postponed the deforestation rules' start and changed: no primary page among environment.ec.europa.eu (pellets_try2)

## 09 Uranium and enrichment for US reactors (`uranium.json`)

**Left open by its own words, nothing held after it (4).**

- 2026-12-10 The NRC staff's draft environmental impact statement for Orano's: left open by its own words (draft), and no later held line says what became of it
- 2026-09-28 General Matter filed its first NRC licence application, for: left open by its own words (filed), and no later held line says what became of it
- 2026-09-10 In Situ Recovery Monitoring and Decommissioning Timeliness (proposed rule): left open by its own words ((proposed rule)), and no later held line says what became of it
- 2026-07 Urenco USA added a fifth cascade of enrichment capacity: left open by its own words (plan to), and no later held line says what became of it

**Told once, nothing held after it (1).**

- 2026-07-30 Crow Butte Resources, Inc.; Crow Butte Project and Marsland: told once, and no later held line says where it stands

**Followed by a later held line on the same matter, paired by rule and kept by a reader's pass of 18 December (not counted as a gap) (1).**

- 2026-08-12 Orano Enrichment USA LLC; (Project Ike Enrichment Facility); Notice -> 2026-12-10 The NRC staff's draft environmental impact statement for Orano's

**By hand, a reader's pass of 18 December (`by_hand.json`) (1).**

- not one matter: 2026-07 Urenco USA added a fifth cascade of enrichment capacity -/-> 2026-11-02 Urenco USA produced its first commercial cylinder of LEU+ (the later line is about LEU+ and a new plant from 2029; it does not say whether the three more cascades were installed)

**What a reader of the last judged try named as missing or told only to its start (leads) (11).**

- Orano's licence steps missing from the timeline (uranium_try3 a)
- DOE's USD 2.7 billion awards missing from the timeline (uranium_try3 a)
- January 2026 spot price peak missing from the timeline (uranium_try3 a)
- No word on a Section 232 or waiver decision (uranium_try3 a)
- Twelve-month list covers only June to December 2026 (uranium_try3 b)
- General Matter's Hanford lease missing (uranium_try3 b)
- Centrus's first centrifuge shipment missing (uranium_try3 b)
- Urenco USA's 700,000 SWU expansion missing from open question 1 (uranium_try3 b)
- Oklo's HALEU deal told without Meta's money (uranium_try3 b)
- Section 232 proclamation of 14 January 2026 missing (uranium_try3 b)
- Opening of Utah uranium lands to claims missing (uranium_try3 b)

**Left out of the list (7).**

- 2026-12-01 enCore Energy began uranium extraction at Upper Spring Creek in South Texas: no primary page among encoreuranium.com (uranium_try3)
- 2026-11-30 The NRC issued Global Laser Enrichment a licence under 10 CFR Part: no primary page among www.gle-us.com (uranium_try3)
- 2026-11-30 Peninsula Energy said it had restored the control software of its Lance: no primary page among cdn-api.markitdigital.com (uranium_try3)
- 2026-11-23 Energy Fuels said it plans to begin a processing campaign at the: no primary page among investors.energyfuels.com (uranium_try3)
- 2026-09 Global Laser Enrichment and Cameco executed an offtake agreement under which Cameco: no primary page among clients3.weblink.com.au (uranium_try3)
- 2026-10-28 Global Laser Enrichment, LLC; Paducah Laser Enrichment Facility; Final Environmental Impact Statement: it cites no page (uranium_try1)
- 2026-09-10 In Situ Recovery Monitoring and Decommissioning Timeliness (NRC): Proposed rule would set: it cites no page (uranium_try1)

## 06 Time to connect new power plants to the grid (`tc.json`)

**Left open by its own words, nothing held after it (4).**

- 2026-11-17 The U.S. Department of Energy's Office of Energy Dominance: left open by its own words (conditional commitment), and no later held line says what became of it
- 2026-05-12 The California ISO found the need for 38 transmission: left open by its own words (draft), and no later held line says what became of it
- 2026-01 Avangrid began operations scheduled on the New England Clean: left open by its own words (scheduled), and no later held line says what became of it
- 2026-06 ERCOT told its Board of Directors, meeting on 1: left open by its own words (proposed), and no later held line says what became of it

**Followed by a later held line on the same matter, paired by rule and kept by a reader's pass of 18 December (not counted as a gap) (1).**

- 2026-06-05 Pattern Energy's SunZia wind and transmission projects, combined the -> 2026-06-18 Pattern Energy announced that SunZia, an approximately 3,650 MW

**By hand, a reader's pass of 18 December (`by_hand.json`) (1).**

- one event: 2025-12-18 The Federal Energy Regulatory Commission issued an order on a show cause proceeding on co-location arrangements = 2025-12-18 FERC found (one order of 18 December 2025 on co-located load, told by the events store and by a stored report)

**What a reader of the last judged try named as missing or told only to its start (leads) (4).**

- PJM's fourth expedited-track acceptance is in the cited source but not reported. (tc_try5 a)
- Policy is padded with PJM co-location orders and omits FERC's MISO and fast-track rulings. (tc_try5 a)
- FERC's 16 April and 18 June 2026 large-load orders are missing from the timeline. (tc_try5 b)
- The July 2026 wind and solar tax credit deadline is missing. (tc_try5 b)

**Left out of the list (12).**

- 2026-11-20 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try5)
- 2026-10 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try5)
- 2025-12-18 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try5)
- 2026-06-18 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try5)
- 2026-06-09 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try5)
- 2026-04-16 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try5)
- 2026-01-22 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try4)
- 2026-01 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try4)
- 2026-11-11 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try3)
- 2026-03-13 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try3)
- 2026-01-14 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (tc_try3)
- 2026-12-03 The Bipartisan American Affordability and Jobs Act became law; under its section: no primary page among www.hklaw.com, www.morganlewis.com (tc_try2)

## 07 Curtailed wind and solar power and where the surplus goes (`curt.json`)

**Left open by its own words, nothing held after it (6).**

- 2026-10-01 Portland General Electric will officially join the Extended Day-Ahead: left open by its own words (will officially join), and no later held line says what became of it
- 2026-09-08 United States Environmental Protection Agency announced the start of: left open by its own words (expected to), and no later held line says what became of it
- 2026-05-13 Interior Secretary Doug Burgum said the administration will appeal: left open by its own words (will appeal), and no later held line says what became of it
- 2026-01-23 The U.S. Department of Energy announced it will restructure: left open by its own words (conditional commitment), and no later held line says what became of it
- 2026-10-01 CAISO and SPP filed a joint report with the: left open by its own words (filed), and no later held line says what became of it
- 2026-03-24 Arevon began construction of its USD 600 million, 250: left open by its own words (began construction), and no later held line says what became of it

**By hand, a reader's pass of 18 December (`by_hand.json`) (1).**

- not one matter: 2026-10-01 CAISO and SPP filed a joint report with the Federal Energy Regulatory Commission -/-> 2026-12-01 The Regional Organization for Western Energy and CAISO announced a framework (the report is on the seams between CAISO's and SPP's markets; the later line is on who governs CAISO's markets)

**What a reader of the last judged try named as missing or told only to its start (leads) (14).**

- Bonneville's 16 March 2026 proposed decision is missing (curt_try5 a)
- Record April and May 2026 curtailment is not told (curt_try5 a)
- ROWE loan guarantee told only to the request, not FERC's August acceptance (curt_try5 a)
- Portland General Electric's EDAM entry is missing from the twelve months (curt_try5 a)
- May 2026 WEIM entries are missing from the twelve months (curt_try5 a)
- Solar passing gas in California is missing (curt_try5 a)
- Buttonbush risk misreads the tax beginning-of-construction rule of Public Law 119-21 (curt_try5 a)
- H.R. 2347's right to sue is told too narrowly (curt_try5 a)
- H.R. 2347's data center cost provision is left out (curt_try5 a)
- Massachusetts permitting injunction is stated too broadly (curt_try5 a)
- Bonneville's proposed Markets+ decision is missing (curt_try5 b)
- Record spring curtailment is never called a record (curt_try5 b)
- Emerald AI's round is arguably missing (curt_try5 b)
- Buttonbush risk misreads the tax beginning-of-construction rule (curt_try5 b)

**Left out of the list (4).**

- 2026-10-29 CAISO published its Western Energy Markets Quarterly Benefits Report for the third: no primary page among www.westernenergymarkets.com (curt_try5)
- 2026-02-27 (not written down: the line names a held grid beside a figure): a held grid's figure: the stage offers no such line (curt_try5)
- 2025-09-19 Assembly Bill 825 signed into law (Governor of California): California law moves: its date 2025-09-19 is outside the twelve months to 2026-12-18 (curt_try4)
- 2026-05 Power Watch and Black Hills balancing authority areas joined WEIM: no primary page among www.westernenergymarkets.com (curt_try3)

