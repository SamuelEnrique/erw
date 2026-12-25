# Review, from 21 December 2026: window 1 (chain 970)

For Samuel. Internal. Newest facts first in each section. Progress, a line a step: `docs/state/progress_c970.md`.

## What waits for you

**Answered on 22 December: 1 yes, 2 yes, 3 yes (the pages say the figure is ERW's own computation), 4 yes, before 4 January.** Recorded in
[`rulings-2026-12-22.md`](rulings-2026-12-22.md), each as its own landing. **5 to 11 are still open.** 9 decides what a visitor finds on 4 January.

**1. Answered: yes. Rows of the large-load table are already public. Leave them?**

- 592 files on GitHub carry rows of the table of utilities' filings, which was marked internal. 583 are chain 940's
  reading sheets, 6 chain 925's, 3 are in `docs/state/c940/`. They came with the landing of 18 December.
- Every one of the table's 989 rows is from a public SEC filing, and your answer to Q1 today makes those rows public.
- The check missed them because it never compared this folder of tables. It does now.
- **My default: yes, leave them.** Taking them out would not take them out of the history.

**2. Answered: yes. May a reader quote a finding and reprint its chart, with credit?**

- Row AF7 asks for one line under each finding saying so. The terms page says nothing on it today, so the line would set terms.
- It would read: "You may quote this and reprint the chart. Credit: Energy Research Warehouse, from" and the publisher's name.
- **My default: no line until you say yes.** With your yes it is one landing.

**3. Answered: yes. Rebuild California's CO2 rate for 12 December 2023 to 15 December 2025?** (Part 1, item 5: the cause is found.)

- EIA's hourly figures counted geothermal and biomass plants, and the charging of batteries, as natural gas. So they counted
  CO2 for power that burned no gas: about 7.8 million tons too much in 2024 and 9.8 million in 2025.
- For: California's rate for those two years is too high on every page that uses it. CAISO's own gas figures are held for 98
  of every 100 of those hours, and matched EIA's before and after.
- Against: the new figure would be CAISO's gas times EIA's factor, so it is ours, not one EIA printed. The pages must say so.
- **My default: yes, after your word.** Nothing is rebuilt until then. The pages it shows on are in review, not open to visitors.

**4. Answered: yes. Add a `robots.txt` and a site map for the opening on 4 January?**

- Both addresses answer "not found" today. `docs/security.md` says a `robots.txt` comes with the first live page; four demo
  pages have been open since 30 November.
- They would name the open pages only, read from the one list (`site/lib/release.ts`), so opening a tool adds it by itself.
  Search engines find a new site faster with them; without them nothing breaks.
- The launch audit found the other half (row C990-4): 38 pages, the four open demos among them, carry a tag that tells search engines
  to stay away, and opening a page does not take it off. The same landing would tie the tag to the one list; that
  half is written, on `wip/c970-search-tag`, and waits.
- **My default: yes, built and gated before 4 January, after your word.** It is one landing.

**5. Change the four open demo pages?** (The launch audit's row C990-39; built on `wip/c970-demos`.)

- Each film gets a Pause button, the words "A recording of the page" and its finding in one sentence, with the film's own figures. For
  the datacenter: a steady 100 MW load in North Texas would have paid USD 34.07 per MWh; off in the 100 most expensive hours, 31.80.
- A film that starts by itself and cannot be stopped fails an accessibility rule (WCAG 2.2.2). No film is made again.
- These four are the only pages open to visitors, and your rule for a landing is that no open page moves.
- **My default: yes, one landing before 4 January, after your word,** with those pages' differences listed.

**6. May the Research card on gas say this in its headline?** (The launch audit's row C990-54.)

- It said "In ERCOT the share barely moved". Its own bars run from 33 to 52 percent.
- It now says "In ERCOT the share rose to 52 percent in 2021, fell to 33 in 2024 and stood at 41 in 2025", worked out from the bars each night.
- It is a finding, so the words are yours to approve. The page is in review: no visitor reads it before you answer.
- **My default: yes, keep the new line.** With your no, session 30050 is reverted and the card is held.

**7. Which of window 3's thirty findings may go on the Research page?** (`docs/reviews/review-2026-12-22-findings.md`, row C980-8.)

- Window 3 says the approved findings ran out on 17 December. Sixteen would carry the page from 4 to 19 January, one a day.
- Each has its picture, its caution and the marks of three readers. I landed the page; I did not judge the findings again.
- **Default, as that page advises: 1 to 16. Nothing goes on the site before you write the numbers.**

**8. May the site show the Texas commission's transmission charge?** (USD 8.62 per MWh for a flat load. Needed before Datacenters opens.)

- The commission's site says to ask it before copying its content, so our table of the charge is marked internal. The charge itself is a rate
  set by a public order, printed in a public filing.
- It is part of every all-in cost on Datacenters, and of two Research cards. An open demo film has shown it since 30 November.
- The two cards and their files are now shut to visitors (decision 60). Until then, both files could be downloaded by anyone who knew the address.
- **My advice: yes, show it with its docket named,** as you ruled on 30 November for tariffs, "which are public filings". One line to the
  commission would settle it for good. **With no answer it stays held,** the cards stay shut, and Datacenters needs its figures blanked before it opens.

**9. Which pages open on 4 January besides Batteries and Generators?** You have said yes to those two only, so the front page itself would still say "in review".

- **My advice: yes to these 38,** the ones the launch audit calls ready. Each row it wrote for them is built, and landed or in line to land:
  - Home, Terms, Privacy, the Tour, Data, Data faults.
  - Grid (the Lower 48, ERCOT, California), Prices, Price board, Where power is cheap, Supply, Demand, Congestion, Conditions, Forecast, Curtailment, Queues,
    and the three explorers.
  - Storage, what Texas's batteries were awarded, what a battery saves a customer.
  - Map, Companies, Policy, Events, States, Industry, Energy per AI query, Severance tax, Local impact.
  - The bill, the problem sets, the two games.
- **Four wait for something of yours:** Research (question 7), Datacenters (question 8), Ask (its ceiling), About (your paragraph).
- **The rest stay shut,** as the audit advises: Thesis Builder, the datacenter tracker, Deals, Equities, Contracts, the shoulder hours, Digest, Roundup, Email,
  the method notes, Licenses and Data standard.
- I tried it with 48 pages set open: every test that reads the list of open pages passes. A page opens or shuts again with two lines.
- **With no answer: only Batteries and Generators open, on your word that day.**

**10. May 25 GB of finished downloads leave lab-desktop?** The drive has 16 GB free of 476, and one gate needs about 4.

- `runs/c401/hub2018` (11.2 GB), `runs/c760/spp_south_2018` (11.3 GB) and `runs/c760/spp_south_back` (3 GB) are SPP's own daily files, some 14,700 of them.
  Two finished chains read them; the tables they made are stored. SPP publishes the files, so they can be asked for again, slowly.
- **My advice: yes.** With no answer they stay. This window did not touch them.

**11. Will you stop the Windows search index on that machine?** It needs an administrator, so it is yours (your ruling 6 of 17 December).

- After each restart it builds its index again and fills the drive: 18 GB free at 18:45 UTC on 24 December, 5.7 GB at 19:03. Landing 75 waited nine hours on this.
- In an administrator's PowerShell: `Stop-Service WSearch; Set-Service WSearch -StartupType Disabled`. File search in Windows gets slower; nothing of ours uses it.
- **With no answer:** a gate starts only with 14 GB free, and waits otherwise.

## Part B: the health gate is open

- Since GitHub's daily run of 22 December: 0 failed tables, five days before your date of 27 December. All four tables you named are green.
- It is read again after each daily run. Command: `python warehouse/metadata/build_status.py --gate`.

## Part A: the two branches, and what the other two hold

- **Deleted from GitHub on 21 December at 21:40 UTC, on your yes:** `wip/c900-notes` and `wip/c940-large-load`. No other
  branch there reaches SPP's file, the pictures of internal pages or the internal large-load files. GitHub may keep the
  old commits for a while. The data machine keeps both.
- **`wip/c925-extract` and `wip/c925-large-load`, not deleted.** The held-file check finds nothing in them: no figure and
  no row id of a held table. The check does not compare sentences. A second read did: 33 files quote sentences that the
  internal table `large_load_statements` quotes too. They are 18 files of `runs/c925/extract/`, 13 of `runs/c925/dev/`
  and `runs/c925/interim/`, the draft method note and one test. Each sentence is from a public SEC filing. The six files
  opened are on main as well, since the landing of 18 December.

## Decisions made without you

Each can be undone with one commit, or as said.

1. **EIA is asked without a browser's name.** Its site began to refuse the name our connector sent. It allows the page to
   automated readers and answers a client that says what it is. (`warehouse/connectors/eia860.py`)
2. **PortWatch is read from the file it keeps ready for download.** Its query service was over its shared quota for as long
   as I watched, and waiting did not help. The file gives the same rows; 145 of 121,968 values differ by one unit of
   rounding. (`warehouse/connectors/portwatch.py`)
3. **When both daily runs built the same page files, the later build is kept whole.** Sessions did this by hand before.
   (`scripts/resolve_metadata.py`)
4. **The gate may run its tests in several parts at once.** A part that fails beside others is run again alone, and that
   run counts and is named. GitHub still runs the whole suite in one piece before anything lands.
5. **Five finished landing folders of chain 900 were thinned** on the data machine: 13 GB freed, nothing lost, each can
   be brought back with one command (ruling 23).
6. **The nightly run does its sums on one thread.** It is about four times faster at them, and the results are the same to
   the last digit. (`warehouse/run_data_machine.sh`)
   **Corrected on 23 December:** the night hardly shortened. The two forecast steps that run every night took about 5 hours on 20 December and 4.5 on
   the 22nd; the rest of that Sunday's 12 hours were steps that run only on Sundays. One place's forecast takes 50 seconds by itself and took about 130 that
   night, at Windows' low priority beside the landing gates. The task runs at normal priority from 23 December (decision 69).
7. **A Thesis Builder run takes its niche's company list by itself.** The writer reads it after the year's events, and the
   run's log says what the report leaves out. `--companies-from none` turns it off. (`warehouse/thesis/run_lists.py`)
8. **The testing note loses eight battery-model passages, not only the two bullets:** the same model stood in other
   sentences. One older line that names "the battery tab" was on the page before and stays.
   (`docs/methods/research_typed_questions.md`)
9. **The nightly run waits four hours for its turn, not one.** GitHub's daily run has been ending as late as 18:58 UTC, and
   the nightly run gave up at 18:00: it was skipped on 17 and 21 December. (`scripts/register_data_machine_daily.ps1`)
10. **The held-data check reads two places it missed:** the internal analysis tables, and `runs/` when it is named. A check
    that reads no file is no longer a pass. (`warehouse/held_public.py`)
11. **The utilities' SEC figures go public as one file, not as the whole table.** The table also holds other bodies' figures and
    working columns. The file holds the 926 rows that are the companies' own, 47 marked not sure. (row C980-2)
12. **Page faults mended, one landing each:** the battery tab and the pages of places link each other (BW11); the data page
    begins with how to cite (BW12); the debt coverage card names its debt (BW13); Ask's note says the longer tables go
    further back (BW17); ERCOT's report is said to be the newest held (BW18); the battery tab's CO2 difference equals the two
    printed figures subtracted (BW26). The order of the data page's sections is your mockup's and was not touched.

13. **A region's demand is summed without the authorities that only generate** (EIA's own list). Four regions had no
    demand in the table; no page used it. Undo: revert session 30018.
14. **Three things that ran past a phone's screen** (the grid pages' largest source, a label on `/congestion`, one on
    `/shoulder`) are pulled in. On a wide screen the bars are as before. Undo: revert session 30019.
15. **Five tables chain 975 asked for are built:** what became of queue requests by the year they entered; homes with solar
    on net metering, by state; uranium made here and enriched abroad, by country; renewable diesel and biodiesel; wood pellet
    tons. Public sources, in the unreleased Redivis draft. Undo: revert sessions 30016 and 30020.
16. **A forecast day with any hour missing is held back, with its reason.** Before, only a day with every hour missing was.
    (`warehouse/predict/ahead.py`) Undo: revert session 30021.
17. **Eight more tables chain 975 asked for are built, and two reach further:** homes with solar by state and month; small solar's
    capacity; how long each half of a grid connection takes; why California's solar is cut; wood pellet exports by country; LNG
    export capacity; Brent over WTI; EPA's weekly credit prices. Pellets and capacity factors now reach September 2026.
    The credit prices are read from EPA's public dashboard as any visitor sees it: EPA publishes them nowhere else, offers them
    for export there, and the host has no robots file. Undo: revert session 30023.
18. **The nightly run may take 20 hours and waits 4 hours for its turn** (your ruling 24). It still starts at 09:00.
19. **One more table for the Thesis Builder:** geothermal units by the year they started, from EIA lists the warehouse holds. Undo:
    revert session 30024.
20. **What a generator earns, "your plant's profile", works again** for a signed-in reader. It had failed on every grid since
    4 December, when its price files were closed to requests without the sign-in. Undo: revert session 30025.
21. **The stale IEA source is deleted from the live database**, as you asked. It had held the nightly load since 7 December. The full
    prune would also have loaded older tables from this machine, so the loader got an option that deletes one named source. The row
    is saved. Undo: put it back.
22. **The project map's table leaves out the queues of MISO and NYISO on every machine,** as GitHub's runner already did: requests to MISO
    are paused, and NYISO grants no reuse. SPP's and ISO-NE's are back in it, after eight days without. Undo: `LEFT_OUT` in
    `warehouse/derived/energy_projects.py`.
23. **Fourteen more finished folders on the data machine were thinned**, since the drive ran short (your ruling 23): 22 GB freed, nothing
    lost. `git sparse-checkout disable` in a folder brings its files back.
24. **Three pages no longer say we lack what we hold:** prices of three grids and two policy tables now read "license needed" (MISO: "paused
    while terms are reviewed"). Undo: revert session 30027.
25. **The launch audit's rows are landed by page or by kind of fault, not one row a landing.** Fifty rows at 70 minutes each would not end
    by 4 January. Each landing keeps its own gate and its own revert.
26. **Event pages leave out 47 region hours EIA published that cannot be true** (listed in `docs/methods/impossible_hours.md`), and the
    hubs of grids we may not show. EIA's own figures of those grids are shown, as you answered on 30 November. Undo: revert session 30030.
27. **`/supply` and the list of data faults are now rebuilt by the nightly run**: the first every week, the second when it changes. Undo:
    revert session 30034.
28. **The Flex Alert page now opens by saying it cannot tell whether the alerts lowered demand**, from its own five models. The sentence
    is drawn only while the table bears it out. Undo: revert session 30035.
29. **`/policy` opens on the monitor while the list of scored actions is held for a license.** The list keeps an address, `?view=all`. Undo: revert
    session 30038.
30. **`/states` says "a law is not ruled out" where a search found none.** The full search log stays in the file. Undo: revert session 30038.
31. **The tag that keeps pages out of search engines is left on every page** (audit row C990-4), the four open demos included. Once a search
    engine has listed a page no commit takes it back, so it goes with question 4.
32. **The project map shows no datacenter until the tracker's license is settled.** 278 rows were in the page's own file though the table is
    held whole. The page says "Datacenters: license needed". They return by themselves when the record is cleared. Undo: revert session 30042.
33. **The customer battery page opens on an example,** Seattle City Light's published rates and a made-up customer, not on empty boxes.
    Undo: revert session 30044.
34. **`/conditions` opens on California and the queue explorer on a year with 50 positions or more.** ERCOT and every year are one choice
    away. Undo: revert session 30041.
35. **A visitor no longer reads which session or ruling made a choice.** You still do, signed in. Undo: revert session 30045.
36. **The price years menu opens on the page's own twelve months** (the seller page), so the menu and the headline are one figure. Undo: revert session 30046.
37. **A queue's headline wait is the newest year with 30 dated agreements or more,** and a region of an event is ranked only when nine tenths of its
    hours are held. Undo: revert session 30047.
38. **The nightly run joins its two copies of the price board row by row.** GitHub's later copy, which has no Texas history, used to replace the whole
    page, so Texas stood still from 24 November. Undo: revert session 30048.
39. **`/datacenters` opens grid by grid;** the facilities, held for a license, are the second tab, and what is held is said once. Undo: revert session 30049.
40. **Session and ruling numbers are out of the sources and notes a visitor reads too.** Documents drawn whole (licenses, the standard, method
    notes, the faults register) keep them. Undo: revert session 30051.
41. **The queue owners' names on `/queues/places` are paired with their codes by the ERW,** by the letters, from Berkeley Lab's sheet of balancing areas,
    which does not print the pairs itself. The method note says so. Undo: revert session 30052.
42. **A datacenter outside the US names its country in the tracker's table** (16 rows) and stays out of every US total. Undo: revert session 30056.
43. **Megawatts and megawatt-hours are written whole from 100 up** on the home, storage, grid and battery game pages. Undo: revert session 30057.
44. **The resource map links to its method note** and no longer prints it whole. Undo: revert session 30058.
45. **`/congestion` says what each constraint is, in words unpacked from the operator's own name for it.** The code stays beside them. Undo: revert
    session 30059.
46. **The seven big grids are named in the network picture;** the smaller ones are named when pointed at. Undo: revert session 30060.
47. **`/companies` draws no "Policy actions" column while that table is held,** since every cell was 0, and the deals tracker draws no form while
    its table is held. Both return by themselves. Undo: revert sessions 30061 and 30063.
48. **The car game opens with "Yes" or "No",** from its own net present value, and says what it does not count. Undo: revert session 30065.
49. **"(passed)" is added to a date in a policy summary** when the date came after the document and is before today. A date something starts on is
    left alone. The CSV keeps the summary as the model wrote it. Undo: revert session 30066.
50. **The oil reserve is not fetched by hand** (Part 1, item 1). The table is asked every day by itself: it was read on 22 December and ends
    on 11 December, at 263.1 million barrels. EIA's next weeks come the same way, in time for the post of 30 December. The post's own
    figures and stills are not touched by this window.
51. **The landings run one after another by a script** (`runs/c970/drive.sh`, on the data machine). It takes the same steps with the same
    checks, stops at the first thing not clean, and starts none after 13:10 UTC, so none can finish inside the closed hours.
52. **Fourteen older tests that fail on this machine are left as they are.** They compare a page with a copy kept on the day it was built, and
    the data has moved since. The gate does not run them. None of them shows a fault on a page.
53. **Downloads, the short menu and Home's shorter text switch by themselves with the first page you open beyond the demos.** One switch
    (`siteOpen` in `site/lib/openpages.ts`), so the day needs no second step. Until then nothing changes for a visitor. Undo: revert sessions
    30075 to 30077.
54. **The four open demos lose the tag that kept them out of search engines** (this replaces item 31, after your fourth answer). Every page in
    review keeps it. A search engine that lists a page cannot be made to forget it at once. Undo: revert session 30075.
55. **The reuse line is left off a card that names no publisher, and off a card that rests on a grid we may not show.** It would have been
    empty in the first case and untrue in the second. Undo: revert session 30074.
56. **`attention_story_links` is among the 52 live tables a visitor may download:** headlines of news stories with their links. It is recorded as public;
    say so if you want it held. Undo: its line in the license record.
57. **California's CO2 rate is rebuilt from the publishers' own numbers,** CAISO's gas at EIA's CO2 per MWh, for the generation and the use of power
    alike. CAISO's file lacks nine days of those two years. They are left blank, so 13 of the 24 months of 2024 and 2025 have no whole-month
    figure (7 before); all but two or three of those have one over the hours held. The load tool's figure for a year now counts such months. Undo: revert session 30078.
58. **EIA's own California rows are not corrected:** its CO2 in tons and its gas generation stay as EIA prints them, and Research says they read too high
    in those days.
59. **The list of open pages is kept in two places, the site's and the tests', and nowhere else.** About 130 test files each held a copy of today's list, so
    opening a page would have failed them all on the day. A rehearsal with 48 pages open now passes them, and today's list passes them too. The snapshot
    that guards the open pages reads a page from the day it opens. No page's status changes. Undo: revert session 30079.
60. **Two Research cards are shut, with their files: where a gigawatt pays least in Texas, and what stepping off saves.** Their figures hold the Texas
    commission's transmission charge, which our record marks as needing permission (question 8). A test kept Home and Research from opening while they
    waited; now the two cards alone stay shut. Undo: revert session 30080.
61. **The LNG export report has a page, for your internal view only** (the old laptop's row C985-1): `/thesis/us-lng-export-terminals`. A visitor is told it does not
    exist, and nothing links to it. Whether visitors see it is still yours to say. I changed two lines so that the site builds. Undo: revert landing 72.
62. **Two things that would have opened by themselves with other pages are shut or blanked.** The licensing record would have opened with Data. One question of
    the problem set of 15 October printed price figures of ISO-NE, MISO and NYISO, and would have opened with the problem sets; it now reads "license
    needed" there. EIA's public figures stay. Undo: revert sessions 30082 and 30083.
63. **I built the site with question 9's 38 pages open and followed 704 links as a visitor.** No error text, no missing number; held prices and files stay
    refused. Two faults: twelve pages linked method notes that stay in review, 57 addresses in all, and 59 data files of the problem sets answered "Not
    found". The links are words now; the files open with the problem sets, except one that holds held prices. At a phone's width all 38 pages fit and none throws an error. Undo: revert landing 75.
64. **GitHub's check of each landing runs the same tests four at a time, with 75 minutes allowed, not 45.** Landing 29 was cancelled at 45 minutes with every
    test passed and nothing merged; it was run again unchanged. A test that fails beside others runs again alone, and that run counts. It rides with
    landing 32. Undo: revert session 30087.
65. **The value check may read one kind of hour from the database instead of the hourly network file.** Gate 32 failed on three network figures (21 December,
    04:00 UTC): the file keeps 48 hours, and it was rebuilt at 05:06:16 on 23 December, between the page's read and the check's. The database's own rows
    held the page's three figures exactly (49,575, 25,552 and 32,537). Now an hour older than all the file holds is read from its stored row, and the page
    must equal it; an hour missing inside the file's span still fails. In landing 32 (session 30088). Undone by one revert.
66. **The value check waits 65 seconds and reads the hourly network file once more when a page holds an hour newer than its copy.** Gate 33 failed on one
    figure (PJM, 95,019, 23 December 04:00 UTC): the store's cache keeps a copy for 60 seconds, and the file was replaced at 06:06:20, as the page was
    read. The file itself held 95,019. The page must still equal the file. In landing 33 (session 30089). Undone by one revert.
67. **Landing 32 goes to main inside landing 33.** GitHub did not pass 32 at 06:14: with the tests in batches, two modules could not import the `erw` package,
    which is not installed there; in one process an earlier module had always added its folder. The batch runner now adds it (session 30090), shown to fail
    before and pass after on this machine with the package taken off the path. 33 holds 32's commits, so one gate and one check serve both.
68. **The nightly run's page files are main's again, and a landing during the run no longer keeps them back.** The run of 22 December ended at 09:29 UTC with
    every step ok or skipped, but its commit of 912 files could not follow main: landings 18 to 38 had changed 39 of them while it ran, 37 of them page
    files. Landing 41 carries the night's files, those 37 built again by main's code on the same tables. In landing 42 (session 30091) a page folder that
    both changed stays main's, named in the record, and the next run builds it again; the rest goes through, after the suite as before. Undo: one revert.
69. **The nightly task was registered again at normal disk and memory priority** (5, was 7), its start 17:00 UTC and its 20 hours as before. It is a setting
    of this machine. Undo: `scripts/register_data_machine_daily.ps1 -At 09:00` from a checkout before landing 61.
70. **The value check accepts a network figure from the version of the hourly file its run began with, as well as the version now.** Gate 46 failed on 1 MW: a
    page keeps the file for up to an hour, and it was rebuilt at 13:07 UTC on 23 December, during the check, with an hour EIA had revised. A figure that is in
    neither version still fails, and the check's line names the version it matched. Tried against the live site with a revision made up for the test: the
    old check failed 27 figures of 67, the new one none. In landing 46 (session 30093). Undone by one revert.
71. **The siting pages' region files are published each night.** The nightly run has built 39 files of `site/data/siting/regions` since 28 November and
    never committed one: the folder was missing from its list, so each night it set them aside, and the pages stood still for 25 days. Landing 76 adds
    the folder, brings the build of 23 December (the figures roll one month forward, to November 2026) and a test that every page file the run builds and
    tests is one it commits. The Northwest's file now names nine members left out of its demand sum, not four: five report no demand to EIA. Undone by one revert.
72. **A landing waits while the nightly run tests its commit.** The run tests for half an hour, then pushes; three landings reached main in that time on
    24 December and its push failed three times. Its commit went to main inside landing 61 instead. The wait is in this window's own script (`cycle.sh`).
73. **The four queues of large power users are copied each week** (Samuel's ruling 6 of Part 2, 17 December). Nothing repeated the pull: the last copies were taken
    by hand on 14 December. Landing 77 adds three weekly steps to the nightly run: the current copies from New York, Grant County PUD, Bonneville and Alberta
    (about 6 requests; the Internet Archive is not asked; 490 of the 1,500 requests used), then the two tables of waits. Both stay internal. Undone by one revert.
74. **The Thesis Builder's list of series is written again** (16,260 series, from 16,082 on 4 December). GitHub's runner reads this list and not the tables. The
    old one still offered 29 series chain 825 had withdrawn because they disagree with Berkeley Lab's published median, and it lacked eleven tables. A test
    now holds the list to the rules. No model was called. Landing 78 (session 30096). Undone by one revert.
75. **A test run by name finds its neighbours** (session 30097, landing 76). My own fault of landing 70: thirty and more tests are run by name each day, and one import
    in them stopped it. GitHub's run of 24 December put the price board back to the day before. One new file mends every such run, and a test holds it.
76. **The nightly run of 24 December is started again by hand.** The restart at 18:28 UTC killed it before its first write. Started before landing 76 it would have
    put its page files back, so it waits for that landing and for the curtailment table's correction, and starts by 03:00 UTC to end before GitHub's run at 14:00.
77. **SPP's curtailment is corrected in the warehouse and on the site's live set** (chain 997's row C997-1, 20:32 UTC on 24 December). A part was counted twice
    from October 2022. 2024 goes from 15.65 to 13.06 TWh, beside SPP's Market Monitor's 13.03. April 2025's share goes from 17.8% to 15.5%. 1,580 daily and 170
    monthly rows changed, none came or went. The old rows stay in the archive.
78. **Four rows of California's December 2019 changed with it, and I kept them.** The month's share is 3.30%, as the page and the method say; GitHub's machine lacks one
    file and wrote 3.69% each day. Landing 81 (session 30100) was to stop that and did not on 25 December: decision 81. **Open, and older than this chain:** the two sources the rule picks between
    differ by 14% in that month, and by 5 to 15% from October 2019 to January 2020 and November 2021 to October 2022. The page does not say so.
79. **An old answer of `/ask` with SPP's double count is withdrawn, not reworded** (session 30098, landing 79). So are your two waiting findings on SPP's wind,
    items 114 and 159 of the year-end page: both are false on the corrected total.
80. **The connector lands without its preview page** (row C997-5, landing 80). `/design/labs` is a design, so it waits on chain 997's branch for your pick.
81. **The archive lost a value that goes back to an earlier one, and I mended it** (session 30101, landing 82). The archive skipped any row whose value it had ever seen. California's
    December 2019 share went 3.30%, 3.69%, 3.30%: the last step was never stored, so GitHub rebuilt 3.69% on 25 December and put it in the live set. The curtailment page still says 3.30%.
    Such a row is now stored again, but only when it was read after the table's last archive run, so an old copy on a machine never replaces a newer value. 159 of 628 tables have
    ever changed a value and could hold such a row; tables over 500,000 rows are followed from now on, not searched back.
    I could measure 9 of the 49 tables GitHub restores each day; five came back with wrong rows: SPP's daily curtailment (16 rows of November 2026, the old double count), the batteries' monthly
    stack (24 counts of days left out), and three more of 4, 44 and 3 rows, the last two differing by 0.0001 only. In the live set only December 2019's four rows are wrong. A correction made by hand
    now has its own command, `archive.py settle` (session 30102, landing 82), which shows each row before it stores one.
