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
