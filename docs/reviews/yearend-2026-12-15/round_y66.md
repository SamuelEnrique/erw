# Round Y66: nine readers on Part BP's candidates (chain 920, session 25001, 17 December 2026, about 04:30 UTC)

**T1 (the states where the average home's electricity bill came to $150 a month or more) survives R0: every reader of draw 1 stopped and none wrote "cannot say". It is kept for every reader, after its faults were checked. T7 (the large utilities charging homes 25 cents or more) and T8 (batteries in the plants planned for 2027) meet the trade rule and are kept for the trade.**
- T1: all nine readings stopped, and eight passed it on (every investor, two engineers, every outsider).
- T7: every investor and every engineer stopped in all three draws, and five passed it on; no outsider stopped.
- T8: every investor and every engineer stopped in all three draws, and two passed it on; every outsider wrote "cannot say".
- They are findings Y66 (q1302), Y67 (q1303) and Y68 (q1312).

**Setup.**
- The round was registered in `preregistered_y66.md` before any reader answered, with the rules of round Y28 restated. The batch is `batch66.md`.
- Every answer is kept word for word in `answers/y66_d<draw>_<persona>.md` (`runs/c920/save_y66.py`). The tally is `runs/c920/tally_y66.py` (`runs/c920/tally_y66.out`).
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q1302 the states where the bill is $150 a month or more | Y Y Y | Y Y Y | Y Y Y | 8 | none | 3 | survives |
| T2 | control: Thanksgiving | n Y Y | n n n | Y Y Y | 3 | none | 3 | dies |
| T3 | q1306 warmer than the 20th century in all 48 | n n n | n Y n | Y Y Y | 0 | none | 3 | dies |
| T4 | q1308 one vehicle in fifty battery-electric | n n n | n n Y | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n Y Y | n n n | Y Y Y | 1 | every investor, every engineer, the outsiders of draws 2 and 3 | 0 | dies |
| T6 | q1311 wind or solar the largest capacity | n n n | n Y Y | n n n | 0 | the outsider of draw 1 | 0 | dies |
| T7 | q1303 utilities at 25 cents or more | Y Y Y | Y Y Y | n n n | 5 | none | 0 | dies |
| T8 | q1312 batteries leading 2027's plans | Y Y Y | Y Y Y | n n n | 2 | every outsider | 0 | dies |
| T9 | control: the queue | Y Y Y | n n n | Y Y Y | 1 | none | 3 | dies |
| T10 | q1313 homes' net metering over 1 GW | n n n | n n n | n n n | 0 | the outsiders of draws 1 and 2 | 0 | dies |
| T11 | q1307 drier than the 20th century | n n n | n n n | Y n Y | 0 | none | 2 | dies |
| T12 | q1314 the states mining coal | n n n | n n n | n n n | 0 | none | 0 | dies |

**The round is valid.** Thanksgiving passes R4 in 3 draws of 3, and the negative control in none.

T3 drew every outsider (R4 in 3 draws) and one engineer, and no pass-on; T11 drew two outsiders, both for Ohio named among the wettest. R4 alone keeps nothing.

## The faults the readers named, checked

The checks are in `runs/c920/faults_y66.py` (`faults_y66.out`), against `answersBP.json` and the tables.

### T1: "dollars as paid; inflation is in the jump" (every investor, every engineer)

Right, and not answerable from the tables: no price index is among the tables the ERW holds as public (round Y65 found the same). The kept finding says "dollars as paid" in its sentence and its source line, and gives the run of counts by year, so 2026 is read against 2025 (23 states) as well as 2019. From 2025 to 2026 the country's bill rose 7.8% ($155.47 to $167.61).

### T1: "a hot 2026 raised use; the jump mixes weather and price" (the engineer of draw 2, the investor of draw 1)

Not the jump. The country's home used 922 kWh a month from January to September 2026, 1% more than in 2019 (912); the price of a kilowatt-hour rose 39% (13.07 cents to 18.19, sales-weighted). At each state's 2019 use and its 2026 price, 30 states would be at $150 or more (South Dakota joins); at its 2026 use and its 2019 price, 2 (Alabama and Connecticut, as in 2019). Twenty of the 46 states' homes used more a month than in 2019.

### T1: "a bill tracks use, so air-conditioned states dominate" (the investor of draw 1)

Right, and the kept finding shows it. 18 of the 29 states paid less a kilowatt-hour than the country (18.19 cents) and are on the list by what their homes use: Alabama, Arkansas, Arizona, Delaware, Florida, Georgia, Indiana, Kentucky, Louisiana, Missouri, Mississippi, North Carolina, Oklahoma, South Carolina, Tennessee, Texas, Virginia and West Virginia. The map proposes the bill, the dollars added since 2019 and the use per home; it draws the first two.

### T1: "the $150 line is arbitrary" (the engineer of draw 2)

It is a round number. The count runs the same way at other lines: at $125, 15 states in 2019 and 42 in 2026; at $175, none in 2019 and 16 in 2026; at $200, none and 2. Both routes now carry the $125 and $175 counts for every year.

### T1: "46 against 48 muddies it" (the investor of draw 3)

Colorado lacks May 2026 and New Mexico March to June; both were under $150 in the same months of 2025 ($106.36 and $98.98). The kept finding says the two are left out.

### T7: "delivery-only customers may be handled inconsistently; Duquesne's figure inflated" (the engineer of draw 2)

The table answers it the other way: each utility's rows are the homes buying their power from it, and revenue, sales and customers move together. San Diego Gas & Electric's homes fell from 1.30 million to 285,000 (78%), Pacific Gas & Electric's by 28%, Massachusetts Electric's by 40% and Public Service of New Hampshire's by 24%, as towns and homes moved to other suppliers; Duquesne's rose 16% (381,000 to 444,000, the January to July means) while its July sales stayed at 353 GWh. The figure is what a home buying its power from the utility paid; it is not inflated by delivery-only customers. The kept finding says "selling electricity to 100,000 homes or more", not "serving": the batch's word was wrong for these utilities.

### T7: "fixed charges raise the cents for low-use utilities" (the engineer of draw 3)

Right for some: San Diego's homes used 331 kWh a month, Con Edison's 388, Los Angeles's 424 and Hawaiian Electric's 446, against 600 to 760 for most of the 19. The kept finding gives each utility's use per home beside its price.

### T7: "nominal cents; public and investor-owned mixed" (the investors, the engineers)

Dollars as paid, as the source line says. Of the 19, 17 are investor-owned; the Long Island Power Authority is a state authority and the Los Angeles Department of Water and Power a city's; the kept finding marks them.

### T8: "8 + 30 + 5 + 4 makes 47, not 48" (the engineers of draws 1 and 3)

Right, and the batch was wrong: solar's 30 included Puerto Rico. Of the 48 states with any plan and Puerto Rico, batteries lead in 8, solar in 29 states and Puerto Rico, wind in 5, gas in 4, hydro in Alaska and other solid biomass in Hawaii. Both routes now carry the count without Puerto Rico and the two others.

### T8: "the eight states' totals may be tiny; West Virginia and Montana a single project each" (the investor of draw 2, the engineer of draw 3)

Partly right. Arizona (2,954 MW in 13 generators), California (4,215 MW in 40), Minnesota (817 MW in 5) and Massachusetts (476 MW in 9) are large; Connecticut (295 MW in 2), Montana (250 MW in 2), West Virginia (150 MW in 1) and New Jersey (49.8 MW in 1) are small. The kept finding leads with the national figure and gives each state's MW.

### T8: "plans slip; 92.5 GW overstates what will run" (every professional)

Right, and EIA's status says how far each is: of the 26.8 GW of batteries, 11.4 GW were under construction in September 2026 (8.1 GW up to half built, 3.4 GW more than half) and 0.8 GW built but not yet running; 6.9 GW awaited regulatory approval and 6.3 GW had not sought it. The kept finding gives the split.

### T3 and T11: "a 1901 to 2000 baseline makes any recent year look extreme" (two investors, two engineers)

Right; NOAA's century average is the one the table holds beside each month. Round Y65's T4 ranked the years from 2000 instead and died too. Both are dead.

### T10: "Texas has no statewide net metering" (two engineers)

The table is EIA's report of net-metered capacity by state as utilities file it; it does not say which programmes count. T10 is dead.

## Lessons for round Y67

- **A post that names a reader's own state in a list draws the outsider, and a list alone carries it:** T1 drew every outsider ("Ohio is on the list") without naming Ohio on its own. T11 drew two outsiders for Ohio among the wettest four: a named extreme is still a post for that state's readers.
- **A bill reaches the outsider where a price does not:** dollars a month stopped every outsider; cents a kilowatt-hour (T7) stopped none.
- **Check a sum the post invites:** T8's four counts did not add to the states named because Puerto Rico was inside one of them. Every count with parts should add up on the page.
- **Say whose homes a utility's figure covers:** where homes choose a supplier, a utility's rows are the homes buying from it, and its count can fall by three quarters in seven years.
- **A century baseline reads as a stacked deck to the trade:** for weather, give the recent decades as well, or leave it.
- **Words the outsider does not know (capacity, net-metered, GW) still lose them:** T6, T8 and T10 lost every outsider.
