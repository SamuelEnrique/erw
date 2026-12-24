# An AI datacenter's own gas plant costs 10 to 20 months of its rent, pipelines and fuel apart, so it must beat the grid by at least that long to pay for itself

Geography United States | written 24 December 2026 | 259 sources cited | every figure is from a cited page or an ERW table; a figure marked [a] is worked out here, and the sum is at the end

**The belief a backer must hold:** when the plants ordered today start up, in 2027 and 2028, a new datacenter will still be a year or two from the grid, so that somebody pays for power that skips the wait.

**The opposite belief:** the grid arrives first, or the line in front of it thins out, and plants bought for two years of speed end their days as very good emergency generators.

This report holds neither. It sets out the figures on which the two part.

## 1. Whoever has a tenant can afford the machine; the wait decides whether it was worth buying

1. **A bare gas plant costs 10 to 20 months of the rent of the datacenter it serves [a].** Plants without a long pipeline cost USD 1.4 to 2.00 million a megawatt [S73, S187, S38]. Three leases of the year bring USD 1.65 to 2.37 million a year for a megawatt of computing [a] [S191, S40, S179], and a site needs about 1.37 megawatts of power for each of those, the average Fermi America gives for recent deals [S48]. Were it one for one, the answer would be 7 to 15 months [a].
2. **So for a plant ordered today, the grid has to be at least 22 to 38 months away [a].** That is the payback on top of the 12 to 18 months one maker gives for a project [S190], and it counts every dollar of rent as if it went to the plant. Pipelines, fuel, spare machines and other costs push the figure up. An owner whose machine and building stand ready has a lower bar, the payback alone; a developer without a tenant has no rent to count at all.
3. **In Texas the grid can be that far away, but not for everyone.** Connections that Oncor finished in 2022 to 2024 took a median of 687 days, or 22.6 months [a], at the bottom of that range [T5]. A load that ERCOT must study today will see no grid project recommended for approval before April 2028 [S11].
4. **Yet few of the loads in that line bring their own power.** Of the 107,296 MW ERCOT has to study, nine projects of 7,278 MW do, 6.8 percent [a]; in September it was 18 projects of 11,960 MW [S11].
5. **On-site power has come in months where the site was small or a building stood ready, and takes one to three years at the large plants now on order.** SpaceX put 130 MW of computing in an old factory in 122 days [S188]. Three large plants signed for or ordered in 2026 promise first or full power between late 2027 and the end of 2028, and the largest is full only in 2030 [S35, S34, S98].
6. **Most of what has been sold does not run.** Of Williams' first five plants, 2,588 MW, one of 200 MW runs [S65, S285]. The largest fuel cell plant on order, 702 MW, is 1.9 times all the fuel cells EIA counts at US power plants [a] [T3, T4], and its two public dates lie nearly two years apart [T4, S98].
7. **The maker of the chips is the most frequent backer of the power.** NVIDIA stands behind at least nine of the firms here (section 5). It also guarantees up to USD 118.0 billion for other firms' sites and power, USD 105.0 billion of it at one of the nine; by its November report it had paid nothing under them [S76].

**What the niche is.** Power made at or beside an AI datacenter, or found in the existing grid by software, so that computing starts before a new grid connection would allow it. Out of scope: large reactors, plants that only sell to the grid, and backup diesel. A megawatt here is in one of four states, announced, contracted, being built or running, and no sum in this report adds across them.

[a] marks a figure worked out here; the sum is at the end.

## 2. The grid is late, its line is being sorted, and large plants of one's own are not quick either

### 2.1 Texas cleared no more load after August, while the load it had cleared drew more, unevenly

Texas publishes two numbers seldom seen side by side: how much large load it has cleared to draw power, and how much that load has been seen to draw. The first figure rose from 6,874 MW in May 2025 to 9,456 MW in August 2026 and then stood still through November. The pause had a cause. After a letter from the governor on 3 August, ERCOT stopped approvals for datacenters; it said on 18 December that they resume, for those that need no further study and have passed its audit [S6]. That opens the door to 98 more loads of 48,258 MW, once each meets its conditions [S11]. The draw rose, unevenly, from 3,966 MW in the July report to 5,115 MW in November [T1].

**Large load in ERCOT, by report (MW)**

| Report | Cleared to draw power | Peaks of those loads, added | Share drawn, percent [a] |
|---|---|---|---|
| 28 May 2025 | 6,874 | 3,489 | 51 |
| 19 November 2025 | 7,502 | 4,185 | 56 |
| 21 January 2026 | 8,786 | 3,977 | 45 |
| 21 May 2026 | 9,062 | 3,900 | 43 |
| 16 July 2026 | 8,926 | 3,966 | 44 |
| 17 August 2026 | 9,456 | 4,370 | 46 |
| 16 October 2026 | 9,456 | 4,132 | 44 |
| 17 November 2026 | 9,456 | 5,115 | 54 |

Source: ERCOT's reports to its large load working group [T1]. **What it does not show:** these are all large loads, not datacenters alone, and each load's own peak is added, whatever hour it fell in, so no single hour drew 5,115 MW. *Drawn from* `aipower_2026_texas_approved.csv`.

### 2.2 Half the Texas projects that promised their own generation have dropped out of that class

ERCOT will study all waiting loads together, once, in what it calls Batch Zero. A load can enter as firm, as flexible, or with generation of its own. ERCOT's own headline for the change since September is "Base Load Up, Studied Load Down": load that is cleared of the study rose from 66.4 to 72.8 GW, and load to be studied fell from 125.4 to 107.3 GW [S11]. Part moved to the front; part went out, as an audit disqualified 18 projects of 11,237 MW [S21]. Own generation lost nine projects of 18 and is now 6.8 percent of the load to be studied [a]; flexible load gained four. A sales deck would have predicted the opposite.

**Loads to go through ERCOT's first joint study, by class (MW of load; projects)**

| Class | 3 September 2026 | 10 December 2026 |
|---|---|---|
| Brings its own generation | 11,960 (18) | 7,278 (9) |
| Can cut its draw when told | 8,515 (11) | 11,665 (15) |
| Firm, does neither | 107,428 (129) | 88,353 (112) |
| All to be studied, by the slide's own total | 125,400 (158) | 107,296 (136) |

Source: ERCOT's slides to the state commission, 17 December 2026 [S11]; its September classes add to 127,903 MW [a], more than the total it prints. A further 406 projects of 321.2 GW stand outside the batch, and complaints about who was left out should be decided by 31 March 2027 [S11]. **What it does not show:** why each project moved; and the megawatts are the load's, not its generators'. A campus planned off the grid altogether, such as Pacifico's GW Ranch [S249], would never appear. *Drawn from* `aipower_2026_batchzero.csv`.

### 2.3 New power plants wait longer for a grid agreement than at any time since 2004

A datacenter that waits for the grid is also waiting for the plants that will feed it, and those stand in a line of their own. US power projects that signed a connection agreement in 2025 had waited a median of 44.8 months since their request, the longest in a series that starts in 2004. Those that began to run in 2025 had needed a median of 30.8 months after their own agreement, a little less than the year before. ERCOT's queue is quicker, at 22.1 months to an agreement, and the California ISO's slower, at 53.0 [T2].

**The wait of a US power plant for its connection (median months)**

| Year the phase ended | Request to agreement | Projects | Agreement to operation | Projects |
|---|---|---|---|---|
| 2007 | 13.7 | 120 | 20.8 | 39 |
| 2012 | 32.1 | 259 | 16.3 | 53 |
| 2016 | 19.4 | 136 | 18.7 | 87 |
| 2020 | 32.6 | 324 | 18.7 | 122 |
| 2022 | 35.6 | 296 | 28.4 | 106 |
| 2023 | 33.0 | 420 | 27.9 | 132 |
| 2024 | 35.2 | 322 | 33.5 | 175 |
| 2025 | 44.8 | 498 | 30.8 | 142 |

Source: Berkeley Lab, Queued Up, 2026 edition; the ERCOT and California ISO figures are counted by the ERW from the same file [T2]. **What it does not show:** a load's wait, or the wait of projects that gave up. The two columns are different groups of projects: they are not two halves of one journey. *Drawn from* `aipower_2026_grid_wait.csv`, which has every year.

### 2.4 On-site power has started in months at small or reused sites, and takes one to three years at large new ones

The record times are real, but they belong to small sites, to a building that stood there, or to a clock that starts late: SpaceX reused the shell of an old factory [S188], and Williams' clock starts at the state's approval, not the contract. Large plants signed for in 2026 are due one to three years later. Dates have slipped on this side too. Two plants Williams sold in 2025 for the first half of 2027 [S279] are now due from the second half of 2027 to mid-2028 [S65], and Nebius' remaining New Jersey fuel cells moved into 2027 [S203].

**How long power took, or is meant to take, with the clock each one uses**

| Who | Size | How long | The clock | Measured or meant | Source |
|---|---|---|---|---|---|
| *On site* | | | | | |
| Bloom, for Oracle | one system | 55 days | to delivery, 90 expected | measured | S219 |
| SpaceX, COLOSSUS | 130 MW of computing | 122 days | start day not told | measured | S188 |
| Redwood, for Crusoe | 12 MW | under four months | building | measured | S13 |
| Williams, Socrates South | 200 MW | under 14 months | state approval to service | measured | S285, S65 |
| Fermi, three small turbines | 116 MW | 8 months | investment decision to power | estimate | S48 |
| Fermi, three large turbines | 728 MW | 22 months | investment decision to power | estimate | S48 |
| ERock, a typical project | any | 12 to 18 months | contract to full commissioning | its own account | S190 |
| Vistra and partners, Bryant Ranch | 486 MW | about 10 to 19 months [a] | December 2026 to first and full power | target | S35 |
| Williams, Argo, in Texas | 2,500 MW | about two years | December 2026 to first power | target | S34 |
| AEP, Cheyenne | 702 MW | about three years | January 2026 order to full operation | target | S259, S98 |
| *From the grid* | | | | | |
| Oncor, Texas | 79 connections of every kind | 687 days median (22.6 months [a]), 825 average | first submission to power | measured, 2022 to 2024 | T5 |
| ERCOT, Texas | new large loads | about 220 days late, on average | against the load's own planned date; no cause told | measured, 2022 to 2024 | T5 |
| Omaha Public Power District | loads under contract, or under 20 MW | 1 to 5 years | from August 2026 to power | expected | T5 |
| Dominion Energy Virginia | last stage only | 24 to 48 months | final design to power | expected | T5 |
| California Energy Commission | loads without a contract | 3 to 5 years | to first service, their own permits and building included | planning assumption | T5 |
| National Grid, New York | part of the load, more of it, all of it | 2 to 4, 4 to 8, 8 years or more | to each stage of upgrades | the utility's example | T5 |

Source: the pages named, and for the grid the utilities' own filings, one by one [T5]. **What it does not show:** a fair race. The clocks start in different places. Oncor's 79 are all its finished transmission connections, not large loads alone, and the unfinished ones are missing. Google told Virginia's commission in October 2025 that some customers might wait up to 20 years; that was a brief's worst case, not a measurement [T5]. *Drawn from* `aipower_2026_waits.csv`.

### 2.5 One fuel cell plant on order is nearly twice all that the country's power plants run

EIA counts 373.8 MW of fuel cells running at US plants, in 187 units; the best year, 2019, added 45.9 MW. It lists three more, all by Bloom Energy, of 806.2 MW together [a]. Cheyenne alone, whose power Google has agreed to buy for 20 years [S98], is 702 MW, or 1.9 times everything running [a]. Dates do not agree. EIA has Cheyenne more than half built and due in February 2027 [T4]; AEP, which controls it, expects full operation by the end of 2028 [S98, S99]. At Hilliard, EIA has the same month, while the owner says the cells go in from early 2027 and work runs to early fall [S37]. EIA's dates may be those of first units.

**Fuel cells at US power plants (MW)**

| Began, or planned for | MW | State |
|---|---|---|
| 2008 to 2015 | 72.0 [a] | running |
| 2016 to 2020 | 204.4 [a] | running |
| 2021 to 2024 | 86.4 [a] | running |
| 2025 | 8.0 | running |
| 2026, to November | 3.0 | running |
| Cheyenne, Wyoming, February 2027 | 702 | listed as over half built |
| Hilliard, Ohio, February 2027 | 79.2 | listed as over half built |
| South Charleston, West Virginia, February 2027 | 25 | listed as over half built |

Source: EIA's inventory of generators for November 2026 [T3, T4]. **What it does not show:** units at plants under one megawatt, or any that have yet to report to EIA; Bloom counts 1.2 GW being deployed for Oracle alone [S219]. *Drawn from* `aipower_2026_fuel_cells.csv`.

## 3. A bare gas plant takes 10 to 20 months of rent to pay for; with pipelines it takes two to three years

### 3.1 The price of a megawatt depends on what the word "megawatt" includes

One party can quote USD 0.6 million a megawatt and another USD 5.7 million, and both tell the truth. The first price is for engines in crates, the second for a whole plant of fuel cells. A datacenter does not run on a crate.

**What a megawatt costs, by what the price buys (USD million)**

| What it buys | Seller and buyer | Size and sum | A megawatt [a] | Source |
|---|---|---|---|---|
| Machine | Caterpillar to Atlas Energy, to 2030 | 1,400 MW, 840 | 0.60 | S231 |
| Machine | ERock to a regional utility | 366 MW, 290 | 0.79 | S190 |
| Machine, with tariffs and engineering | Caterpillar to Atlas Energy | 328 MW, 273.0 | 0.83 | S116 |
| Turbines from another owner, for 2027 | to Solaris | over 66 MW, 114.0 | at most 1.73 | S112 |
| Running rental fleet | Distributed Power Solutions to Kodiak | 384 MW, 675 | 1.76 | S245 |
| Both Atlas orders, if for one plant, before labor | Caterpillar; WMC | 328 MW, 613.5 [a] | 1.87 | S116 |
| Gas plant | ProPetro's own cost | its guidance | 1.4 to 1.5 | S73 |
| Gas plant | El Paso Electric, McCloud, for Meta | 366 MW, 551.8 | 1.51 | S187 |
| Gas plant with batteries | Solaris, a hypothetical sample | 300 MW, 600 | 2.00 | S38 |
| Gas plant with pipelines | Williams, Neo, in Ohio | 682 MW, 2,300 | 3.37 | S208 |
| Gas plant with pipelines | Williams, Socrates | 556 MW, 2,000 | 3.60 | S273, S65 |
| Expected cost of a first phase, storage in it and not split | Vistra and partners, Bryant Ranch | 486 MW, 2,300 | 4.73 | S35 |
| Fuel cell equipment only | FuelCell Energy to Fit Energy | 30 MW, 90.8 | 3.03 | S125 |
| Fuel cell plant | AEP, Cheyenne | 702 MW, 4,000 | 5.70 | S98 |

Solaris paid twice as much a megawatt for its two turbines in September as for seven more in the quarter after, at USD 0.8 million [a] [S59]; its filing leaves the difference unexplained. ERock's prospectus names El Paso Electric's McCloud, 366 MW, and in the next paragraph tells of 366 MW sold to "a regional electric utility" for USD 290 million; both bridge to a new substation [S190]. They look like one plant. If they are, the engines are 53 percent of its cost [a]. FuelCell Energy still sells below what its units cost to make [S182]. *Drawn from* `aipower_2026_cost.csv`.

### 3.2 About a year's rent covers the cheapest plant; a dear one, or an early grid, breaks the sum

**What one megawatt brings in a year (USD million)**

| Who earns it | Basis | A megawatt a year [a] | Source |
|---|---|---|---|
| Kodiak, renting out power units | revenue, third quarter of 2026 times four; 382 MW earning or contracted | 0.44 | S55 |
| Solaris, supplying power on long contracts | its own estimate of yearly operating profit before interest, tax and depreciation, on about 1,850 MW | 0.44 | S112 |
| Applied Digital, 210 MW leased for 15 years | average rent on computing load | 1.65 | S191 |
| Applied Digital, 150 MW leased for 18 years | the same | 2.00 | S40 |
| TeraWulf, 401 MW leased to Anthropic for 20 years | the same | 2.37 | S179 |
| Cipher Digital, 700 MW gross contracted | its own projection of yearly income after the sites' costs, for each gross megawatt | 1.23 | S66 |
| CoreWeave, selling computing | revenue, third quarter of 2026 times four, chips included; 1,700 MW active at its end | at most 8.6 | S54 |

Do not subtract one row from another: they count different things. They show the order of size. A bare gas plant is the smaller bill on the site. TeraWulf's guidance for its sites is USD 8 to 10 million a megawatt of computing [S179]; the plant for that megawatt costs USD 1.9 to 2.7 million [a], about a fifth to a third of it. With pipelines it is about half, at 4.6 to 4.9 million [a], and a fuel cell plant, at 7.8 million [a], costs as much as the building.

A plant must cover the whole site, not the computers alone. Fermi America counts 1.37 megawatts of site for each of computing, the average of deals announced from mid-2024 to October 2025 [S48]; Crusoe's plant for Microsoft at Abilene, 900 MW for two buildings of 336 MW, gives 1.34 [a] [S220].

**Months of rent from one megawatt of computing that pay for the 1.37 MW of plant behind it [a]**

| Plant, and its price a megawatt (USD million) | At the highest rent, 2.37 | At the lowest rent, 1.65 |
|---|---|---|
| Bare gas plant, 1.4 to 1.51 | 9.7 to 10.5 | 13.9 to 15.0 |
| Bare gas plant, Solaris' sample, 2.00 | 13.9 | 19.9 |
| Gas plant with pipelines, 3.37 to 3.60 | 23.4 to 25.0 | 33.6 to 35.8 |
| Bryant Ranch, storage in the price, 4.73 | 32.8 | 47.1 |
| Fuel cell plant, 5.70 | 39.5 | 56.7 |

Read the table as a break-even. If the grid would have come in the end, the plant buys only time, and the rent of the months gained has to cover it. Put 10 to 20 months on top of ERock's 12 to 18 to build, and the grid must be at least 22 to 38 months away [a]. Rent after the landlord's costs gives much the same: on Cipher's projection a bare plant takes 14 to 19 months [a].

**One bridge gives both dates on one page, and at the rents above it fails the sum.** Bryant Ranch is due to start in the fourth quarter of 2027 and to be full by mid-2028; a grid connection could follow as early as 2029 [S35]. If it did, the plant would have gained 6 to 15 months [a], against the 33 to 47 that its first phase needs, storage in the price. Its buyer must value speed at more than the rent, or expect the grid later than the release allows.

**What the sum leaves out cuts both ways.** Against the plant: fuel is extra, and so are spares, as when Bloom installs 328 MW to guarantee Nebius 250 [S202]. ERock's risk pages say "12 to 18 months or more" [S190], and Argo and Cheyenne are set for two and three years (section 2.4). The building may set the clock, for a new 100 MW site takes about two years by the benchmark SpaceX cites [S188]. And a lease runs a fixed 15 to 20 years, so a late grid postpones rent; it does not cancel it. For the plant: some owners get it sooner; it keeps a value when the grid arrives, as backup or moved to the next site, and an early start can win the tenant, not only the month. *Drawn from* `aipower_2026_earns.csv`.

### 3.3 Skipping the wait does not make cheap power

Nebius will pay Bloom up to USD 2.6 billion over ten years for 250 MW of guaranteed fuel cells: USD 119 a megawatt-hour if every one of them ran every hour [a]. The filing's note leaves open who buys the gas [S202]. Industry paid an average of USD 91.6 for a delivered megawatt-hour across the country in October 2026, USD 71.9 in Texas and USD 134.8 in New Jersey [T6], where the first of those units run [S203]. So the contract looks dear in Texas and fair in New Jersey, before fuel.

Fuel is the smaller sum and the wilder one. By Bloom's own figures for the gas a kilowatt-hour takes [S247], gas at the price Texas power plants paid in July 2026 comes to USD 15 to 19 a megawatt-hour, and at January's price to USD 36 to 44 [a] [T7, T8]. Solaris' contracts leave the fuel risk with the customer [S112], and Williams' contract in Utah bills fuel each month [S243]. The suppliers have thought about January.

### 3.4 Where the terms are told, they protect the seller of power; one large buyer of computing can leave on 90 days' notice

**Terms of on-site power contracts, the buyer's credit, and what holds if the grid arrives**

| Seller and site | MW | Term | Buyer, and its credit where told | If the buyer leaves, or the grid comes | Source |
|---|---|---|---|---|---|
| Solaris, Stateline | 900 | 7 years | a datacenter customer | owes all the revenue left in years 1 to 3, half after | S112 |
| Solaris, Hatchbo | 660 | 10 years, option of 8 | affiliate of an investment-grade technology company | owes half the revenue left, plus the service payments | S112 |
| Solaris, October contract | 900 | 15 years, option of 15 | investment-grade technology and industrial company | machines may serve several sites | S59, S38 |
| Williams, Socrates | 556 | 10 years, option of 5 | a Meta affiliate | no right to cancel | S65, S285 |
| Williams, Argo | 2,500 | 20 years | an investment-grade cloud giant | - | S34 |
| Chevron and Joulent, Kilby | 2,670 | 20 years | Microsoft | - | S139, S176 |
| AEP, Cheyenne | 702 | 20 years | Google | was conditional when signed; AEP to be paid back if the conditions failed | S98, S259 |
| El Paso Electric, McCloud | 366 | bridge of up to 5 years | Meta, which bears the plant's whole cost | the substation takes over; the plant turns to serving the grid | S187, S32, S190 |
| ERock, Bryant Ranch | 486 | bridge | a frontier AI lab's campus | units may turn to backup; grid as early as 2029 | S29, S35 |
| Kodiak, West Texas | 76 | 6 years | a datacenter | - | S113 |

A dash marks terms the cited pages leave out. The protection stops one floor up. Anthropic pays SpaceX USD 1.25 billion a month for computing at the COLOSSUS sites, and after the first three months either side may leave on 90 days' notice [S188]. The three leases of section 3.2 run for 15 to 20 years; Google backs the financing of TeraWulf's [S179].

Two companies already say what becomes of the plant. SpaceX's first COLOSSUS site is designed to buy grid power as it is available and to fall back on its own plant when the grid is curtailed; the second is to run mainly on a gas plant of its own [S188]. Crusoe says the turbines at Abilene will end as backup [S283].

## 4. One order of fuel cells tops every startup's round of the year but Crusoe's

The table keeps three kinds of money apart, because they are promises of different strength. Equity buys a share of a company. Debt must be paid back. An order buys machines, and part of it can be lost: SoftBank booked a loss of USD 3.73 billion when it changed its plans for power equipment, USD 2.85 billion of it advance payments it will not see again. It may win back up to USD 2.1 billion in rebates on later purchases, under conditions, which the loss leaves out [S53].

**Where the capital went, 24 December 2025 to 24 December 2026 (USD million)**

| Who | Sum | Date in 2026 | From whom, and in what state | Source |
|---|---|---|---|---|
| **Equity in young companies** | | | | |
| Crusoe, Series F | 3,900 | 17 September | first closing of an anticipated sum; Atreides, Mubadala, Valor | S117 |
| Valar Atomics, Series B | 1,000 | 4 August | Sequoia; closed | S147 |
| VoltaGrid | 1,000 | 11 May | Blackstone funds, Halliburton; signed; 775 of it new capital | S205 |
| Form Energy, Series G | 750 | 12 August | its investor's page names no lead | S137 |
| Antora Energy, Series C | 550 | 30 July | G2, Eclipse; closed | S151 |
| Giga Energy | 465 | 9 December | equity led by CIV, with other financing | S24 |
| Redwood Materials, Series E | 425 | January | final close; Google joined | S248 |
| Blue Energy | 380 | 21 April | VXI Capital | S214 |
| Reverion, Series B | 175 | 29 September | Kembara; second closing in December | S110, S9 |
| Emerald AI, Series A | 150 | 25 August | Energize, DCVC; valued at 1,050 | S130 |
| Heron Power, Series B | 140 | February | Andreessen Horowitz, Breakthrough | S121 |
| Peak Energy, Series B | 132 | 24 November | General Motors Ventures; 25 of debt beside it | S39 |
| TAR, Series A | 120 | September | Spark Capital | S126 |
| Cardinal Data Power, Series A | 70 | July | Hood River Capital | S155 |
| GridCARE, Series A | 64 | May | Sutter Hill, John Doerr | S201 |
| DG Matrix, Series A | 60 | February | Engine Ventures | S246 |
| Verse, Series B | 54 | June | Bessemer | S306 |
| Critical Loop, Series A | 26 | 13 April | Conifer, Hanover | S316 |
| Teragen, pre-seed | 6 | 26 August | BEVC, Energy Capital Ventures | S128 |
| **Equity in projects and larger firms** | | | | |
| Alphabet buys Intersect | 5,900 | 10 March | whole company | S228 |
| Williams sells 49 percent of five plants | 5,340 | 13 July | group led by Blackstone | S170 |
| SB Energy | 3,000 | 17 August | NVIDIA; half prepaid, shares and the rest wait on a public offering | S133, S134 |
| Joulent, 35 percent | 1,750 | 1 July | National Grid; carried at 1,263 on 30 September | S176, S177 |
| SB Energy | 1,000 | 9 January | OpenAI and SoftBank, half each | S255 |
| ERock, public offering | 400 | 11 June | new shares | S138 |
| **Debt** | | | | |
| Fuel cells for Nebius | 1,700 | July | senior debt led by MUFG, with money from Morgan Stanley for the tax credits in the sum | S159 |
| Solaris, 7.000 percent notes | 1,250 | 1 October | noteholders | S59 |
| Crusoe, secured on gas generators | 700 | 22 October | Neuberger | S81 |
| Fermi, convertible notes | 431 | 14 July | noteholders | S164 |
| Atlas Energy, bridge loan | up to 424 | October | Goldman Sachs | S77 |
| Valar Atomics, credit | 200 | 4 August | Erebor Bank | S147 |
| **Orders for equipment** | | | | |
| AEP, fuel cells for Cheyenne | 2,650 | 4 January | unconditional purchase | S259 |
| Liberty Energy, power equipment | 2,100 | to 30 September | several makers; 1,600 still to pay | S84 |
| SpaceX, mobile turbines | 2,000 | 30 April | agreed; closing was expected in May | S188 |
| Atlas Energy, 1,400 MW to 2030 | 840 | March | Caterpillar; reserved | S231 |
| Atlas Energy, 328 MW and plant for one project | 273.0 and 340.5 | September | Caterpillar; other makers | S116 |
| Solaris, 30 turbines | 626 [a] | 13 March | Colusa Power's place in line and Baker Hughes | S59 |

Fifteen of the rounds in young companies add up to USD 3,677 million [a]. That counts only rounds whose own pages give a sum. It leaves out USD 5,790 million at Crusoe, VoltaGrid, Giga and Redwood [a], whose sums are anticipated, signed, mixed or partly older. Of the fifteen, three quarters went to five firms [a]: two that build reactors and three that build batteries for hours or days. Count the other four too and Crusoe alone has 41 percent [a]. Citybiz reported in October 2026 that VoltaGrid's round had closed. Rounds with no sum on the company's own page: NVIDIA in Lancium [S131] and in Cloverleaf [S132], Constellation in Blue Energy [S161], Solaris in Deployable [S140], Siemens' lead in Skeleton, told as nine digits [S97]. A sum on a slide is not a sum spent: Bloom and Brookfield call their partnership USD 25 billion [S159], and Bloom's own commitment to the ventures under it stood at USD 71.6 million [S80]. *Drawn from* `aipower_2026_capital.csv`.

## 5. Fourteen investors stand in three or more of these companies, and the most frequent one sells the chips

The count takes every investor whom a company's or an investor's own page names, in any round. It counts pairs, not money: a page rarely says who put in how much.

**Investors in three or more of the companies here**

| Investor (kind) | Companies | Which, with round and date | Source |
|---|---|---|---|
| NVIDIA and its arm NVentures (chip maker) | 9 | Cloverleaf, Emerald A, Lancium and SB Energy, August 2026; Crusoe F, September 2026; Redwood E, 2026; TerraPower, June 2025; ThinkLabs A, day not told; Verse B, June 2026 | S132, S130, S131, S134, S117, S13, S322, S372, S306 |
| Lowercarbon Capital (climate fund) | 5 | Antora C, July 2026; Arbor, round not told; Crusoe E, October 2025; Emerald A; Giga, December 2026 | S151, S290, S374, S130, S24 |
| Valor Equity Partners (growth investor) | 5 | Aalo B, August 2025; Crusoe E and F; Valar B, August 2026; Heron and Redwood, on its list of January 2026 | S375, S374, S117, S147, S382 |
| Gigascale Capital (climate fund) | 4 | Form F, October 2024; Arbor, Heron and Radiant, on its page of June 2026 | S314, S194 |
| Energy Impact Partners (utilities' fund) | 4 | Emerald A; Form F; Reverion B, September 2026; ThinkLabs A, which it led | S130, S314, S110, S372 |
| Breakthrough Energy Ventures (climate fund) | 3 | Antora C; Form F; Heron B, February 2026 | S151, S314, S121 |
| DCVC (venture firm) | 3 | Emerald A; Mainspring F, April 2025; Radiant C and D, November 2024 and December 2025 | S130, S288, S376, S377 |
| Emerson Collective (family investor) | 3 | Antora B, February 2024; Emerald A; GridCARE A, May 2026 | S384, S130, S201 |
| Engine Ventures (deep technology fund) | 3 | Blue Energy, April 2026; DG Matrix A, February 2026; Form F | S214, S246, S314 |
| GIC (Singapore state fund) | 3 | Crusoe F; Form F; Vantage, round not told | S117, S314, S329 |
| John Doerr (private person) | 3 | Antora C; Emerald A; GridCARE A | S151, S130, S201 |
| MCJ (climate fund) | 3 | Aalo B; Crusoe E; Paces A, July 2024 | S375, S374, S308 |
| Salesforce Ventures (company's fund) | 3 | Antora C; Crusoe E; Emerald A | S151, S374, S130 |
| Temasek (Singapore state investor) | 3 | Amperesand A, November 2025, as DG Matrix tells it; Form F; Mainspring F | S246, S314, S288 |

Twenty-nine more stand in two, listed in the annex. Ten of those pair Crusoe with one other firm: to back Crusoe is, for many, a ticket to the rest. GE Vernova, Siemens, RWE and Chevron are there too, buying a view of their own future customers.

Emerald AI's Series A is where the field meets: twelve of the names in the two lists are in that one round [S130], which makes its shareholders' meeting a fair-sized energy conference.

**NVIDIA's larger bet is a promise, not a share.** Its guarantees for other firms' sites and power could cost it up to USD 118.0 billion, against which it had paid nothing by late October 2026. Of that, USD 105.0 billion, 89 percent [a], stands behind SB Energy, and USD 9.5 billion behind power and systems [S76]. It is also an anchor investor of Helix, a partner at Bryant Ranch [S35]. A lender who relies on them is lending to a chip maker, whatever the sign on the gate says. *Drawn from* `aipower_2026_investors.csv`.

## 6. Thirty-one startups work on one shared problem, and few yet run a datacenter's power

**The niche in six parts**

| Part | How it works | What speaks for it | What stands in the way |
|---|---|---|---|
| Gas engines and turbines | small machines set in rows at the site, on pipeline gas | 200 MW in service under 14 months after its approval [S285, S65] | air permits; places in line; January's gas price |
| Fuel cells | gas turned to power without a flame | 55 days to deliver one system [S219]; a 30 percent federal credit [S284] | USD 5.7 million a megawatt [S98] |
| Power equipment at the site | batteries and solid-state transformers that smooth, bridge or shrink the connection | 12 MW at 99.2 percent over seven months [S13] | datacenter orders are mostly for 2027 on [S222, S87] |
| Small reactors | factory-built units, trucked or barged in | six test reactors critical in one federal programme [S16] | the largest output so far is 100 kW of heat [S174] |
| Site finders and grid software | find spare grid, or let the load bend | over 400 MW opened at one Oregon site [S201] | the utility must say yes |
| Builders and owners | sell computing or space with the power already in it | 1 GW of datacenters running at one of them [S117] | debt, and one tenant at a time |

**How the startups were chosen:** every privately held young firm found that sells into this niche and whose pages give at least four of seven facts, ordered by name. A dash marks a fact missing from the firm's own pages, its investors' pages about it and its filings. "Raised" is the total where the firm gives one, else the last round. The brackets in the first cell run in the order of the columns, each page once, at its first use.

**Where young firms are few.** Fuel cells took the year's largest order, USD 2,650 million [S259], and gas machines sell years ahead (section 7.1); the two parts hold two and four young firms here. Equipment has nine, small reactors eight. That is a count, not a recommendation: the size of Bloom and Caterpillar may be why the first two are thin.

### 6.1 Gas machines: one has a gigawatt book, the others have a first customer to serve

| Company | Problem | Solution | Founders | Raised (USD) | People | Founded | Place | Where it stands |
|---|---|---|---|---|---|---|---|---|
| Arbor Energy [S290] | grid short, turbines back-ordered | 3D-printed turbine that burns gas with oxygen and holds back the carbon | Brad Hartwig | - | - | 2021 | El Segundo, California | in development |
| Boom Supersonic [S332, S333, S82, S270] | usual small turbines are sold out and fade in heat | 42 MW turbine on trailers | Blake Scholl | 300 million Series B, December 2025 | - | 2014 | Denver | first deliveries planned for mid-2027 |
| Mainspring Energy [S334, S288, S289, S335, S101] | late connections and substations | linear generators, 250 kW to over 100 MW, several fuels | Shannon Miller, Adam Simpson | over 800 million by April 2025 | - | 2010 | Menlo Park, California | AEP bought 190 MW, may take 1,600 by 2034 |
| VoltaGrid [S336, S239, S205] | sites wait, or grow in phases | gas engines in 25 MW blocks | Nathan Ough | 1.0 billion signed, May 2026 | - | 2020 | Houston | order book of about 7,500 MW to 2030 |

VoltaGrid has the orders, Mainspring a utility as its buyer, Boom a factory making parts before a first delivery, and Arbor a design. Boom announced 29 turbines for Crusoe in December 2025 [S270]; TechCrunch reported in September 2026 that the two had ended the order, and Boom's October release names no customer [S82].

### 6.2 Fuel cells: the young firms bring efficiency, the listed ones bring factories

| Company | Problem | Solution | Founders | Raised (USD) | People | Founded | Place | Where it stands |
|---|---|---|---|---|---|---|---|---|
| Reverion [S110, S337, S9] | connection delays, public objection | 500 kW solid oxide plants, 74.2 percent efficient by its own measure; run in reverse to make gas | Stephan Herrmann, Felix Fischer, Jeremias Weinrich, Maximilian Hauck, Luis Poblotzki | 175 million Series B, 2026 | about 250 | 2022 | Eresing, Germany | seven commercial plants run |
| Teragen Energy [S128, S338, S300] | on-site power is dear, dirty and bulky | modular solid oxide cells from Berkeley Lab | Ruofan Wang, Joshua Persky, Emerson Reiter | 6 million pre-seed, 2026 | - | - | Southborough, Massachusetts | prototypes |

Both sell a better cell into a market that Bloom serves by the gigawatt. Reverion's plants run in Europe and its new factory, for 250 MW a year, is to be in Germany; datacenters are its new market [S110]. Teragen's money is meant to reach a first pilot.

### 6.3 Equipment at the site: much is reserved, one microgrid carries computers today

| Company | Problem | Solution | Founders | Raised (USD) | People | Founded | Place | Where it stands |
|---|---|---|---|---|---|---|---|---|
| Antora Energy [S151, S340] | energy limits growth | batteries that hold power for days as heat in carbon | Justin Briggs, Andrew Ponec, David Bierman | 550 million Series C, 2026 | - | 2018 | - | 5 GWh plant runs in South Dakota; deals with cloud giants, unnamed |
| Critical Loop [S316, S341, S75] | years of waiting for upgrades | movable 1 MW batteries with generators | Bala Ramamurthy, Andrew Grinalds, Lydia Maher | 49 million, debt included | - | - | - | first 25 MW site, for a manufacturer, due early 2027 |
| DG Matrix [S342, S311, S246, S343] | transformers take years | solid-state transformer joining grid, generation and load | Haroon Inam, Subhashish Bhattacharya | over 100 million | over 250 engineers | 2023 | Raleigh | agreed to feed one live cluster [S111] |
| Form Energy [S222, S137, S344] | firm power on a short grid | iron-air batteries, up to 100 hours | Mateo Jaramillo, Yet-Ming Chiang, Ted Wiley, William Woodford, Marco Ferrara | 750 million Series G, 2026 | - | 2017 | - | Crusoe reserved 12 GWh from 2027 |
| Heron Power [S87, S345, S121] | scarce electrical gear | 5 MW converter in place of a transformer | Drew Baglino | 140 million Series B; 60 million credit | - | - | - | Vantage reserved over 1 GW |
| Peak Energy [S39, S347, S348] | demand outruns storage | sodium-ion batteries with no active cooling | Landon Mossburg, Liam O'Connor | 157 million Series B, 25 of it debt | - | 2023 | Burlingame, California | datacenter pilot planned |
| Redwood Materials [S224, S13, S349, S248] | a connection takes two to four years | storage from used car batteries | JB Straubel | 425 million Series E, 2026 | - | 2017 | - | 12 MW and 63 MWh run Crusoe modules |
| Skeleton Technologies [S97, S350, S315] | chips swing load in milliseconds | supercapacitors beside the racks | Taavi Madiberk, Oliver Ahlberg | EUR 392 million before October 2026 | - | 2009 | - | US production in preparation |
| ZincFive [S189, S351, S27] | fast swings, overheating | nickel-zinc backup cabinets | Tim Hysell, co-founder | 34.5 million bridge notes, 2026 | 494 | 2016 | Tualatin, Oregon | nearly 2 GW shipped or under contract |

Redwood's plant is the evidence of the group: small, off a battery that has had one life already, and in use. Form, Heron and Antora hold the larger promises. ZincFive has sold the most and is the most exposed: its prospectus doubts it can go on without new cash [S27], a customer has sued over four fires, which it disputes, and the vote on the merger that would fund it falls on 28 December 2026 [S28].

### 6.4 Small reactors: a billion-dollar round, and one computer lit

| Company | Problem | Solution | Founders | Raised (USD) | People | Founded | Place | Where it stands |
|---|---|---|---|---|---|---|---|---|
| Aalo Atomics [S318, S352, S150] | energy is needed faster | factory-built 50 MW plants | Matt Loszak, Yasir Arafat | over 300 million | 200 | 2023 | Austin, Texas | 10 MW reactor due in the first quarter of 2027 [S175] |
| Blue Energy [S353, S354, S25] | nuclear costs too much | shipyard-built plants, gas first | Jake Jurewicz, Matt Slotkin | over 450 million | - | 2023 | Chevy Chase, Maryland | gas due 2028 or 2030, by two releases [S136, S25] |
| Deployable Energy [S321, S355, S356, S140, S26] | upgrades take time | 1 MW reactor, linked in chains | Bobby Gallagher, Lance Maul | Solaris bought in, no sum on its page | - | - | Houston | test critical, under one watt [S174] |
| Kairos Power [S357, S358, S215, S115, S359, S216] | new power must be quick and cheap | reactors cooled by fluoride salt | Mike Laufer, Edward Blandford | up to 100 million from Samsung C&T, 2026 | over 500 | 2016 | Alameda, California | building a plant of up to 50 MW for the grid |
| Last Energy [S360, S266, S361, S362] | plants take too long | 20 MW pressurized-water reactor in clusters | Bret Kugelmass | over 100 million Series C, December 2025 | - | 2019 | Texas | early-works licence sought [S89] |
| Radiant [S363, S264, S319] | nuclear turns land into a nuclear site | 1 MW reactor brought by truck | Doug Bernauer | over 575 million | - | 2020 | El Segundo, California | Equinix pre-ordered 20; deliveries planned for 2028 [S17] |
| TerraPower [S364, S254, S322, S251] | demand grows | 345 MW reactor, here for comparison | Bill Gates, Nathan Myhrvold, John Gilleland | 650 million, June 2025 | - | 2008 | Bellevue, Washington | building in Wyoming [S234] |
| Valar Atomics [S365, S366, S147, S367] | plants built one by one | hundreds of small reactors on one campus | Isaiah Taylor | 1 billion Series B, 2026 | - | - | Torrance, California | test unit runs one NVIDIA computer [S8] |

Critical is not the same as useful: a test reactor can be critical at less heat than a light bulb gives. Valar's unit has gone further, to 100 kW of heat and enough electricity to run an AI model on one desktop computer [S174, S8]. Aalo's date falls first; Blue Energy is to begin as a gas plant, and its release of 17 December moved first gas power to 2028 from the 2030 it gave eight days before.

### 6.5 Site finders: software sells months, and utilities decide whether to grant them

| Company | Problem | Solution | Founders | Raised (USD) | People | Founded | Place | Where it stands |
|---|---|---|---|---|---|---|---|---|
| Cardinal Data Power [S155] | too little power at hand | campuses with their own gas engines | the Allred and Hunt families | 70 million Series A, 2026 | - | - | Dallas | letter of intent, 750 MW; first power meant for 2027 |
| Emerald AI [S86, S130] | new capacity takes years | software that lowers computing load at peaks | Varun Sivaram | 150 million Series A, 2026 | - | - | - | runs at one whole datacenter in California |
| Giga Energy [S43, S24] | building takes 18 to 24 months | factory-built datacenters on land with power | Brent Whitehead, Matt Lohstroh | 465 million, 2026 | over 430 | 2019 | Houston | 14 sites a utility has approved |
| GridCARE [S201] | six to ten years of waiting | finds unused grid capacity | Amit Narayan, Ram Rajagopal | 64 million Series A, May 2026 | - | - | Redwood City, California | projects of over 2 GW in hand |
| Paces [S369, S370, S308, S307] | sites fail on grid or permits | site search and reports in days | James McWalter, Charles Bai | 11 million Series A, 2024 | - | - | Brooklyn, New York | nearly 200 developers use it |
| ThinkLabs AI [S10, S371, S372] | every project waits for a study | digital twin that runs the study | Josh Wong | 28 million Series A, day not told | - | 2024 | - | a California utility cut a study from 30 to 45 days to two minutes [S114] |
| Verse [S183] | years of waiting | runs on-site batteries so the load can flex | Seyed Madaeni, Matt Penfold | 54 million Series B, 2026 | - | - | - | sells software; works with a battery developer [S306] |

A study that takes two minutes still joins a queue that takes years. Emerald and Verse sell a load that bends, GridCARE and Paces a better address, Giga and Cardinal the address with a building on it. The rule that would reward them is new: a load that may be interrupted is to pay less for the grid (section 8).

### 6.6 Builders: Crusoe buys from half of this report

| Company | Problem | Solution | Founders | Raised (USD) | People | Founded | Place | Where it stands |
|---|---|---|---|---|---|---|---|---|
| Crusoe [S117, S373] | developers pick a site, then find it has no power | starts from the power, builds the datacenter, rents the computing | Chase Lochmiller, Cully Cavness | 3.9 billion Series F, first closing | over 1,800 | 2018 | Denver | over 6 GW contracted, 1 GW running, both datacenter capacity |

Crusoe is a customer as much as a startup. It has contracted for 29 GE Vernova turbines of nearly 1 GW [S282], 438 MW of Bergen engines [S192] and 13 PROENERGY sets of 50 MW [S217], reserved Form's batteries [S222], runs on Redwood's [S13] and means to try Aalo's reactor [S150]. Whoever backs one of its suppliers has backed Crusoe too.

**Startups with three of the seven facts.** Amperesand makes solid-state transformers and has raised over USD 100 million [S312, S339]; ON.energy makes battery backup and has 5 GW announced with Crusoe [S157, S346]; TAR plans solar and battery plants off the grid and names one pilot [S126]; Camus Energy sells utilities software for flexible connections [S19, S368]; Splight sells software that lets existing lines carry more [S304, S305].

## 7. The makers are booked for years, and Williams and Solaris have sold several times what they run

### 7.1 A place in line has become a product

**Who sells the machines, and how far ahead they are sold**

| Maker | What is sold | Terms or price told | Source |
|---|---|---|---|
| GE Vernova | 122 GW of gas turbines under contract: 64 ordered, 58 in reserved slots | expects 2026 orders to be about 50 percent dearer a kilowatt than 2025's, part of it a richer mix of small turbines; about 20 percent paid six years ahead; sold out through 2032 by the end of 2027, by its own account | S71, S72, S30 |
| Caterpillar | power generation sales of USD 3,421 million in the third quarter, up 30 percent | price rises capped at 8 percent a year in one contract | S70, S231 |
| Baker Hughes | 1,100 MW for a US technology company; 1,300 MW for Dynamis; about 1,000 MW for Kodiak | delivery to Kodiak by 2030 | S74, S152, S171 |
| Wärtsilä | over 3 GW for US datacenters in seven orders | 412 MW in Ohio due in early 2028 | S107, S218 |
| INNIO | 1.72 GW for one unnamed US campus developer; 1,500 MW for VoltaGrid | VoltaGrid's by 2028 | S83, S239 |
| Bloom Energy | revenue of USD 1,235.8 million in the third quarter, up 138.1 percent | two customers were 43 and 26 percent of it; factory to reach 2 GW a year | S79, S80, S241 |
| ERock | 1,104 MW installed for all customers; backlog of USD 1.6 billion | factory to reach 2.1 GW a year in 2028 | S46 |

About 80 percent of GE Vernova's 100 or so customers are the traditional kind [S72], a count of customers and not of gigawatts. The line itself is traded. Solaris paid USD 66.9 million to Colusa Power for its place, before the turbines [S59]. It can also be regretted: SoftBank's loss is 39 percent of the USD 9.48 billion its unit had paid for equipment [a] [S53]. SoftBank's report names no maker; the Wall Street Journal reported in November 2026 that it had reserved turbines from GE Vernova, which says its own SoftBank contract, just under 8 GW, is moving ahead [S30].

### 7.2 Four states of a megawatt, side by side and never added

**The same firms' megawatts, by state, at the latest date each gives in 2026 (MW)**

| Firm | Announced or optioned | Contracted or ordered | Being built | Running | Source |
|---|---|---|---|---|---|
| Bloom Energy | Oracle's Jupiter campus in New Mexico, up to 2,450; Oracle, up to 2,800; NTT DATA, 900 worldwide; these may overlap | Cheyenne, 702; Nebius, 328 | Hilliard, 72.9 | first Nebius units in New Jersey | S212, S219, S60, S98, S202, S37, S203 |
| ERock | - | Bryant Ranch, 486; Anthropic, 470 | McCloud, 366 | 1,104 installed, all customers | S29, S138, S46 |
| Fermi America | about 17,000 "if customers sign"; a letter of intent for 600 of powered land, with USD 200 million prepaid | its lease with TensorWave ended | 300, by EIA's list | - | S309, S47, S52, T4 |
| FuelCell Energy | up to 380 | 30 | - | 8.75 delivered | S125, S182 |
| ProPetro | 2,600 of machines, options included | 510 | - | one datacenter site | S211, S73 |
| Solaris | 3,600 | 3,200 | - | 820 earning, on average, third quarter | S38, S296 |
| Williams | over 5,000 in all | first five plants, 2,588; Argo, 2,500 | Socrates North | Socrates South, 200 | S34, S65, S285 |

Read along a row, not down a column. Solaris earned on 26 percent of what it has under long contract [a], and on 14 percent less than a quarter before, because it handed back rented machines as planned [S296]. Fermi has air permits for 6 GW [S48]; EIA lists 11,679 MW of its gas units, 300 MW of them under construction [a] [T4]. The TensorWave lease ended on 10 November 2026 [S47]. A permit is the cheapest megawatt there is. *Drawn from* `aipower_2026_states.csv`.

### 7.3 Eight buyers stand behind these plants; Meta, Microsoft and SpaceX have some of it running

| Buyer | On-site power tied to it | State | Source |
|---|---|---|---|
| Amazon | 72.9 MW of fuel cells at Hilliard, Ohio; first call on X-energy's reactors, with no duty to buy | being built; option | S37, S50 |
| Anthropic | 470 MW of ERock generators | ordered; no site named | S138 |
| Google | 702 MW of fuel cells at Cheyenne, inside a plan of 2,700 MW, 590 of it through the grid | contracted | S98, S127 |
| Meta | Socrates South, 200 MW; McCloud, 366; Socrates the Younger, 340 planned, 250 of it approved gas | runs; being built; approved | S285, S65, S32, S181 |
| Microsoft | Kilby, 2,670 MW; a 900 MW plant at Abilene; Nebius' New Jersey computing, on Bloom's cells | contracted; site work begun; first units run | S139, S220, S203 |
| OpenAI | its 1,200 MW Texas campus is to get new generation from SB Energy | planned | S255, S256 |
| Oracle | Jupiter, up to 2,450 MW; 2,300 MW from VoltaGrid | announced; air permit pending for Jupiter | S212, S278, S5 |
| SpaceX | COLOSSUS I and II, brought online almost entirely on its own plant; USD 2,000 million more of turbines agreed | runs, with the grid beside it | S188 |

Speed has a legal bill. The plaintiffs suing SpaceX's xAI count at least 27 turbines put in at Southaven, Mississippi, without a permit, and a federal court refused in October to dismiss the case [S68]; by their latest brief there were 59 in late September [S69]. The state had issued a permit in March [S229], which Mississippi Today reported as upheld in November 2026.

## 8. Lawmakers are clearing the path for on-site power, and sending the bill for the grid to those who stay on it

**The measures that bear on on-site power**

| Date | Measure | What it does to on-site power | Where it stands | Source |
|---|---|---|---|---|
| 3 December 2026 | Public Law 119-155, section 2107 | datacenters pay a share of the added cost of the grid that serves them; a state may make service depend on their building, buying or contracting new generation equal to their demand; loads that can be cut pay less | FERC has 90 days to propose a rule, a year more to finish it | S12, S33 |
| 17 December 2026 | FERC on load beside a power plant, in PJM's territory only | upholds new grid services for loads that limit their draw | rates still to be set | S12, S263 |
| 8 October 2026 | Texas rule for loads of 75 MW or more | USD 50,000 a megawatt of security, co-located loads included | in force; standard contract pending | S104, S6 |
| 13 November 2026 | Texas environmental permits | ends a pause on permits for datacenters and their plants | normal review resumed; first permit on 16 November | S93, S94 |
| May 2026 | Texas commission on co-location | lets a 760 MW datacenter sit beside a 1,099 MW plant, if it can hand the output back within 30 minutes | approved | S210 |
| 14 August 2025 | Ohio House Bill 15 | lets a third party own a plant beside the customer and sell to it | in force | S280 |
| read 14 November 2026 | Ohio House Bill 646 | new datacenters above 250 MW would have to supply themselves | only in a Senate committee's version of the bill | T9 |
| 7 May 2025 | Utah Senate Bill 132 | private plants, apart from the utility, for loads of 100 MW or more | first contract, for Williams' Aquila, awaits an order | S286, S225, S244 |
| 2026 | Virginia demand flexibility law | quicker connection possible for loads that bend; carbon-emitting plants do not count | utilities file by 15 January 2027 | T9 |
| 15 January 2026 | EPA standards for turbines | an easier class for turbines that stay up to 24 months | in force; being reconsidered in part | S252, S253 |
| 2026 | EPA on what counts as building | would let work on harmless parts start before the air permit | proposed | S206, S207 |
| after 31 December 2025 | Tax credit 48E for fuel cells | 30 percent of the investment | in the tax code | S284 |
| 1 October 2026 | Tennessee Valley Authority charge | about USD 1.5 million for each megawatt asked for above 5 MW | in force | S45 |

The last row is the one to put beside section 3. The Tennessee Valley Authority charges a new datacenter about USD 1.5 million for each megawatt it asks for, toward the grid's added plants, and may revise the rate for later ones [S45]. Read as paid once, the charge for joining the grid there is about the price of a bare gas plant (section 3.1), before a kilowatt-hour is bought from either.

## 9. The case for rests on the length of the wait; the case against rests on the calendar

**What a backer would have to believe, and when each belief can be checked**

| Belief | The figure here | What would show it wrong | Known by |
|---|---|---|---|
| *For* | | | |
| The grid stays two years away or more | Oncor's past median was 687 days, under two years [T5]; a Texas load to be studied sees no grid project recommended before April 2028 [S11] | ERCOT's study lets most of the 107,296 MW connect as the grid stands [S11] | 8 October 2027 |
| Buyers want more power than machines exist | 122 GW under contract at GE Vernova [S71] | slots resold below cost, or a second loss like SoftBank's [S53] | end of 2027, when it expects to be sold out through 2032 |
| Large plants can come on time | 200 MW in under 14 months from approval, the contract's own time not counted [S285, S65] | Bryant Ranch misses its first date [S35] | fourth quarter of 2027 |
| Contracts outlive the wait | terms of 6 to 20 years, bridges apart (section 3.4) | a buyer pays to leave | from 2028, as terms begin |
| The law will favor loads that bring power | states may ask for it [S33] | FERC's rule gives them nothing | the proposal, early March 2027; the rule, up to a year later |
| *Against* | | | |
| The line is partly air | 18 projects disqualified by audit and 406 left outside the study [S21, S11] | most loads post their security and commit | 7 December 2027 |
| On-site plants slip as the grid does | two Williams plants and Nebius' cells, each later than first told [S279, S65, S203] | Socrates North and Bryant Ranch start on time | end of 2026; fourth quarter of 2027 |
| Announced plants will not be built | Fermi: 17,000 MW in view, no tenant signed [S309, S47] | a lease of 200 MW, which its landlord requires by the end of the year | 31 December 2026 |
| Fuel cells cost too much and come late | USD 5.7 million a megawatt; two dates for one plant [S98, T4] | Cheyenne runs in 2027 | end of February 2027, then end of 2028 |
| Reactors miss the window | 100 kW of heat so far [S174] | Aalo's 10 MW unit makes power [S175] | end of March 2027 |
| Neighbors and courts slow the engines | the Southaven suit [S68]; Jupiter's permit pending [S5] | both decided for the plants | Jupiter's next conference is on 5 January 2027 [S64] |

**Where value would collect: an argument.** Three hands could hold the value. *The makers* have it now: they expect prices up about half in a year, part of it the mix, and take cash years ahead [S72, S30]. That lasts until factories catch up: Bloom means to double its output by the end of 2026, and ERock to add 900 MW a year by 2028 [S241, S46]. *The owners of plants* hold it if contracts outlive the wait: Williams builds at about five times yearly earnings [S279], while Kodiak bought a running fleet at 7.4 times [S245]. That gap is the reward for building, and it closes if money keeps coming at the 6.35 percent Williams' partners accept [S165]. *The finders* sell software against the same wait at almost no capital, and lose their market on the day the wait ends. The case against all three is the tenant's: a bare plant is a fifth to a third of the building's cost (section 3.2), so a tenant can pay well for speed once, and bargains hard at renewal. A plant with pipelines asks it to pay far more.

The startups have the least room. A firm that sells speed must grow into one that sells power before the grid arrives, and power is the older, thinner business.

## 10. The answers have dates, from 28 December 2026 to the end of 2028

**Open questions, and the date each may close**

| Open question | Date |
|---|---|
| Whether ZincFive's merger, and its new cash, goes through [S28] | 28 December 2026 |
| Whether Fermi signs a first tenant, or its landlord may end the lease [S47] | 31 December 2026 |
| Whether Socrates North starts on time and Williams runs all 556 MW [S65] | end of 2026 |
| What FERC proposes to charge datacenters for the grid; its final rule may take a year more [S33] | early March 2027 |
| Which of EIA's and AEP's dates holds for Cheyenne [T4, S98] | February 2027 |
| Whether GW Ranch makes power, and for whom; its page has yet to name a customer [S250] | first quarter of 2027 |
| Who wins the Texas complaints about places in the study [S11] | 31 March 2027 |
| Whether Boom's first turbine reaches a customer [S82] | mid-2027 |
| How much of the 107,296 MW Texas can connect, how much commits, and which lines are to be built for it [S11] | 8 October 2027, 7 December 2027, April 2028 |
| Whether Kilby and Argo make first power [S176, S34] | 2028 |

Four gaps have no date. Who buys the gas under Nebius' contract is left open [S202], and with it the full price of that power. The price in Williams' Utah contract is blacked out [S243]. SpaceX gives a sum for its turbines without their megawatts [S188]. And at the first COLOSSUS site, which buys from the grid when it can [S188], the hours its own plant still runs are left untold.

**What this report leaves out.** Large reactors, but for TerraPower as a yardstick; Oklo and Deep Fission, both listed; X-energy, but for Amazon's option; Antares, which raised two large rounds in the year and names military customers only [S20, S153]; Branch Energy, whose batteries stand at shops and hotels [S120]; Joule Capital Partners' Utah campus [S293]; hydrogen fuel cells and their makers; diesel. It gives no figure of the grid operators outside Texas and California, whose data terms are narrower. A startup is here only if its pages could be found and give enough; that favors those that publish.

**What is told from the press.** Five turns stand here on the word of a newspaper or a trade site, each with its month and without its figures, because no primary page confirms them. The fifth is Kilby's: energynewsbeat, citing the Houston Chronicle, reported in December 2026 that Texas had approved Kilby's air permits, which stood on the state agency's agenda for 16 December [S18].

**The questions a partner must settle**

1. How many months away is the grid at this site, by whose word, and since what date does that clock run?
2. Is the machine in hand, ordered, or reserved, and what does it cost to walk away?
3. Who pays when gas doubles in a January?
4. When the grid arrives, who owns a plant that still has ten years to earn, and who has to buy its power?
5. Which of the megawatts on the slide are running?

**And two for the lab that must buy the power**

6. If the plant is late, or the grid is early, who pays, and for how many years (section 3.4)?
7. When the grid comes, may the units turn to backup or move to the next site, and who decides?

## Annex. Twenty-nine investors stand in two of these companies

**Investors in two of the companies here, with round and date where first named**

| Investor | Which | Source |
|---|---|---|
| Activate Capital; Ribbit Capital; StepStone | Antora C; Crusoe E | S151, S374 |
| Altimeter Capital | Boom B, December 2025; Crusoe E | S270, S374 |
| Andreessen Horowitz | Heron B; Radiant B | S121, S376 |
| ARK | Boom B; Radiant D | S270, S264 |
| Atreides Management | Crusoe F; Valar B | S117, S147 |
| Bessemer | Boom B; Verse B | S270, S306 |
| Blackstone funds | Lancium; VoltaGrid, signed May 2026 | S131, S205 |
| Capricorn | Form F; Redwood E, January 2026 | S314, S248 |
| Chevron and its venture arm | Mainspring, round not told; Radiant C and D | S289, S376, S264 |
| Coatue | Form F; Verse B | S314, S306 |
| Eclipse | Antora C; Peak, seed and B, November 2026 | S151, S379, S39 |
| Founders Fund | Crusoe D and F; Radiant D | S380, S117, S264 |
| GE Vernova | Emerald A; Form F | S130, S314 |
| Google and its venture arm | Redwood E; Verse B | S248, S306 |
| Marunouchi Innovation Partners | Emerald A; Mainspring F | S130, S288 |
| NGP | Cloverleaf, 2024; Form F | S132, S314 |
| Radical Ventures | Crusoe F; Emerald A | S117, S130 |
| RWE | Emerald A; Reverion B, December 2026 | S130, S9 |
| Siemens | Emerald A; Skeleton, October 2026 | S130, S97 |
| Spark Capital | Crusoe E; TAR A, September 2026 | S374, S126 |
| Tishman Speyer | Aalo B; Peak A, July 2024 | S375, S379 |
| TPG | Crusoe F; Form F | S117, S314 |
| Upper90 | Crusoe E; Giga, December 2026 | S374, S24 |
| VamosVentures | Aalo B; Form F | S375, S314 |
| Westly Group | Antora C; Giga, December 2026 | S151, S24 |
| Xora | GridCARE A; Peak A and B | S201, S383, S39 |
| Y Combinator | Boom B; Paces A | S270, S308 |

## References

- T1. ERW table `ercot_large_load_status`: ERCOT, large load approved to energize and observed peaks, by report, May 2025 to November 2026; retrieved 11 December 2026. https://www.ercot.com/committees/tac/llwg
- T2. ERW table `interconnection_phases_annual`: Lawrence Berkeley National Laboratory and GridTracker, Queued Up, 2026 edition, months by phase and year; Texas and California counted by the ERW; retrieved 21 December 2026. https://eta-publications.lbl.gov/publications/queued-2026-edition-characteristics
- T3. ERW table `eia860m_operating_generators`: EIA-860M, inventory of operating generators as of November 2026; retrieved 23 December 2026. https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx
- T4. ERW table `eia860m_planned_generators`: EIA-860M, inventory of planned generators as of November 2026; retrieved 23 December 2026. https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx
- T5. ERW table `large_load_public`: waits stated for large loads in public documents, one row a statement; retrieved 14 October 2026. https://github.com/SamuelEnrique/erw/blob/main/docs/methods/large_load_public.md. The documents used: Oncor, Texas Docket 58306, item 210, page 64, https://interchange.puc.texas.gov/Documents/58306_210_1533872.PDF; ERCOT, Texas Project 55999, item 121, page 8, https://interchange.puc.texas.gov/Documents/55999_121_1495046.PDF; Omaha Public Power District, Nebraska 2026 Load and Capability Report, page 93, https://powerreview.nebraska.gov/sites/default/files/doc/2026%20Load%20and%20Capability%20Report.pdf; Dominion Energy Virginia, PUR-2026-00011, exhibit 5, page 18, https://www.scc.virginia.gov/docketsearch/DOCS/8c2x01!.PDF; California Energy Commission, Data Center Methodology Memo, page 8, https://www.energy.ca.gov/sites/default/files/2026-04/Data_Center_Methodology_Memo_ada.pdf; National Grid, New York Case 26-E-0045, page 25, https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BC0F2229E-0000-CB4A-ACB1-7638211C6B93%7D; Google, PUR-2025-00058, brief, page 5, https://www.scc.virginia.gov/docketsearch/DOCS/88yl01!.PDF
- T6. ERW table `eia_retail_electricity_prices`: EIA, Electric Power Monthly, average retail price of electricity to industry, by state and month; retrieved 23 December 2026. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a
- T7. ERW table `eia_gas_prices_state_monthly`: EIA, Natural Gas Monthly, price of natural gas sold to electric power consumers, Texas; retrieved 21 October 2026. https://www.eia.gov/naturalgas/monthly/
- T8. ERW table `eia_gas_heat_content_monthly`: EIA, Natural Gas Monthly, heat content of natural gas delivered to consumers, Texas; retrieved 22 December 2026. https://api.eia.gov/v2/natural-gas/cons/heat/
- T9. ERW table `state_large_load_laws`: state laws and bills on large loads, one row a measure; retrieved 28 November 2026. Ohio Sub. H.B. 646, committee version, https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb646/06_RCS/pdf/; Code of Virginia 56-596.7, https://law.lis.virginia.gov/vacode/title56/chapter23/section56-596.7/
- S5. New Mexico Environment Department: Notice of No Administrative Record Supplement as of December 21, 2026, AQB 26-57. https://www.env.nm.gov/opf/wp-content/uploads/sites/13/2026/07/2026-12-21-AQB-26-57-NMEDs-Ntc-of-No-Supp-to-AR-filed.pdf
- S6. ERCOT: Market Notice M-E121826-01. https://www.ercot.com/services/comm/mkt_notices/M-E121826-01
- S8. Valar Atomics: cleared for unrestricted operations. https://www.valaratomics.com/docs/Valar-Atomics-Cleared-for-Unrestricted-Operations-Now-Powering-a-Large-Language-Model
- S9. Reverion completes its Series B: Aviva Investors, RWE Generation and De Hoge Dennen come on board. https://reverion.com/en/reverion-completes-second-closing-of-its-series-b-aviva-investors-rwe-generation-and-de-hoge-dennen-come-on-board/
- S10. Duquesne Light Company and ThinkLabs are screening interconnection requests in minutes, not hours. https://thinklabs.ai/news/duquesne-light-company-and-thinklabs-interconnection-screening
- S11. ERCOT: Batch Zero Verification Results and Study Schedule, PUC Open Meeting. https://www.ercot.com/files/docs/2026/12/17/ERCOT_Batch_Zero_Verification_PUC_OM_2026-12-17.pdf
- S12. Federal Energy Regulatory Commission: order on rehearing, 197 FERC 61,193, Docket EL25-49-003, 17 December 2026. https://www.ferc.gov/sites/default/files/2026-12/EL25-49-003.pdf
- S13. Redwood Materials: its technology at work for Crusoe. https://www.redwoodmaterials.com/news/redwood-technology-is-the-unlock-for-the-future-of-energy/
- S16. U.S. Department of Energy: Office of Nuclear Energy celebrates Radiant microreactor achieving criticality. https://www.energy.gov/ne/articles/department-energys-office-nuclear-energy-celebrates-radiant-microreactor-achieving
- S17. Radiant: its full-power test begins with criticality. https://www.radiantnuclear.com/news/radiant-starts-full-power-test-with-criticality
- S18. Texas Commission on Environmental Quality: commissioners' agenda, 16 December 2026, item 3, Docket 2026-1292-AIR. https://www.tceq.texas.gov/downloads/agency/decisions/agendas/2026/261216.pdf
- S19. Camus Energy and PPL Corporation Expand Partnership. https://www.camus.energy/press-releases/camus-energy-and-ppl-corporation-expand-partnership-to-support-growing-electricity-demand
- S20. Antares Announces $465M Series D at $4B Valuation to Power the Endless Frontier. https://www.antaresindustries.com/updates/series-d
- S21. Batch Zero Eligibility Verification and Audit Report, 10 December 2026. https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf
- S24. Giga Energy Raises $465M. https://www.gigaenergy.com/news/giga-energy-raises-465m
- S25. Blue Energy: awarded USD 110 million by Texas. https://www.blueenergy.co/news/blue-energy-awarded-110-million-to-build-texas-first-new-nuclear-power-plant-in-40-years
- S26. Deployable Energy selected for Texas Advanced Nuclear Energy grant. https://www.deployable.energy/blog/post/deployable-energy-selected-for-7-87-million-texas-advanced-nuclear-energy-grant
- S27. Spark I Acquisition Corporation, proxy statement and prospectus. https://www.sec.gov/Archives/edgar/data/1884046/000110465926135580/tm2617742-32_424b3.htm
- S28. Spark I Acquisition Corporation, Form 8-K. https://www.sec.gov/Archives/edgar/data/1884046/000110465926139308/tm2632301d1_8k.htm
- S29. ERock Announces 486 MW Agreement to Supply Onsite Power for West Texas AI Data Center Campus. https://erock.com/newsroom/erock-announces-486-mw-agreement-to-supply-onsite-power-for-west-texas-ai-data-center-campus/
- S30. Goldman Sachs Industrials and Materials Conference, GE Vernova transcript. https://www.gevernova.com/sites/default/files/goldman-sachs-industrials-and-materials-conference-2026-ge-vernova-transcript.pdf
- S32. Texas Regulators Approve El Paso Electric's McCloud Generation Facility. https://www.epelectric.com/news/texas-regulators-approve-el-paso-electrics-mccloud-generation-facility
- S33. Congress: H.R. 2347, enrolled (Public Law 119-155), section 2107. https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm
- S34. Williams Expands Power Platform with 2.5-Gigawatt Project. https://www.williams.com/2026/12/02/williams-expands-power-platform-with-2-5-gigawatt-project-2/
- S35. Vistra, Diamondback and Helix: joint venture for Bryant Ranch, 2 December 2026. https://investor.vistracorp.com/news-events/news-releases/detail/347/vistra-diamondback-energy-and-helix-digital-infrastructure-announce-partnership-and-multi-technology-power-agreement-for-a-data-center-campus-in-west-texas
- S37. AEP Ohio: Scioto Darby Creek Road Fuel Cell System Project. https://www.aepohio.com/community/projects/scioto-darby-creek/
- S38. Solaris Energy Infrastructure investor presentation, November 2026. https://ir.solaris-energy.com/~/media/Files/S/Solaris-IR/reports-and-presentations/sei-investor-presentation-november-30-2026.pdf
- S39. Peak Energy Expands Series B Total Financing to $157 Million. https://peakenergy.com/news/latest/peak-energy-expands-series-b-total-financing-to-157-million
- S40. Applied Digital release, 23 November 2026 (Form 8-K, exhibit 99.1). https://www.sec.gov/Archives/edgar/data/1144879/000149315226054002/ex99-1.htm
- S43. Giga Energy: company fact page, updated November 2026. https://www.gigaenergy.com/about
- S45. Tennessee Valley Authority, Form 10-K for the year ended 30 September 2026. https://www.sec.gov/Archives/edgar/data/1376986/000137698626000041/tve-20260930.htm
- S46. ERock, Inc., Form 8-K exhibit 99.1: ERock Reports Third Quarter 2026 Results. https://www.sec.gov/Archives/edgar/data/2110029/000119312526456998/eroc-ex99_1.htm
- S47. Fermi Inc. Form 10-Q for the quarter to 30 September 2026. https://www.sec.gov/Archives/edgar/data/2071778/000207177826000058/frmi-20260930.htm
- S48. Fermi Inc. investor presentation, 12 November 2026. https://www.sec.gov/Archives/edgar/data/2071778/000121390026118351/ea031197701ex99-2.htm
- S50. X-energy 10-Q for the quarter ended 30 September 2026. https://www.sec.gov/Archives/edgar/data/2088896/000119312526456659/xe-20260930.htm
- S52. Fermi Inc.: Form 8-K, customer prepayment funded. https://www.sec.gov/Archives/edgar/data/2071778/000121390026122877/ea0313210-8k_fermi.htm
- S53. SoftBank Group Corp. Consolidated Financial Report for the six-month period ended September 30, 2026. https://group.softbank/media/Project/sbg/sbg/pdf/ir/financials/financial_reports/financial-report_q2fy2026_01_en.pdf
- S54. CoreWeave third quarter 2026 release (Form 8-K, exhibit 99.1). https://www.sec.gov/Archives/edgar/data/1769628/000176962826000461/coreweave3q26earningspress.htm
- S55. Kodiak Gas Services Reports Third Quarter 2026 Financial Results. https://www.sec.gov/Archives/edgar/data/1767042/000176704226000076/kgsq32026earningsrelease.htm
- S59. Solaris Energy Infrastructure Form 10-Q for the third quarter of 2026. https://www.sec.gov/Archives/edgar/data/1697500/000162828026071604/sei-20260930.htm
- S60. NTT DATA Announces Agreement with Bloom Energy for 900 MW of Onsite Power Generation. https://www.nttdata.com/en-us/news/2026/ntt-data-announces-agreement-with-bloom-energy
- S64. New Mexico Environment Department: notice of the third status conference, AQB 26-57. https://www.env.nm.gov/opf/wp-content/uploads/sites/13/2026/07/2026-12-11-AQB-26-57-Ntc-of-3rd-Status-Conf-filed.pdf
- S65. SEC filing by Williams: Williams Form 10-Q for the third quarter of 2026. https://www.sec.gov/Archives/edgar/data/107263/000010726326000036/wmb-20260930.htm
- S66. Cipher Digital business update, 2 November 2026 (Form 8-K exhibit). https://www.sec.gov/Archives/edgar/data/1819989/000181998926000047/cipherdigital_businessup.htm
- S68. Federal court, Northern District of Mississippi: opinion and order, No. 3:26-cv-00074, as hosted by Earthjustice. https://earthjustice.org/document/xai-denied-motion-to-dismiss-pollution-case
- S69. NAACP's brief, as hosted by Earthjustice: Plaintiffs' brief against an interlocutory appeal, 25 November 2026, NAACP v. X.AI Corp. https://earthjustice.org/document/naacp-opposition-brief-to-xais-motion-for-interlocutory-appeal-and-stay-pending-appeal
- S70. Caterpillar third quarter 2026 results. https://www.sec.gov/Archives/edgar/data/18230/000001823026000052/ex991toformcat3q2026earnin.htm
- S71. GE Vernova third quarter 2026 results. https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm
- S72. GE Vernova third quarter 2026 results call, transcript. https://www.gevernova.com/sites/default/files/gev_webcast_transcript_10282026.pdf
- S73. ProPetro third quarter 2026 earnings call, prepared remarks. https://www.sec.gov/Archives/edgar/data/1680247/000168024726000122/exhibit993-3q26earningsc.htm
- S74. Baker Hughes third quarter 2026 results. https://www.sec.gov/Archives/edgar/data/1701605/000170160526000033/earningsreleaseex991093020.htm
- S75. Critical Loop Debuts CLB-5100 Power System with 25 MW SRG COMMERCIAL Deployment. https://www.criticalloop.com/news/blog/critical-loop-debuts-clb-5100-power-system-with-25-mw-srg-commercial-deployment
- S76. NVIDIA, Form 10-Q: NVIDIA Form 10-Q for the quarter ended 25 October 2026. https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm
- S77. Atlas Energy Solutions Form 8-K, October 2026. https://www.sec.gov/Archives/edgar/data/1984060/000110465926117979/tm2628081d1_8k.htm
- S79. Bloom Energy Reports Record Third Quarter 2026 Financial Results. https://www.sec.gov/Archives/edgar/data/1664703/000162828026066890/ex991_q326financialresults.htm
- S80. Bloom Energy: Form 10-Q for the third quarter of 2026. https://www.sec.gov/Archives/edgar/data/1664703/000162828026066931/be-20260930.htm
- S81. Neuberger Specialty Finance and Crusoe Announce $700 Million Facility. https://www.crusoe.ai/resources/newsroom/neuberger-and-crusoe-announce-700-million-facility
- S82. Boom Supersonic Completes First Turbine Core, Unveils 2GW Superpower Superfactory, Launches World's Most Advanced All-Digital Casting Platform. https://boomsupersonic.com/press-release/superpower-superfactory
- S83. Follow-on order brings orders from INNIO data center customer to 1.72 GW. https://www.innio.com/en/news-media/press-releases/innio-secures-620-mw-data-center-follow-on-order/
- S84. SEC filing by Liberty Energy: Liberty Energy Form 10-Q for the third quarter of 2026. https://www.sec.gov/Archives/edgar/data/1694028/000169402826000062/lbrt-20260930.htm
- S86. Emerald AI Integrates with NVIDIA DSX and Demonstrates Power-Flexible AI Computing in Iceland. https://www.emerald.ai/blog/emeraldai-nvidia-nscale-demonstrate-grid-responsive-ai-demo-iceland
- S87. Vantage and Heron Power Electronics Announce Gigawatt-Scale 800 VDC Agreement. https://heronpower.com/news-stories/vantage-and-heron-power-electronics-announce-gigawatt-scale-agreement
- S89. U.S. Nuclear Regulatory Commission: Last Energy, Inc., Caldwell Site, Caldwell County, Texas. https://www.nrc.gov/licensing-applications/new-reactor-licensing/advanced-reactors/who-were-working-with/advanced-reactor-app-proj/last-energy-inc-caldwell-site-caldwell-county-texas
- S93. Texas Commission on Environmental Quality: response to the governor's data center directive. https://www.tceq.texas.gov/downloads/response/tceq-response-gov-abbott-dc-directive.pdf
- S94. Gibson, Dunn & Crutcher: Texas data center dates after the 2026 elections, quoting the agency. https://www.gibsondunn.com/texas-data-center-critical-dates-and-procedures-following-the-2026-elections/
- S97. Skeleton Technologies secures strategic investment led by Siemens. https://www.skeletontech.com/news/skeleton-technologies-secures-strategic-investment-led-by-siemens-to-expand-us-manufacturing
- S98. American Electric Power: AEP Advances Innovative Energy Solution for Google with 702MW of Bloom Fuel Cells. https://www.aep.com/news/stories/view/12314/
- S99. American Electric Power: December 2026 investor handout. https://docs.aep.com/docs/investors/eventspresentationsandwebcasts/December_2026_Investor_Handout.pdf
- S101. Mainspring Energy Signs Landmark 1.6 GW Agreement with AEP for Reliable, Affordable Power Capacity. https://www.mainspringenergy.com/news/mainspring-energy-signs-landmark-1-6-gw-agreement-with-aep-for-reliable-affordable-power-capacity
- S104. Texas Administrative Code, title 16, section 25.194: large load interconnection standards. https://ftp.puc.texas.gov/public/puct-info/agency/rulesnlaws/subrules/electric/25.194/25.194.pdf
- S107. Wärtsilä to supply 282 MW onsite power solution for a U.S. data center. https://www.wartsila.com/zaf/media/news/05-10-2026-wartsila-to-supply-282-mw-onsite-power-solution-for-a-u-s-data-center-as-ai-growth-intensifies-demand-for-reliable-power-3797450
- S110. Reverion Raises $175M Series B. https://reverion.com/en/reverion-raises-175m-series-b-to-scale-production-of-its-dispatchable-carbon-negative-power-plants-tenfold/
- S111. TerraFlow Energy and DG Matrix to Deploy First U.S. VRFB and Solid-State Transformer Architecture. https://www.dgmatrix.com/news-and-media/press-release/terraflow-energy-and-dg-matrix-to-deploy-first-u-s-vrfb-and-solid-state-transformer-architecture-to-power-live-high-performance-compute/1235
- S112. Solaris Energy Infrastructure, information for note investors, September 2026. https://www.sec.gov/Archives/edgar/data/1697500/000119312526397255/d182097dex991.htm
- S113. Kodiak Gas Services Announces Power Supply Agreement with West Texas Data Center. https://ir.kodiakgas.com/news-events/press-releases/detail/86/kodiak-gas-services-announces-power-supply-agreement-with
- S114. 5 Companies Using NVIDIA AI for Clean Energy. https://blogs.nvidia.com/blog/clean-energy-nvidia-ai/
- S115. Kairos Power and Samsung C&T Agree to Pursue Strategic Investment and Collaboration for KP-FHR Deployment. https://www.kairospower.com/updates/kairos-power-and-samsung-c-t-agree-to-pursue-strategic-investment-and-collaboration-for-kp-fhr-deployment
- S116. Atlas Energy Solutions Form 8-K, September 2026. https://www.sec.gov/Archives/edgar/data/1984060/000119312526401172/aesi-20260918.htm
- S117. Crusoe Raises $3.9 Billion Series F for its Vertically-Integrated AI Infrastructure Platform. https://www.crusoe.ai/resources/newsroom/crusoe-announces-series-f-funding
- S120. Clean Energy Ventures: Branch Energy Raises $33M to Deliver AI Power in Weeks, Not Years. https://cleanenergyventures.com/news/branch-energy-raises-33m-to-deliver-ai-power-in-weeks-not-years
- S121. Heron Power Secures $60 Million Credit Facility. https://heronpower.com/news-stories/heron-power-secures-60-million-credit-facility-and-adds-ex-tesla-cfo-zach-kirkhorn-to-its-board
- S125. FuelCell Energy: Form 10-K, fiscal year 2026. https://www.sec.gov/Archives/edgar/data/886128/000110465926138447/fcel-20261031x10k.htm
- S126. TAR home page. https://www.tar.com/
- S127. Black Hills 10-Q for the quarter ended 30 September 2026. https://www.sec.gov/Archives/edgar/data/1130464/000119312526449130/bkh-20260930.htm
- S128. Teragen Energy Raises Oversubscribed $6M Pre-Seed Round. https://www.energycapitalventures.com/post/teragen-energy-raises-oversubscribed-6m-pre-seed-round-to-power-todays-frontier-industries
- S130. Emerald AI Raises $150M Series A at $1.05B Valuation. https://www.emerald.ai/blog/emerald-ai-raises-150-million-series-a
- S131. Lancium Announces Partnership with NVIDIA. https://lancium.com/2026/08/24/lancium-announces-partnership-with-nvidia-to-advance-gigawatt-scale-ai-factory-development-across-its-15-gw-portfolio/
- S132. Cloverleaf Infrastructure Forms Strategic Partnership with NVIDIA. https://www.cloverleafinfra.com/newsroom/cloverleaf-infrastructure-forms-strategic-partnership-with-nvidia-to-accelerate-data-center-infrastructure-development
- S133. NVIDIA Guarantees SB Energy's PORTS-Pike Technology Campus in Ohio to Exclusively Host NVIDIA AI Compute. https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Guarantees-SB-Energys-PORTS-Pike-Technology-Campus-in-Ohio-to-Exclusively-Host-NVIDIA-AI-Compute/default.aspx
- S134. SB Energy: Form S-1/A, draft prospectus of 19 November 2026. https://www.sec.gov/Archives/edgar/data/2133037/000162828026075026/sbenergy-sx1a3.htm
- S136. Blue Energy: accepted into the Institute of Nuclear Power Operations, December 2026. https://www.blueenergy.co/news/blue-energy-becomes-first-gas-to-nuclear-platform-accepted-into-institute-of-nuclear-power-operations
- S137. Form Energy, portfolio page of its investor Engine Ventures. https://engineventures.com/companies/form-energy
- S138. ERock, Inc., Form 8-K exhibit 99.1: ERock Reports Second Quarter 2026 Results. https://www.sec.gov/Archives/edgar/data/2110029/000119312526344714/eroc-ex99_1.htm
- S139. Chevron Form 10-Q for the second quarter of 2026. https://www.sec.gov/Archives/edgar/data/93410/000009341026000167/cvx-20260630.htm
- S140. Deployable Energy Welcomes Strategic Investment and Commercialization Collaboration with Solaris Energy Infrastructure. https://www.deployable.energy/blog/post/deployable-energy-welcomes-strategic-investment-and-commercialization-collaboration-with-solaris-ene
- S147. Valar Atomics: Announcing our $1B Series B led by Sequoia. https://www.valaratomics.com/docs/Announcing-our-1B-Series-B-Led-By-Sequoia
- S150. Crusoe and Aalo Atomics form strategic partnership. https://www.aalo.com/post/crusoe-and-aalo-atomics-form-strategic-partnership
- S151. Antora Closes $550 Million in Series C Funding to Meet Surging Energy Demand and Reindustrialize America. https://www.antora.com/insights/series-c
- S152. Dynamis Power Solutions Awards Baker Hughes Major Power Generation Order. https://investors.bakerhughes.com/news/press-releases/news-details/2026/Dynamis-Power-Solutions-Awards-Baker-Hughes-Major-Power-Generation-Order-for-Data-Centers-Oil--Gas/default.aspx
- S153. Antares Raises $470M Series C to Deploy Nuclear Microreactors for Critical Missions. https://www.antaresindustries.com/updates/antares-raises-470m-series-c-to-deploy-nuclear-microreactors-for-critical-missions
- S155. Empery Digital Announces $20 Million Strategic Investment in Cardinal Data Power. https://www.sec.gov/Archives/edgar/data/1829794/000168316826005723/empery_ex9901.htm
- S157. Crusoe and ON.energy to Deploy 5 GW of AI UPS at Multiple Hyperscale Campuses. https://www.on.energy/press/crusoe-and-on-energy-to-deploy-5-gw-of-ai-upstm-at-multiple-hyperscale-campuses
- S159. Bloom Energy: Building AI Infrastructure Takes a Village. https://www.bloomenergy.com/blog/building-ai-infrastructure-takes-a-village/
- S161. Blue Energy Receives Strategic Investment from Constellation. https://www.blueenergy.co/news/blue-energy-receives-strategic-investment-from-constellation-to-accelerate-commercialization-of-novel-shipyard-manufacturing-and-project-financing-model-for-new-nuclear
- S164. Fermi Inc. Form 8-K, 15 July 2026. https://www.sec.gov/Archives/edgar/data/2071778/000121390026078366/ea0298074-8k_fermi.htm
- S165. Williams power joint venture slides, July 2026. https://www.sec.gov/Archives/edgar/data/107263/000119312526301533/d152507dex992.htm
- S170. Williams Announces $5.34 Billion Investment in Power Innovation Joint Venture from Blackstone. https://www.sec.gov/Archives/edgar/data/107263/000119312526301533/d152507dex991.htm
- S171. Kodiak Gas Services, Baker Hughes Announce Multi-Year Gas Turbine Order Agreement. https://ir.kodiakgas.com/news-events/press-releases/detail/82/kodiak-gas-services-baker-hughes-announce-multi-year-gas
- S174. U.S. Department of Energy (slides kept by the NRC): Department of Energy slides on the reactor pilot programme. https://www.nrc.gov/docs/ML2619/ML26198A212.pdf
- S175. Aalo Atomics: technology page, read 24 December 2026. https://www.aalo.com/technology
- S176. National Grid Ventures to invest $1.75 billion in Joulent. https://www.sec.gov/Archives/edgar/data/1004315/000165495426006411/a6288k.htm
- S177. National Grid plc: Form 6-K, half-year results to 30 September 2026. https://www.sec.gov/Archives/edgar/data/1004315/000165495426009528/a8672b.htm
- S179. TeraWulf third quarter 2026 release (Form 8-K, exhibit 99.1). https://www.sec.gov/Archives/edgar/data/1083301/000162828026071306/a_wulfearningsreleaseq32026.htm
- S181. Ohio Power Siting Board: OPSB authorizes construction of Licking County power plant. https://content.govdelivery.com/accounts/OHPUC/bulletins/41dd5f2
- S182. FuelCell Energy: fourth quarter and fiscal year 2026 results. https://www.sec.gov/Archives/edgar/data/886128/000110465926138076/fcel-ex99d1.htm
- S183. Norrsken VC: Smarter energy decisions: Why we've invested in Verse. https://www.norrsken.vc/news/verse
- S187. City of El Paso: opposes the proposed McCloud certificate. https://www.elpasotexas.gov/assets/Press-Releases/2026.06.18-NEWS-RELEASE_City-Opposes-Proposed-McCloud-Generation-CCN-Cites-Deficient-Analysis-and-Risks-to-Ratepayers.pdf
- S188. SpaceX prospectus, Form 424B4, 12 June 2026. https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm
- S189. ZincFive to Go Public via a Business Combination with Spark I. https://zincfive.com/news/zincfive-the-leader-in-nickel-zinc-immediate-power-solutions-for-data-centers-and-ai-infrastructure-to-go-public-via-a-business-combination-with-spark-i/
- S190. ERock prospectus, Form 424B4, 10 June 2026. https://www.sec.gov/Archives/edgar/data/2110029/000119312526265898/d12401d424b4.htm
- S191. Applied Digital Form 10-Q for the quarter ended 31 August 2026. https://www.sec.gov/Archives/edgar/data/1144879/000114487926000059/apld-20260831.htm
- S192. Crusoe Partners with Bergen Engines in ~750MW U.S. Power Agreement for AI Data Centers. https://www.crusoe.ai/resources/newsroom/bergen-engines-signs-approx-750mw-u-s-power-agreement-with-crusoe-for-ai-data-centers
- S194. Gigascale Capital: Backing Founders Rebuilding the Physical Economy. https://gigascale.com/insights/gigascale-fund-i-physical-economy/
- S201. Future Energy Ventures, an investor in GridCARE: FEV participates in GridCARE's $64M Series A. https://fev.vc/fev-participates-in-gridcares-64m-series-a-led-by-sutter-hill-ventures-and-john-doerr/
- S202. Nebius 6-K, first quarter 2026, fuel cell capacity agreement. https://www.sec.gov/Archives/edgar/data/1513845/000110465926064092/nbis-20260331xex99d2.htm
- S203. Nebius: letter to shareholders, third quarter 2026. https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-2.htm
- S205. VoltaGrid Announces $1 Billion Strategic Equity Investment from Blackstone and Halliburton to Fund Growth and Acquisition of Propell. https://voltagrid.com/voltagrid-announces-1-billion-strategic-equity-investment-from-blackstone-and-halliburton-to-fund-growth-and-acquisition-of-propell
- S206. EPA Proposes Redefining Begin Actual Construction. https://www.epa.gov/newsreleases/epa-proposes-redefining-begin-actual-construction-remove-unnecessary-impediments
- S207. Environmental Protection Agency: Clean Air Act resources for data centers. https://www.epa.gov/stationary-sources-air-pollution/clean-air-act-resources-data-centers
- S208. Williams first quarter 2026 results. https://www.sec.gov/Archives/edgar/data/107263/000010726326000015/wmb_20260331xer.htm
- S210. ERCOT: Grid reliability, data centers and net-metering arrangements. https://www.ercot.com/files/docs/2026/06/01/ERCOT-Trending-Topic-Grid-Reliability-Data-Centers-Net-Metering-Arrangements.pdf
- S211. ProPetro: PROPWR Secures Strategic Framework Agreement with Caterpillar Inc. https://www.sec.gov/Archives/edgar/data/1680247/000168024726000058/exhibit994-catframeagree.htm
- S212. Oracle, BorderPlex and Bloom Energy to Power Project Jupiter with Fuel Cell Technology. https://www.oracle.com/news/announcement/oracle-borderplex-and-bloom-energy-to-power-project-jupiter-with-fuel-cell-technology-2026-04-27/
- S214. Blue Energy raises $380M. https://www.blueenergy.co/news/blue-energy-raises-380m-to-build-worlds-first-project-financeable-nuclear-plant
- S215. Kairos Power breaks ground on Hermes 2 demonstration plant. https://www.kairospower.com/updates/kairos-power-breaks-ground-on-hermes-2-demonstration-plant
- S216. Kairos Power: agreement with Omterra on the Hermes 2 steam turbine. https://www.kairospower.com/updates/kairos-power-and-omterra-sign-binding-agreement-for-hermes-2-steam-turbine-generator-package
- S217. PROENERGY To Deliver Major Generating Equipment To Power Crusoe AI Factories. https://www.proenergyservices.com/2026/04/proenergy-to-deliver-major-generating-equipment-to-power-crusoe-ai-factories/
- S218. Wärtsilä's 34SG engine makes its data center debut with new 412 MW U.S. project. https://www.wartsila.com/gbr/media/news/16-04-2026-wartsila-s-34sg-engine-makes-its-data-center-debut-with-new-412-mw-u-s-project-3740972
- S219. Bloom Energy and Oracle Expand Strategic Partnership to Deploy up to 2.8 GW. https://www.bloomenergy.com/news/bloom-energy-and-oracle-expand-strategic-partnership-to-deploy-up-to-2-8-gw-to-accelerate-ai-infrastructure-build-out/
- S220. Crusoe announces new 900 MW AI factory campus in Abilene, Texas, to support Microsoft AI infrastructure. https://crusoe.ai/resources/newsroom/crusoe-announces-new-900-mw-ai-factory-campus-in-abilene-texas-to-support-microsoft-ai-infrastructure
- S222. Form Energy and Crusoe Announce Agreement for 12 Gigawatt-Hours of Iron-Air Batteries. https://www.crusoe.ai/resources/newsroom/form-energy-crusoe-announce-agreement-for-12-gigawatt-hours-of-iron-air-batteries-for-ai-data-centers
- S224. Redwood Materials: how it delivers energy faster and cheaper. https://www.redwoodmaterials.com/news/how-redwood-is-delivering-energy-faster-and-cheaper/
- S225. Will-Power UT (Williams): amended application for a closed private generation contract, Utah docket 26-2660-01, 7 May 2026. https://pscdocs.utah.gov/electric/26docs/26266001/345263AmndAplctn5-7-2026.pdf
- S228. SEC filing by Alphabet: Alphabet Form 10-Q for the third quarter of 2026. https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm
- S229. NAACP, SELC condemn Mississippi approval of xAI power plant. https://naacp.org/articles/naacp-selc-condemns-mississippi-approval-xai-power-plant-regulators-ignore-public
- S231. Atlas Energy Solutions Form 8-K, March 2026. https://www.sec.gov/Archives/edgar/data/1984060/000119312526099341/aesi-20260304.htm
- S234. TerraPower: start of construction in Wyoming. https://www.terrapower.com/TerraPower-Commences-Construction-on-Americas-First-Utility-Scale-Advanced-Nuclear-Power-Plant
- S239. VoltaGrid Orders 1.5 GW for Behind-the-Meter Power Generation from INNIO. https://voltagrid.com/voltagrid-orders1-5-gw-for-behind-the-meter-power-generation-from-innio
- S241. Bloom Energy: Form 10-K for 2025. https://www.sec.gov/Archives/edgar/data/1664703/000162828026006516/be-20251231.htm
- S243. Will-Power UT (Williams): amended and restated power purchase agreement, Eagle Mountain, Utah, redacted. https://pscdocs.utah.gov/electric/25docs/25266001/344513RdctdExhbtAPPA3-24-2026.pdf
- S244. Public Service Commission of Utah: docket 26-2660-01. https://psc.utah.gov/2026/04/02/docket-no-26-2660-01/
- S245. Kodiak Gas Services to Acquire Distributed Power Solutions. https://www.sec.gov/Archives/edgar/data/1767042/000119312526039600/d109879dex991.htm
- S246. DG Matrix: news and media page, Series A. https://www.dgmatrix.com/news-and-media/page/3
- S247. Bloom Energy Server data sheet, February 2026. https://www.bloomenergy.com/wp-content/uploads/bloom-energy-server-datasheet-feb-2026.pdf
- S248. Redwood Materials Announces Final Close of $425M Series E. https://www.redwoodmaterials.com/news/redwood-materials-announces-final-close-of-425m-series-e/
- S249. Pacifico Energy Secures 7.65 GW Power Generation Permit for GW Ranch Project. https://www.pacificoenergy.com/post/pacifico-energy-secures-7-65-gw-power-generation-permit-for-gw-ranch-project
- S250. Pacifico Energy: GW Ranch project page, read 24 December 2026. https://www.pacificoenergy.com/gw-ranch
- S251. Korea Hydro & Nuclear Power Joins TerraPower Investor Base. https://www.terrapower.com/KHNP-Joins-TerraPower-Investor-Base
- S252. Environmental Protection Agency: performance standards for stationary combustion turbines, Federal Register, 15 January 2026. https://www.federalregister.gov/documents/full_text/text/2026/01/15/2026-00677.txt
- S253. Environmental Protection Agency: notice on petitions to reconsider the turbine standards, Federal Register, 4 December 2026. https://www.federalregister.gov/documents/full_text/text/2026/12/04/2026-24693.txt
- S254. TerraPower: deal with Meta. https://www.terrapower.com/terrapower-announces-deal-with-meta
- S255. OpenAI: Stargate and SB Energy partnership, January 2026. https://openai.com/index/stargate-sb-energy-partnership/
- S256. OpenAI: Stargate community plan, January 2026. https://openai.com/index/stargate-community/
- S259. American Electric Power: Form 8-K, 4 January 2026. https://www.sec.gov/Archives/edgar/data/4904/000000490426000003/aep-20260104.htm
- S263. Federal Energy Regulatory Commission: order of 17 December 2026, Docket EL25-49-003. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20261217-el25-49-003.pdf
- S264. Radiant: Series D, December 2025. https://radiantnuclear.com/news/series-d-announcement
- S266. Last Energy announces oversubscribed Series C. https://www.lastenergy.com/news-press/last-energy-announces-oversubscribed-100-million-series-c
- S270. Boom Supersonic to Power AI Data Centers with Superpower Natural Gas Turbines; Adds $300 Million in New Funding. https://boomsupersonic.com/press-release/boom-supersonic-to-power-ai-data-centers
- S273. Williams third quarter 2025 results. https://www.sec.gov/Archives/edgar/data/107263/000010726325000143/wmb_20250930xer.htm
- S278. VoltaGrid Collaborates with Oracle to Power Next-Gen AI Data Centers. https://voltagrid.com/voltagrid-collaborates-with-oracle-to-power-next-gen-ai-data-centers
- S279. Williams Form 8-K, 1 October 2025. https://www.sec.gov/Archives/edgar/data/107263/000010726325000138/wmb-20251001.htm
- S280. State of Ohio: Ohio Revised Code 4928.73, Mercantile customer self-power system. https://codes.ohio.gov/ohio-revised-code/section-4928.73
- S282. GE Vernova and Crusoe announce major 29-unit aeroderivative gas turbine deal to deliver power to AI data centers. https://www.crusoe.ai/resources/newsroom/ge-vernova-and-crusoe-announce-major-29-unit-gas-turbine-deal
- S283. Crusoe: an inside look at the Abilene AI datacenter. https://www.crusoe.ai/resources/blog/an-inside-look-at-the-abilene-ai-data-center
- S284. Office of the Law Revision Counsel, U.S. House of Representatives: 26 U.S.C. 48E. https://uscode.house.gov/us/usc/t26/s48E/
- S285. OPSB approves construction of Licking County natural gas-fired power plant. https://content.govdelivery.com/accounts/OHPUC/bulletins/3e43bed
- S286. Utah State Legislature: S.B. 132 Electric Utility Amendments, enrolled copy. https://le.utah.gov/~2025/bills/sbillenr/SB0132.pdf
- S288. Mainspring Energy: USD 258 million Series F, April 2025. https://www.mainspringenergy.com/news/mainspring-secures-258-million-in-financing-to-scale-linear-generator-business-adds-energy-and-tech-leaders-to-board
- S289. Mainspring Energy: company page. https://www.mainspringenergy.com/company
- S290. Lowercarbon Capital, an investor: page on Arbor Energy. https://lowercarbon.com/company/arbor/
- S293. Caterpillar: agreement with Joule and Wheeler, August 2025. https://investors.caterpillar.com/news/news-details/2025/Joule-Caterpillar-and-Wheeler-Announce-an-Agreement-to-Power-Americas-Growing-Data-Center-Energy-Needs/default.aspx
- S296. Solaris Energy Infrastructure: third quarter 2026 results. https://www.sec.gov/Archives/edgar/data/1697500/000162828026070286/sei-ex99x9302026.htm
- S300. The Engine: page on Teragen Energy. https://engine.xyz/resident-companies/teragen-energy
- S304. Splight: home page. https://www.splight.com/
- S305. Blue Bear Capital, an investor in Splight: portfolio page. https://bluebearcap.com/portfolio-companies/
- S306. Bessemer Venture Partners: page on Verse's Series B. https://www.bvp.com/news/powering-the-ai-energy-revolution-with-verse
- S307. Paces: home page. https://www.paces.com
- S308. Paces: USD 11 million Series A, July 2024. https://www.paces.com/news/paces-raises-11-million-to-accelerate-clean-energy-development
- S309. Fermi Inc.: third quarter 2026 release. https://www.sec.gov/Archives/edgar/data/2071778/000121390026118351/ea031197701ex99-1.htm
- S311. DG Matrix: Interport 360 release. https://www.dgmatrix.com/news-and-media/press-release/dg-matrix-unveils-interport-360-sst-and-interport-os-for-ai-factories-based-on-nvidia-mgx/1240
- S312. Amperesand: home page. https://www.amperesand.io
- S314. TPG, an investor: Form Energy's USD 405 million Series F, October 2024. https://www.tpg.com/news-and-insights/form-energy-secures-405m-in-series-f-financing-to-expand-iron-air-battery-business-and-operations
- S315. Skeleton Technologies: first close of its funding round before a listing. https://www.skeletontech.com/news/skeleton-announces-first-close-of-pre-ipo-funding-round
- S316. Critical Loop: USD 26 million Series A, April 2026. https://www.criticalloop.com/news/blog/critical-loop-raises-26m-series-a-to-accelerate-grid-interconnection
- S318. Aalo Atomics: home page. https://www.aalo.com/
- S319. Radiant: careers page. https://www.radiantnuclear.com/careers
- S321. Deployable Energy: applications page. https://www.deployable.energy/applications
- S322. TerraPower: USD 650 million raise, June 2025. https://www.terrapower.com/terrapower-announces-650-million-fundraise
- S329. Vantage Data Centers: investment from GIC and ADIA in its Asia-Pacific platform. https://vantage-dc.com/news/vantage-data-centers-secures-1-6b-investment-in-apac-platform-from-gic-and-adia/
- S332. Boom Supersonic: page "ai needs more power", read 24 December 2026. https://boomsupersonic.com/news/ai-needs-more-power
- S333. Boom Supersonic: page "superpower", read 24 December 2026. https://boomsupersonic.com/superpower
- S334. Mainspring Energy: page "data center", read 24 December 2026. https://www.mainspringenergy.com/solutions/data-center
- S335. Mainspring Energy: page "mainspring energy appoints tom linebarger ceo shannon miller president", read 24 December 2026. https://www.mainspringenergy.com/news/mainspring-energy-appoints-tom-linebarger-ceo-shannon-miller-president
- S336. VoltaGrid: page "data centers", read 24 December 2026. https://voltagrid.com/data-centers
- S337. Reverion: page "team", read 24 December 2026. https://reverion.com/en/team/
- S338. Teragen Energy: page "about", read 24 December 2026. https://www.teragenenergy.com/about
- S339. Amperesand: page "about", read 24 December 2026. https://www.amperesand.io/about
- S340. Antora Energy: page "company", read 24 December 2026. https://www.antora.com/company
- S341. Critical Loop: page "team", read 24 December 2026. https://www.criticalloop.com/team
- S342. DG Matrix: page "about", read 24 December 2026. https://www.dgmatrix.com/about
- S343. DG Matrix: page "home", read 24 December 2026. https://www.dgmatrix.com/
- S344. Prelude Ventures, an investor in Form Energy: page "form energy", read 24 December 2026. https://www.preludeventures.com/portfolio/form-energy
- S345. Heron Power: page "data centers", read 24 December 2026. https://heronpower.com/solution/data-centers
- S346. ON.energy: page "team", read 24 December 2026. https://www.on.energy/team
- S347. Peak Energy: page "about", read 24 December 2026. https://peakenergy.com/company/about
- S348. Peak Energy: page "gigafactory announcement", read 24 December 2026. https://peakenergy.com/news/latest/gigafactory-announcement
- S349. Redwood Materials: page "about", read 24 December 2026. https://www.redwoodmaterials.com/about/
- S350. Skeleton Technologies: page "about", read 24 December 2026. https://www.skeletontech.com/about
- S351. ZincFive: page "company", read 24 December 2026. https://zincfive.com/company/
- S352. Aalo Atomics: page "company", read 24 December 2026. https://www.aalo.com/company
- S353. Blue Energy: page "approach", read 24 December 2026. https://www.blueenergy.co/approach
- S354. Blue Energy: page "about", read 24 December 2026. https://www.blueenergy.co/about
- S355. Deployable Energy: page "home", read 24 December 2026. https://www.deployable.energy/
- S356. Deployable Energy: page "meet the deployable energy leadership team", read 24 December 2026. https://www.deployable.energy/blog/post/meet-the-deployable-energy-leadership-team
- S357. Kairos Power: page "the path to deployment", read 24 December 2026. https://www.kairospower.com/updates/the-path-to-deployment
- S358. Kairos Power: page "google and kairos power partner to deploy 500 mw of clean electricity generation", read 24 December 2026. https://www.kairospower.com/updates/google-and-kairos-power-partner-to-deploy-500-mw-of-clean-electricity-generation
- S359. Kairos Power: page "about", read 24 December 2026. https://www.kairospower.com/about
- S360. Last Energy: page "about", read 24 December 2026. https://www.lastenergy.com/about
- S361. Last Energy: page "last energy announces 40m series b accelerates deployment of first microreactor", read 24 December 2026. https://www.lastenergy.com/news-press/last-energy-announces-40m-series-b-accelerates-deployment-of-first-microreactor
- S362. Last Energy: page "faq", read 24 December 2026. https://www.lastenergy.com/faq
- S363. Radiant: page "radiant expands manufacturing", read 24 December 2026. https://www.radiantnuclear.com/news/radiant-expands-manufacturing
- S364. TerraPower: page "about", read 24 December 2026. https://www.terrapower.com/about/
- S365. Valar Atomics: page "home", read 24 December 2026. https://www.valaratomics.com/
- S366. Valar Atomics: page "mission", read 24 December 2026. https://www.valaratomics.com/mission
- S367. U.S. Nuclear Regulatory Commission: page "valar atomics", read 24 December 2026. https://www.nrc.gov/licensing-applications/new-reactor-licensing/advanced-reactors/who-were-working-with/pre-app-activities/valar-atomics
- S368. Camus Energy: page "home", read 24 December 2026. https://www.camus.energy
- S369. Paces: page "data center developers", read 24 December 2026. https://www.paces.com/data-center-developers
- S370. Paces: page "about", read 24 December 2026. https://www.paces.com/about
- S371. ThinkLabs AI: page "home", read 24 December 2026. https://thinklabs.ai/
- S372. ThinkLabs AI: about. https://thinklabs.ai/about
- S373. Lowercarbon Capital, an investor in Crusoe: page "crusoe", read 24 December 2026. https://lowercarbon.com/company/crusoe/
- S374. Crusoe: Series E. https://www.crusoe.ai/resources/newsroom/crusoe-announces-series-e-funding
- S375. Aalo Atomics: Series B. https://www.aalo.com/post/aalo-closes-100m-series-b
- S376. Radiant: Series C. https://radiantnuclear.com/news/series-c-announcement
- S377. DCVC, an investor: page on Radiant. https://www.dcvc.com/news-insights/radiant-raises-300-million-series-d-toward-portable-nuclear-energy-at-scale
- S379. Eclipse, an investor: page on Peak Energy. https://eclipse.capital/blog/the-next-frontier-of-clean-energy-storage-our-investment-in-peak-energy
- S380. Crusoe: Series D. https://www.crusoe.ai/resources/newsroom/crusoe-closes-series-d-funding
- S382. Valor Equity Partners: portfolio list. https://www.valorep.com/growth-investments
- S383. Peak Energy: Series A. https://peakenergy.com/news/latest/xora-innovation-leads-55m-series-a-funding-round-in-us-battery-maker-peak-energy
- S384. Antora Energy: Series B. https://www.antora.com/insights/series-b

## The sums behind this report

Each figure worked out here, with its inputs and where each comes from. Every sum was done again by a script.

| Figure | What it is | How it is worked out |
|---|---|---|
| 51 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2025-05-28, percent | 100 x 3,489 [T1, 2025-05-28] / 6,874 [T1, 2025-05-28] |
| 56 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2025-11-19, percent | 100 x 4,185 [T1, 2025-11-19] / 7,502 [T1, 2025-11-19] |
| 45 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2026-01-21, percent | 100 x 3,977 [T1, 2026-01-21] / 8,786 [T1, 2026-01-21] |
| 43 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2026-05-21, percent | 100 x 3,900 [T1, 2026-05-21] / 9,062 [T1, 2026-05-21] |
| 44 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2026-07-16, percent | 100 x 3,966 [T1, 2026-07-16] / 8,926 [T1, 2026-07-16] |
| 46 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2026-08-17, percent | 100 x 4,370 [T1, 2026-08-17] / 9,456 [T1, 2026-08-17] |
| 44 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2026-10-16, percent | 100 x 4,132 [T1, 2026-10-16] / 9,456 [T1, 2026-10-16] |
| 54 | peaks of the cleared loads, added, as a share of the megawatts cleared, report of 2026-11-17, percent | 100 x 5,115 [T1, 2026-11-17] / 9,456 [T1, 2026-11-17] |
| 6.8 | load of the projects that bring their own generation, as a share of the load that waits for the study, percent | 100 x 7,278 [S11] / 107,296 [S11] |
| 127,903 | megawatts of load in the three classes on 3 September 2026 | 11,960 [S11] + 8,515 [S11] + 107,428 [S11] |
| 48,258 | megawatts of the 98 base loads still to be energized | 72,776 [S11] - 15,496 [S11] - 9,022 [S11] |
| 22.6 | Oncor's median wait, days turned into months | 687 [days, the median Oncor states (large_load_public, Docket 58306)] / 30.4375 [days in an average month] |
| 10 | months from the signing of Bryant Ranch (2 December 2026) to the first day of the fourth quarter of 2027 | (303 [days from 2 December 2026 to 1 October 2027] - 0 [none taken off]) / 30.4375 [days in an average month] |
| 19 | months from the signing of Bryant Ranch to the last day of the second quarter of 2028 | 576 [days from 2 December 2026 to 30 June 2028] / 30.4375 [days in an average month] |
| 806.2 | megawatts of the three planned fuel cell plants on the EIA list | 702 [T4, Tallgrass - Cheyenne, WY] + 79.2 [T4, AEP - Hilliard, OH] + 25 [T4, Cologix - South Charleston, WV] |
| 1.9 | the Cheyenne plant against all fuel cells running at US power plants, times | 702 [T4, Tallgrass - Cheyenne, WY] / 373.8 [T3] |
| 72.0 | megawatts of fuel cells that began in 2008 to 2015 | 1.2 [T3, 2008] + 1.1 [T3, 2010] + 1.1 [T3, 2011] + 13 [T3, 2012] + 39.8 [T3, 2013] + 4.6 [T3, 2014] + 11.2 [T3, 2015] |
| 204.4 | megawatts of fuel cells that began in 2016 to 2020 | 24.9 [T3, 2016] + 43.6 [T3, 2017] + 44.9 [T3, 2018] + 45.9 [T3, 2019] + 45.1 [T3, 2020] |
| 86.4 | megawatts of fuel cells that began in 2021 to 2024 | 29.5 [T3, 2021] + 34.2 [T3, 2022] + 8.7 [T3, 2023] + 14 [T3, 2024] |
| 0.60 | Caterpillar generation reserved by Atlas Energy, USD million a megawatt | 840 [S231] / 1,400 [S231] |
| 0.79 | ERock generators sold to a regional utility, USD million a megawatt | 290 [S190] / 366 [S190] |
| 0.83 | Caterpillar generators and engineering bought by Atlas Energy, USD million a megawatt | 273 [S116] / 328 [S116] |
| 1.73 | two turbines of over 66 MW bought by Solaris, USD million a megawatt | 114 [S112] / 66 [S112] |
| 0.8 | seven turbines of over 200 MW bought by Solaris, USD million a megawatt | 163 [S59] / 200 [S59] |
| 1.76 | the running fleet of Distributed Power Solutions, USD million a megawatt | 675 [S245] / 384 [S245] |
| 1.51 | the McCloud plant, USD million a megawatt | 551.8 [S187] / 366 [S187] |
| 2.00 | Solaris' sample project, USD million a megawatt | 600 [S38] / 300 [S38] |
| 1.87 | both Atlas Energy orders together, taken as one plant, USD million a megawatt | (273 [S116] + 340.5 [S116]) / 328 [S116] |
| 613.5 | both Atlas Energy orders, USD million | 273 [S116] + 340.5 [S116] |
| 3.37 | Neo, pipelines included, USD million a megawatt | 2,300 [S208] / 682 [S208] |
| 3.60 | Socrates, pipelines included, USD million a megawatt | 1,000 [millions in a billion] x 2 [S273] / 556 [S65] |
| 4.73 | the first phase at Bryant Ranch, storage included, on the gas megawatts, USD million a megawatt | 2,300 [S35] / 486 [S35] |
| 3.03 | fuel cell equipment for Fit Energy, USD million a megawatt | 90.8 [S125] / 30 [S125] |
| 5.70 | the Cheyenne fuel cell plant, USD million a megawatt | 1,000 [millions in a billion] x 4 [S98] / 702 [S98] |
| 53 | the sum ERock's prospectus gives for 366 MW of generators, as a share of the cost of the McCloud plant, percent | 100 x 290 [S190] / 551.8 [S187] |
| 1.65 | average rent of the 210 MW lease, USD million a megawatt a year | 5,200 [S191] / 210 [S191] / 15 [S191] |
| 2.00 | average rent of the 150 MW lease, USD million a megawatt a year | 5,400 [S40] / 150 [S40] / 18 [S40] |
| 2.37 | average rent of the 401 MW lease, USD million a megawatt a year | 19,000 [S179] / 401 [S179] / 20 [S179] |
| 0.44 | Kodiak power revenue of the quarter, times four, USD million a megawatt a year | 4 x 41.955 [S55] / 382 [S55] |
| 0.44 | Solaris' own estimate of yearly adjusted EBITDA, USD million a megawatt | 820 [S112] / 1,850 [S112] |
| 8.6 | CoreWeave revenue of the quarter, times four, USD million a megawatt active at its end | 4 x 3,661 [S54] / 1,700 [S54] |
| 0.14 | one month of the lowest rent, USD million a megawatt | 1.65 / 12 [months in a year] |
| 0.20 | one month of the highest rent, USD million a megawatt | 2.37 / 12 [months in a year] |
| 1.23 | Cipher Digital, its projected yearly income after site costs for each gross megawatt contracted, USD million | 864 [S66] / 700 [S66] |
| 1.34 | megawatts of plant for each of critical IT at Abilene | 900 [S220] / (2 [buildings, as the same sentence of S220 says] x 336 [S220]) |
| 9.7 | months of rent that pay for the plant behind one megawatt of critical IT: gas plant at USD 1.4 million a megawatt, highest rent | 12 [months in a year] x 1.37 [S48] x 1.4 [S73] / 2.37 |
| 13.9 | months of rent that pay for the plant behind one megawatt of critical IT: gas plant at USD 1.4 million a megawatt, lowest rent | 12 [months in a year] x 1.37 [S48] x 1.4 [S73] / 1.65 |
| 10.5 | months of rent that pay for the plant behind one megawatt of critical IT: gas plant at the McCloud price, highest rent | 12 [months in a year] x 1.37 [S48] x 1.51 / 2.37 |
| 15.0 | months of rent that pay for the plant behind one megawatt of critical IT: gas plant at the McCloud price, lowest rent | 12 [months in a year] x 1.37 [S48] x 1.51 / 1.65 |
| 13.9 | months of rent that pay for the plant behind one megawatt of critical IT: Solaris' sample price, highest rent | 12 [months in a year] x 1.37 [S48] x 2.00 / 2.37 |
| 19.9 | months of rent that pay for the plant behind one megawatt of critical IT: Solaris' sample price, lowest rent | 12 [months in a year] x 1.37 [S48] x 2.00 / 1.65 |
| 23.4 | months of rent that pay for the plant behind one megawatt of critical IT: the Neo price, highest rent | 12 [months in a year] x 1.37 [S48] x 3.37 / 2.37 |
| 33.6 | months of rent that pay for the plant behind one megawatt of critical IT: the Neo price, lowest rent | 12 [months in a year] x 1.37 [S48] x 3.37 / 1.65 |
| 25.0 | months of rent that pay for the plant behind one megawatt of critical IT: the Socrates price, highest rent | 12 [months in a year] x 1.37 [S48] x 3.60 / 2.37 |
| 35.8 | months of rent that pay for the plant behind one megawatt of critical IT: the Socrates price, lowest rent | 12 [months in a year] x 1.37 [S48] x 3.60 / 1.65 |
| 32.8 | months of rent that pay for the plant behind one megawatt of critical IT: the Bryant Ranch price, highest rent | 12 [months in a year] x 1.37 [S48] x 4.73 / 2.37 |
| 47.1 | months of rent that pay for the plant behind one megawatt of critical IT: the Bryant Ranch price, lowest rent | 12 [months in a year] x 1.37 [S48] x 4.73 / 1.65 |
| 39.5 | months of rent that pay for the plant behind one megawatt of critical IT: the Cheyenne price, highest rent | 12 [months in a year] x 1.37 [S48] x 5.70 / 2.37 |
| 56.7 | months of rent that pay for the plant behind one megawatt of critical IT: the Cheyenne price, lowest rent | 12 [months in a year] x 1.37 [S48] x 5.70 / 1.65 |
| 10 | the low end of the range in the title, months, to the nearest month | 9.7 + 0 [nothing added] |
| 20 | the high end of the range in the title, months, to the nearest month | 19.9 + 0 [nothing added] |
| 7 | the same at one megawatt of plant for one of computing, low end, months | 12 [months in a year] x 1.4 [S73] / 2.37 |
| 15 | the same at one megawatt of plant for one of computing, high end, months | 12 [months in a year] x 2.00 / 1.65 |
| 14 | months of Cipher's projected income after site costs that pay for a gas plant at USD 1.4 million | 12 [months in a year] x 1.4 [S73] / 1.23 |
| 19 | months of Cipher's projected income after site costs that pay for a gas plant at Solaris' sample price | 12 [months in a year] x 2.00 / 1.23 |
| 22 | months until the grid at which a gas plant breaks even on rent: shortest build, cheapest plant, highest rent | 12 [S190] + 9.7 |
| 38 | months until the grid at which a gas plant breaks even on rent: longest build, dearest bare plant, lowest rent | 18 [S190] + 19.9 |
| 15 | months from 1 October 2027 to 1 January 2029: the most the Bryant Ranch plant gains if the grid comes at the first day of 2029 | 458 [days from 1 October 2027 to 1 January 2029] / 30.4375 [days in an average month] |
| 6 | months from 30 June 2028 to 1 January 2029: the same from full power | 185 [days from 30 June 2028 to 1 January 2029] / 30.4375 [days in an average month] |
| 1.9 | plant behind one megawatt of critical IT, USD million: cheapest bare gas plant | 1.4 [S73] x 1.37 [S48] |
| 2.7 | plant behind one megawatt of critical IT, USD million: dearest bare gas plant | 2.00 x 1.37 [S48] |
| 4.6 | plant behind one megawatt of critical IT, USD million: plant with pipelines, Neo | 3.37 x 1.37 [S48] |
| 4.9 | plant behind one megawatt of critical IT, USD million: plant with pipelines, Socrates | 3.60 x 1.37 [S48] |
| 7.8 | plant behind one megawatt of critical IT, USD million: fuel cell plant, Cheyenne | 5.70 x 1.37 [S48] |
| 19 | cheapest bare plant as a share of TeraWulf's dearer building, percent | 100 x 1.9 / 10 [USD million a megawatt of critical IT, the text of TeraWulf release, whole page of S179: cost guidance of $8 million to $10 million per critical IT MW] |
| 34 | dearest bare plant as a share of TeraWulf's cheaper building, percent | 100 x 2.7 / 8 [USD million a megawatt of critical IT, the text of TeraWulf release, whole page of S179: cost guidance of $8 million to $10 million per critical IT MW] |
| 119 | what Nebius pays Bloom at most, if every guaranteed megawatt ran every hour, USD a megawatt-hour | 2.6 [S202] x 1,000,000,000 [dollars in a billion] / (250 [S202] x 10 [S202] x 8,760 [hours in a year]) |
| 15 | gas for one megawatt-hour at 5,811 Btu a kilowatt-hour, at the price Texas power plants paid in 2026-07, USD | 2.68 [T7, 2026-07] / (1,015 [T8, 2026-07] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour]) x 5,811 [S247] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour] |
| 19 | gas for one megawatt-hour at 7,127 Btu a kilowatt-hour, at the price Texas power plants paid in 2026-07, USD | 2.68 [T7, 2026-07] / (1,015 [T8, 2026-07] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour]) x 7,127 [S247] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour] |
| 36 | gas for one megawatt-hour at 5,811 Btu a kilowatt-hour, at the price Texas power plants paid in 2026-01, USD | 6.31 [T7, 2026-01] / (1,016 [T8, 2026-01] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour]) x 5,811 [S247] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour] |
| 44 | gas for one megawatt-hour at 7,127 Btu a kilowatt-hour, at the price Texas power plants paid in 2026-01, USD | 6.31 [T7, 2026-01] / (1,016 [T8, 2026-01] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour]) x 7,127 [S247] / 1,000 [cubic feet in a thousand, and kilowatt-hours in a megawatt-hour] |
| 626 | what Solaris paid and still owed for 30 turbines, USD million | 66.9 [S59] + 64.3 [S59] + 364.9 [S59] + 130.2 [S59] |
| 3,677 | fifteen rounds in young companies, USD million | 1000 x 1 [S147] + 750 [S137] + 550 [S151] + 380 [S214] + 175 [S110] + 150 [S130] + 140 [S121] + 132 [S39] + 120 [S126] + 70 [S155] + 64 [S201] + 60 [S246] + 54 [S306] + 26 [S316] + 6 [S128] |
| 5,790 | rounds left out of the fifteen, USD million | 1,000 [millions in a billion] x (3.9 [S117] + 1 [S205]) + 465 [S24] + 425 [S13] |
| 41 | Crusoe's round as a share of all nineteen, percent | 100 x 1,000 [millions in a billion] x 3.9 [S117] / (3,677 + 5,790) |
| 3,000 | what NVIDIA has prepaid and agreed to put into SB Energy, USD million | 1,000 [millions in a billion] x (1.5 [S134] + 1.5 [S133]) |
| 76 | the rounds of Valar, Blue Energy, Form, Antora and Peak as a share of the fifteen, percent | 100 x (1000 x 1 [S147] + 380 [S214] + 750 [S137] + 550 [S151] + 132 [S39]) / 3,677 |
| 89 | SB Energy's part of NVIDIA's guarantees, percent | 100 x 105 [S76] / 118 [S76] |
| 39 | SoftBank's loss as a share of what its unit had paid for equipment, percent | 100 x 3.73 [S53] / 9.48 [S53] |
| 26 | Solaris' megawatts earning in the third quarter as a share of those under long contracts, percent | 100 x 820 [S296] / 3,200 [S296] |
| 11,679 | Fermi America's planned gas units on the EIA list, megawatts | 11,259.3 [T4, P] + 120 [T4, T] + 300 [T4, U] |
