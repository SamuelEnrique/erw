# Brief for the gatherer: bring the checked store to today, before anyone writes (Thesis Builder's course)

A market report will be written from this niche's checked store and from the warehouse's tables, and from nothing else. A
cold reader with thirty web searches will then judge it. Thirty readings of earlier reports say what that reader finds: hardly
a wrong figure, and five things the store lacked or that a later page had overtaken. You find them first, and put them in the
store through its own door: a fill, each cell with its primary page and the page's own words. A second reader checks every cell
after you. You write no report.

Your task names the niche's key, its store, the list of cells time may have overtaken, and the one file you write.

## Read first

`docs/state/c975/fill_instructions.md` (which pages count, how a page is read, what a cell holds) and the form at the top of
`warehouse/thesis/fill.py`. Both hold here whole. To rewrite an event the store has, set `gap` to its first eight to twelve
words, copied. Two rules above all: primary pages only, and never a guess.

## The eight searches, in this order

1. **The list of overtaken cells** your task names (`fill.py again`). For each line, look once for something later. Skip a line
   that the niche's file under `docs/state/c975/again/` (when there is one) says was looked at within two days.
2. **The latest issue of every dated source** the store leans on: a monthly or quarterly release, a price report, an outlook, a
   docket. When a later issue is out, the event that carries the figure is written again with the latest value, the value a
   year before when the page has it, and what it counts.
3. **The five or six companies that matter most.** Each one's own news page and filings for the last 90 days. A regulator's or a
   court's closing counts as an event.
4. **The year's deals, contracts, rounds and closures the store lacks**, 22 December 2025 to today. The larger ones first. A
   company a principal would name in the first minute and the store does not hold is written whole.
5. **What one unit earns and costs.** The report must show the economics of the niche for one unit (a pound, a gallon, a megawatt,
   a barrel, a project) and its size. Which prices, costs, fees, margins, volumes, returns or capacities does that sum need, and
   which does the store lack? The filings the store already cites often hold them a page further on. Write each as an event with
   its day (or as part of a company's role), with what it counts and what it leaves out.
6. **What a cited page says beside the fact that was taken from it.** Open again the pages behind the first-rank events: a term, a
   price, a buyer, a partner, a total, a condition the store's passage leaves out. A report that says "not given" of a thing its
   own cited page gives lost a point in every reading so far.
7. **The law and the courts.** For each rule, notice, credit or order the store leans on: was it vacated, stayed, replaced or taken up again? One search
   each, by its own number. Of each law, order or rule cited, read the list of its sections, and open every one whose title touches the niche: the law of
   3 December 2026 was in the store by two sections, and two more in the same text, on the queues themselves, cost a report its third reading. Then one search for the laws signed in the last 90 days that touch the niche. (On 22 December a court had struck down the
   tax notice one report leaned on, and a law of three weeks before had changed the timetable of another: both readers of each saw it.)
8. **The young companies.** Two or three searches in the niche's own words with "raises", "Series A", "Series B" and the year: every private company
   whose business is this niche and that raised in the last eighteen months, with its own release or its investor's. One missing name can undo a first-page
   finding ("only two companies say that surplus power is their feed"). A round only the press prices is listed in your note with the paper's name.

At most about 35 web searches (the allowance is shared; when it is refused, go to the pages directly). About 60 minutes. Quality
before number: 15 to 40 cells that change what a principal would read are better than a hundred that do not.

## What you write

- The fill, at the path your task names. Check it with `fill.py check` until it says clean.
- Beside it, at the path your task names, a note of at most 40 lines: what each of the eight searches found; what was looked for
  and not found, with where; what only the press tells (with the address; it is not used); which events, by date and first
  words, are now the niche's five to eight key figures.

Change no other file. No commit, no push. Never rm with a wildcard. Scratch files in a folder of your own named after the key
under `runs/`. Never start Python on an empty here-document: put a script in a file and run the file. Run nothing in the
background that outlives you. Use they and them for a person whose pronouns the page does not state. No em dash.

Reply in at most fifteen lines: cells and events written, the three finds that matter most, what no primary page gives.
