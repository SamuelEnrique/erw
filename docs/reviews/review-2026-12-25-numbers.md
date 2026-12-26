# The numbers a visitor will read on 4 January

For Samuel. Chain 1003, from 25 December 2026. Internal. Nothing was landed; each mend is a row for window 1.

**109 pages, findings and cards read. Right: 7. Right with a named mend: 78. Do not open: 24.**

**The sums are sound and some of what they rest on is not.** Of the many figures worked again, nearly all equal the ERW's own tables. The faults are in what a table holds, how old a page's file is, or what a sentence claims.

**By when**

| When | What | Rows |
|---|---|---|
| Public today | Three films under `/demos` each say something untrue. None has to come down: one line under each makes it true. The branch `wip/c970-demos` prints two of the same faults and should not land as written | C1003-71 to 73 |
| Before the next nightly upload | Lab-desktop's table of fuel prices is the unmended one | C1003-12 |
| Before 1 January | ERCOT's real-time prices, the price explorer and ERCOT's hub history stop at the new year, and EIA's files of 2027 are read as data when they are a web page | C1003-131 to 133 |
| Before any `/grid` page opens | A visitor could reach prices held for a license. This closes the pages of ERCOT, SPP and the Lower 48 too, whose own numbers need small mends only | C1003-65 |
| Before `/data/methods` opens | Held figures stand in notes. Their places are in `runs/c1003/held_page_files.md` on lab-desktop and not here, because this file is public | C1003-181 |
| Before `/research` opens | Battery cards that the page hides open by their address | C1003-237 |

**Seven causes clear most of the worst rows.** Each is mended once, at the source:

- **California's demand counts batteries charging, and was an hour late until December 2025** (C1003-51, 53): `/grid?grid=caiso`, `/forecast`, `/conditions`, `/demand`, `/explore/demand-growth`, the view of all grids under `/cost-of-power`, the events and a card.
- **SPP's demand repeats one value for hours or days at EIA** (C1003-66, 141), **and whole days of forecast stand as demand** (C1003-203): `/grid?grid=spp`, `/conditions`, `/demand`, the events.
- **Flows between authorities are read from one side only, counted inside a region, or kept when impossible** (C1003-41, 199, 218): the network page and its public film, the COVID page, a finding.
- **Rows that a new build leaves behind are counted twice** (C1003-153): `/states`. The shared writer drops an old row only when told to, and two files in `warehouse/` tell it. The others were not searched.
- **Tables never built again after a ruling** (C1003-172, 209): three of them, while `/data/faults` calls their faults fixed.
- **Page files made by hand, or by a step that did not run, under words such as "newest" and "today"** (C1003-7, 95, 163, 166, 191, 194): owners, prices compared, companies, severance, the car, the problem sets.
- **One request counted twice or more in the queue file** (C1003-83): `/queues`, its places, a card.

**The one to read first is Generators (`/cost-of-power/seller`),** because you said yes to it on 22 December: a Texas solar plant is shown earning about a fifth too much (C1003-19).

**What this did not check.** Most tool pages were read as they open and their other views from files, not in a browser. The routes a visitor could take to held prices and hidden cards were read in the code and not tried on the live site. ERCOT's site and others that bar programs were not asked, so ERCOT's prices were held against saved copies. No question was sent to `/ask`. No mend here has been built. Not read at all: `/deals`, `/contracts`, `/equities`, `/attention`, `/shoulder`, `/privacy`, `/terms`, `/data/licenses`, the draft reports, and the grid pages of the four grids whose data is held. One page, `/data/standard`, was read by one helper only.

## One line a page

| Page | Verdict | Why |
|---|---|---|
| `/cost-of-power/seller` | **Do not open** | Texas solar, the page's first view, is shown producing and earning about a fifth too much; California solar about an eighth too little; California wind and SPP solar are wrong too (C1003-19). Texas wind, the battery and the gas peaker are sound |
| `/grid?view=network` | **Do not open** | Its first sentence says how much each grid sent out and took in, and is far from EIA's own totals for California and PJM (C1003-41). With the sentence taken out it is right with named mends |
| `/grid?grid=caiso` | **Do not open** | California's demand counts batteries charging under the words "how much power customers use", its forecast error and evening ramps are therefore not real (C1003-51), and the clean view's 2024 and 2025 lack the CO2 rate you ruled (C1003-52) |
| `/supply` | **Do not open** | Its first figure, gas in storage against normal, is not worked the way EIA does, and the page says it is (C1003-100); half its rows are a report behind |
| `/forecast` | **Do not open** | It says the ERW's forecast beat the operator's in 19 places and the claim stands in 2 (C1003-105). The mend is words and one condition, no new data; Texas, the view a visitor meets, is right on who was closer |
| `/curtailment/where-when` | **Do not open** | SPP's 2026 adds a new area, its rise is a change of market, and its ranking mixes two markets (C1003-126 to 128) |
| `/conditions` | **Do not open** | It opens on California's demand with batteries charging in it (C1003-140). With that mended, or opened on Texas with California's demand blank, it can open |
| `/policy` | **Do not open** | Three kinds of line in its first view are untrue (C1003-159 to 161). With those and the count of open comments mended it can open |
| `/events/caiso-heat-2020` | **Do not open** | It prints the carbon figure and line it says it does not have, and a fall in hydro that is EIA's missing hours (C1003-172, 173) |
| `/data/methods` | **Do not open** | One or more notes hold what no visitor may see (C1003-181) |
| `/play/ev` | **Do not open** | Its prices are those of August and early November under the word "newest", and ten places change their answer (C1003-191). One script mends it |
| `/events/covid-2020` | **Do not open** | Its headline fall and the direction of its power between regions are wrong (C1003-198, 199), and it has the carbon and hydro faults of C1003-172 and 173 |
| `/data/faults` | **Do not open** | It says that it lists every fault and that no table shows a wrong figure for those it calls fixed, and neither is so (C1003-209, 210) |
| `/about` | **Do not open** | Its two counts and its sentence on copies are untrue (C1003-212 to 214). All three are words or a filter |
| `/start` | **Do not open** | It gives the counts of C1003-212 and 213 and a link that has ended |
| `Research: net electricity trade of the grid regions` | **Do not open** | Its first sentence names the wrong region (C1003-218) |
| `Research card: does gas set the price less often?` | **Do not open** | Its headline reads as the opposite of its number (C1003-224) |
| `Research card: batteries and midday prices, by grid` | **Do not open** | It compares 2026 with itself, and from 4 January with three days of 2027 (C1003-226) |
| `Research card: batteries and curtailment` | **Do not open** | Its finding turns round with the right solar held fixed (C1003-228) |
| `Research card: who rescues whom` | **Do not open** | Its count of authorities that turned is untrue (C1003-232) |
| `Research card: the dearest hour, by grid` | **Do not open** | It gives the wrong direction for California (C1003-233) |
| `Proposed finding 9: America uses no more energy than in 2000` | **Do not open** | Its headline is no longer true (C1003-240) |
| `Proposed finding 12: Texas makes almost twice as much wind and solar power as California` | **Do not open** | The title stands and its second sentence does not (C1003-242) |
| `Proposed finding 3: Texas now pumps six times as much oil as Venezuela` | **Do not open** | Six is 2025; now it is about five (C1003-249) |
| `/curtailment` | **Right with a named mend** | The California share is said to cover January to November and covers January to October (C1003-1); SPP's western area: a reason that is not true (C1003-2); Texas, "the last 88 days" are 88 of 97 (C1003-3) |
| `/storage` | **Right with a named mend** | The owners tab is two inventories old, under the words "Operating MW today" (C1003-7); Early batteries: energy called unreported that EIA reports (C1003-8); "The last 24 hours": California's line holds 8 of them (C1003-9) |
| `/board` | **Right with a named mend** | Texas power on the price board is a day behind, against the board's own week table (C1003-11); The data machine still holds the closed-day gas prices, and could bring them back (C1003-12); World Bank prices stop at September and are not marked old (C1003-13) |
| `/cost-of-power/battery` | **Right with a named mend** | The Texas storm case pays reserve prices that today's cap forbids (C1003-24); USD 1.64 billion supposes the 2021 storm every year for twenty years (C1003-25); California's "Price years" disagree with the page's own figures (C1003-26) |
| `/grid?grid=ercot` | **Right with a named mend** | Records set on days when the data was misfiled (C1003-31); What is being built: nuclear shown as hybrid, hydrogen as hydro (C1003-32); California's row shows the EIA series the site says it withholds (C1003-33) |
| `/grid (the Lower 48)` | **Right with a named mend** | "The latest day EIA has published" was two days old (C1003-38); A visitor's "other" is not EIA's, under the head "Fuel, as EIA names it" (C1003-39); Regions count authorities that closed years ago (C1003-40) |
| `/datacenters` | **Right with a named mend** | Two utilities with signed load are shown as "none stated" (C1003-46); Five companies with figures are left out and not named (C1003-47); Kentucky Power is given another company's tariff (C1003-48) |
| `/cost-of-power?view=allgrids and view=grids` | **Right with a named mend** | Rebuild `headroom.json` before it opens (C1003-57) |
| `/grid?grid=spp` | **Right with a named mend** | No grid page may open before C1003-65 is mended |
| `/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)` | **Right with a named mend** | One line under each film makes it true; no film has to come down (C1003-71 to 73) |
| `/cost-of-power` | **Right with a named mend** | Choosing 2026 charges ten months as a whole year, for twenty years (C1003-75); "Off in the 100 most expensive hours of each year" (C1003-76); A method note prints figures of prices held for a license (C1003-81) |
| `/queues` | **Right with a named mend** | Build the table again with each request once before it opens (C1003-83): the default view moves by 0.4 of a point, New York's by half |
| `/demand, as metered and with the weather taken out` | **Right with a named mend** | Texas, the view a visitor meets, has no fault; California's growth is batteries (C1003-87) |
| `/demand, consumption by state and by region` | **Right with a named mend** | "Oregon +17.3 percent" heads a list and is not growth (C1003-91) |
| `/prices, /prices?tab=ercot, /prices/compare` | **Right with a named mend** | The comparison of hubs is a month old, and a name changes (C1003-95); The page says it prices more than it does (C1003-96); One hub's December stops three days early (C1003-97) |
| `/cost-of-power/battery/awards` | **Right with a named mend** | The fleet does not beat the model once both pay for charging alike (C1003-112). The site has no page of public grants or contracts |
| `/battery/customer` | **Right with a named mend** | The page as it opens (USD 11,830 a year) is right; with other sizes it can give a battery more than its power allows (C1003-116) |
| `/congestion` | **Right with a named mend** | "The costliest limit" is one case of a line, and not the costliest element (C1003-122); SPP's 2014 counts limits that were only watched (C1003-123); "SPP prints shadow prices as negative numbers, California as positive" (C1003-124) |
| `/explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG` | **Right with a named mend** | The numbers are right today. **On 1 and 2 January their builder and ERCOT's real-time pull stop (C1003-131 to 133), three days before the site opens** |
| `/grid/caiso/alerts` | **Right with a named mend** | Its main sentence, that it cannot say whether Flex Alerts lowered demand, holds with the hours set right |
| `/queues/places` | **Right with a named mend** | The share of each state's people outside the grids is wrong (C1003-145), and the repeats of C1003-83 are here |
| `/storage/places` | **Right with a named mend** | A Washington utility is shown with batteries that stand in Texas and Arizona (C1003-147) |
| `/map` | **Right with a named mend** | 14 marks stand in another state or in the sea (C1003-148); ERCOT's reactors are drawn as hybrids (C1003-149); The page sends the browser how many rows the held lists have (C1003-150) |
| `/states` | **Right with a named mend** | Build generation again without its old rows, and read gas again, before it opens (C1003-153, 154). Texas, the state it opens on, has only the gas |
| `/companies` | **Right with a named mend** | 61 generators are counted both as working and as planned (C1003-163); A hydrogen project is listed as hydro (C1003-164) |
| `/industry` | **Right with a named mend** | Rounding only |
| `/severance` | **Right with a named mend** | The "latest" certified price for Texas wells is three months old (C1003-166); New Mexico's rates are last year's (C1003-167) |
| `/impact` | **Right with a named mend** | Three states are said to have no property tax rule held, and have one (C1003-168); "First full calendar year from today" is typed as 2027 (C1003-169) |
| `/ai-energy` | **Right with a named mend** | Two of Google's figures carry one description and measure two things (C1003-170); Three figures of whole fleets show no year (C1003-171) |
| `/events/caiso-heat-2022` | **Right with a named mend** | California's highest hour is one hour late, in three event pages (C1003-175) |
| `/events/ercot-heat-2023` | **Right with a named mend** | "The price tells the emergency" is untrue (C1003-176); The central region's rise rests on repeated hours (C1003-177); The record of 2023 has fallen (C1003-178) |
| `/events/east-heat-2025` | **Right with a named mend** | California's demand and gas are not compared like with like (C1003-179); Words on prices that the page does not show (C1003-180) |
| `/explore/interconnection` | **Right with a named mend** | ERCOT's wait is not a wait to operation (C1003-182) |
| `/explore/demand-growth` | **Right with a named mend** | It opens with no word that California's growth is batteries charging (C1003-51, 185) |
| `/learn/bill` | **Right with a named mend** | Its numbers are right. The words on what a bill is made of (C1003-186, 187), a charge that ends on 31 December (188), and Samuel's answer to question 13 on the utilities' terms come first |
| `/learn/problems` | **Right with a named mend** | A new edition after the mends; the storm set's flows and the 5 kW battery come first (C1003-192, 193) |
| `/play/battery` | **Right with a named mend** | The solar-heavy day is no longer the most (C1003-197) |
| `/events` | **Right with a named mend** | How many regions an event reached rests on uneven years (C1003-200) |
| `/events/uri-2021` | **Right with a named mend** | Who held the price, and two numbers that do not subtract (C1003-201) |
| `/events/elliott-2022` | **Right with a named mend** | Its count of regions reached only (C1003-200) |
| `/events/cold-2025` | **Right with a named mend** | Words on hubs that are not drawn (C1003-180) |
| `/events/cold-2026` | **Right with a named mend** | SPP's peaks of late January are repeated hours, and a sentence is broken (C1003-202) |
| `Research: LNG exports as a share of gas production` | **Right with a named mend** | LNG's share of 2025 is from before EIA's revision, and its date is not the publisher's (C1003-204) |
| `Research: reactor power level by week` | **Right with a named mend** | Closed reactors count as reactors at zero (C1003-205) |
| `Research: commercial electricity in Virginia` | **Right with a named mend** | Virginia ends in 2024 beside a finding that gives 2025 (C1003-206) |
| `Research: ERCOT's midday price` | **Right with a named mend** | The title does not name the grid (C1003-207) |
| `Research: U.S. share of the world's oil and liquids` | **Right with a named mend** | Three years have been revised, and "liquids" is not explained (C1003-208) |
| `/tour` | **Right with a named mend** | The paused digest (C1003-215) |
| `/` | **Right with a named mend** | "Strongest flag of the day" is the twelfth, and a record is one new plant (C1003-216) |
| `/ask` | **Right with a named mend** | Two sample questions meet California's demand (C1003-51) and ERCOT's queue (C1003-57) |
| `Research: power's CO2 per MWh` | **Right with a named mend** | The CO2 does not end in 2022, and is divided by too many MWh (C1003-219) |
| `Research: coal consumption by country` | **Right with a named mend** | A year behind EIA on the finding that leads Research (C1003-220) |
| `Research: the wait from request to operation` | **Right with a named mend** | The report it cites gives another wait (C1003-221) |
| `Research: gasoline over crude oil` | **Right with a named mend** | It starts from the lowest year of all (C1003-222) |
| `Research: gas's share of power in ten states` | **Right with a named mend** | Every figure worked again agrees |
| `Research card: batteries and midday prices in ERCOT` | **Right with a named mend** | "Over the same years" are not the same years (C1003-230) |
| `Research card: batteries and curtailment by the hour` | **Right with a named mend** | "Net load alone" is not alone (C1003-231) |
| `Research card: the queue that did not get built` | **Right with a named mend** | Repeats of requests only: 85 percent becomes 86, gas 82 becomes 83, other 89 becomes 90, and 3,591 GW becomes 3,580 (C1003-83) |
| `Research card: the dearest hour moved` | **Right with a named mend** | California's first full year, a cause, and a month (C1003-234) |
| `Research card: hours below zero in the west` | **Right with a named mend** | "Worst" and "most" pass over this year and SPP (C1003-235); An hour of exactly zero counts as below it (C1003-236) |
| `Research card: siting, the battery's swing` | **Right with a named mend** | Cards that Research hides open by their address (C1003-237); One day is almost half of the widest node (C1003-238) |
| `Research card: siting, flexible load (shut)` | **Right with a named mend** | Six hubs are of other months than the card says (C1003-239) |
| `Proposed finding 11: nine tenths of new capacity` | **Right with a named mend** | A newer month is out, and "this year" turns in January (C1003-241) |
| `Proposed finding 13: power bills after inflation` | **Right with a named mend** | The index is not EIA's own (C1003-243) |
| `Proposed finding 14: more oil with fewer rigs` | **Right with a named mend** | And your answer to question 16 on the rig count comes first |
| `Proposed finding 15: more oil sold than bought` | **Right with a named mend** | Propane and ethane make the whole of it (C1003-245) |
| `Proposed finding 16: Britain and coal` | **Right with a named mend** | Britain makes none of its power from coal; it does buy some (C1003-246) |
| `Proposed finding 1: Russia enriched more of America's reactor fuel` | **Right with a named mend** | Shares of the work, not of the uranium (C1003-247) |
| `Proposed finding 2: data centers and offices` | **Right with a named mend** | "This year" will be read as 2027 (C1003-248) |
| `Proposed finding 4: a home's day in Gemini prompts` | **Right with a named mend** | 120,000 median prompts are not 120,000 prompts (C1003-250) |
| `Proposed finding 5: China's solar in one year` | **Right with a named mend** | A year old, with a number that has no source (C1003-251) |
| `Proposed finding 7: gas power in 2002` | **Right with a named mend** | A label one too low, a clause missing, and years that move (C1003-252) |
| `Proposed finding 8: Microsoft and Denmark` | **Right with a named mend** | The bars are from before EIA's revision (C1003-253) |
| `/research, its charts and weeks` | **Right with a named mend** | Two labels on charts (C1003-254, 255). The findings and cards have their own lines |
| `/digest` | **Right with a named mend** | A record given with the wrong record before it (C1003-258) |
| `/roundup` | **Right with a named mend** | Its label on the Lower 48's batteries (C1003-255), and the pause of C1003-215 |
| `/data` | **Right with a named mend** | The counts of C1003-212 and 213, and tables called whole that are not (C1003-259) |
| `/thesis/us-lng-export-terminals (internal)` | **Right with a named mend** | Two sentences that hold for part of what they cover (C1003-260) |
| `Research: U.S. private datacenter construction` | **Right** | Every figure worked again agrees |
| `Research: sources of U.S. electricity` | **Right** | Every figure worked again agrees |
| `Research: commercial electricity sales by state` | **Right** | Every figure worked again agrees |
| `Research card: siting a gigawatt (shut)` | **Right** | Every figure worked again agrees |
| `Proposed finding 10: more oil from Venezuela than from Saudi Arabia` | **Right** | Run it again after EIA's release of 31 December |
| `Proposed finding 6: Germany and coal` | **Right** | Every figure worked again agrees |
| `/data/standard` | **Right** | Every figure worked again agrees |

## For Samuel to rule

**Before anything opens: 11, 13, 15 and 16.** The rest can wait; each has a safe state now.

1. **ERCOT's report paths.** Your ruling 2 of 6 November says no new request goes to `/misapp` and `/misdownload`, but for the daily price pull. The daily run still asks them each day for battery offers
   (`run_daily.sh:462`, `ercot_dam_esr.py --daily`) and a weekly job does too (`dm_ercot_sced_pull`), while three method notes say that nothing does. The daily one was approved in the prompt of session 116, before the ruling, and the ruling does not name it. Its runs since 22 November timed out. Stop both, or allow them? This chain stopped nothing.
2. **SPP's wind and solar shares** (C1003-66): SPP's own file, or months left blank where EIA repeats hours? SPP's file is the better record.
3. **ERCOT's day-ahead prices of 7 and 8 November** (C1003-80): fill them from the yearly workbook already on the machine? Your default of 17 November was not to.
4. **ComEd's signed load** (C1003-46): about 45 percent of 9 GW from its deck, or the 6,500 MW under agreement in the ERW's table?
5. **The board's off-peak change across a holiday** (C1003-14): leave it blank when one of the two days is a holiday and the other is not?
6. **EIA's archive of state sales.** EIA's robots file now refuses `/electricity/data/eia861m/archive/`, which `eia861m_sales.py` reads. The copy held stays good; the connector should not ask again without your word.
7. **The customer's battery under four hours** (C1003-121): your decision of 29 November makes 399 kWh save more than 400. Put 85 percent at every length, or keep it with a warning?
8. **The price explorer's first sentence** (C1003-135): it says evening prices run "wider" than midday's, and midday's were the wider in 7 of 12 years. The new words are in the row.
9. **A publisher's own error** (C1003-147): EIA gives four Texas and Arizona batteries the code of a Washington utility. Correct it in the ERW, or print a note beside it?
10. **Counts of held rows** (C1003-150): `/data` and `/deals` tell a visitor how many rows a held table has. Is that meant?
11. **Held figures in words** (C1003-65 and 181): the places are in `runs/c1003/held_page_files.md` on lab-desktop. Taking them out of the files does not take them out of git's history. Is that enough?
12. **Hours that EIA filled later.** Its six-month files now hold four hours that the events leave blank. With them California's effect of 2020 goes from 11.47 to 9.92 percent and New England's of 2025 from 6.75 to 9.69. The pages say that nothing is filled: keep that, or take them?
13. **Rates of utilities whose terms are strict** (`/learn/bill`). As written: PG&E bars programs that copy for use on a website; Edison's host refuses all robots; San Diego allows personal use and no republication without leave; Oncor and CenterPoint are in the license record as "needs written permission". Your ruling of session 140 calls tariff lines public filings and is on CenterPoint's record only. Does it cover all five? Without a yes, the page should wait.
14. **San Diego's season** (C1003-189): by the letter of your ruling of 14 October the page would open on summer.
15. **Battery cards at launch** (C1003-237): `/research` hides them by your ruling of 4 December, and their addresses would open with it on 4 January. By the code, the daily chart pictures answer at their addresses already, those on batteries too (C1003-257). Shut for the public too?
16. **The rig count** (C1003-244): the count is Baker Hughes's, which EIA prints "with permission". Our record calls the table public, and it is in the live set, the Redivis lists and the package. Hold it as ICE's prices are held until its terms are read, or let it stand?

## The faults, worst first

### A main figure or sentence is wrong (74)

**C1003-71. Public now, the datacenter film: "the 100 most expensive hours" are not** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: Turns off in the 100 most expensive hours of each year: USD 31.80 per MWh, 2.27 saved, 4.37 "if perfectly foreseen"
- Right: The load follows a rule on day-ahead prices, and 38 of its 100 hours are among the 100 dearest. The true 100 give 30.10, 3.97 saved; the "foreseen" figure turns off 125 hours.
- Cause: `site/lib/datacenter.ts:280`, and `weights()`, whose 100 hours start again each calendar year. Also `/cost-of-power` and `/start`.
- Mend: Under the film: "The load follows a rule using day-ahead prices; it caught 38 of the 100 dearest hours. Avoiding all 100 would give USD 30.10. The foreseen figure turns off 125 hours." Then the tool's own sentence.

**C1003-72. Public now, the network film: California's imports are short of EIA's total** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: Net imports 6,337 MW at 17:00 and 6,740 MW at 18:00 (28.52 percent of demand)
- Right: 6,931 and 7,434 (31.46 percent), by California's own filing. Every other figure of the film stands.
- Cause: As C1003-41: Arizona's report of one tie is read (1,646 MW), not California's (2,329).
- Mend: Under the film: "California's net imports here use some neighbors' reports. The California operator's own report to EIA is higher: 6,931 MW at 17:00 and 7,434 MW at 18:00 (31.46 percent of demand).".

**C1003-73. Public now, the battery film: "earned" is a model, and the plant loses money** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: Earned USD 80.40 per kW; covered its debt 2.58 times
- Right: A model that knows each price ahead (the last case is a day-ahead schedule), with debt at 20 percent of cost. Over 20 years at the page's own costs all three cases lose: USD 58.4, 24.6 and 28.4 million after tax, for 100 MW.
- Cause: The film was made before the tool's words became "would have earned" (22 December).
- Mend: Under the film: "A model, not a real battery; the first two results know every price ahead. Debt is 20 percent of cost. Over 20 years at these revenues, all three lose money.".

**C1003-131. Before 1 January: ERCOT's real-time prices will stop on 2 January** (`/explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG`)

- It says: Nothing yet. Run with the clock at 2 January, the pull fails, and `/prices`, the hubs' pages and the explorer stand at 31 December
- Right: The daily report holds the days; only the yearly workbook is missing until ERCOT posts it, on Sunday 3 January at the earliest.
- Cause: `iso_prices.py:1471-1473` asks for a workbook of 2027 and stops before it reads the daily report. It stops this pull, not the daily run.
- Mend: With no workbook for the running year, log it and read the daily report alone; an earlier year with none must still fail.

**C1003-132. Before 1 January: the explorer's builder and ERCOT's hub history stop** (`/explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG`)

- It says: Run at 1 January: "HB_HUBAVG 2027: no intervals" and "no member of ercot_all_hub_prices_history for 2027"
- Right: Both go on. The builder heals when prices come; the history fails every day until mended, and loses nothing for about four months.
- Cause: `warehouse/derived/ercot_peak_premium.py:201-203`; `append_ercot` in `hub_history.py`, and `table_migrations.csv` with no 2027 rows (asked in session 271).
- Mend: Skip a year with no interval yet (tried: it builds, and still stops when days are missing). Add the two rows **and** start an empty file for the year: the rows alone do not mend it.

**C1003-133. Before 1 January: EIA's files of 2027 are read as data when they are a web page** (`/explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG`)

- It says: EIA answers for a file not yet posted with a web page and no error
- Right: The tables of regions, fuels and interchange are then not rebuilt, 31 December included, and `forecast_error.py` and `authority_facts.py` fail on the page that was saved. `interchange_pairs.py:50` holds a list of years to 2026 and would leave 2027 out without a word.
- Cause: `eia930_region_hourly.py:122` and the interchange download; `YEARS = range(2018, 2027)`, also in `q_interchange_year.py:32`, `hourly930.py:40`, `release_v1.py:453`.
- Mend: Keep no saved copy that is not the CSV, go on with the half year that came, and take the years from the tables held.

**C1003-19. Solar plants produce and earn the wrong amount: Texas a fifth too much, California an eighth too little** (`/cost-of-power/seller`)

- It says: Texas solar 2,538 MWh per MW, USD 58.54 per kW over twelve months, debt coverage 0.65. California solar 2,046, USD 30.84, 0.26
- Right: Texas 2,067 to 2,238 MWh, USD 47.73 to 51.65, coverage 0.50 to 0.55. California 2,306 to 2,329, USD 34.44 to 35.14, 0.31 to 0.32. For 2025, page against EIA's plant survey: Texas solar 2,597 and 2,114; California solar 2,080 and 2,362; SPP solar 2,334 and 2,003; California wind 3,128 and 2,361. Texas wind is right (2,902 and 2,951). The page has Texas sun ahead of California's; the survey has it behind.
- Cause: `warehouse/derived/merchant_revenue.py:112-116` and `:219-224` divide the hourly output of one set of plants by the nameplate of another. In Texas EIA lists 7,269 MW as not yet in commercial operation, much of it already generating: its output is counted and its size is not (this explains 2025 and 2026, less of 2023 and 2024). In California EIA-930 holds 12 percent less solar than CAISO's own supply and the survey. `page.tsx:441` says CAISO's own supply is used; it feeds only the price received.
- Mend: California solar: CAISO's own hours. Texas: count those plants from the month they generate, or scale each year to the survey. California wind: show none until plants and output match. Correct the source line. **If not done by 4 January, open the page without solar and without California wind, or keep it shut**.

**C1003-65. Once `/grid` is live, a visitor can reach prices held for a license** (`/grid?grid=spp`)

- It says: Nothing today: the page is in review
- Right: No held price for any visitor. Shown by running the site's own functions, not on the live site. The files and the way in are in `runs/c1003/held_page_files.md` on lab-desktop, not here, because this repository is public.
- Cause: `site/proxy.ts` lets a live page through before it reads the address's choices, and one drawing function has no license test.
- Mend: The license test in that function, and the held values out of the page files and their builder.

**C1003-181. Some method notes hold figures that are held for a license** (`/data/methods`)

- It says: The lines are in `runs/c1003/held_page_files.md` on lab-desktop, not here, because this repository is public
- Right: None of them in a public file or page.
- Cause: `held_public.py` reads tables and not sentences, and the site draws every method note as a page.
- Mend: Take the held figures out, and look for such sentences in every note before `/data/methods` opens. **For Samuel:** see question 11.

**C1003-105. The ERW is said to beat operators whose forecast is scored against another demand** (`/forecast`)

- It says: The ERW's was closer, in 19 of 64 places: California 3.30 percent against 10.02, SPP 3.75 against 9.09
- Right: The claim stands in 2 (PacifiCorp East and Western Lower Colorado). Against its own demand California's operator misses by 2.25 percent, and SPP's by 1.43: both closer than the ERW. The page's own check flags 17 of the 19. "The operator's was closer" held in all 45 places where it is said.
- Cause: `site/app/forecast/view.tsx:329-357` never reads the flag. The problem set "A forecast's report card" repeats it for California (4.08 against 4.71; on sound months the operator is closer).
- Mend: Name no winner where a month of the 30 days is flagged. In the problem set take Tennessee, or sound months only.

**C1003-237. Cards that Research hides open by their address** (`Research card: siting, the battery's swing`)

- It says: Not shown on `/research`
- Right: This card and the four on batteries have no line of their own in `release.ts`, so each address opens to every visitor on the day `/research` does. The other two siting cards have one and stay shut.
- Cause: `site/lib/release.ts:124`; `/research/card/[id]` tests only that the card exists, while `/research` asks `cardShown` (`researchhide.ts`), written for the ruling of 4 December that no battery page is named to a reviewer. Read in the code, not tried.
- Mend: A "review" line for each card that `cardShown` hides, or the same test on the card's own page. **For Samuel:** question 15.

**C1003-100. Gas in storage against "Normal" is not EIA's comparison** (`/supply`)

- It says: Lower 48, 11 December: 265 Bcf over normal (+7.6 percent), 187 over the year before (+5.2)
- Right: 221 (+6.3) and 163 (+4.5) by EIA's method: the same calendar date, worked between two weeks. The method gives the figures EIA printed for 16 January 2026 (2,924 and 2,888 Bcf); the page's gives 2,892 and 2,791. One region's word turns from looser to tighter; in five weeks of 2026 the national word would reverse.
- Cause: `back()` in `supply_page.py:138` steps 364 days. The hover (`page.tsx:34`), the method note and `decisions.ts` say it is EIA's way. Also `board_page.py:199` (the board's gas storage), `gas_balance_weekly.py`, `q_gas_storage.py:135`, `q_crude_stocks.py:72`.
- Mend: The calendar date for gas, in `compare()` and `season()`, and the three sentences.

**C1003-51. California's demand counts batteries charging, and calls it what customers use** (`/grid?grid=caiso`)

- It says: How much power customers use: peak 30,618 MW at 9:00 on 24 December; forecast error +7,272 MW (23.8 percent); evening ramps from -2,314 to +2,035 MW
- Right: CAISO's own demand at 9:00 was 23,212 and its peak 26,473 at 17:00. EIA's figure also holds batteries charging and pumps: 2,776 MW on average on 1 to 18 December, 8,890 at noon. Like for like, the forecast error is 0.6 percent, and the ramps are +5,789 to +10,329.
- Cause: `YourGrid.tsx:117`; `Conditions.tsx:175-187` sets that demand against a forecast without charging; `caiso_reliability.py:52`. Also `/conditions`, cost of power's load weights (a little low), and **`/forecast`, which shows the operator missing by 5.14 percent and the ERW by 4.14: the comparison flatters the ERW**.
- Mend: Say it beside the figure, take California's forecast error off, take the ramp less charging, take the operator's line for California off `/forecast`.

**C1003-52. The CO2 rate Samuel ruled for California is missing from "How clean, and when"** (`/grid?grid=caiso`)

- It says: Flat load 188.2 kg per MWh in 2024 and 178.4 in 2025; carbon-free 53.2 and 54.7 percent; cleanest hours of April 2024 at 8, 15, 16 and 17
- Right: 146.4 and 127.9; 60.0 and 65.3 percent; 12 to 15. The live monthly table is right, so the view disagrees with itself (May 2025: 79.6 and 139.7).
- Cause: `mix_clean.py:141` reads an old local carbon table, `mix_profile.py:267` keeps EIA's generation to December 2025, and no job runs the snapshot. Also `/cost-of-power`, "How clean?" and its row of seven grids.
- Mend: Refresh the table, take CAISO's supply from 12 December 2023, build and load. **A trap: `mix_clean.py:150` would shift the refreshed hours a second time; take it out.** Until then hide 2024 and 2025.

**C1003-140. The first figure a visitor meets is demand with batteries charging** (`/conditions`)

- It says: California, highest peak demand 31,755 MW, on 3 December; demand far above forecast at midday (10.0 percent on average)
- Right: 28,798 MW on 22 December, the hour from 18:00; 2.1 percent on California's own demand. The page never names charging.
- Cause: `conditions_page.py:123` and `:182`, `page.tsx:262` and `:94`, as C1003-51. `caiso_area_load_hourly` counts charging too and is no mend.
- Mend: California's own demand, or EIA's less the charging in `caiso_fuel_supply`; or open on Texas with California's demand blank.

**C1003-159. Rules withdrawn, delayed or only proposed are said to take effect** (`/policy`)

- It says: 28 December: the reactor regulator's AP1000 rule takes effect; 1 January: EPA's fuel standard reallocation takes effect
- Right: The first was withdrawn on 4 December. The second is a proposal; its date is April's final rule's. Three Energy Department rules shown for 28 December are delayed to 21 June 2027. Five of the ten lines to 31 January are false.
- Cause: `monitor_site.py:172` and `records.py:207` keep the dates of older documents; `MonitorCalendar.tsx:47` prints the newest title beside them.
- Mend: Drop a date that a later document ends, read "delayed until", and print each date's own document.

**C1003-160. Other agencies' permits are called decisions of FERC** (`/policy`)

- It says: Decision due: FERC, four lines in the first view
- Right: The permits of other agencies are due by then (18 CFR 157.22(a)); water certificates carry the same words. 66 steps to come in all.
- Cause: `warehouse/policy/fields.py:235` and `:240`; `policymonitor.ts:197`.
- Mend: Two kinds with their own words.

**C1003-161. A reactor's heat is given as its power, and other figures are not the notice's own** (`/policy`)

- It says: Largest of December: 3,354 MW and 3,000,000 Dth a day; 181,000 and 281,970 Dth a day
- Right: 3,354 is thermal, and the largest electric figure is 308 MW. 3,000,000 is a misprint of the notice ("300,0000"; 300,000 is likely, not proven). The last two are 194,400 and 311,970. Nine of 14 monthly MW maxima are wrong.
- Cause: `warehouse/policy/fields.py:372`, `:402`, `:414` and `:462`.
- Mend: A unit for thermal MW, no number with misplaced commas, and the new figure where a notice says from one to another.

**C1003-172. The page prints the carbon intensity it says it does not have** (`/events/caiso-heat-2020`)

- It says: No carbon intensity is drawn; then 305.93 kg a MWh, and a line of 14 days
- Right: Neither the figure nor the line. `/events/covid-2020` too.
- Cause: `event_window_daily` was built on 19 October; the ruling of 30 November is in the code and the table was never built again.
- Mend: Run `event_window.py` and `event_study.py`, then load; compare before and after. First make the build drop the same weekday on both sides when an hour is out, or California's lowest week of the COVID page moves from 12 April (right) to 29 March.

**C1003-198. The country's fall in demand counts a utility in one year and not the other** (`/events/covid-2020`)

- It says: 10.62 percent below at the lowest, 11.82 in one week, 6.06 in all; on the card of `/events` too
- Right: About 10.0, 11.1 and 5.35.
- Cause: Puget Sound has 48 of 2,207 hours of 2020 (`event_window.py:67-84`), as on `/demand` and `/explore/demand-growth`.
- Mend: Puget Sound's daily series, or the same authorities in both years.

**C1003-199. Power is shown going the wrong way** (`/events/covid-2020`)

- It says: The Midwest sends 3,892 MW to the central region
- Right: The central region sends 970 MW to the Midwest (2,140 GWh).
- Cause: Two hours of about 5.4 million MW on 17 March 2020; `region_files.py:624` does not screen pairs. Ten such hours in all, one in June 2025. The files behind `/supply` and the regions' trade on `/grid` hold them too; their figures were not read.
- Mend: Take the other side's report beyond 20,000 MW.

**C1003-173. California's hydro did not fall so** (`/events/caiso-heat-2020`)

- It says: Hydro 1,158.1 GWh below the baseline, net generation 813.2 above
- Right: About 235 below and 1,736 above, with the operator's own hydro. EIA has it in 13 of the window's 363 hours.
- Cause: `region_files.py` (`screened_region`, `event_doc`) does not know EIA's hole; `/events/covid-2020` too.
- Mend: Leave both cells out and say why.

**C1003-191. The car's prices are not the newest, and ten places turn** (`/play/ev`)

- It says: Power 18.16 cents (August), gasoline 3.995 dollars (9 November), called the newest; paid back in 3.6 years, worth 3,887 dollars
- Right: 18.64 cents (October) and 3.324 (21 December): 5.1 years and 1,333 dollars. 39 of 51 places are worth it, not 49: New York, Massachusetts, Illinois, Ohio, Michigan, Connecticut, New Hampshire, Rhode Island, Vermont and the District of Columbia turn.
- Cause: `site/data/ev_prices.json` is built by hand (17 November); prices also typed at `play/ev/Decisions.tsx:19` and `:23`.
- Mend: Build it each day and read the typed figures from it.

**C1003-41. Who sent out the most power: the figures are far from EIA's own totals** (`/grid?view=network`)

- It says: CAISO took in the most, 4,892 MW; PJM sent out the most, 3,577 MW
- Right: EIA's totals for that hour: 5,693 and 1,124. Over twelve months the grid named as the largest sender is EIA's in 64.5 percent of hours. PJM's own filings do not agree with each other, so 1,124 is what PJM files and not proof of the flow.
- Cause: Each tie is read from the authority first in the alphabet (`warehouse/derived/grid_network.py:161-164`, `pair_flows` in `network_hourly.py`), and the two ends can differ even in direction. It is said only in a closed fold. The ruling of 29 November (`rulings-decided-2026-11-29.md`) asked for the grid's own total beside the sum; it is not built. Also the network and exchange views of every grid, `/learn/problems` set E question 2, the replication file, and **the film on `/demos/network`, which is public now** (by its written list of figures; the film was not watched).
- Mend: Read EIA's total interchange (type TI) for the sentence and the table's first column. With no time, take the sentence out.

**C1003-226. A year is compared with itself** (`Research card: batteries and midday prices, by grid`)

- It says: From 13.8 times in 2026 to 13.8 times in 2026 to date
- Right: From 3.3 in 2025 to 13.8. On 4 January it will set 13.8 against three days of 2027.
- Cause: `batteries_lunch_grids.py:60` and `:217`: a year counts as whole at 90 percent.
- Mend: Whole only once it has ended, and no comparison with a year of a few days.

**C1003-57. ERCOT's queue is short by 131,627 MW** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 298,606 MW and 1,169 requests waiting, on all 14 ERCOT rows
- Right: 430,233 MW and 1,639 requests, as `/datacenters` prints for the same queue. SPP's and California's are two months old and dated.
- Cause: Signed agreements were counted as completed. The connector was mended on 16 November; `iso_queue_snapshot_summary` (6 November) and `headroom.json` (22 October) were not built again, and nothing schedules them.
- Mend: Build both, in that order, and put them in the daily run.

**C1003-126. SPP's curtailment of 2026 has its new western area in it** (`/curtailment/where-when`)

- It says: 2026: 11,848 GWh, solar 384; 2025: 11,600
- Right: The same area as 2025 gives 11,603 to 23 December, solar 185. `/curtailment` says 959,363 MWh for November where this page says 980,500.
- Cause: `where_when.py:98` adds the areas.
- Mend: One row for each area.

**C1003-127. The jump in SPP South's hours below zero is a change of market** (`/curtailment/where-when`)

- It says: 4.42 percent in 2023, 13.18 in 2024
- Right: The first is day-ahead, the second real time. In real time: 11.56 and 13.18; day-ahead: 4.42 and 5.98.
- Cause: The market is chosen year by year, and `iso_hub_prices_history_2018` is not read.
- Mend: Read it, and one market for a place.

**C1003-128. The ranking of places mixes day-ahead and real time, unmarked** (`/curtailment/where-when`)

- It says: 17 places in one order
- Right: Four of Texas's are day-ahead and 13 real time. All on day-ahead, California's SP15 passes SPP South and Houston's two fall to last.
- Cause: `ranks()` in `where_when.py` drops the market. By reading, "Where free energy is" on `/curtailment` does the same for Texas, said on hover only.
- Mend: Two lists.

**C1003-66. SPP's wind and carbon-free shares are up to six points low** (`/grid?grid=spp`)

- It says: Wind: October 2025 38.3 percent, December 41.1, January 2026 33.3; carbon-free in January 42.3; solar in March 0.86
- Right: SPP's own file: 42.4, 43.3, 39.1; 47.3; 1.59. Months without repeats agree to about 0.1.
- Cause: EIA repeats whole hours for days (243 hours in January 2026), and `flags()` (`warehouse/derived/mix_profile.py:245`) counts them as real. Also the clean view, `/cost-of-power/seller`, the Central region and `carbon_intensity_monthly`.
- Mend: **A choice for Samuel:** SPP's own file for the shares (better), or leave repeated hours out, which blanks five of the last 14 months.

**C1003-153. Some generation is counted twice in 35 states and places** (`/states`)

- It says: Delaware 5.1 TWh, 84.9 percent gas; District of Columbia 226,118 MWh, 38.3 percent gas; Utah 0.7 percent high; Alaska's 2025 2.3 percent high
- Right: 5.0 and 88.1; 208,408 and 41.5. 166 of 1,508 printed cells move; the national rows and Texas are right.
- Cause: `generation_mix.py` calls `write_csv` (`iso_prices.py:810`), which merges, without naming the rows that are gone, so 307 rows of 27 September stand beside the new ones. Also the grid page by state, `q_generation_mix.py`, `funfact.py`, `mix_views.py`. **Any other builder that writes a whole table through `write_csv` without `gone` can keep old rows in the same way: only two files in `warehouse/` pass it. The others were not searched**.
- Mend: Pass the dropped keys as `gone`, then build again; `mix_history.json` too.

**C1003-209. Faults called fixed still stand in three tables** (`/data/faults`)

- It says: 19 faults are fixed: no table shows the wrong figure
- Right: `ba_supply_monthly` still gives PJM 4,165,723 thousand MWh for October 2021 (55,905 by the rule) and New York 12,654,357 for February 2026 (12,268,881); `ai_power_regions` gives California's carbon as 142.8 (142.2); `event_window_daily` is C1003-172.
- Cause: `ba_supply.py`, `ai_power_regions.py` and `event_window.py` were not run after the ruling of 30 November; `faults.yaml` says fixed. The exchange view of `/grid`, a draft report, Ask and the downloads read them.
- Mend: Run the three and load; until then call entries 2 to 9 open.

**C1003-75. Choosing 2026 charges ten months as a whole year, for twenty years** (`/cost-of-power`)

- It says: A year's energy: USD 24.91 million; present value USD 218.02 million
- Right: 29.91 and about 261.8. Three labels also say "last twelve months" for any window chosen.
- Cause: `site/app/cost-of-power/model.ts:81` (k = 1); fixed words in `LoadScenarios.tsx`. By reading, the same in `seller/model.ts` and `battery/Scenarios.tsx:96`.
- Mend: Scale by the hours held, and take the labels from the window.

**C1003-210. "Every fault" leaves out at least seven of the publishers' own** (`/data/faults`)

- It says: Lists every fault
- Right: Missing: SPP's repeated hours (C1003-66, 141), Tennessee's 43,225 MW (92), the queue file's repeats (83), California's late hour from June 2022 (137), PJM's ties (41), Oregon's class (91), and a notice's misprint (161).
- Cause: `data/faults/page.tsx:48` and a list kept by hand.
- Mend: Add the seven, and write "recorded so far".

**C1003-212. Two in five of the tables "the tools read" cannot be read** (`/about`)

- It says: The tools read 97 tables, 20,056,008 rows
- Right: 57 are in the live set, 8,483,195 rows in the catalogue and about 1.44 million loaded. The other 40 have no row there, and Ask and the downloads refuse them.
- Cause: `site/lib/about.ts:21` does not test `in_live_set`. Also `/start` and `/data`.
- Mend: Count only those in the live set, or say "the catalogue lists".

**C1003-213. Tables called public that the license record does not clear** (`/about`)

- It says: 616 public tables, 178,828,531 rows
- Right: 557 and 173,561,070; of the other 59, 50 read "license needed". `/data` lists 117.
- Cause: `warehouse/metadata/build_status.py:244` counts a column of `coverage.csv`, not the verdict. Also `/start`, `/data` and `STATUS.md`.
- Mend: Count the verdict.

**C1003-218. The Northwest did not send out the most** (`Research: net electricity trade of the grid regions`)

- It says: The Northwest sent out 4,419 MW on average, the most
- Right: About 2,770 by its own ties and 2,787 by its neighbors' reports. The Mid-Atlantic is first, 3,727. California as the top importer stands. The 13 regions here add to about 300 MW; EIA's net imports are 1,573.
- Cause: `build_queue.py:398-428` takes EIA's total for the region, a sum of its members; about 1,650 MW of ties inside the Northwest do not cancel. The same total is on `/cost-of-power?view=allgrids` (Northwest 4.5 percent, 6.5 by ties) and in the Northwest's net imports on the event pages (Elliott 3,107 out, 1,349 by ties); `/supply` is right.
- Mend: Build it from the ties in `eia930_daily_interchange`, the mean of both reports; hold the finding back until then. Its "taken on" day is C1003-204.

**C1003-224. The share in the headline is of the hours when gas did not pay** (`Research card: does gas set the price less often?`)

- It says: Gas sets the price less often? In ERCOT the share rose to 52 percent in 2021
- Right: The figures are right (52.0, 32.7, 40.9) and are of the hours priced below a gas plant's fuel cost.
- Cause: `gas_sets_price.py:171`; `test_session30050_gas_headline.py` holds the words. Twice on `/research` too.
- Mend: "The hours priced below a gas plant's fuel cost rose to".

**C1003-227. An untrue sentence, and two trends the numbers cannot tell** (`Research card: batteries and midday prices, by grid`)

- It says: The years in which that fleet was built are not on the chart; California and SPP are flat; SPP from September 2024
- Right: 65 percent of the fleet came in the months drawn (11,306 of 17,502 MW). California's sign turns with whose load is used, and SPP's range is from 42 below to 77 above: neither can be told. SPP is held for 83 months from 2019.
- Cause: `batteries_lunch_grids.py:393` and `:112` (demand with charging, C1003-51). `negative_prices_west` and `peak_hour_grids` say the same of SPP.
- Mend: "About a third was built before"; the operator's own load; "cannot tell".

**C1003-228. The sign depends on a solar figure that curtailment has already cut** (`Research card: batteries and curtailment`)

- It says: Days with more charging see more curtailment, even with solar held fixed: 925 MWh more for each GWh
- Right: With solar as it was before curtailment, 520 MWh less (error 129 to 154).
- Cause: `batteries_curtailment.py:64` and `:82` hold delivered solar fixed; on `/research` too.
- Mend: Solar before curtailment, and drop "without either being wrong" here (`:151`) and in the hourly card (`:322`).

**C1003-232. Eleven authorities did not turn in the storm** (`Research card: who rescues whom`)

- It says: 6 authorities turned exporter during Winter Storm Uri, 5 turned importer; PacifiCorp East the largest new exporter
- Right: None held one sign in both years before it, on its own report and its neighbors', and then turned. PacifiCorp East sent 14,315 MWh a day in 2019 and took 15,029 in 2020. The large imports of ERCOT and SPP stand, and both already took more than they sent in 2020.
- Cause: `who_rescues_whom.py:113-119` pools the two years, and averages reports that disagree in sign. Also its table, its film's file and the card's other events.
- Mend: Ask for one sign in each year, in the mean and in its own report, and 1,000 MWh a day: none turns exporter and one importer.

**C1003-233. California's dearest hour moved later, not earlier** (`Research card: the dearest hour, by grid`)

- It says: Earlier in California
- Right: Later, past 22:00: peaks from 22:00 to 05:00 are 12.9, 19.4, 35.4 and 39.2 percent of days from 2023 to 2026. On a day from noon to noon the middle hour is 19, 21, 22, 23. Texas stands (17 to 19).
- Cause: `peak_hour_grids.py:208` and `peak_hour_moved.py:122` take a middle hour across midnight; `analysisflow.ts:34` still says five grids.
- Mend: "Past 22:00 in California", and a day from noon to noon.

**C1003-240. America did use more energy in 2025 than in 2000** (`Proposed finding 9: America uses no more energy than in 2000`)

- It says: No more energy than in 2000: 96.5 against 96.7 quadrillion Btu
- Right: 96.87 against 96.69; 4.1 percent more with wind, sun and water at the fuel they save.
- Cause: EIA's revision of 22 December; `docs/state/c980/findings/words.py:12`.
- Mend: "About as much energy as in 2000", 96.9 and 96.7, and the way of counting named.

**C1003-242. The two states are not even** (`Proposed finding 12: Texas makes almost twice as much wind and solar power as California`)

- It says: As a share of its own power, the two are even
- Right: California 43.6 percent and Texas 33.2 with rooftops, as in the first sentence and the chart. Even (34.1 and 32.6) only without them.
- Cause: `share_pct` in `figures.py` leaves out small solar; `words.py:21`.
- Mend: "Rooftops included, California makes more of its power so: 44 percent against 33".

**C1003-249. "Now six times" is last year's** (`Proposed finding 3: Texas now pumps six times as much oil as Venezuela`)

- It says: Texas now pumps six times as much
- Right: 5.92 in 2025. By month in 2026: 6.70, 5.93, 5.46, 5.32, 5.00, 5.04, 5.01, and 4.85 in August.
- Cause: `words.py:34`.
- Mend: "In 2025", or "now five times" with the months to August drawn, after EIA's release of 31 December.

**C1003-87. California's growth in demand is batteries charging** (`/demand, as metered and with the weather taken out`)

- It says: 2025 against 2019: +4.45 percent as metered, and +4.6 more than the temperature explains, a finding; 2024 and 2026 too
- Right: Without charging (1,621 MW on average in 2025): -2.1 percent, and -1.8, give or take 2.8: no growth in any year. Four of seven grids grew beyond temperature in 2025, not five.
- Cause: EIA's demand counts charging, as C1003-51. The metered view says it in one hover, the weather view nowhere. Also `/demand?view=country`, `/cost-of-power?view=allgrids` and Research's `q_demand_growth`.
- Mend: Take charging off before the fit in `demand_weather.py`; print the figure without it beside the metered one and in the ranking.

**C1003-83. 138 requests are counted twice, 104 of them in New York** (`/queues`)

- It says: A request is counted once. New York: 19.42 percent of 1,035 reached operation, 71.98 withdrawn; the United States 18.78
- Right: New York 11.09 percent of 938, and 79.42 withdrawn (gas 25, not 40; wind 17, not 29); the United States 18.41. Active MW and the median waits do not move.
- Cause: Berkeley Lab's file repeats them (New York 104, TVA 29, Puget 3, Duke 2) against its own codebook, and `prepared()` in `warehouse/derived/queue_summary.py` counts rows. Also `/queues/places` (TVA in operation 31,683 MW, should be 18,850), New York on `/cost-of-power`'s regions (withdrawn 87.1, should be 93.1), the finding `queue_divorce` (its 85 percent becomes 86) and the draft `ai-gigawatts`.
- Mend: One row for each operator and request number, the fuller one; build again. `queue_outcomes` must equal Berkeley Lab's own sheets and needs its own decision.

**C1003-146. Operating MW of three utilities count requests twice** (`/queues/places`)

- It says: TVA 31,683, Duke 14,448, Puget Sound 783
- Right: 18,850, 13,180 and 545.
- Cause: C1003-83.
- Mend: C1003-83.

**C1003-163. 61 generators are counted both as working and as planned** (`/companies`)

- It says: Entergy Texas: 2,527 MW planned, 6,436 in all
- Right: 1,221 and 5,130. 5,907 MW at 51 companies.
- Cause: The working list is October's and the planned one was read on 24 October (September's); `companies_page.py:177` takes the month from newer tables, so the page calls both October and its own warning stays blank.
- Mend: Run `companies.py`, then `companies_page.py`, from tables of one month, keep each list's month with the links, and put both on a schedule.

**C1003-203. A forecast stands as demand, and is a record on other pages** (`/demand, as metered and with the weather taken out`)

- It says: `/demand` with the weather taken out: SPP's winter peak grew 21.0 percent, marked a finding; 49,924 MW on 20 January 2026. `/datacenters`: MISO's peak of 2025, 120,343 MW
- Right: 10.6 percent; 45,624 on 26 January; EIA now has 118,661.
- Cause: EIA's adjusted column holds the forecast for whole days and `eia930_region_hourly.py:158` takes it as it is. Also `/demand` by country and `/conditions`; on this page the Midwest moves from 25.1 to about 25.2.
- Mend: Leave out six or more adjusted hours in a row that equal the forecast.

**C1003-91. The fastest growing industrial load is a change of billing class** (`/demand, consumption by state and by region`)

- It says: Oregon, industrial: +17.3 percent, first of the list
- Right: Flat on like months (+0.1 and +0.3 percent), and -1.6 over two years. Oregon's growth is commercial, printed as +0.9. Texas's commercial +8.0 is +0.6 with industrial added; South Dakota is +6.2 over one year and -0.8 over two. The other rows stand.
- Cause: EIA has revised 2025's months and not yet those to August 2026; one utility filed 1,263 GWh as industrial in 2024 and 1,790 as commercial in 2025. `site/app/consumption/view.tsx:84-88` and `:155` rank one class alone.
- Mend: Both classes together and the two-year change in each row; leave out a row whose two-year sign is opposite.

**C1003-92. An operator is said to miss a peak by 50 percent on one bad hour** (`/demand, consumption by state and by region`)

- It says: Tennessee, COVID-19: the peak missed by -50.26 percent
- Right: -1.77. EIA prints 43,225 MW for 21 April 2020, 14:00 UTC, between 14,516 and 14,733; the page's own table of years leaves it out. Seven more places move, among them Nevada in January 2026 (-33.69, should be -7.36) and Sacramento's area in Uri (-29.24, should be -1.77).
- Cause: `warehouse/derived/forecast_error.py:92-101` and `:182-183` do not screen demand.
- Mend: `impossible_hours.screen` first, with a test of one lone hour for small places, whose real hours the rule would drop.

**C1003-112. The fleet is said to earn more per MWh than the model** (`/cost-of-power/battery/awards`)

- It says: The fleet netted USD 45.97 per MWh against the model's 38.45, so price narrows the gap by 0.74
- Right: The fleet's figure pays for 0.71 MWh of charging for each MWh sold, the model's for 1.16. Charged alike the fleet nets about 36.5, and price widens the gap by about 0.19.
- Cause: `site/lib/storageawards.ts:320-321`, `Offers.tsx:72-73`; `tests/test_session116_page.py:246-247` and `:343` hold the old rule.
- Mend: Charge the fleet 1/0.86 MWh for each MWh sold, or take the price row out.

**C1003-101. Last week's reports are shown as the newest** (`/supply`)

- It says: Gas and crude of 11 December, futures positions of 16 December; crude -2.1, tighter
- Right: 18 and 21 December, out on 23 December: crude turned looser, West Coast refineries went from -8.0 to +5.6.
- Cause: Read on Saturdays only (`run_daily.sh:404`, `run_data_machine.sh:412`). The commission also issues more than one report a week now, and "period before" skips one.
- Mend: Refresh before it opens, then run when a report's hour has passed.

**C1003-102. Oil and gas production is from November's Outlook** (`/supply`)

- It says: Bakken crude 1,208 thousand barrels a day, -10, outside its range; Permian +15, looser
- Right: December's Outlook came out on 8 December: 1,227 and +3.5; Permian -1. All 12 rows moved and six words reverse.
- Cause: `classify()` in `scripts/sync.py:159` calls a table current when its rows and newest date are equal, so **any table a publisher revises in place can stay old on the data machine**.
- Mend: Compare the time it was read too; print the issue.

**C1003-106. "The last 30 days" were not forecast ahead** (`/forecast`)

- It says: Over the last 30 days the ERW's forecast missed by 4.68 percent
- Right: All 30 were run afterwards, as if made the day before. Texas has 9 made ahead, 4.56 percent (its operator 1.24); SPP 9, 6.08.
- Cause: `warehouse/predict/run.py:447`.
- Mend: Say so, and give the count and the error of those made ahead.

**C1003-116. A battery can put out more than its power allows** (`/battery/customer`)

- It says: With 800 kWh typed in the example: 800 kWh out in the peak hours, USD 18,193 a year
- Right: 100 kW gives at most 400 kWh in four hours: USD 11,830.
- Cause: `site/lib/customerbattery.ts:113-114` limits by the building only.
- Mend: Add power times hours to the limit, with its own sentence.

**C1003-122. "The costliest limit" is one case of a line, and not the costliest element** (`/congestion`)

- It says: The costliest limit was the line from Russett to S. Brown, 331,253
- Right: That is the line under one contingency. Taken whole the line is 355,949, and the Duncan transformer leads with 453,027.
- Cause: `site/app/congestion/page.tsx:164-167` leaves the contingency out.
- Mend: Name the contingency in the sentence.

**C1003-254. Heating oil is called diesel** (`/research, its charts and weeks`)

- It says: New York Harbor ultra-low sulfur diesel: 3.61 dollars a gallon (10 December), 3.25 (23 December)
- Right: EIA names that series No. 2 heating oil. Diesel was 3.81, down 0.25, then 3.37, down 0.35.
- Cause: `warehouse/analysis/watch.py:62-63` and `plain_names.json`. Also `/research/2026-W49`, the gallery and both pictures; `/board` is right.
- Mend: Series `EER_EPD2DXL0_PF4_Y35NY_DPG`; build the names and the gallery again and correct the stored charts.

**C1003-255. "Lower 48 battery discharge" leaves out the largest fleets** (`/research, its charts and weeks`)

- It says: 44,284 MWh a day in the week of 30 November
- Right: At least about 100,600: California, New York and PJM are not in it (32 percent of the MW), and one grid's charging is taken from another's discharge. It grew as grids began to report, 4 in November 2024 and 23 now.
- Cause: The label in `watch.py`. Also the Roundups of weeks 41 and 45 and the charts of 17 and 24 December; `/storage` says it rightly.
- Mend: Name the three and the netting.

**C1003-166. The "latest" certified price for Texas wells is three months old** (`/severance`)

- It says: Gas 1.36 dollars, oil 53.55, for August 2026; a gas well of 60 Mcf a day owes 1,266.03 dollars for later months
- Right: September 1.23 and 48.59, October 1.24 and 50.29, November 1.36 and 53.83; that well owes nothing.
- Cause: `site/data/severance_rules.json` (`certified`), typed again at `site/app/severance/Decisions.tsx:33`. Found on 16 November (`severance-faults-2026-11-16.md`, row 2) and not mended. Also a set of `/learn/problems` and `severance_screen.py`.
- Mend: Add the three months for both, and read them each month.

**C1003-137. 15 of the 38 alert days are read an hour late** (`/grid/caiso/alerts`)

- It says: -503 MW (-1,275 to 247); 6 September 2022 -1,452; 2020 +103; value USD -5.47 million
- Right: -480 (-1,186 to 213); -525; -117; -4.36 million.
- Cause: `flex_alert_scorecard.py:205-221` never sets the hours right, as C1003-53.
- Mend: Move demand an hour earlier from 2022-06-14 07:00 to 2025-12-02 23:00 UTC, but for 15 June 2022; build both tables, and change the typed figures. **Do not call today's `true_hours`: it starts in 2023 and gives a worse -671**.

**C1003-141. SPP's demand stands still for days** (`/conditions`)

- It says: 24 August 2021: peak 29,892 MW; 6 to 16 March 2026: 32,864 every day
- Right: 50,534 by SPP's own record; 31,312 to 40,582. 2,809 hours in 73 runs, 93 whole days.
- Cause: EIA repeats a value, and `impossible_hours.py` cannot see a run of equal hours. Also SPP's page file of `/demand`, `event_window_daily` (`/events`) and `eia930_daily_demand`.
- Mend: Leave out runs of six equal hours or more, there, for all who read it.

**C1003-182. ERCOT's wait leaves out every project that works** (`/explore/interconnection`)

- It says: 2021: 15 approved, a wait of 5.02 years; active and completed positions only
- Right: None of the 613 working projects that Berkeley Lab lists for ERCOT is in ERCOT's report, so the wait is of projects approved and not yet working. Berkeley Lab's median is 3.13 years on 45 projects; both together 3.45 on 60.
- Cause: `site/lib/explore/interconnection.ts:25`, `Decisions.tsx:27`, `queue_statistics.py:18`. Also `/map?tab=queues&iso=ercot` and "Completed" on Texas's grid page.
- Mend: Say that working projects leave the report; no wait for ERCOT, or another name for it.

**C1003-185. California's growth is batteries charging, unsaid** (`/explore/demand-growth`)

- It says: 2025 on 2019: 4.45 percent above; the Lower 48's 2020 3.30 below and 2021 3.26 above
- Right: About 2.1 below without charging; about 2.6 below and 2.5 above with the same authorities each year.
- Cause: C1003-51, and Puget Sound's missing 2020.
- Mend: As there; until then a sentence on the opening view.

**C1003-186. "Everything else" holds power as well as wires** (`/learn/bill`)

- It says: Everything else, 202.72 dollars: the wires, programs and credits
- Right: 36.48 of it is PG&E's charge for power above the wholesale price; Edison 44.03 of 201.65, San Diego 86.84 of 309.80, Oncor 35.01 and CenterPoint 31.77 of 75.87 each.
- Cause: `BillCalc.tsx:167`, `learn/bill/page.tsx:117`.
- Mend: The words of `site/lib/problems.ts:284`.

**C1003-187. More than half of each Texas bill is in no tariff** (`/learn/bill`)

- It says: Five real bills from the utilities' own tariffs
- Right: The energy charge, 54.42 of 95.27 dollars at Oncor and 51.18 of 95.28 at CenterPoint, is set so that the bill equals EIA's average for July.
- Cause: `learn/bill/page.tsx:80` and `:109`; also `problems.ts:280`.
- Mend: Say so in the first lines and on the two cards.

**C1003-192. Four flows do not add to the total beside them** (`/learn/problems`)

- It says: Tennessee's neighbors: 57, 2,561, 4,827 and -52 MW; total 5,807
- Right: Tennessee's own reports, 57, 732, 5,070 and -52, add to 5,807; the page gives the neighbors' reports, which add to 7,393.
- Cause: `storm-across-the-country.ts:118` reads `flow_mw`.
- Mend: `flow_mw_b`, and say whose report it is.

**C1003-193. The home battery does what its power cannot** (`/learn/problems`)

- It says: A 5 kW battery earns 0.492 dollars a day in October and 0.404 in November
- Right: 0.471 and 0.382: the answer moves all its power in one hour, which needs 14.2 kW.
- Cause: `battery.ts:610`; `check-values.mjs:913-920` repeats it.
- Mend: Spread it over hours at 5 kW.

**C1003-202. SPP's peaks of late January are repeated hours, and a sentence is broken** (`/events/cold-2026`)

- It says: 28 to 30 January: 35.4, 33.1 and 31.4 percent above; the highest carbon intensity "not held on ."
- Right: About 23.7, 24.3 and 26.8 (an estimate from SPP's forecast); 565.79 kg a MWh on 28 January.
- Cause: C1003-141; `eia930_all_emissions` lacks SPP from December 2025 to February 2026 by a rule since mended, and `EventWindow.tsx:113` has no guard.
- Mend: As C1003-141; write those days again; guard the sentence.

**C1003-258. A record given with the wrong record before it** (`/digest`)

- It says: 12 November: the record until now was 765,381 MWh, in July 2024
- Right: 1,034,451, in July 2026. August's 1,060,504 is still the highest, by 2.5 percent. The correction shows in the internal view only.
- Cause: `CORRECTIONS` in `research/page.tsx` is drawn for the newest chart only.
- Mend: The line in `ISSUE_NOTES` (`site/lib/digest.ts:487`).

**C1003-145. The share of people outside the seven grids is worked from the wrong thing** (`/queues/places`)

- It says: California 0.1 percent, Kentucky 82.1, Missouri 5.1; Oklahoma and Maine not listed
- Right: By customers in EIA's survey: 18.1, 57.1, 24.9, 8.0 and 6.5; Arkansas and Iowa are missing too.
- Cause: `eia_county_region.py:154-157` gives a whole county to the utility area with the most customers in the whole state, so Los Angeles goes to California's operator. `/states`, "Who operates its grid", takes the same (California 99.93 percent).
- Mend: `queue_places.py:81` from the survey's customers by state, and the column renamed. `ba_counties.csv` is no mend (it gives California 30.6).

**C1003-20. "Price years" offers part of a year as a whole one** (`/cost-of-power/seller`)

- It says: California 2024: 11.26; 2026: 21.83. Texas 2026: 47.04
- Right: The page's own chart has twelve months of 2024 at 19.39; to October 2026 is 25.99, and Texas 51.74. A reader who picks California 2024 prices every year of the plant's life on four months: coverage -0.02, not 0.10.
- Cause: `price_years_by_window` was built on 27 November from a snapshot of 4 October, and nothing schedules it.
- Mend: Compute the choices from the page's own months and offer whole years only.

**C1003-11. Texas power on the price board is a day behind, against the board's own week table** (`/board`)

- It says: ERCOT day-ahead 27.88, 24 December, day +13.36; spark spread 8.98
- Right: 9.37 for 25 December, day -18.51, spark spread -9.53; the tables held it an hour before the build and the page's own week table prints 9.37. 62 daily power rows are behind.
- Cause: `page_keep.py:84` keeps the old row whenever the runner's history is shorter, and `:138` then holds Henry Hub and every spark and heat row to it. ERCOT was behind in all seven builds checked since 18 December.
- Mend: Join the new days to the held series and work the row out again.

### A statement is untrue (94)

**C1003-24. The Texas storm case pays reserve prices that today's cap forbids** (`/cost-of-power/battery`)

- It says: reserve prices stood near the cap (February 2021); one repeat of that week pays USD 3,105.51 per kW
- Right: The cap was 9,000 and Responsive Reserve cleared above it in 114 of 120 hours, up to 25,674. Prices are now held to the cap, 5,000, falling to 2,000 after 12 hours: the week would pay at most about 1,274 per kW. The page's lifetime value goes from -58.4 to +33.2 million with one repeat as printed, and stays below zero (-20.8) when capped.
- Cause: `site/app/cost-of-power/battery/page.tsx:248`, `finance.ts:96`, `Scenarios.tsx:365`.
- Mend: Say the prices went far above the cap; show the capped figure, or say beside it that today's rules forbid it.

**C1003-76. "Off in the 100 most expensive hours of each year"** (`/cost-of-power`)

- It says: Off in the 100 most expensive hours of each year: USD 31.66 against 33.93
- Right: The figures are right and the words are not: the hours are picked from day-ahead prices and 38 are among the 100 dearest. Hindsight with 100 hours saves 4.04, not 2.27; the page's "foreseen" 4.34 uses 119 hours.
- Cause: `model.ts:170`, `site/lib/datacenter.ts:33` and `:280`, as C1003-71.
- Mend: "Off in up to 100 hours a year, chosen from day-ahead prices".

**C1003-31. Records set on days when the data was misfiled** (`/grid?grid=ercot`)

- It says: ERCOT, lowest share of natural gas in an hour: 1.0 percent, 22 January 2020; cleanest hours of 2019 and 2020
- Right: 7.1 percent, 18 March 2025. On five days (18 December 2019; 8, 15, 22 January and 18 March 2020) EIA files ERCOT's gas under "Other". SPP's highest day of solar is false in five years too: EIA repeats one value all night, 34,656 MWh on 4 June 2026 against a true 26,785 on 17 October 2026. Four more records, of grids whose own data is held, have the same fault.
- Cause: `warehouse/derived/mix_views.py:221-233` and `mix_profile.py` `flags()` drop only zeros; `site/data/mixplus` was last built on 6 October. The five days are also in ERCOT's monthly mix and carbon rate (January 2020: 334.9, about 352 without them).
- Mend: Rank no hour that repeats all night, no day with sun at night, no ERCOT hour with "Other" over 10 percent; build the files again; add the days to the known faults.

**C1003-12. The data machine still holds the closed-day gas prices, and could bring them back** (`/board`)

- It says: Henry Hub, 12-month mean 3.38
- Right: 3.39 on 249 trading days; the board's series holds 7 closed days, 3 July and 7 September 2026 among them. The live set is mended.
- Cause: `scripts/sync.py:159` calls the longer, unmended local `eia_fuel_spot_prices` "ahead" and never replaces it; its log advises uploading it, which would undo the mend. Inferred, not seen: after EIA's next release the table reads as "diverged" and Henry Hub and the spark rows could stand at 22 December across the opening.
- Mend: **Before the next nightly run: do not upload it; build `eia_fuel_spot_prices` from the archive on the data machine.** Then let the later retrieval win in `classify`.

**C1003-188. Charges that end, still in the bill** (`/learn/bill`)

- It says: Oncor 95.27 dollars; CenterPoint 95.28
- Right: 93.09 from 1 January, when a surcharge has ended; 95.45 since 13 November, when a refund did. California's rates often change on 1 January too.
- Cause: `bill_rules.json:556`: a line has no last day.
- Mend: A last day on such lines; read the five tariffs again in January where their terms allow it.

**C1003-215. A link that has ended, and daily things that have stopped** (`/start`)

- It says: The review link works until the end of 17 December; one finding a day; a daily digest
- Right: The day has passed; 14 findings and none since 17 December; the newest digest is of 12 November.
- Cause: `site/lib/reviewer.ts:25`, `site/app/start/page.tsx:177` and `:202`; `site/lib/tour.ts`, `site/app/tour/page.tsx:23`. The same words on `/tour`, `/privacy`, `/research`, `/digest`, `/roundup` and `/subscribe`.
- Mend: Hide the line once it has ended; date the findings; say that the digest is paused.

**C1003-32. What is being built: nuclear shown as hybrid, hydrogen as hydro** (`/grid?grid=ercot`)

- It says: hybrid 2 projects, 2,657 MW; hydro 2 projects, 1,312 MW
- Right: Nuclear 2 projects, 2,656.5 MW (a turbine upgrade at South Texas and Blue Energy Center); hydro 1, 1,232 MW; other 5, 279.6 MW; no hybrid.
- Cause: `warehouse/derived/energy_projects.py`, `QUEUE_TECH`: "other than Combined-Cycle" matches gas and "hydro" matches "hydrogen". `/map` and every reader of `technology_group` takes it.
- Mend: Read ERCOT's fuel before " - "; match `hydro(?!gen)`.

**C1003-42. The balls keep one hour's carbon color for a whole week** (`/grid?view=network`)

- It says: 117 to 341 kg CO2 per MWh; Texas the reddest at 341
- Right: The hour is 23:00 UTC of 23 December, sunset in Texas (22 December for California, unsaid). Over the day Texas averages 212 and over the week 281, fourth of seven; MISO is the highest on both. The week runs from 83 to 571.
- Cause: `Network.tsx:167`, `latest()` in `grid_network.py:182-198`; also the map, the gravity view, the hover and the panel.
- Mend: Color by `carbon_intensity_daily` of the day shown, as the stories do.

**C1003-58. Orders that only open a case are shown as the newest decided rule** (`/cost-of-power?view=allgrids and view=grids`)

- It says: Newest decided: SPP, docket 60332; California, EL26-71
- Right: The first is a procedural order and the second opens a proceeding. SPP's newest decided in the file is ER26-247-000, 14 January 2026; California has none.
- Cause: `status_class` in `data/datacenter/rules.json`, read at `lib/siting.ts:636`; "Your load" reads the same file.
- Mend: Set six such rows to open.

**C1003-7. The owners tab is two inventories old, under the words "Operating MW today"** (`/storage`)

- It says: 56,121 MW, 662 companies, ten largest hold 18.1 percent; Florida Power & Light fifth with 1,014.5 MW
- Right: November's inventory, which the other two tabs show: 58,038 MW, 682 companies, ten largest 18.9 percent; Florida Power & Light second with 1,834.0 MW.
- Cause: The step runs monthly, before EIA's release (`run_data_machine_tables.sh:142`, `:175`). October's copy was left on the branch `wip/red-dm-2026-12-04`. Ask reads the live table, which stands at October.
- Mend: Run the step daily, build `site/data/storage_owners.json` again once, and drop "today" (`owners/view.tsx:131`).

**C1003-25. USD 1.64 billion supposes the 2021 storm every year for twenty years** (`/cost-of-power/battery`)

- It says: At 2021's prices the project's lifetime value is USD 1.64 billion
- Right: The sum is right and the sentence leaves out that 2021 is repeated 20 times. 2021 once, then the last twelve months, gives 178 million. The lead and three more sentences say "earned" of a modeled plant.
- Cause: `Scenarios.tsx:537`, `:542`, `:196`; `page.tsx:214`, `:274`.
- Mend: "If every year were like it", and "would have earned".

**C1003-59. Gaps in what a utility files are shown as its forecast error** (`/cost-of-power?view=allgrids and view=grids`)

- It says: Operator's forecast error: Duke Energy Florida 23.68 percent, Colorado 14.12, SPP 8.53
- Right: Duke's filing is below demand in every hour (3.85 percent once set to the same level). Colorado, Salt River, California, SPP and LG&E are largely gaps of level too. ERCOT, PJM, MISO and Southern stand.
- Cause: `siting_regions.py:1125-1141` drops the flag that `/forecast` prints.
- Mend: Carry the flag into the cell.

**C1003-67. SPP's forecast error is not a miss** (`/grid?grid=spp`)

- It says: Forecast 47,178 MW, demand 40,669, error -16.0 percent
- Right: SPP's own forecast for the hour was 40,131, a miss of 1.0 percent. What is filed with EIA has run 4 to 14 percent above SPP's own since May 2025; why is not known.
- Cause: `site/components/grid/Conditions.tsx:133-187`; `/conditions` reads the same filing.
- Mend: Read `spp_mtlf_hourly`, or show no error and say why.

**C1003-26. California's "Price years" disagree with the page's own figures** (`/cost-of-power/battery`)

- It says: Last twelve months 80.12; 2026 71.68; every month 102.08
- Right: 81.18, 77.69 and 101.64; the page prints the first two itself. `/cost-of-power` has the same (34.07 beside 33.93).
- Cause: `price_years_by_window` is built by hand, last on 27 November.
- Mend: `scripts/price_years_rebuild.py --apply` before 4 January, then a daily step.

**C1003-46. Two utilities with signed load are shown as "none stated"** (`/datacenters`)

- It says: Signed: none stated, for ComEd and CenterPoint Houston
- Right: ComEd's own deck, which the page links, says about 45 percent of about 9 GW has signed security agreements; the ERW's table holds 6,500 MW under agreement. CenterPoint's quarterly report says its 12,000 MW, shown as "asked for", has executed agreements. Which of ComEd's two figures to print is a choice.
- Cause: Lines chosen by hand in `lines_980.csv`; `UtilityFilings.tsx:56` prints "none stated" for any gap.
- Mend: Add both lines; print "not shown" where a figure is held and not drawn.

**C1003-138. Seven of the "38 alert days" had no Flex Alert, and only such days are valued** (`/grid/caiso/alerts`)

- It says: Over 38 alert days, Flex Alerts
- Right: 31 had one: -321 MW (-1,096 to 468); the other seven -1,332. The only four days given dollars are among the seven.
- Cause: `page.tsx:188` and `:320`.
- Mend: "31 of them with a Flex Alert" and "none of these four days had one".

**C1003-93. "The three coldest whole days" leave out the coldest** (`/demand, consumption by state and by region`)

- It says: Tennessee: 16 January 2024, 14.1 F
- Right: 23 December 2022, 7.4 F, the page's own day of most demand. The Carolinas lack 24 December 2022, and Texas lacks 15 and 16 February 2021. No reader is told.
- Cause: An hour of weather counts only if every station holds it (`noaa_region_weather.py`), and a day needs 20 of them (`forecast_error.py:138-147`).
- Mend: Take hours with 80 percent of the stations' weight, and name the days left out. The weather table itself feeds other fits: change it only by a ruling.

**C1003-53. California's evening ramps of the 2022 and 2024 peaks are read an hour late** (`/grid?grid=caiso`)

- It says: 6 September 2022: 6,269 MW; 5 September 2024: 9,530
- Right: 3,485 and 7,477. EIA's California demand is an hour late from 14 June 2022 to 2 December 2025; the site's known faults say from 1 November 2023, which is right for generation only.
- Cause: `caiso_reliability.py` never calls `true_hours`. The late hours are also in `/grid/caiso/alerts`, `/demand` for 2022 and 2023, and the hourly curve of the 2022 heat event.
- Mend: A start date of its own for demand, there and in the known faults.

**C1003-33. California's row shows the EIA series the site says it withholds** (`/grid?grid=ercot`)

- It says: California: natural gas 43.5 percent, solar 22.2 percent (24 December)
- Right: EIA's figures for California broke on 16 December 2025 (554 to 454 GWh a day). By CAISO's own supply gas was 40.6 percent on 23 December where EIA gives 43.9. The California page withholds the series for this reason.
- Cause: `MixTable`, `site/components/grid/Conditions.tsx:288`, lacks the test that line 229 has. It stands on every grid's mix view, the Lower 48's and California's own.
- Mend: Withhold the row, or draw `caiso_fuel_supply`.

**C1003-88. California's peaks of 2022 and 2023 are timed an hour late** (`/demand, as metered and with the weather taken out`)

- It says: 6 September 2022, 17:00; 16 August 2023, 18:00
- Right: 16:00 and 17:00; California's own list says 16:57 and 17:59. The MW stand.
- Cause: `warehouse/derived/caiso_join.py:365` starts at November 2023, as C1003-53.
- Mend: As C1003-53, and the "late-hours" decision in `site/lib/decisions.ts`.

**C1003-60. The Northwest's carbon rate is a tenth too high** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 256.2 kg per MWh; peak 60,319 MW
- Right: 233.9, from EIA's own sheet; 66,146. The other twelve regions are within 0.4 percent.
- Cause: `siting_regions.py:1296` divides the whole region's CO2 by 91.4 percent of its demand; 2021 to 2025 are high too.
- Mend: Divide by the demand in EIA's workbook.

**C1003-129. "The newest whole year" is not over** (`/curtailment/where-when`)

- It says: 2026, in all 17 rows
- Right: 8,400 to 8,568 of 8,760 hours. In 2025 SPP North is second, here sixth. It heals on 1 January and returns each December.
- Cause: `where_when.py:148` and `:104`.
- Mend: Whole only once the year has ended.

**C1003-154. Natural gas of 2025 is from before EIA's revision** (`/states`)

- It says: Texas homes 221.5 billion cubic feet, industry 2,047.0; the country's industry 8,626.1
- Right: 211.9, 2,033.1 and 9,016.0; 221 of 260 cells move.
- Cause: Both tables were read once, on 21 October, and are on no schedule. Also `gas_balance_weekly.py`.
- Mend: Read both now and again after EIA's release of 31 December, then put them on a schedule.

**C1003-167. New Mexico's rates are last year's** (`/severance`)

- It says: Latest published table; Rio Arriba, 1,000 barrels: 7,489.60 dollars
- Right: A table for September 2026 to August 2027 is out; 7,691.33. 11 of 35 district rates moved; the state's own did not, so the page's opening figure of 6,381.73 stands.
- Cause: The same file; words at `page.tsx:87`, `lease/view.tsx:46` and `Decisions.tsx:53`.
- Mend: The new rates and dates.

**C1003-176. "The price tells the emergency" is untrue** (`/events/ercot-heat-2023`)

- It says: The price tells the emergency
- Right: 17 August reached 5,054.88 dollars and 30 August 5,009.63 without one, the cap being 5,000. The market monitor names ERCOT's own cut of 1,500 MW for a limit on its lines on 6 September, and that summer's new reserve.
- Cause: `ercot-heat-2023/page.tsx:61-64`, `docs/methods/events.md:105`.
- Mend: Those days, the cap and the monitor's cause in place of the sentence.

**C1003-179. California's demand and gas are not compared like with like** (`/events/east-heat-2025`)

- It says: Demand 2.0 percent below, gas 468.6 GWh below
- Right: About 5.8 percent and 1,020 GWh below. Charging is in EIA's demand of 2024 and 2025 and not of 2023 (part of 2024's is an estimate).
- Cause: As C1003-51; the day EIA began to count it is not known (between September 2023 and June 2024).
- Mend: The operator's own supply, or both cells left out.

**C1003-68. SPP's highest hour of wind is not the highest** (`/grid?grid=spp`)

- It says: 24,779 MW, 3 September 2026
- Right: 26,086 MW, 20 December 2025, 00:00 UTC, in SPP's own files. EIA repeated 15,786 through that storm. Solar's highest hour is out of date too (2,724; EIA now 3,011).
- Cause: `warehouse/derived/mix_views.py:221-233`; files of 6 October, as C1003-31.
- Mend: Build again with SPP's file, or with a note. A plain rebuild would make 10 December 2026 the top day of solar on a bad figure of EIA's.

**C1003-162. Comment periods that have closed are counted as open** (`/policy`)

- It says: Open for comment: 15
- Right: 1 on 25 December; 12 have closed and 2 have no date. "In effect" is untrue of the three delayed rules too.
- Cause: `warehouse/policy/fields.py:209`, `policymonitor.ts:29`.
- Mend: "Comments closed" by the day the page is read.

**C1003-194. "The latest complete month" is not** (`/learn/problems`)

- It says: October 2026: solar's price is 72.25 percent of the mean
- Right: Right for October. November is whole: 59.95 percent.
- Cause: `merchant_snapshot.json` is of 30 November and its builder is switched off (`run_data_machine.sh:605-632`). Also `/cost-of-power/seller`.
- Mend: Build it again, or give its date.

**C1003-89. The Lower 48's fall of 2020 leaves out Puget Sound Energy** (`/demand, as metered and with the weather taken out`)

- It says: 2020 -3.30 percent, 2021 +3.26
- Right: About -2.6 and +2.5. EIA's hourly file holds 109 of the year's 8,784 hours for Puget; its daily one holds all. 2025's +7.03 stands.
- Cause: EIA's national total lacks it. Also `/explore/demand-growth`, `q_demand_growth`, and `/events` on COVID-19 (-6.06 percent, about -5.3 with Puget).
- Mend: Add Puget's daily figures, or a note beside both years.

**C1003-107. "The filed forecast is not the operator's own" is false for California and Texas** (`/forecast`)

- It says: In those months the filed forecast is not the operator's own forecast
- Right: California's equals its own in 720 of 720 hours; EIA's demand is what differs. In February 2021 Texas cut load. True for SPP.
- Cause: `lines.tsx:307`; `tests/test_session10409_forecast_lines.py:60` holds the words.
- Mend: "The two do not measure the same demand, or demand was cut".

**C1003-204. LNG's share of 2025 is from before EIA's revision, and its date is not the publisher's** (`Research: LNG exports as a share of gas production`)

- It says: 14.0 percent, taken from the publisher on 6 November 2026
- Right: 13.9 (13.929). Production was read on 21 October; 6 November is when our table was made. Three more findings give a wrong day: ERCOT's midday price, net trade by region, and the reactors.
- Cause: `facts()` of `build_queue.py:65` takes the newest day of any row in the table; production is on no schedule (C1003-154).
- Mend: Read production again, build again, and date a finding by the rows it draws.

**C1003-13. World Bank prices stop at September and are not marked old** (`/board`)

- It says: Brent 116.80; LNG Japan 14.25; Europe less US 22.47, Japan less US 11.30, Japan less Europe -11.17
- Right: November is published: Brent 95.3, LNG Japan 16.66 (September itself revised to 16.26), spreads 25.43, 13.72 and -11.71. 16 rows.
- Cause: No schedule runs `wb_pink_sheet.py`, and its line 126 would use October's saved workbook again. The 132-day limit marks the rows only from 12 January.
- Mend: Ask for the workbook afresh, on a schedule, with a limit of about 75 days.

**C1003-95. The comparison of hubs is a month old, and a name changes** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: Twelve months to October 2026: most hours below zero, SP15, 11.79 percent
- Right: To November: SPP South, 12.27 (SP15 11.87). In real time for the month the widest day goes from SPP North to ERCOT's West zone.
- Cause: `price_compare` runs only on GitHub's machine, which lacks one table and skips it; the file is of 30 November.
- Mend: A step in `run_data_machine.sh`, and one rebuild. ERCOT's hubs then read "not held" for November until C1003-80 is answered.

**C1003-205. Closed reactors count as reactors at zero** (`Research: reactor power level by week`)

- It says: Highest week 97.4 percent, lowest 78.7
- Right: 98.1 and 79.1 without the five that had closed; the weeks stay. 2020 goes from 89.4 to 91.4 and 2021 from 90.2 to 91.7.
- Cause: `f_reactor_weeks` (`build_queue.py:259`): the regulator goes on listing a closed unit at 0. `test_r6` of `test_session12603_hostile.py` holds the old figure.
- Mend: Leave out a unit's days after it closed.

**C1003-108. California's highest hour is demand with batteries charging** (`/forecast`)

- It says: 27,016 MW at 14:00
- Right: Customers' demand was highest from 17:00 to 19:00 on all 30 days, 27,266 MW on average.
- Cause: As C1003-51; the page never names batteries.
- Mend: Say so under the figure, or leave it out.

**C1003-219. The CO2 does not end in 2022, and is divided by too many MWh** (`Research: power's CO2 per MWh`)

- It says: CO2 data end in 2022; 362 kg a MWh
- Right: Only that table ends. EIA gives 389 for 2022, 356 for 2024 and 359 for 2025; 3.7 percent of the MWh here are of plants whose CO2 is left out.
- Cause: `build_queue.py:368-389`.
- Mend: `eia_power_co2_state_annual`, held to 2024.

**C1003-113. "A floor on market revenue" is not a floor** (`/cost-of-power/battery/awards`)

- It says: So this is a floor on market revenue
- Right: At the hub's price, real time took money away on 26,918 of 68,255 days of a battery, and from 72 of 342 batteries over the whole 208 days. The fleet as a whole gained in each month.
- Cause: `page.tsx:158-159` and `:201`, `RealTime.tsx`; `tests/test_session115_page.py:112` and `:121` ask for the word.
- Mend: "One part of market revenue; real time can add or take away".

**C1003-220. A year behind EIA on the finding that leads Research** (`Research: coal consumption by country`)

- It says: 2024: world 9,718 million short tons, South Africa 184.3
- Right: 9,715 and 183.6 now; 2025 is out: India still second with 1,365, and Turkey takes eighth place from Germany.
- Cause: The table was last read on 23 October.
- Mend: Read again and build for 2025.

**C1003-117. A visitor's own bill keeps Seattle's 26 days** (`/battery/customer`)

- It says: On your numbers
- Right: With all six bill and battery numbers typed over, the days stay 26: a Monday to Friday customer reads 12,028 where 21 days give 10,774.
- Cause: `Calc.tsx:20` and `:40`.
- Mend: Count the days among the example's numbers.

**C1003-221. The report it cites gives another wait** (`Research: the wait from request to operation`)

- It says: 5.4 years in 2025
- Right: Right by our rule, on 163 requests: ERCOT 69, PJM 47, the Southeast 19, California 14, SPP 11, the West 3, none from the other three. The report says 61 months and a slight fall, because it counts 128 of SPP's that its own file marks withdrawn or active.
- Cause: `build_queue.py:465`; `/queues` has the same figure.
- Mend: Both figures and the counts in the source line; "requests", not "plants".

**C1003-118. The footer says every number is read from the ERW's tables** (`/battery/customer`)

- It says: Every number on this site is read from the ERW tables
- Right: Untrue here ("No ERW table is read on this page") and on `/severance`, `/learn/bill`, `/play/battery`, `/play/ev`, `/impact` and the `/cost-of-power` pages, which take typed or cited numbers. It is on every page, the public `/demos` too.
- Cause: `site/app/layout.tsx:47`.
- Mend: Add: "unless the page says that a number is typed, assumed or from a cited document".

**C1003-225. Gas at Henry Hub stands for gas in Texas, and five years of SPP are missing** (`Research card: does gas set the price less often?`)

- It says: ERCOT 40.9 percent in 2025, 38.8 in 2019; SPP from 6 July 2023
- Right: 31.9 and 27.7 at what Texas's plants paid; the note warns only of dearer gas. SPP is held from July 2018: 46.0, 36.8, 53.3, 52.3 and 35.6 for 2019 to 2023.
- Cause: `gas_sets_price.py:37`.
- Mend: Both prices, or the warning both ways; read `iso_hub_prices_history_2018`. Draw no bar for 2027 before the year is whole.

**C1003-21. "Every month held" is only the full years** (`/cost-of-power/seller`)

- It says: Every month held: 130.80 (Texas solar), 29.66 (California)
- Right: 130.80 averages 84 of 100 months; all 100 give 121.51. California's is 2025 alone, 12 of 39 months.
- Cause: `price-years.mjs:124`, `site/lib/priceyears.ts:83`.
- Mend: Say "Every full year held, averaged".

**C1003-123. SPP's 2014 counts limits that were only watched** (`/congestion`)

- It says: 501 constraints, 49,355 constraint-hours
- Right: 467 and 32,759: SPP marks 16,596 rows MONITORED, all with a price of zero, March to August 2014. The second of "bound most" never bound.
- Cause: `congestion_page.py:170` and `:172` never read the state; also `constraints_binding_monthly`.
- Mend: Leave those rows out.

**C1003-230. "Over the same years" are not the same years** (`Research card: batteries and midday prices in ERCOT`)

- It says: A fleet of November 2026 beside a multiple of 2025
- Right: 13,909 MW at the end of 2025. 2026 to date is 23.8 times, about twice 2025, and no sentence says so. The fleet is C1003-147's too.
- Cause: `batteries_lunch.py:237`.
- Mend: The same dates, and 2026 named.

**C1003-54. A stored answer of Ask is no longer true** (`/grid?grid=caiso`)

- It says: 69 monthly values; the lowest before 2026 is 94.5725, May 2019
- Right: 53 values; 79.6187, May 2025. The answer on SP15 for March 2025 is partly old too.
- Cause: q12 and q15 in `eval_s302_fixtures.json`.
- Mend: Take both off, or run them again.

**C1003-234. California's first full year, a cause, and a month** (`Research card: the dearest hour moved`)

- It says: The first full year is 2025; a later peak is what a solar-heavy grid does to prices; inventory of August 2026
- Right: 2024 (366 days, 48.1 percent in the evening), which the chart leaves out; the next sentence says that no cause is shown; the inventory is November's, on both cards.
- Cause: `peak_hour_moved.py:197-216`, `peak_hour_grids.py:284`.
- Mend: The first year of 300 days; drop the sentence; print the table's month.

**C1003-109. PJM's operator is said to miss the peak's hour, on clocks that differ** (`/forecast`)

- It says: Its hour, exactly: the ERW 50.5 percent, PJM 12.4
- Right: With PJM's filing moved by one hour it is 63.2, and the order turns. California before December 2025 and Arizona are the same. Which clock is wrong is not settled.
- Cause: The two series are stamped an hour apart.
- Mend: "Not compared" for PJM, Arizona, California and their regions.

**C1003-235. "Worst" and "most" pass over this year and SPP** (`Research card: hours below zero in the west`)

- It says: West's worst year was 2022 with 1,014 hours; in 2025 West still had the most
- Right: 2026 has 1,047 already, in the same paragraph. In 2025 SPP North, on the card, had 1,044 and West 637.
- Cause: `negative_prices_west.py:114`, `:148` and `:167`.
- Mend: Count this year; "of ERCOT's hubs".

**C1003-47. Five companies with figures are left out and not named** (`/datacenters`)

- It says: Missing: Google with Black Hills
- Right: Arizona Public Service (5,800 MW committed), WEC in Wisconsin (3,200 and 1,300), Black Hills (over 3,000), ALLETE and Otter Tail have figures and no line.
- Cause: Typed words in `UtilityFilings.tsx`, and `lines_980.csv`.
- Mend: Draw Arizona and Wisconsin, name the rest.

**C1003-238. One day is almost half of the widest node** (`Research card: siting, the battery's swing`)

- It says: PALACIOS_RN, 105.86 dollars; a few days
- Right: 46.7 percent is 26 January 2026. Without it 56.56, 52nd of 195, and JUNCTION_RN leads with 86.36.
- Cause: `siting-card.mjs:183`; the node list of all grids too.
- Mend: Name the day.

**C1003-84. The words on hybrids are not true of ERCOT** (`/queues`)

- It says: ERCOT's count one figure; 1,507 requests, 326.2 GW, with a battery of no stated size; the summary does not say how
- Right: ERCOT files the solar and the battery as two requests, each with its MW. Without them it is 968 requests and 210.6 GW. The file's codebook does say how.
- Cause: `site/app/queues/page.tsx` lines 32, 246, 271, 286, `site/lib/decisions.ts`, the method note; `tests/test_audit_queues_1.py` holds the wrong words.
- Mend: Words only.

**C1003-244. The rig count is Baker Hughes's, and the title names neither kind nor year** (`Proposed finding 14: more oil with fewer rigs`)

- It says: 71 percent fewer rigs; public
- Right: Oil rigs, in 2025. EIA's page says "used with permission", and its page on reuse says that such items may need the owner's leave. Our record calls the table public on EIA's sentence alone; ICE's prices, in the same case, are held.
- Cause: `docs/licenses.md:2794`. The table is also in the live set, the Redivis lists and the package.
- Mend: **For Samuel:** question 16. "Oil rigs" and 2025 in the title.

**C1003-14. Off-peak moves compare a holiday's 24 hours with a night's 8** (`/board`)

- It says: SP15 off-peak: day -25.63, week -24.06; SPP North 7-day average 10.11
- Right: On the same 8 hours -9.18 and -7.62. SPP North's average by hours is 13.87, as the page's week table says.
- Cause: `board_page.py:185` gives a day of 24 off-peak hours the weight of a night of 8.
- Mend: Weigh the averages by hours. Whether to leave a move blank between a holiday and a weekday is Samuel's to say.

**C1003-147. A Washington utility is shown with batteries that stand in Texas and Arizona** (`/storage/places`)

- It says: PUD No. 1 of Douglas County: 350 MW in operation, 383 planned; ERCOT 19,655 and 23,174
- Right: None. ERCOT has 19,855 (272 units) and 23,407 planned with Pine Forest and Hoke; the others are in Arizona.
- Cause: EIA's own code for those plants. Also `/storage`, home, `/play/battery`, Texas's grid page, `/map` and two cards of Research.
- Mend: Corrected codes by plant at `eia860.py:268`. **For Samuel:** to correct a publisher's code, or to print a note.

**C1003-246. Britain makes none of its power from coal; it does buy some** (`Proposed finding 16: Britain and coal`)

- It says: Got 39 percent; now it gets none
- Right: 39.2 and 0 are of what it makes. It bought 29.7 TWh net in 2025, 9.6 percent, some from countries that burn coal.
- Cause: `words.py:29`, `stills.py:73`.
- Mend: "Made" and "makes none".

**C1003-148. 14 marks stand in another state or in the sea** (`/map`)

- It says: Big Creek Solar (Arkansas, 400 MW) in California; Mullin Creek (Missouri, 490 MW) in Kansas; Cobalt (250 MW) in the Pacific
- Right: 12 plants, 1,953 MW, and two of California's requests are more than five miles out of their state; seven more at sea are wind farms and stand right.
- Cause: EIA's own places or states; `project_map.py:163` draws them.
- Mend: Leave such marks off and say how many.

**C1003-48. Kentucky Power is given another company's tariff** (`/datacenters`)

- It says: Rate DCP (in effect)
- Right: Tariff I.G.S. only. Rate DCP is East Kentucky Power Cooperative's.
- Cause: `site/lib/datacenter/filings.ts:29`, `includes("Kentucky Power")`.
- Mend: `startsWith`.

**C1003-155. What a state sends and takes does not add up** (`/states`)

- It says: Vermont 2024: makes 2.26 TWh, sells 5.45, sends out 2.68
- Right: It took 6.18 from Canada, which the file holds and the page does not draw. New York 8.85, Washington 1.23, North Dakota 0.70.
- Cause: `Operates` in `site/app/states/page.tsx`.
- Mend: Draw imports, exports and direct use. EIA has 2025 for this now; the page stops at 2024.

**C1003-96. The page says it prices more than it does** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: Every public hub and zone of six ISOs, refreshed every 15 minutes
- Right: 11 hubs of three grids and no zone; day-ahead is read once a day, and MISO not since 4 October.
- Cause: `site/app/prices/page.tsx:96`.
- Mend: Say it from the rows.

**C1003-168. Three states are said to have no property tax rule held, and have one** (`/impact`)

- It says: Texas, Illinois and Montana: no property tax rule held
- Right: The rule is held and the local levy is not. All nine amounts agree; Montana's 2.4 million dollars leaves out a tax of 0.20 dollars a MWh that is held (1.73 million, present value).
- Cause: `site/app/impact/Forecast.tsx:518` tests for a figure, not a rule; `test_session4221_forecast_readers.py:37` holds the old words.
- Mend: "Rule held, local levy not"; Montana's tax added or named.

**C1003-114. Why the data stop is not said, and what is said is not so** (`/cost-of-power/battery/awards`)

- It says: The most recent months that fit were taken
- Right: Day-ahead stops on 31 August and real time on 27 August because the pull met its own limit of 12 GB and the daily step has brought nothing since 21 November.
- Cause: `RealTime.tsx:71-73`.
- Mend: Both last days, and the limit.

**C1003-169. "First full calendar year from today" is typed as 2027** (`/impact`)

- It says: 2027
- Right: 2028 from 2 January 2027, so it is untrue on the day the site opens.
- Cause: `forecast.ts:21`, `dcimpact.ts:16`, `forecastui.ts:93`.
- Mend: Name the year without "from today".

**C1003-27. "Longer than any Texas then had" is untrue at 2 and 4 hours** (`/cost-of-power/battery`)

- It says: a battery longer than any Texas then had
- Right: EIA lists Castle Gap, 9.9 MW and 42 MWh (4.2 hours), running since June 2019. True at 8 hours.
- Cause: `page.tsx:193`.
- Mend: "Longer than the Texas fleet's average then (0.6 to 1.4 hours)".

**C1003-119. "No figure for a commercial customer's battery was read"** (`/battery/customer`)

- It says: No figure was read; both are figures for batteries on the grid
- Right: The Lazard page it cites gives 88 to 92 percent for commercial batteries: 12,031 to 12,407 a year in the example.
- Cause: `Decisions.tsx`, `round-trip`, and the method note; `test-battery-customer-read.mjs:114` holds the sentence.
- Mend: State both.

**C1003-170. Two of Google's figures carry one description and measure two things** (`/ai-energy`)

- It says: 0.24 Wh and 0.10 Wh, both the median text prompt
- Right: 0.24 counts all that serves the prompt; 0.10 a narrower part, on busier machines. Said on hover only.
- Cause: `x_measures` in `ai_energy_published/rows.csv`; `site/app/ai-energy/page.tsx:76`.
- Mend: "(a narrower boundary)" on the face.

**C1003-124. "SPP prints shadow prices as negative numbers, California as positive"** (`/congestion`)

- It says: One sign each
- Right: In 2026, 11.4 percent of SPP's are positive and 20.6 percent of California's negative. No figure moves.
- Cause: `Decisions.tsx:23`, `congestion_page.py:292`, the method note.
- Mend: "Most".

**C1003-175. California's highest hour is one hour late, in three event pages** (`/events/caiso-heat-2022`)

- It says: 2022: 63,622 MW, 00:00 UTC; 2023: 54,130, 01:00; 2025: 43,273, 02:00 (California's region)
- Right: 63,874 at 23:00 on 6 September; 54,582 at 00:00 on 17 August; 43,460 at 01:00 on 28 June. 2020 is right (58,099).
- Cause: EIA's hour for California from 14 June 2022 to 2 December 2025, as C1003-51.
- Mend: Move California's hour in `region_demand` before the regions are added.

**C1003-134. "Last computed today" stands beside figures two days older** (`/explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG`)

- It says: Last computed on 25 December 2026 (today); spread at the peak in 2026, 24.955
- Right: The figures are of 23 December's build; today's is 24.81, and December's midday median 12.83, not 13.33.
- Cause: `Freshness` in `site/components/explore/Explore.tsx:58` takes the day from the catalogue and the figures from the page's older read. `/explore/interconnection` can do the same.
- Mend: The day from the rows drawn.

**C1003-177. The central region's rise rests on repeated hours** (`/events/ercot-heat-2023`)

- It says: 7.2 percent, on 41,684 MW
- Right: 6.4 percent, on 46,024; 127 of 987 hours of the baseline repeat.
- Cause: C1003-141.
- Mend: Leave out runs of six equal hours by authority before the regions are added.

**C1003-135. "How much wider than at midday" is not what is measured** (`/explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG`)

- It says: How much higher and how much wider the price runs from 16:00 to 21:00 than at midday
- Right: The spread is the evening's own. Midday's was the wider in 7 of 12 years, 2015 among them (9.33 against 7.64).
- Cause: The first sentence, and `docs/methods/ercot_peak_premium.md:112` and `:199`. It was kept by default on 17 November, without this count.
- Mend: **For Samuel:** "how much higher the price runs from 16:00 to 21:00 than at midday, and how widely it ranges in those hours".

**C1003-183. Points and a headline that rest on one project** (`/explore/interconnection`)

- It says: California's wait falls from 6.10 to 1.20 years; 361 requests against the first year's
- Right: Of 22 points 11 rest on fewer than ten projects and two on one; the first year, 1999, has one request.
- Cause: `explore/interconnection/page.tsx:207` and `:224-228`; also `/map?tab=queues`.
- Mend: Compare with 2006, the first year of 50 or more; no point under five waits, the rule of `/queues`.

**C1003-149. ERCOT's reactors are drawn as hybrids** (`/map`)

- It says: Nuclear 4 requests, 162 MW; hybrid 287, 77,019
- Right: Nuclear 6 and 2,819; hybrid 285 and 74,363; hydro 10 and 1,282.
- Cause: `energy_projects.py:117`, as C1003-32.
- Mend: As C1003-32.

**C1003-15. "The week's highest real-time intervals" is ten from each grid** (`/board`)

- It says: The week's highest real-time intervals
- Right: 18 of its 30 are among the week's true top 30; 235 higher intervals are left out, the first NP15 on 23 December at 96.47.
- Cause: `trader_view.py:191`; the heading at `BoardView.tsx:393`; also `Workbench.tsx:327`.
- Mend: Say "the ten highest in each grid".

**C1003-156. Two authorities that ended in April still operate seven states' grids** (`/states`)

- It says: Wyoming 36.35 percent and South Dakota 24.54 under two of the Western Area's authorities
- Right: Both ended on 1 April 2026, when SPP's western area began; how their people divide since cannot be told.
- Cause: `build_serving` in `states_page.py` does not read `retired`; California's share here is C1003-145.
- Mend: Print the end date.

**C1003-189. San Diego's winter does not hold 1 October** (`/learn/bill`)

- It says: Winter, the season on 2026-10-01; 332.91 dollars
- Right: Its summer runs to 31 October. 332.91 stands as a winter's bill; a summer's is 310.97.
- Cause: `learn/bill/page.tsx:69`, `Decisions.tsx:34`, `bill_rules.json:818`.
- Mend: "Winter (November to May)".

**C1003-195. A rule on average cost that is not one** (`/learn/problems`)

- It says: Average cost is above the simple average price
- Right: Not in Southern California in 7 of 39 months (November too), nor in the north in 2.
- Cause: `problems.ts:231`.
- Mend: "In Texas, in most months".

**C1003-200. How many regions an event reached rests on uneven years** (`/events`)

- It says: Uri 9 of 12, Elliott 10 of 13; the COVID page speaks of 364 and 728 days
- Right: Uri 8: the Northwest rests on one year alone. Elliott 10 or 11. Every region of the COVID page rests on 2019 alone.
- Cause: `region_files.py:444-450` averages whichever years exist; a set of `/learn/problems` too.
- Mend: Equal years, or name them.

**C1003-211. Entries that are out of date** (`/data/faults`)

- It says: California's supply lacks four days; an autumn day of its prices is not written; interchange below 500 MWh; several fixed entries say "still open"
- Right: Five days (2 November 2025; 21 August, 22 September, 1 and 16 November 2026), and 8 March is held; all 25 hours are held; 5,000.
- Cause: `faults.yaml`, the fields `open`, `erw_does` and `evidence`.
- Mend: Rewrite them and take the snapshot again.

**C1003-38. "The latest day EIA has published" was two days old** (`/grid (the Lower 48)`)

- It says: the latest day EIA has published, so far: 2026-12-23 ... 2,012,931 MWh
- Right: 25 December, 1,996,199 MWh, as the same page's mix view gave a second later; `/grid` itself drew all of 24 December lower down.
- Cause: `site/components/grid/MixView.tsx:106` asks with no date, so its kept answer never changes and is served first (inferred: the answer's headers were not kept). The strip stands on every grid's mix view but California's; `app/page.tsx:52` and `:110`, `app/start/page.tsx:69` and `lib/grid.ts:127` read the same way and were not caught old.
- Mend: `since: daysAgo(9)`, as the read beside it has.

**C1003-214. The pages do keep copies** (`/about`)

- It says: Never a copy of their own
- Right: 65 of 104 pages draw files under `site/data`, some weeks older than their tables.
- Cause: `site/app/about/page.tsx:68`.
- Mend: "Some through files built from them, each with its date".

**C1003-39. A visitor's "other" is not EIA's, under the head "Fuel, as EIA names it"** (`/grid (the Lower 48)`)

- It says: Fuel, as EIA names it: other 11,152 MW
- Right: EIA's other is 3,277; for a visitor the page folds storage into it. Read from the code, not from a visitor's page.
- Cause: `NowView.tsx:208`; the same head at `YourGrid.tsx:172`.
- Mend: Head it "Fuel" for a visitor and say what "other" holds.

**C1003-216. "Strongest flag of the day" is the twelfth, and a record is one new plant** (`/`)

- It says: Strongest flag of the day; Rhode Island's wind at a record 238,231 MWh
- Right: The chart is the strongest not yet shown, twelfth in rank; 16 of 31 charts come from a list, not the scanner. 224,437 MWh are Revolution Wind's; without it 13,794, and no record.
- Cause: `site/app/page.tsx:95`, `site/app/research/page.tsx:305`.
- Mend: Print the reason the record gives; name the plant.

**C1003-69. SPP's prices are two days old** (`/grid?grid=spp`)

- It says: Day-ahead 23 December 5.27; real time 22 December 6.40
- Right: 25 December, 15.93, held since 15:55 UTC that day.
- Cause: `site/lib/grid.ts:127` asks with no date, so an old kept answer is served first (inferred), as C1003-38. Every grid page uses it; Texas and California were current.
- Mend: `since: daysAgo(45)`.

**C1003-217. Two stored answers on California's grid page are old** (`/grid?grid=caiso`)

- It says: Low before 2026: 94.5725, May 2019; mean 24.2911
- Right: 79.6187, May 2025; 24.4236 on all 743 hours.
- Cause: `site/data/grid_ask_examples.json` is not compared after a table is built again.
- Mend: Drop the two or ask again.

**C1003-247. Shares of the work, not of the uranium** (`Proposed finding 1: Russia enriched more of America's reactor fuel`)

- It says: Russia enriched more uranium for America than America did: 26 and 23 percent
- Right: Shares of the enriching work. By uranium sent to be enriched the same report has America 37 percent and Russia 8. The careful line leaves out 2021 (27.8 against 19.2).
- Cause: `words.py:5`, `details.py:5` in `docs/state/c980/findings/`.
- Mend: "Did more of the enriching", and 2021 added.

**C1003-248. "This year" will be read as 2027** (`Proposed finding 2: data centers and offices`)

- It says: This year; bars of 45 and 32 billion dollars
- Right: 63.4 against 41.0 billion in the first ten months of 2026; bars 45.7 and 32.5. No figure of 2027 before 1 March.
- Cause: `words.py:6`, `figures.py:48`; findings 11 and 22 too.
- Mend: Read the table again after 4 January, then name the months of 2026.

**C1003-1. The California share is said to cover January to November and covers January to October** (`/curtailment`)

- It says: In 2026, January to November ... 6.52 percent
- Right: The MWh cover eleven months, the share ten. With the 28 days of November held it is 6.44 percent.
- Cause: `site/app/curtailment/page.tsx:291` writes the months of the MWh beside a share with fewer. November will not fill by waiting: CAISO's Outlook lacks the clock-change day and 16 November.
- Mend: Name the share's own months in the sentence.

**C1003-2. SPP's western area: a reason that is not true** (`/curtailment`)

- It says: no hourly wind and solar output is held
- Right: It is held since 1 April 2026 (`eia930_ba_wind_solar_hourly`, `eia930:SWPW`). What falls short is SPP's own curtailment, with 24 days missing; only August passes the 95 percent rule, at 2.89 percent.
- Cause: A fixed sentence at `warehouse/derived/curtailment_shares.py:298`; it is also in `shares.json`, in Ask (`pagefiles.ts:395`) and in `docs/methods/curtailment.md:99`.
- Mend: Give the true reason, or compute the share for the months that pass.

**C1003-8. Early batteries: energy called unreported that EIA reports** (`/storage`)

- It says: that list has no energy column; energy not reported 113, 126, 114, 112, 111, 106, 97, 40 and 39 MW for 2015 to 2023
- Right: EIA's retired list has the column, filled for 46 of 50 batteries. Unreported: 0 MW to 2020, then 1, 1 and 6. Average hours in 2015 are 0.74, not 0.61; in 2021 2.63, not 2.66. No MW total moves, and nothing from 2024 on.
- Cause: `warehouse/connectors/eia860m_retired_all.py:73-86` drops the column; the words stand at `buildout/view.tsx:125`. Samuel's ruling of 29 November that these stay blank was given on the same wrong premise.
- Mend: Carry the column, build and load `storage_buildout_monthly` again, correct the words.

**C1003-256. A week still shows the double count of SPP's curtailment** (`/research, its charts and weeks`)

- It says: `/research/2026-W49`: 73,543 MWh, down 537,675
- Right: 67,530, down 415,292.
- Cause: The stored line was not made again after the mend of 24 December. No published Roundup has it.
- Mend: Correct the line.

**C1003-259. Seven tables start later here than their row says** (`/data`)

- It says: The smaller tables whole
- Right: Sales to customers and industry's energy start in September 2024, not 2001; the daily carbon and curtailment tables on 17 September 2026; hourly carbon in October 2025; supply by authority in September 2025.
- Cause: `live_set.yaml:249-281`; `site/app/data/page.tsx:383`; also `site/lib/chat/tools.ts:117`.
- Mend: Name them with their first day here.

**C1003-260. Two sentences that hold for part of what they cover** (`/thesis/us-lng-export-terminals (internal)`)

- It says: 1.0 million tonnes a year rests on an expansion applied for; exports run above baseload
- Right: 4.5 of the 25.25 rests on plants not decided (Texas LNG 2.0, Rio Grande's sixth train 1.5, one expansion 1.0). Exports ran below baseload from 2019 to 2022.
- Cause: `site/data/thesis/us-lng-export-terminals.json`.
- Mend: Name the three; name the years.

### A date, a label or a small sum is wrong (63)

**C1003-150. The page sends the browser how many rows the held lists have** (`/map`)

- It says: Counts of held rows in the page's data, not drawn
- Right: None sent. No held row itself reaches a visitor, and no deal can be reached from the map.
- Cause: `faceOf()` in `site/lib/projectmap.ts:32`.
- Mend: Drop those counts there. **For Samuel:** `/data` and `/deals` print such counts by design.

**C1003-120. The example's rates end in January** (`/battery/customer`)

- It says: Seattle's rates, read 16 November 2026
- Right: True to 31 December. The council adopted an average rise of 9.5 percent for 2027.
- Cause: `customerbattery.ts:41-44`.
- Mend: "Rates of 2026, replaced in January 2027", then type the new ones.

**C1003-81. A method note prints figures of prices held for a license** (`/cost-of-power`)

- It says: Nothing to a visitor today; `/data/methods` is in review
- Right: None. The lines are in `runs/c1003/held_page_files.md` on lab-desktop, not here.
- Cause: The held-data check does not know them, and `coverage.csv` still marks the tables public.
- Mend: Take the figures out before `/data/methods` opens, and the differences that give them back.

**C1003-61. Capacity "coming" is counted from a past month** (`/cost-of-power?view=allgrids and view=grids`)

- It says: ERCOT 24,269 MW, California 8,276, SPP 3,870
- Right: 24,512, 7,664 and 2,683 for December 2026 to November 2027. The page counts from September 2026.
- Cause: `headroom.json`, as C1003-57.
- Mend: Build it after each EIA inventory.

**C1003-62. "Cost against carbon, 2026-12" is a part of a month** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 2026-12
- Right: 498 of 744 hours for ERCOT, 496 for California, 378 for SPP, unsaid. The newest month held for all is October.
- Cause: `GridsView.tsx:119`, and the three "cheapest hour" lines.
- Mend: The newest month at least 90 percent held.

**C1003-77. "The last twelve months" of Price years are a month behind the headline** (`/cost-of-power`)

- It says: The last twelve months, November 2025 to October 2026: 34.07 ... the page's own figure
- Right: 33.93, to November; 27 of 33 choices are behind.
- Cause: `price_years_by_window` was last built by hand on 27 November, as C1003-20 and C1003-26.
- Mend: Put it in the daily run.

**C1003-78. Two Texas delivery charges are out of date** (`/cost-of-power`)

- It says: TNMP 7.09, CenterPoint 7.67
- Right: 7.88, and 7.77 since a refund ended on 13 November; the commission's reports of 1 December.
- Cause: The table was read on 7 October with TNMP's sheet of September 2025 (`texas_delivery_charges.py:147`). Also the hover at `AllGridsView.tsx:172`, and `tables.csv`.
- Mend: Read the commission's reports, or print the dates.

**C1003-63. "The last 90 days" ended on 20 November** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 95 changes in the last 90 days
- Right: They run from 18 August to 20 November; 58 fall in the 90 days to 25 December.
- Cause: Fixed words at `LargeLoadSection.tsx:131` and `LargeLoadRules.tsx:207`.
- Mend: `changesInWords()`, with the dates.

**C1003-49. ERCOT's cheapest and dearest zones are picked across two markets** (`/datacenters`)

- It says: 2021 cheapest San Antonio 146.46; 2023 dearest Austin 60.05; last twelve months 33.91 to 38.63
- Right: In real time: 2021 South 147.49, 2023 West 59.42, last twelve months 33.91 to 35.53. Day-ahead: West 144.83, West 64.68, 34.91 to 38.63.
- Cause: `ends()` in `site/app/datacenters/GridsView.tsx`.
- Mend: Compare zones of one market and name it.

**C1003-34. "Today so far" is yesterday, and "the last 24 hours EIA has published" are not the last** (`/grid?grid=ercot`)

- It says: Today so far: demand; The last 24 hours EIA has published
- Right: Served at 3:17 PM Central on 25 December, "today" was 24 December; the page's own mix block ran five hours later than the "last 24 hours".
- Cause: `site/components/grid/YourGrid.tsx:86`, `:163`, `:491`; the title came with row LA32. California's and SPP's pages have it too, and `site/lib/tour.ts:44-45`.
- Mend: Name the day in both titles.

**C1003-35. Hourly charts are in UTC under a page that says Central** (`/grid?grid=ercot`)

- It says: Times are Central time unless marked UTC
- Right: No hourly axis is marked: the peak is 7:00 AM in words and stands at 13:00 on the chart.
- Cause: `site/components/TimeChart.tsx`, `TICK.minute`; every page with that chart.
- Mend: Print "UTC" on the axis.

**C1003-36. Clean view: the 2026 bar is January to September and does not say so** (`/grid?grid=ercot`)

- It says: 2026: 47.96 percent carbon-free
- Right: 47.26 to November, held in the table. All seven grids' files stop at September: California 71.58 against 68.14, SPP has no 2026 bar.
- Cause: `CleanView` in `site/components/mix/views.tsx`; nothing schedules `mix_clean.py --snapshot`. `/cost-of-power` reads these files.
- Mend: Write the months on the bar, and schedule the step.

**C1003-55. Months "left out though the table still holds them" are not in the table** (`/grid?grid=caiso`)

- It says: though the table still holds them
- Right: The live table holds none of California's ten. Eight can now be computed from CAISO's own supply (May 2020: 111.1).
- Cause: `YourGrid.tsx:293`, `Emissions.tsx:93`; the list, `carbon_left_out.json`, is of 5 October.
- Mend: "No whole-month figure", and build the list again.

**C1003-110. "The last 30 days" are six for the Carolinas** (`/forecast`)

- It says: The last 30 days
- Right: 144 of 720 hours, none after 1 December; 15 of 64 places hold fewer than 720. The count is in the table and not in the sentence.
- Cause: `view.tsx`.
- Mend: The days held in the sentence; no sentence under half.

**C1003-97. One hub's December stops three days early** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: ERCOT West, peak median 28.475 and spread 14.05, "last input 2026-12-25"
- Right: 28.74 and 14.40; the points stop at 22 December. They are sent to the browser and not drawn at first.
- Cause: `site/lib/supabase.ts` keeps each 1,000 rows apart, as C1003-79; by the code, the same can happen at `GridsView.tsx:63`, `consumption/view.tsx:67`, `EventWindow.tsx:54`, `Emissions.tsx:118`.
- Mend: Keep the whole read as one.

**C1003-79. The hourly CO2 lacks 98 hours** (`/cost-of-power`)

- It says: 9,994 hours, 306.08 kg per MWh
- Right: 10,092 and 306.19.
- Cause: Likely, not seen: `site/lib/supabase.ts` keeps each 1,000 rows apart while the table's window slides.
- Mend: Read between fixed dates.

**C1003-80. Day-ahead prices of the six ERCOT hubs lack 7 and 8 November** (`/cost-of-power`)

- It says: Hub day-ahead stops at October: HB_NORTH 34.77
- Right: 34.54 to November, once the two days are in.
- Cause: The two days are in ERCOT's workbook on the machine and not in the table. Also C1003-64, and by search the battery page, `/prices/compare` and the board.
- Mend: **A question for Samuel:** the default since 17 November is not to fill them, because the path to them was closed. ERCOT's yearly workbook, already on the machine, holds them now: may they be filled from it? Until then, say that two days are missing.

**C1003-40. Regions count authorities that closed years ago** (`/grid (the Lower 48)`)

- It says: Northwest 24, Southwest 10, Florida 10, Midwest 6, Southeast 3, Mid-Atlantic 2
- Right: 20, 7, 9, 4, 2 and 1: EIA marks 60 active, the page counts 72. No energy sum is touched.
- Cause: `RegionViews.tsx:67` counts every code listed, though `index.json` holds which are active; also `RegionViews.tsx:81` and `:319`, `RegionTool.tsx:38`, `AuthorityFacts.tsx:156`.
- Mend: Count the active ones, name the retired with their dates.

**C1003-142. A few of California's limits had no price** (`/conditions`)

- It says: Most constraint-hours in a day: 236
- Right: 215. 3,703 rows of 2026, nearly all since May, have a price of zero. SPP's zeros are marked binding by SPP and stand.
- Cause: `conditions_page.py:137`; also `congestion_page.py:100` and `constraints_binding_monthly`.
- Mend: Count priced rows only for California.

**C1003-43. Two retired authorities are counted among those that file** (`/grid?view=network`)

- It says: 70 balancing authorities, 158 reporting pairs
- Right: 68 and 156: WWA retired on 1 October 2025 and WAUW on 1 April 2026.
- Cause: `grid_network.py:167-169`; a neighbor still files zeros for them.
- Mend: Leave out codes EIA lists as retired.

**C1003-151. "Datacenters not read" where the list is held for a license** (`/map`)

- It says: Datacenters not read
- Right: License needed, which is said on hover only.
- Cause: `ResourceMap.tsx:547` and `:801`.
- Mend: "License needed".

**C1003-85. 62 sums are one MW high** (`/queues`)

- It says: Active requests of 2005: 1,289 MW
- Right: 1,288 (1,288.45, rounded twice).
- Cause: The builder was mended on 29 November (7365a6c25b); the table and `site/data/queues.json` were not built again.
- Mend: With C1003-83.

**C1003-157. Three small figures and words** (`/states`)

- It says: Batteries' MWh beside 80,381 MW; 4,677 MWh in the fold; no public source by the hour
- Right: 22,224 of those MW are pumped storage; 2,438; New York has one.
- Cause: `page.tsx`, `Decisions.tsx`.
- Mend: "In batteries"; the figure from the table; the exception.

**C1003-90. California's batteries are held from 2018, not "from June 2025"** (`/demand, as metered and with the weather taken out`)

- It says: from June 2025
- Right: Hourly from June 2018.
- Cause: `AGAINST_SALES`, `explore/demand-growth/Decisions.tsx:68`, `Charging.tsx:19`, `demand_growth.md`.
- Mend: The date, and whole years.

**C1003-164. A hydrogen project is listed as hydro** (`/companies`)

- It says: Element H2Gen, 79.6 MW, hydro
- Right: ERCOT has no hydro request in the companies' links.
- Cause: `companies.py:266` finds "hydro" in "hydrogen".
- Mend: Look for hydrogen first.

**C1003-98. A sentence on hubs "held since late August 2026" fits none** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: They are in the month and not in the twelve months
- Right: Month and year hold the same 19 names.
- Cause: Fixed words at `compare/page.tsx:205` and `:101`.
- Mend: Draw it only when the lists differ.

**C1003-171. Three figures of whole fleets show no year** (`/ai-energy`)

- It says: 10.8 TWh; 18,061,781 MWh; 37,026,353 MWh
- Right: 2020, 2024 and fiscal 2025. Meta's report of 19 November gives 24,523,035 MWh for 2025, and the page says "Newest".
- Cause: `page.tsx:78` puts the year in a hover.
- Mend: Draw the year; add Meta's 2025.

**C1003-103. Eight of 21 are drawn as if they were all** (`/supply`)

- It says: Changes outside the five years' range
- Right: 21 are outside; the 8 farthest are drawn.
- Cause: `page.tsx:212`.
- Mend: "The 8 farthest of 21".

**C1003-174. An untrue sentence on what the warehouse holds** (`/events/caiso-heat-2020`)

- It says: The warehouse holds no weather or supply data
- Right: It holds both, and the page uses the weather. The hours compared (4:56 and 5:37 in the afternoon) came before the shedding (after 6:38 and 6:28); demand less wind and sun was highest on 14 August, 41,499 MW.
- Cause: Typed words.
- Mend: Drop the sentence and add the net figure.

**C1003-130. Three sentences on what is held** (`/curtailment/where-when`)

- It says: SPP publishes by day; California's 2026, fewer than 90 percent of days; every month held
- Right: Every five minutes; 91.5 percent, with December missing; the last 24 of 154 months.
- Cause: `where_when.py:94` and `:77`, `Decisions.tsx:15`, `page.tsx:93`; `curtailment_worth.py:442` repeats the first.
- Mend: The three wordings.

**C1003-178. The record of 2023 has fallen** (`/events/ercot-heat-2023`)

- It says: All-time peak demand record of 85,464 MW
- Right: True on that day. 91,134 MW on 22 July 2026; September's record fell too (86,647).
- Cause: A dated quotation with nothing after it.
- Mend: One sentence, read from `ercot_zone_load_hourly`.

**C1003-139. The notes do not match the builder** (`/grid/caiso/alerts`)

- It says: Training to 31 October 2025; 27 hours screened out; 12 July 2021 lacks its own weather
- Right: To 26 August 2025, where the airports' weather stops; 37 hours; it lacks the day before's, at Fresno. No figure moves.
- Cause: `Decisions.tsx:25`, `:32`, `:57`, `page.tsx:243` and `:324`.
- Mend: The words. Say also that two of the five models' intervals leave out zero.

**C1003-180. Words on prices that the page does not show** (`/events/east-heat-2025`)

- It says: Where its prices come from, and that the hubs have no baseline days
- Right: No price is shown: all three hubs are held for a license. `/events/cold-2025` and `/events/cold-2026` name four hubs and draw one.
- Cause: Typed in each page.
- Mend: Say that they are held.

**C1003-143. The median of ERCOT's price adder is another span's** (`/conditions`)

- It says: 1.6 cents, from July 2018
- Right: 2.3 cents; 1.6 is from June 2014.
- Cause: Typed at `page.tsx:102`, in `grid_conditions.md:12`, and held by `test_audit_conditions_6.py:28`.
- Mend: 2.3.

**C1003-152. Three totals are one too high** (`/map`)

- It says: 749,584; 106,809; 192,376
- Right: 749,583; 106,808; 192,375.
- Cause: `project_map.py:282` rounds each row first.
- Mend: Round once.

**C1003-3. Texas, "the last 88 days" are 88 of 97** (`/curtailment`)

- It says: the last 88 days
- Right: 19 September to 24 December is 97 days; nine are missing (15, 30, 31 October; 1, 5, 6, 7, 8, 16 November) and the axis hides the gaps. The sums are right for the 88.
- Cause: `site/app/curtailment/page.tsx:98` and `:117`, on `ercot_wind_solar_hsl_daily`.
- Mend: Draw every calendar day and write "88 of 97 days" in the title.

**C1003-4. Texas, November 2026: one hour's wind limit is counted double** (`/curtailment`)

- It says: 7.53 percent
- Right: 7.49 percent; wind below its limit 642,712 MWh, not 649,105; 1 November alone 4.53 percent, not 5.84.
- Cause: ERCOT's limit for the second 01:00 hour of the clock change (11,385.93 MW) looks like both hours added. `build()` in `warehouse/derived/ercot_estimate_page.py` keeps it because it filters each fuel alone. `docs/reviews/curtailment-faults-2026-11-16.md` row 3 says the day "enters no month"; it does. Also `ercot_wind_solar_hsl_monthly` and Ask.
- Mend: Keep only hours that both fuels hold; correct the faults file; name the hour in the site's known faults.

**C1003-9. "The last 24 hours": California's line holds 8 of them** (`/storage`)

- It says: The last 24 hours, to 23:00 UTC
- Right: ERCOT, ISO-NE, MISO and SPP hold all 24 hours of 24 December; California ends at 07:00 UTC. The 30-day chart is short the same way (705 of 721 hours).
- Cause: CAISO's 24 December had 287 of 288 intervals, so the day was left out; `site/app/storage/page.tsx:335` never compares the two ends.
- Mend: When California ends earlier, both notes name its last hour.

**C1003-10. Nine shares of the largest owners are 0.1 too high** (`/storage`)

- It says: ten largest 18.1 percent; ERCOT's five largest 22.8
- Right: 18.0 (18.045) and 22.7 on the same inventory; seven others alike.
- Cause: Rounded twice: `storage_owners.py:70-74` keeps two decimals, `owners/view.tsx:90, 98, 99, 122` prints one.
- Mend: Keep four decimals in the table, or print two.

**C1003-16. Montana's gas price for power plants is stuck at July** (`/board`)

- It says: 2.40, July, stale
- Right: 2.21, October: held in the table, and EIA's newest.
- Cause: EIA withdrew seven months of 2025, so the series is shorter and `page_keep.py:84` keeps the old row for good.
- Mend: Apply the length rule to daily rows only.

**C1003-28. California's year chart carries a note on Texas in 2021** (`/cost-of-power/battery`)

- It says: a battery longer than any Texas then had, and 2021 is one week of February
- Right: California is held from August 2023; the note belongs to the Texas view.
- Cause: `page.tsx:190` asks the year and not the grid.
- Mend: Ask for the grid.

**C1003-165. Three cells of the outlook are one too high** (`/industry`)

- It says: Iron and steel 1,035, 1,111 and 1,039
- Right: 1,034, 1,110 and 1,038; 261 of 17,424 cells of the outlook in all.
- Cause: Rounded twice, `industry_page.py:137` and `industry.ts:252`.
- Mend: Keep three decimals in the file.

**C1003-184. The page's date is newer than its rows** (`/explore/interconnection`)

- It says: 21 December: 257 withdrawn, 102 waiting
- Right: 258 and 101 on that day.
- Cause: The header and the rows are kept in two caches (`site/lib/data.ts:115`); how they came apart is not proven. Any page made the same way can do so.
- Mend: Date the page from its rows.

**C1003-190. California's wholesale price is weighted with charging** (`/learn/bill`)

- It says: September: 44.85 and 38.52 dollars
- Right: 45.65 and 39.78 without it. October lacks 24 hours of demand, so "a price in every hour" is not the whole of it.
- Cause: `cost_of_power.py:142-150`; also `/cost-of-power`.
- Mend: Weight without charging, or say so.

**C1003-196. Hours apart below zero, and question numbers that do not match** (`/learn/problems`)

- It says: "-7 hours apart" on some days; questions named by number
- Right: The order turns on 11 of 48 days since 4 November (today's answer is right). Six of the fold's numbers name another question, and it names the edition of 15 October.
- Cause: `problems.ts:449`; `learn/problems/Decisions.tsx:23-69`, `docs/methods/problem_sets.md`.
- Mend: Say which came first; name questions by subject and the edition from the list.

**C1003-197. The solar-heavy day is no longer the most** (`/play/battery`)

- It says: The most of the days the warehouse holds
- Right: 19.5 percent on 29 August led the days held when it was chosen; 17 October had 25.7.
- Cause: Words frozen in `battery_levels.json` (`battery_levels.py:184`).
- Mend: "Of the days held when the level was chosen".

**C1003-201. Who held the price, and two numbers that do not subtract** (`/events/uri-2021`)

- It says: Held at the ceiling; 155,794.96 MWh above, 16.24 percent
- Right: True, but by order of the Texas commission, until 19 February 09:00, 33 hours after the load shed ended. The two printed figures subtract to 143,553.5, 14.96 percent: the other is weighted by weekday.
- Cause: `uri-2021/page.tsx:35`; `EventStudy.tsx:102`, in every event study.
- Mend: One sentence for each.

**C1003-206. Virginia ends in 2024 beside a finding that gives 2025** (`Research: commercial electricity in Virginia`)

- It says: 78.7 TWh in 2024
- Right: Right. EIA's sales have 86.6 for 2025, and the finding of 16 December on the same page says 87.
- Cause: The long series ends in 2024.
- Mend: Add 2025 from `eia_retail_sales_monthly`, or say so.

**C1003-207. The title does not name the grid** (`Research: ERCOT's midday price`)

- It says: Midday real-time price as a percent of the all-hours mean
- Right: ERCOT's; each zone's own mean.
- Cause: `build_queue.py:246`; `test_r7` holds the old title.
- Mend: "ERCOT midday real-time price, percent of all-hours mean".

**C1003-208. Three years have been revised, and "liquids" is not explained** (`Research: U.S. share of the world's oil and liquids`)

- It says: 15.9 percent in 2017, 21.5 in 2023, 22.2 in 2024
- Right: 15.7, 21.4 and 22.1; 22.3 for 2025 stands and is not final. It holds crude, gas liquids, biofuels and refinery gain.
- Cause: `eia_world_oil_monthly` was read before the revision.
- Mend: Read again; name the parts.

**C1003-222. It starts from the lowest year of all** (`Research: gasoline over crude oil`)

- It says: 2.04 dollars a barrel in 1987, 19.33 in 2025
- Right: Both right; 1987 is the lowest of the 39 years and a reader is not told.
- Cause: `build_queue.py:493`.
- Mend: "The lowest of the 39 years".

**C1003-229. The title takes a cut as given** (`Research card: batteries and curtailment`)

- It says: By how much do batteries cut curtailment
- Right: Both cards say that they do not show cause.
- Cause: Typed in both modules.
- Mend: "Do batteries cut curtailment?".

**C1003-231. "Net load alone" is not alone** (`Research card: batteries and curtailment by the hour`)

- It says: Net load alone predicts 913; seen, 812
- Right: That fit holds the hour and the month too; alone it gives 1,104. The finding stands.
- Cause: The tile's label.
- Mend: "Net load, the hour and the month predict".

**C1003-236. An hour of exactly zero counts as below it** (`Research card: hours below zero in the west`)

- It says: West 638 in 2025, Houston 130 in 2026; intervals from 2018
- Right: 637 and 129; the count starts in 2019.
- Cause: `negative_prices_west.py:80-92`; also `q_ercot_hub_price.py:334` and `q_caiso_hub_rt.py:171`.
- Mend: Round the mean first; take the span after the filter.

**C1003-239. Six hubs are of other months than the card says** (`Research card: siting, flexible load (shut)`)

- It says: December 2025 to November 2026, row by row; 43.21 and 32.54 dollars
- Right: The hubs are of November 2025 to October 2026; 43.01 and 32.32 on the months printed.
- Cause: `siting-card.mjs:115`, as C1003-64.
- Mend: As there.

**C1003-241. A newer month is out, and "this year" turns in January** (`Proposed finding 11: nine tenths of new capacity`)

- It says: Nine tenths, this year
- Right: Holds: 89.0 percent of 50.67 GW in January to November 2026; gas 10.8.
- Cause: The still is of the month before.
- Mend: The new month in the still, the source line and the note; name 2026.

**C1003-243. The index is not EIA's own** (`Proposed finding 13: power bills after inflation`)

- It says: Source: EIA
- Right: The Bureau of Labor Statistics', through EIA. With October, 5 percent below 2010 becomes 4; 2010 is the highest year drawn.
- Cause: `words.py:11`.
- Mend: Name the Bureau; run again with October and after 12 January.

**C1003-245. Propane and ethane make the whole of it** (`Proposed finding 15: more oil sold than bought`)

- It says: Counting fuels, 2.85 million barrels a day sold net in 2025
- Right: Holds; 2.88 of it are propane, ethane and butane, and without them trade was even (0.91 sold in 2026 so far).
- Cause: `words.py:14`.
- Mend: Name them in the small line; run again each week until its day.

**C1003-250. 120,000 median prompts are not 120,000 prompts** (`Proposed finding 4: a home's day in Gemini prompts`)

- It says: 120,000 Gemini text prompts
- Right: At the median of 0.24 Wh. Google says that a few heavy prompts can raise the mean and prints none.
- Cause: `words.py:9`.
- Mend: "120,000 typical text prompts".

**C1003-251. A year old, with a number that has no source** (`Proposed finding 5: China's solar in one year`)

- It says: 2024; about 235 GW
- Right: True of 2024 on any count. 2025 is out: 315 GW added against 211 in all. No file has a source for 235.
- Cause: `words.py:8`.
- Mend: Use 2025; source 235 or drop it.

**C1003-252. A label one too low, a clause missing, and years that move** (`Proposed finding 7: gas power in 2002`)

- It says: 68 GW in 2002; the last seven years
- Right: 68.53, so 69. In January the seven years are 2020 to 2026, 44.7 GW, still less. The clause its marker asked for is missing: gas made 41 percent of the country's power in 2025.
- Cause: `stills.py:32`, `rank.py:5`.
- Mend: The label, the years by name, the clause.

**C1003-253. The bars are from before EIA's revision** (`Proposed finding 8: Microsoft and Denmark`)

- It says: Bars of 2024 in the old order
- Right: The sentence holds: Denmark 36.2 TWh in 2024 and 38.5 in 2025, Microsoft 37.0. Morocco (37.1) now passes Microsoft.
- Cause: The table was read on 23 October.
- Mend: Read again and draw 2025.

**C1003-257. A false record, changes one cent off, and pictures that answer now** (`/research, its charts and weeks`)

- It says: 7 October: PJM's batteries added 223.0 MW, the record until now being 110.0; changes such as 0.18
- Right: May 2026 had 208.9; 0.19. Five charts are off by 0.01, because both values are rounded first. By the code, not tried, every daily picture answers anyone at its address today, those on batteries too; none is of held data.
- Cause: `watch.py:224`; proofs are copied to `public/digest-charts`, which `site/proxy.ts` does not name.
- Mend: Take the proofs out; round once; decide with question 15 whether battery pictures stay open.

### True, and unclear (30)

**C1003-5. Texas zones: day-ahead and real-time prices in one table, unmarked** (`/curtailment`)

- It says: Cheapest against dearest place ... LZ WEST 35.53
- Right: The card is right for real-time prices. The table shows LZ AEN at 38.63 and three more zones above it, which are day-ahead prices.
- Cause: The hub and zone table in `site/app/curtailment/Sections.tsx` has no column for the market.
- Mend: A Market column.

**C1003-6. California's share is ERW's own and the page does not say so** (`/curtailment`)

- It says: 15.81 percent for April 2026
- Right: Right by CAISO's metered output (15.89 in its monthly report). CAISO's daily report prints 18.44 for the same month, so a reader who looks it up finds another figure.
- Cause: The line for CAISO at `site/lib/freeenergy.ts:35`; the question still stands open in `docs/methods/curtailment.md`.
- Mend: One clause: ERW's share, over metered output; CAISO's daily report uses a smaller one.

**C1003-17. Heating oil, propane and citygate gas stopped in October** (`/board`)

- It says: Heating oil 6.190 (19 October), propane 2.689, citygate gas 5.43 (July), each marked stale
- Right: EIA has 4.756 and 2.818 for 21 December and 5.30 for September.
- Cause: No schedule reads either table. Refreshing them is question 1 of the 17 December rulings, with no answer found.
- Mend: A weekly step.

**C1003-18. "Highest in its year's range" names uranium, one of five that tie** (`/board`)

- It says: Highest in its year's range: Uranium
- Right: Zinc, a fuel credit and both California allowances are at their tops too, two of the five on old rows.
- Cause: The order of the file decides (`board.ts:584`).
- Mend: Leave out old rows and state the tie.

**C1003-22. The last twelve months end in October though November is held** (`/cost-of-power/seller`)

- It says: Last twelve months (November 2025 to October 2026), beside a battery pair for December to November
- Right: Both are dated, so both are true. Through November: Texas solar 57.39 and California 30.38 on today's model.
- Cause: The snapshot's builders are switched off (`run_data_machine.sh:605-617`).
- Mend: Run them, or say in one sentence that November is left out.

**C1003-23. California's sentence on prices below zero is typed by hand** (`/cost-of-power/seller`)

- It says: 32 percent and 20.5 percent, for eleven months to September 2026
- Right: Right for those months; over the page's own twelve, 30.7 and 18.1.
- Cause: `site/app/cost-of-power/seller/page.tsx:315`.
- Mend: Compute it.

**C1003-29. Texas ends in October and a visitor is not told why** (`/cost-of-power/battery`)

- It says: Twelve months to October 2026
- Right: Texas's reserve prices are held to 30 October only (the ruling of 6 November); the reason is drawn in the internal view alone.
- Cause: `page.tsx:138`, `internal &&`.
- Mend: Show the line to everybody.

**C1003-30. Reserve products: one split of several, to the dollar** (`/cost-of-power/battery`)

- It says: ERCOT 2021 Regulation Up 10.66 million
- Right: Any split from 10.65 to 22.84 million gives the same total; the totals are right.
- Cause: Equal prices in `battery_stack.py`.
- Mend: One sentence in the table's tip (`Income.tsx`).

**C1003-37. Gravity's "last twelve months" end in September** (`/grid?grid=ercot`)

- It says: Over the last twelve months: 0.08 percent
- Right: Right for October 2025 to September 2026, said only in a closed fold; 0.10 to November 2026.
- Cause: `ba_supply_monthly` was last built on 2 October.
- Mend: The months in the title (`ExchangeView.tsx:124`), and a monthly build.

**C1003-44. Two scales of ball size in one picture** (`/grid?view=network`)

- It says: Larger where more power is used or traded
- Right: The seven grids are sized by demand and the rest by trade: Southern Company (22,382 MW) is drawn smaller than New England (12,217).
- Cause: `Network.tsx:228`.
- Mend: Say that the two are not to be compared.

**C1003-45. "The last twelve months" lack SPP's winter** (`/grid?view=network`)

- It says: Last twelve months
- Right: October 2025 to September 2026; SPP holds 204 of 365 days, none from December to February.
- Cause: The table was last built on 2 October, and no schedule builds it.
- Mend: Schedule it, print the months, and name a month with no days.

**C1003-50. Parts beside their totals, with no word** (`/datacenters`)

- It says: LG&E and KU 12,800 and 2,300 signed; AEP 84,000 beside AEP Texas 49,000
- Right: The filing calls the 2,300 part of its pipeline, and AEP Texas is inside AEP's 84,000. "Do not add" stands in the next section.
- Cause: `lines_980.csv` has the caution for PPL Electric only.
- Mend: Two cautions, and "do not add" over that table.

**C1003-56. Two views explain California's break of December 2025 in opposite ways** (`/grid?grid=caiso`)

- It says: The mix view takes EIA's earlier gas as right
- Right: The clean view is right: the earlier figure was wrong (EIA's gas 252 GWh a day, CAISO's 178).
- Cause: `CaisoMixWithheld.tsx:21`.
- Mend: One sentence.

**C1003-64. Six ERCOT hubs cover another twelve months than the other rows** (`/cost-of-power?view=allgrids and view=grids`)

- It says: One ranking by price
- Right: The hubs run November to October, the rest December to November. On the same months they fall by 0.02 to 0.28 USD, and LZ_NORTH and HB_HOUSTON change places.
- Cause: 7 and 8 November are empty by ruling, so November is 93.3 percent held, under `NEAR = 0.95` (`lib/datacenter.ts:29`). The hubs stay at October until November 2027.
- Mend: One window for all, with a floor of 0.9.

**C1003-70. SPP's western area is counted in the queue and nowhere else, unsaid** (`/grid?grid=spp`)

- It says: 133,648 MW, 621 projects
- Right: 71 of them, 14,054 MW, are in SPP's western expansion; demand, mix and price leave that area out.
- Cause: `docs/grids/spp.md`; the queue's note in `YourGrid.tsx`.
- Mend: One sentence in each.

**C1003-74. The datacenter film's GPU figures are on an older power per GPU** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: USD 0.0691 and 0.0645 per GPU-hour; 49,310 GPUs (1.3 kW each, which the film states)
- Right: 0.0678, 0.0633 and 50,277 at the 1.275 kW the tool uses since 4 December.
- Cause: The film is older than the change.
- Mend: A clause, or the next recording.

**C1003-82. "3 agree within USD 1" names no grid, and Texas is not one** (`/cost-of-power`)

- It says: 3 agree within USD 1
- Right: Two are California's and one New England's, day-ahead peak hours, January to September. The summer peaks also leave out 2021, unsaid.
- Cause: `crossWords` in `crosschecks.ts:70`.
- Mend: Name them; one clause for 2021.

**C1003-86. Active capacity is 196 GW below Berkeley Lab's own total, said far from the figure** (`/queues`)

- It says: 1,864,963 MW active
- Right: Right for the file. Berkeley Lab prints 2,061 GW, with its own estimate of unsized batteries added.
- Cause: `site/app/queues/page.tsx`.
- Mend: One sentence under the figure.

**C1003-94. Two small sentences** (`/demand, consumption by state and by region`)

- It says: The review lags by a few months; no change shown where the earlier total is zero
- Right: One month today, and it will grow (EIA has paused the review until spring 2027); Rhode Island's commercial lacks a month at EIA.
- Cause: `view.tsx:250`, `:187`, `:197`.
- Mend: Print both months from the rows; "or a month has no value".

**C1003-99. SPP's day-ahead lacks two days** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: South 28.95, North 34.27
- Right: 28.92 and 34.20 with 4 June and 15 October, which SPP publishes. No order moves.
- Cause: Rows missing in `iso_hub_prices_history`.
- Mend: Read the two days.

**C1003-104. A percent of a position that changes sign** (`/supply`)

- It says: Oil futures: -971.6 percent
- Right: The base was 74 contracts: the arithmetic is right and says nothing.
- Cause: `supply_page.py:164` and `:170`.
- Mend: No percent for net positions or net imports.

**C1003-111. Texas's price forecast is compared with itself** (`/forecast`)

- It says: 9.80 against 9.80 USD, did equally well
- Right: Both are yesterday's price.
- Cause: The method chosen for Texas is the simple one.
- Mend: "The ERW's forecast is the day before's price, repeated".

**C1003-115. Three small words** (`/cost-of-power/battery/awards`)

- It says: 2026: 243 of 243 days; 33 percent of what it put out had been sold; 32.2 percent and 252 batteries in the notes
- Right: 243 of 365; sales equal to 33 percent (matched by battery and hour, 23); 31.8 and 263 for August, the month the page shows.
- Cause: `storageawards.ts:124`, `RealTime.tsx:120-121`, `Decisions.tsx`.
- Mend: The words, and the notes filled from the rows.

**C1003-121. A battery of just under four hours saves more than one of four** (`/battery/customer`)

- It says: 399 kWh: USD 12,763; 400 kWh: 11,830
- Right: By the decision of 29 November (85 percent of power from four hours up, all of it below), which does not mention this. The 85 percent was also found with the next 48 hours known.
- Cause: `customerbattery.ts:105-106`.
- Mend: A warning under four hours, or by ruling 85 percent at every length.

**C1003-125. Hours without a price, and a part of California's price, are not said on the face** (`/congestion`)

- It says: Sooner 7,756 hours; energy, congestion and losses
- Right: 6,861 of them have a price (California's first: 5,355 of 7,306). Since 1 May 2026 California's price has a greenhouse gas part, 5.91 USD on average, named on hover only.
- Cause: `congestion_page.py`; the page's words.
- Mend: Show priced hours where they differ; one sentence on the part.

**C1003-136. Three words that will age** (`/explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG`)

- It says: Grew 4.47 times; up to 36 hours after real time; the price cap
- Right: From 2 January the page opens on 2015 against 2026, about 3.2 times; day-ahead runs 24 hours ahead as a rule and 48 at most; the cap fell from 9,000 to 5,000 USD in 2022, which cuts 2021's mean from 148 to 104, and a new real-time market began on 5 December 2025: neither is told.
- Cause: `Decisions.tsx:32` and its "no-cap" entry; `site/app/prices/[entity]/page.tsx:213`.
- Mend: Name both years beside the ratio; the hours; one sentence with both dates, after ERCOT's notice is read.

**C1003-144. 32 days draw a peak with hours missing, unsaid** (`/conditions`)

- It says: A day's peak
- Right: California 14, PJM 11, New York 5, SPP 2; at most 2 percent out where it can be told.
- Cause: `conditions_page.py:155`.
- Mend: Leave the peak out when its hour or more than three hours are missing, and say so.

**C1003-158. Two words on what is counted** (`/states`)

- It says: Biofuels under petroleum and under renewables; retired already
- Right: About 1,941 trillion Btu are in both rows of the country; the retired are of January 2025 to November 2026.
- Cause: `page.tsx`.
- Mend: One clause each.

**C1003-223. "The highest share" can be read as of 2001** (`Research: gas's share of power in ten states`)

- It says: The highest share
- Right: Of 2025; in 2001 Florida was fourth.
- Cause: `build_queue.py:536`.
- Mend: Put the clause on 2001 last.

**C1003-261. "Six new projects" of eight** (`/thesis/us-lng-export-terminals (internal)`)

- It says: 1,000 to 1,368 dollars a tonne
- Right: Right for six; the two left out are its ends, CP2 (1,625 to 1,675) and Sabine Pass (929 to 1,000).
- Cause: The same file.
- Mend: Say so.
