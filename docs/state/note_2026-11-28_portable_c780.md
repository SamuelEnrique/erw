# Chain 780, the portable laptop: the All grids tab's new section, and the browser read of 28 November (note for Samuel)

Energy Research Warehouse (ERW). Kept current through the night; state at 17:12 UTC on 28 November 2026. Session 11600. The chain's first commit was at 10:37 UTC; it stops twelve hours after. Step by step: `docs/state/progress_c780.md`. The read: `docs/reviews/browser-read-2026-11-28.md`. The report: `archive/sessions/SESSION_11600_REPORT.md`.

## 1. The new section: "Where the next gigawatts can go"

**Where:** `https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions`, on the All grids tab of "What a datacenter pays", under the hub table and above "Large-load rules by utility". The tab is in review, so you see it in the internal view.

**It is on production since 16:57 UTC.** The desk landed it whole at 16:47 UTC with its third gate (`docs/state/landing_request_portable.md`, rows 68 and 74: the section as first asked, and what the phone's read and the pictures mended in it), on the regions files built 14:10 UTC. Read there right after, at 1280 px and at 390 px: 39 of 39 and 37 of 37 checks; 1,243 figures beside the files, none differing; the phone's five cases by a finger; the five cases by the keyboard alone; the site's own value check 1,550 of 1,550. The tab loads as fast as before (a first load of 4 s on a phone, then about 1.1 s).

**What to click** (the figures below are those of the desktop's files built 28 November 14:10 UTC, the ones on production as this is written; they move with each daily build):

- Open the address above. **You should see** "37 places side by side, a row a place and a column a count: 13 regions, 7 market operators and 17 balancing authorities", then "A blank cell is a count held for a license; a word in a cell is why a count is not shown. The reason is on its hover.", three lists ("Places listed", "A, side by side", "B, side by side"), a fold "Columns shown: 10 of 25", and a table of 37 rows and ten columns: one column from each of the ten subjects (price, congestion, how tight the grid runs, what waits to connect, large loads, carbon, neighbours, what is spare, the forecast, datacenters).
  - California's row: day-ahead price 30.27 USD/MWh, peak demand 61,700 MW, active requests 228,966 MW.
  - A blank cell is a count held for a license (Mid-Atlantic's price; every cell of the datacenter column). Put the mouse on it: "license needed" and why.
  - "not a market", "paused", "not held": a count not shown for another reason, in a word; the reason is on hover.
- **Put the mouse on a column's unit** ("USD/MWh" under "Day-ahead price, mean"). You should see what the count is, the period it covers and where it comes from, and, where the file gives the publisher's address, a link "Open its source".
- **Put the mouse (or a finger) on a small line beside a figure.** You should see its first and last month, its lowest and its highest month, how many of the 24 months are held, and its five whole years (2021 to 2025).
- **Press "PJM".** Under "Price" and under "Congestion" you should read "license needed" (the reason on hover), and figures everywhere PJM's own data is not needed (its peak, its queue, its utilities' rules).
- **Press a column's name** ("Peak demand"). You should see the table sorted by it, largest first, the column moved to the front, and the line above the table say so and add "The order is the column's, not a ranking of places." Press again: smallest first. A place with no figure there is last either way. The back button undoes each press.
- **Open the fold "Columns shown"**, tick and untick, press "Show these columns". The table keeps your columns; the address carries them, so a link you copy opens the same table.
- **Press a place's name** ("ERCOT"). You should see a panel above the table with everything its file holds:
  - its hubs' prices, each mean with a small line of its last 24 months (ERCOT Hub Average, day-ahead: 34.57 USD/MWh);
  - how tight it runs: peak 91,075 MW, 8.90 percent above the year before, the hour of the peak (22 July 2026, 22:00 UTC), the planning reserve margin 11.40 percent for summer 2027; a count the file does not hold says "not held";
  - what waits to connect: 408,002 MW in 1,796 active requests, 70.10 percent withdrawn historically, 3.80 years from request to operation, and the queue by fuel;
  - the large-load rules of its utilities, each utility's name opening its document, and the long words of a rule cut with the whole on hover;
  - carbon by hour of day as a small line with its lowest and highest hour; its partners; how well its demand is forecast (the operator's error 2.08 percent, the ERW forecast's 4.91);
  - "Datacenters already there": the words "license needed", the reason on hover.
  - "Close" puts the panel away.
- **Press A on one row and B on another** (or use the two lists). You should see "A and B, side by side": all 25 counts, A beside B.
- **Press "CSV of these 37 places and 10 columns".** A file of the rows and columns shown, with a Python and a Stata reader beside it.
- **On your phone:** the table scrolls sideways inside its own frame and its first column stays in place; the page itself does not scroll sideways; every mark opens on a tap; after you press a column's name the table comes back to its start, with that column first. In an opened place's lists (its hubs, its utilities' rules, its constraints) a row's name stays in place too while you scroll to its figures and its words.
- **Near the top of the tab,** under "Hubs and zones / ERCOT nodes": one line, "Under the table: where the next gigawatts can go, every region side by side", which jumps to the section.

**What is real and what is blank:**

- **Real:** every figure, from the desktop's files, each with its key into its file. Set beside the files of 14:10 UTC in a build: 1,243 figures at each width, and 10,538 with every one of the 37 places opened; none differs. The site's own value check passes the tab on that build.
- **Blank, license needed** (a count's cell is blank with the reason on hover; a whole section or list held says "license needed" in words): PJM's, NYISO's and ISO-NE's prices; every datacenter count and the list of datacenters (the site holds both datacenter tables since 21 October). The contract first called those two tables public; the desktop corrected it within the hour (data request 584), and the section itself blanks a count of any table the site holds, whatever a file carries.
- **In a word, with the reason on hover:** MISO's prices ("paused"); a price for a place that is no market; carbon and curtailment where the warehouse holds none for the place.
- **A link from a hover to the publisher's report** is drawn where the file gives an address: the place's own operator's for a table of several publishers. The first files gave one address a source, the wrong document for most places; the desktop corrected it at 12:10 UTC (data request 586). Where a file gives none, the source is in words.
- **No score, no rank, no advice, no colour.** No map: the site has none of the regions to reuse.

**Seen:** twelve builds, at 1280 px with a mouse and 390 px with a finger; the ninth on main's own regions files with nothing put in place, the last on the desktop's newest (37 places); every list of five places measured on a phone's width (each row's name stays in place and every column is seen whole beside it); the keyboard alone from the top of the tab to its foot; the five readers' cases taken on a phone's width with a picture at every step. An accessibility audit found no item in the section, and one of the tab's own that was there before (filed for the desk). Then on production, as above.

**Two things you would have met in the files of 12:10 UTC, mended in those of 14:10 UTC** (data request 590, which the desktop answered within the hour): PJM's, NYISO's, ISO-NE's and MISO's "Hours of negative price" read "not a market", where the reason is the license or the pause; and a figure's source listed other operators' report codes beside its own.

**The tab is heavy, and the section adds to it.** The tab's page is 1.2 MB of markup with the section (95 KB as it travels): the section is 182 KB of that; the tab's own hub table is 855 KB, more than half of it the words of its hovers. Before the section, the tab's first load on production took 4.5 to 5.0 seconds and each load after it about one (15:32 UTC). After the landing (17:06 UTC): a first load of 4.0 seconds on a phone, then a median of 1.15 seconds; 0.95 seconds at 1280 px. As a browser holds it, the page is 2,699 KB where it was 2,245 KB.

## 2. A fault of the whole tab, found on the way and mended: the back button

- **What you would have met** (row CP2 of the read of 26 November): on the All grids tab, change the Profile list to "flexible", press the browser's back button: the address goes back and the page does not.
- **Why:** two parts of the tab wiped what the site's router keeps on the address the page was opened on.
- **Mended, landed at 16:47 UTC (landing row 69), seen on production at both widths:** change the Profile, press back: the list and the sentence read "datacenter" again.

## 3. The browser read: what landed since 26 November

Read on production at 1280 and 390 px. In full: `docs/reviews/browser-read-2026-11-28.md`.

- **`/forecast`** (79 addresses, all 64 places): 158,232 figures agree with the files at each width. **"Tomorrow" was Friday 27 November, a day past,** at 10:46 UTC: the place files had not been rebuilt with the daily run (data request 582, answered). Since the desk's landing of 13:37 UTC it is Saturday 28 November, the day of the read: still not the day after. Read whole again on the new files at 14:24 UTC: 158,405 figures agree at each width. The place that held no hour (583) now says "no forecast", and its file says why; on a phone the reason cannot be opened (it stands in a title), filed for the old laptop's audit.
- **`/equities`** (45 addresses): 22,111 figures agree. Eight small companies' newest revenue reads "0", because the table writes whole USD million.
- **`/impact`:** all 93 announced datacenters picked, each opening its document; coal, biopower and the trough clean at both widths. Where a document's figure is not taken, the page now says so and why.
- **The held grids' price files:** all 44 answer "not found" to a visitor.
- **One held price is still shown, and two pictures of it are open to anyone** (found 16:36 UTC; data request 591, for the desktop). On `/research`, the card "Impact of an event on a series" uses NYISO's New York City price as its control. Its two boxes say "license needed"; the sentence under them, the line of the chart and the chart's "Table" give the figures. The card's two pictures (`/findings/impact_study_1600x900.png` and `impact_study_1080x1350.png`) open with no cookie and print the two averages, and the card's data file (`/findings/erw_2026_impact_event_control.csv`) opens with no cookie and holds that price for each of 56 days. Nothing was removed by this laptop: the files are the desktop's.
- **The Grid tool on a phone is 506 px wide** on ten addresses, under a note that prints a failed run's raw error text; its newest whole day is 24 November (data request 587). The width is mended and landed (landing row 70): 390 of 390 px on production at 17:04 UTC. The note's words are the desktop's; the note is not drawn now, the day being held again.
- **Chart labels printed over each other** on seven pages. Three are mended at their cause, landed and seen on production (landing rows 71 and 72): the datacenter tracker's Grids view, the datacenter page's "Cost by year" on a phone, the Clean view's heat map on a phone. Four more I had missed in the first write-up and found on a second sweep: the policy monitor's sectors and a research card's names on a phone (row 71's mend reaches both), the dates under the supply page's storage charts (mended on the same branch, landing row 75, not landed yet), and the end names of CAISO's queue chart on the map (filed for the desk). Pictures before and after are in the review's folder.
- **Every bar chart of one kind is shrunk to the screen on a phone,** its figures under 6 px (the datacenter tracker's Grids view, a company's page, the seller tab, the capital page, demand growth). The brand's rule for a phone stopped reaching it when the chart got its hover. Mended and landed (landing row 73), seen on production: 600 px wide in a frame that scrolls, its figures readable.
- **The site's own figure check, run whole:** 15,217 of 15,244 match; the rest were of the hour or are a floor to lower (`/policy`).
- **The first minute:** every one of the 54 addresses of the menu, the home page, the foot and the tour answers.

**Fixed here, each on its own branch with a test, landed by the desk at 16:47 UTC and seen on production after:** the tab's back button; the Grid tool's width on a phone; the years and the hours printed over each other; the bars' figures on each other; the bar chart's width on a phone. **Fixed and still waiting for the desk (landing row 75):** the dates under the supply page's charts. **Filed for the desktop:** data requests 582 to 591. **Filed for the old laptop's audits:** the heading "Tomorrow" over a past day, the small companies' "0", one doubled period on `/impact`. **Filed for the desk:** the floor of `/policy`; the first line under "Large-load rules by utility" on a phone, which breaks after "124"; two regions of that part that a screen reader hears under one name; a hover opened by the keyboard that Escape does not close; the end names of CAISO's queue chart on the map and a note printed over a research card's bars; the weight of the tab's own hub table. **Read after it landed:** the old laptop's eight rows of words (the desk's landing of 13:37 UTC) are on production and read as their rows say, on `/equities` and `/impact`, at both widths.

## 4. What waits for you (each left as it is; nothing was decided for you)

- **The section's name.** Today: "Where the next gigawatts can go".
- **Its place on the tab.** Today: under the hub table, above the large-load rules; one line near the top leads to it.
- **The columns it opens on.** Today: the first of each of the ten subjects.
- **How the section says a part is held.** Today: a count's cell is blank, "license needed" on hover; a whole section or list held says the words "license needed" under its heading, because a blank there read as nothing drawn; the lead says once what a blank cell is.
- **Figures worked out from held grids' prices, in three public files** (a problem edition's data file of 15 October, and two findings' files, one of them the median and 99.9th percentile price by period for NYISO and ISO-NE): the same question as line 14 of the read of 26 November. The event card's control (section 3) is not this question: those are the held prices themselves.
- **What `/forecast` calls the day it draws when that day is not tomorrow.** Today: "Tomorrow".
- **A small company's revenue on `/equities`** when it is under half a million dollars. Today: "0".
- **Keyboard stops:** the new section adds about 320 to a tab that had more than 500; `/equities` has 662 before its foot.
- **A chart of twelve names or fewer on a phone, when two neighbouring names meet** (landing row 71). Until 16:47 UTC on production: printed over each other, unreadable (the years under "Cost by year"; the twelve sectors on the policy monitor; the seven technologies of a research card). Since the landing none stands on another, and few names are written: every second year, three of the twelve sectors, two of the seven technologies; the rest are in the hover and the Table switch. For years that reads well; for names you may want another form on a phone. Pictures before and after: `docs/reviews/browser-read-2026-11-28/sweep/`.
- **Six mends on pages this laptop does not own tonight** (the Grid tool's width, two charts' labels, the supply page's dates, the bars' figures, the bar chart's width on a phone). The chain says such a fault is a row for its owner; each is that, and each also has a branch and a landing row (70 to 73 and 75). The desk landed rows 70 to 73 at 16:47 UTC; row 75 waits. Say "take them back" and each can be reverted on its own.
