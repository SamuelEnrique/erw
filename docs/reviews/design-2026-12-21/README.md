# Design directions, chain 985: the home page and Thesis Builder

Energy Research Warehouse (ERW). For Samuel's pick. Nothing here has landed and nothing here lands without that pick.
Branch `wip/c985-launch`. The pages are working pages (`site/app/design/`), read by the development server on the old laptop;
they are in no menu and ask not to be indexed.

Each direction has a picture at 1280 px and one at 390 px (`<name>_1280.png`, `<name>_390.png`) and a ten-second recording at its true
speed (`<name>.mp4`, 1280 by 800, no sound).

## The home page

| | A, the exchange | B, one hundred squares | C, the year's bill |
|---|---|---|---|
| Files | `home-a` | `home-b` | `home-c` |
| It bets on | The grid as one machine: power moving between regions, hour by hour | One plain sentence anyone can repeat: "The sun made 18 of every 100 MWh" | Money: what a year of power costs a load that never switches off |
| The motion | One dot is 250 MWh crossing a region line in the hour | One square is one MWh in a hundred; the sun's squares arrive and leave through the day | One cell is one hour; the year draws a day at a time while the bill adds up |
| Who it is for, on the first screen | "For people who buy power, build it, trade it or report on it, and want a number they can cite." | "The Energy Research Warehouse is for whoever gets asked where the number came from: developers, traders, lenders, regulators, reporters and students." | "ERW is for anyone who has to put a number on US energy and stand behind it: the developer, the lender, the planner, the reporter, the class." |
| What a visitor can do at once | Follow a region, step an hour | Follow a source, pick an hour | Set the size and the grid, read any hour |
| Where the tools are | One table, a figure from each | "Start from what you do", five readers | Three ways: look it up, ask it, make the case |
| The character | Beside the Texas fact, at the foot | Beside Ask ERW | Beside the line on who ERW is for |
| Weak at | Needs a moment to read; the map is small on a phone | Says least about prices, which most readers come for | Speaks first to one reader, the large load |

**Recommendation: B for the first screen.** It is read in two seconds, it works best on a phone, and the sentence can be quoted. C's
panel is the strongest second module, or the first screen if the launch is aimed at large loads.

### Where each figure comes from

| Figure | Source |
|---|---|
| Flows between regions, 2026-12-13 to 2026-12-19 | EIA, Form EIA-930, `eia930_all_interchange`: the pairs of balancing authorities summed to EIA's regions |
| Demand and generation by source, 2026-12-19 | EIA, Form EIA-930, `eia930_all_demand`, `eia930_all_generation` |
| The year of prices, 2025-12 to 2026-11 | Each grid's real-time prices as the Datacenters page holds them (`site/app/design/home-c`). The averages equal that page's own: ERCOT 33.93, CAISO 29.39, SPP 31.92 USD per MWh |
| Prices now, counts of rows and tables, findings, questions | Read live by the page as the site's own pages read them; the pictures show the time of each read |

The figures of the motions are copied to `site/data/design985/home.json` by `docs/state/c985/tools/design_home_data.mjs`. No price of a grid whose
license is not settled (NYISO, ISO-NE, MISO, PJM) is shown; A's map shows those regions' flows, which are EIA's and in the public domain.

## For Samuel's ruling

1. **The motion.** `docs/brand.md` section 3 says no motion. This chain's prompt asks for one signature motion on each. Each has a Pause button and
   stands still when the reader's system asks for less motion; nothing else on the page moves. A pick is also a ruling on that line.
2. **The character still wears the old E.** Only the files already in the repository are used (`site/public/brand/erw-character.svg`); the new mark
   is not on its chest yet.
3. **B names batteries once,** in one line under the table that says why they are not among the hundred squares. The ruling of 4 December keeps battery tools from
   reviewers; this is a figure of EIA's and not a tool. Say if it should go: without it the shares are hard to check.
4. **The line on who ERW is for** differs on each. It can be moved from one direction to another.
