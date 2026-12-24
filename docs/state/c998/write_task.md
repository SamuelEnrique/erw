# The writer's task beside `agent/aipower/write1.md` (chain 998)

You write an investment thesis for a paying reader: super polished, very valuable for a venture investor, and true to the last word. Read, in this order:

1. `docs/state/c998/agent/aipower/write1.md` and what it names: `warehouse/thesis/course/writer.md` (its hard rule, its faults of reasoning, the figures file, the check) and the store `store1.md`, whole.
2. `docs/state/c998/thesis_brief.md`: the eleven parts, in place of `writer.md`'s list of sections, the form, the length. Where the two differ, `thesis_brief.md` rules on parts, headings, form and length; `writer.md` on facts.
3. `docs/state/c998/agent/aipower/startups1.md` (36 startups, each fact with its source id) and `funders1.md` (the investors, pair by pair). Their ids are in `sources1.json` with the store's.
4. `docs/state/c998/tables_note.md` (the ERW's tables), `docs/state/c998/charts/*.csv` (three data files made from them), and `docs/state/c998/press_notes.md`: what only the press tells (one plain sentence each where it bears
   on a thing you tell, no figure), and the second readers' cautions on figures that stand.

What this thesis can say that nobody else can, if the store bears it. Test each before you write it:

- Texas in public counts: what has been cleared, what draws, what waits for the study due in October 2027, and how few of those that wait bring their own generation.
- The wait: Berkeley Lab's medians for a power plant, beside the waits that utilities state on the record for a load (`large_load_public`, one by one), beside the days and months of sites that built their own.
- What a megawatt costs, by what the price buys (machine, plant, plant with pipelines, with batteries), and what a megawatt of datacenter earns its landlord in a year: the sum of months that pays for a plant, both ways, with its cautions.
- Announced, contracted, being built, running: the same firms' megawatts in four columns that are never added together.
- Two public dates for the largest fuel cell plant in the country that do not agree.
- Who is in more than one of these companies, from the rounds' own pages.
- What would show each belief wrong, with the date on which it will be known.

The startups: tables by part of the niche, one row a company, the seven facts in the columns, each cell short; then the two or three sentences that set the group against each other. Every startup of `startups1.md` with four facts or
more has its row; "Where it stands" (running, ordered, planned) may be an eighth column when the store bears it. Order them by name inside a group: no ranking.

Each of the three to five trends says under its table which file or table a designer draws it from. Write one CSV for each visual that the three files do not cover, in `docs/state/c998/charts/`, named `aipower_2026_<word>.csv`, with `#`
lines at its head (what it is, the sources' ids and addresses, the day) and tidy rows, by a script of your own at `docs/state/c998/thesis_charts.py`; figures as in the report.

Then the title. It carries the niche's finding in one sentence that a partner could repeat or dispute, and no word about batteries.

Before you finish: `export THESIS_COURSE_WORDS=7000,10500`, the check says clean; read the first page against its sections once more; read the whole aloud in your head for a sentence no person would write. A partner should want to
steal a line from every page. Write only the files `write1.md` names, the CSVs and their script. No commit, no push. Reply in at most fifteen lines: the title, the words, the sources, the five findings in one line each, what the store lacked.
