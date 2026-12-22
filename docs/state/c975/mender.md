# Brief for a mender (chain 975, Part C, after two readers judged a report)

Two fresh readers judged one report of the tool. What was wrong or missing in the checked store is mended in the store, from
pages, never by a hand on the report. Work in `C:\Users\Shared\Documents\erw-c975`. Read `docs/state/c975/fill_instructions.md`
first: its rules for a cell hold here whole (primary pages only: a company's own releases and filings, its investors' own
pages, a regulator, an operator; the passage copied word for word; "not found" stays empty and listed; nothing from
pitchbook.com, crunchbase.com or a paid source; never misoenergy.org or scc.virginia.gov; robots honoured by `read_page.py`).

1. Read both verdicts, `docs/state/c975/verdicts/KEY_tN_a.md` and `_b.md`, and the niche's lists in
   `warehouse/thesis/lists/store/companies/KEY.json` and `events/KEY.json`.
2. For each fault that lies in a cell (a role, a status, an owner, a round, an event, its present state), find the primary page
   and write the cell anew. The verdicts often name the page. A fact only the press tells (a round no company, investor or
   filing has published) is not written: list it under "press_only" with the press page's address, for the owner to decide.
3. For each thing the readers miss (an event of 21 December 2025 to 21 December 2026, a company, a law), write it when a
   primary page tells it and an investor in this niche would want it. A company that went public in the span gives an event
   and its offering; its private rounds of the span are events too. A figure superseded since (an outlook, a schedule) gets its
   present state. An event the readers call padding may be given rank 3, with the reason: write it again whole with its rank.
4. The numbers a reader needs to judge the niche (a market price beside a contract price, a cost, a capacity, a contract's
   size and term) are events or part of a role when a primary page states them with a date.
5. Write in plain whole sentences a reader can use, with no word about the page or the reading ("the page gives no", "named on
   the form"). No sentence of advice; nothing that picks a winner. No figure of PJM, MISO, NYISO, ISO-NE or SPP.

Write `docs/state/c975/fill/KEY_vN.json` (N the try the verdicts judged), in the same form as the earlier fills, and check it with
`fill.py check` until it is clean. Then reply in at most ten lines: how many cells and events, what is not found, what is
press only, and which faults of the verdicts are not the store's (the writing, a chart, a rule of the assembly).

Go straight to pages: the shared web search allowance is probably spent. Scratch files in a folder of your own. Change no code and
no other file; no commit, no push; never rm with a wildcard.

## Added at 23:36 on 21 December, from the first ten verdicts

- **The larger fact on the same page.** Seven of ten readers found, on a page the report itself cites, a fact that outweighs the
  one taken: the exemptions beside a charge, the largest claim beside a small one, the loads already running inside a total, a
  passed retest beside two failures. For every page behind a rank 1 event and every page the verdicts name, read on past the
  passage. When the page qualifies, exceeds or reverses the cell, write the cell again with it.
- A total states what it counts when a reader could take it for something else.
- A subsidiary or a project company that did raise money from outside in the span has that as its round, not "no round
  applies".
- A deal's amount is its whole price. The part paid in cash is said beside it.

## Added at 00:06 on 22 December: the key figures

The report now prints, under Timing and from the store itself, the niche's key figures: the 5 to 8 checked events that size its
market (the price today, the volume, the capacity at work and being built, a cost, how much is used, what sets the price). They
are named in `warehouse/thesis/lists/store/figures.json`. When the readers miss a market number, or a figure in the store is
not the latest its page gives, write it as an event with its day, the latest value, the one a year before when the page has it,
and what it counts, in one or two sentences. In your reply name the events, old and new, that should be the niche's key
figures, in the order an investor would read them.

Never start Python on an empty here-document (`python - <<E` with nothing in it): it does not end, and holds a processor. Put a script
in a file of your own and run that with `$PY`.

A figure you work out from the page's own (a sum, a share, a price for each unit) goes in the cell with the word "(computed)" beside it
and with `"computed": [{"figure": "37", "how": "5872 / 158.2"}]` in the cell: every number of `how` stands in `said` (or is a power of ten, or the 8760 hours of a year), only + - * / and
brackets, and `fill.py check` does the sum again. Figures are written in digits, never in words to pass the check.
