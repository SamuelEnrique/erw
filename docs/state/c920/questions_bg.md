# Chain 920, Part BG: twenty questions (q1121 to q1140), written before any table was opened for them (17 December 2026, about 01:10 UTC)

The next twenty, in the way of Parts A to BF. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column). No table's data was read before this file was committed: only `coverage.csv`'s spans and row counts (`runs/c920/least_used_bg.txt`, the count of each table's earlier questions, Part BF's included), its `derived` column, and the connectors' own descriptions of their columns. Tables the ERW computes from forecasts or models of its own are left out: a post should carry a publisher's figure.

**Each question names its span**, from the newest month, week, day or list that `coverage.csv` gives for its table (round Y48's lesson). A day the coverage gives as the last may be partial, so a span ends the day before it. A list held as one snapshot is named by the month it was read.

**Checked three ways** (round Y51's lesson): against the 1,120 questions before them by subject and by table (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`, with broad words: freezing, uprate, day ahead, acres, out of service, wind with each country), and against the bodies of the kept findings in `candidates.md`, not their titles alone. Each table below was asked at most twice before; each question asks it a new measure:

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1121 | the months of the year Texas's grid calls for help | q439 asked how many notices in a year |
| q1122 | the kinds of notice California's grid issues, and their months | q1061 asked days with any notice |
| q1123 | the hour of the day the central plains' grid buys most regulation | q692 asked its reserves in a year, in total |
| q1124 | the most power Texas's batteries drew to charge in one hour | q644 asked morning against evening; q193 (another table) the hours they charge |
| q1125 | what Texas's batteries agree a day ahead to buy, against to sell | q686 and q447 asked what they sell |
| q1126 | the states whose reactors reported the most events | q411 asked how many events, and scrams |
| q1127 | the years the NRC renewed the most reactor licences | q494 asked licences to 80 years |
| q1128 | the kinds of reactor in the newest applications to build | q495 asked how many applications |
| q1129 | the microreactors among the designs in talks with the NRC | q368 asked how many designs, and their fuel |
| q1130 | the states with the most uranium processing capacity | q606 asked how many plants work |
| q1131 | the cooling chosen by new plants against old | q510 asked the water's source |
| q1132 | the plants in each grid operator's market, and in none | q623 asked plants over 50 years old |
| q1133 | the utilities that own or run transmission, by kind of owner | q674 asked how many utilities, and the small ones |
| q1134 | the federal acres in California authorized for solar against wind | q649 asked projects and megawatts |
| q1135 | the wood pellet mills, and the people they employ | q725 asked the price; q120 and q354 (other tables) the tons |
| q1136 | Germany's power from combined heat and power plants | q546 and q976 asked coal |
| q1137 | Botswana's electricity distributed | q593 asked the share it makes itself |
| q1138 | Finland's wind power | q504 and q950 asked nuclear |
| q1139 | Sweden's wind power | q506 asked trade; q993 nuclear |
| q1140 | Norway's net sales abroad | q422 asked January against July; q949 use |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- hours below freezing where each grid's weather is measured (q749), Germany's wind and sun (q380), the month of 2026 with the most nuclear capacity out (q1044 asked the day; q971 December);
- reactor uprates (q729), the uranium plants producing (q606), the lower 48's fuels in December (q841).

## BG1. The grid in winter's hours

- **q1121.** In which months of the year has Texas's grid called on its customers to save power, or declared an emergency, in the notices held from February 2011 to 14 October 2026: winter or summer? (`ercot_grid_notices`)
- **q1122.** Which kind of notice has California's grid operator issued most often from 1998 to 7 October 2026, and in which months of the year do its notices fall? (`caiso_grid_emergencies`)
- **q1123.** In which hour of the day did the central plains' grid (SPP) buy the most regulation-up reserve on average in September 2026, against September 2025? (`spp_as_quantities`)
- **q1124.** What was the most power Texas's batteries drew to charge in a single hour from 1 February to 27 August 2026, and when? (`ercot_sced_esr_hourly`)
- **q1125.** How much energy did Texas's batteries agree a day ahead to buy for charging from 6 December 2025 to 2 September 2026, against what they agreed to sell? (`ercot_dam_esr_awards`)

## BG2. Reactors and uranium

- **q1126.** Which state's nuclear plants reported the most events to the NRC from 7 May 2025 to 16 October 2026? (`nrc_event_notifications`)
- **q1127.** In which year did the NRC renew the most reactor operating licences, and how many renewals did it issue from 1977 to April 2026? (`nrc_license_actions`)
- **q1128.** What kinds of reactor, and how many units, do the applications to build new reactors received from March 2025 to May 2026 propose? (`nrc_new_reactor_applications`)
- **q1129.** How many of the companies in pre-application talks with the NRC in October 2026 propose microreactors, and how many of the projects are inactive? (`nrc_advanced_reactor_preapplicants`)
- **q1130.** Which state holds the most uranium mill and in-situ recovery capacity in EIA's list of 2026, and how much of it is operating? (`eia_uranium_facilities`)

## BG3. Plants, utilities, land and pellets

- **q1131.** What kind of cooling did the cooling systems that entered service since 2010 use, against those from before 1980, in EIA's list of October 2026? (`eia860_cooling_systems`)
- **q1132.** How many of America's power plants are in each grid operator's market, in EIA's list of October 2026, and how many in none? (`eia860_plants_annual`)
- **q1133.** How many of America's utilities own or operate transmission, by kind of owner, in EIA's list of October 2026? (`eia861_utility_data`)
- **q1134.** How many acres of federal land in California are authorized for solar, against wind, in BLM's list of October 2026, and how many acres are pending? (`blm_ca_renewable_rows`)
- **q1135.** How many wood pellet mills did America have in May 2026, against May of each year since 2016, and how many people did they employ? (`eia_wood_pellets_monthly`)

## BG4. Abroad

- **q1136.** How much of Germany's net electricity in July 2026 came from combined heat and power plants, and from which fuels? (`destatis_de_electricity_monthly`)
- **q1137.** How much electricity did Botswana distribute from January to June 2026, against the same months of each year since 2016? (`statsbots_botswana_electricity_monthly`)
- **q1138.** How much electricity did Finland's wind turbines make from January to June 2026, against the same months of each year held? (`statfi_finland_electricity_monthly`)
- **q1139.** How much electricity did Sweden's wind turbines make from January to August 2026, against the same months of each year held? (`scb_sweden_electricity_monthly`)
- **q1140.** How much electricity did Norway sell abroad, net of what it bought, from January to September 2026, against the same months of each year held? (`ssb_norway_electricity_monthly`)
