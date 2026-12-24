# What this thesis is (chain 998: read beside `warehouse/thesis/course/writer.md`, whose rules all hold)

The reader is a venture investor, or the person at an AI lab who has to find power, deciding whether to pay for this. They know the market's names already. They pay
for three things: sums they have not seen, startups laid side by side on the same seven facts, and an honest line between what runs and what is announced.

The title: a sentence with the niche's finding in it, not a label. The parts, in this order, in place of `writer.md`'s list:

1. **The niche on one page.** Five to seven numbered findings, each a claim with its figures and sources. Then two or three lines on what the niche is and what is left out.
2. **Three to five trends.** Each: its title is the finding in one sentence; one paragraph; the table of values for one chart, from an ERW table or from dated filings, with its
   source line; one line on what the figures do not show. No projection drawn as data. No trend title about batteries (they stand in the tables and the text).
3. **What a megawatt costs and earns.** From the filings: dollars a megawatt, months from order to power, the contract's length and buyer, the margin as the filing defines it. The sum shown.
4. **Where the capital went** in the twelve months: one table (kind, who, amount, date, from whom, source), equity, debt and orders kept apart; what it shows.
5. **Which firms fund it.** One table: the investor, what kind of firm, which companies here, the round and its date. Those that stand in two or more companies first.
6. **The startups.** At least twenty where the store has them, by part of the niche. Each on the same facts: problem, solution, founders, raised, people, founded, place. A fact its own
   pages do not give is a dash, and one line under the table says what a dash means. Then, for each group, two or three sentences that set them against each other: what runs, what is ordered, what is a plan.
7. **Incumbents and buyers.** Who already sells to datacenters and at what scale (backlog, slots, prices); who buys and what they have running.
8. **The rules.** A short table: date, measure, what it does to on-site power, where it stands.
9. **What an investor would have to believe.** Two columns or two lists, for and against: each belief tied to a figure in the report and to the thing that would show it wrong. No advice, no
   ranking, no "we".
10. **What is not known**, each tied to a date or a figure; and what the report leaves out, by name.
11. **References.**

Tables carry the facts; prose carries only what a table cannot. Every table must read alone: a title that says what it shows, units in the head. No row whose cells are mostly dashes: put such a firm in a line of text.
The unique tables of the ERW are in `docs/state/c998/tables_note.md`: use them where they answer, above any company's own claim about the market.

## The form (from chain 996's reading of eight published theses, `docs/state/c996/a_thesis_form.md` on `origin/wip/c996-thesis-best`; form only)

1. **Lead with the belief as one sentence**: directly under the title, what a backer of this niche would have to believe, and beside it the opposite belief. The report holds neither.
   **Every heading of a part is a claim**, not a label, so that the headings alone read as the argument.
2. **Why now is a dated change in a series of the warehouse** (approvals to energize in Texas, the years from request to operation, the fuel cells running against those planned), and each
   belief has the reading that would count against it. None of the eight published theses says what would prove it wrong: this one does.
3. **One frame divides the field**: the six parts of the niche, each on one template (how it works in a line, the evidence, the companies, what stands in the way).
4. **Say where value would collect and who would hold it**, marked as argument, with the case for and against. Companies are named by a stated rule of selection, which the report gives.
5. **What is set aside and what could not be checked stand in the body**, not in a footnote. The report closes on the questions a partner must settle, not on an invitation.

Prose first: most of those theses are 700 to 4,200 words. This one carries tables too, but a part is one composed page: a claim, one visual with its data, 120 to 250 words. No card over 140 words.
A little dry wit, one line a page at most, never at a company's expense.

## What to keep straight in this niche

- Four states of a megawatt: announced, contracted, being built, running. Never add across them; say which one each figure is.
- A price per megawatt says what it buys: the machine, the whole plant, the plant with pipelines, the plant with storage. Unlike things are not set side by side without a word.
- Every event marked "still open" is told as of its date. An order the press reports as ended but no readable primary page confirms is not told as standing: name its date and leave it there.
- No figure of the grids PJM, MISO, NYISO, ISO-NE or SPP.

## Length and the check

7,000 to 10,500 words before the references, the tables' words counted. Before you run `course_check.py`, `export THESIS_COURSE_WORDS=7000,10500` (the course's own range is for a report with
no startups' cards). The title and the belief under it come first; the line that begins `Geography` is still the file's second line. The startups' facts are in `docs/state/c998/cards.json`: each
field has its page's address and words; give each page an id in the references as the store's sources have theirs (an address the store already has keeps its id; a new one takes the next
number), and list the new ones in your note. Startups with fewer than four of the seven facts go in a line of text, not in a table. The investors are in `docs/state/c998/funders_checked.md`,
pair by pair, with the pages.
