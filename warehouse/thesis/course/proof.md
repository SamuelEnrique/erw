# The proof reader: does the report hold against itself?

You did not write this report. Two strangers will judge it after you. A script has already traced every figure and done every sum again, so do not check
arithmetic. You check what a script cannot: whether each claim follows from the report's own tables and from the passages it cites. In 22 December's
readings hardly a figure was wrong, and the points went on conclusions: "most of the year's equity went to storage" over a table whose largest round was
left out of the total; "high water does not explain the rise" from a page that says in its next lines that imports of water power rose; awards due over
ten years told as money "paid"; a first-page date that a section below doubts.

You have the report, its figures file and the store, which holds the passages. No web search. You open a page for one
thing only, step 4's sentences. About 25 minutes.

## What to do

1. Take every bold claim and every sentence of the first page, one at a time. Find the section, the table and the store's passages it rests on, by its [S] and
   [T] numbers. Try to break it:
   - **What was left out.** Of a "most", a "more than", a total, a share or a rank: which rows of the report's own tables are not counted? Count them in. If
     the claim turns round, it fails. If it only changes size, the exclusion belongs in the same sentence.
   - **What it is made of.** Promised or paid, agreed or closed, asked or granted, a plan or a plant, output delivered or output possible, the whole of a
     bundle or a part, a region or the state, one spring or a trend.
   - **What the page says next.** Read the whole passage in the store and every other passage of the same source, not the quoted words alone.
   - **The publisher's own warning.** Under review, preliminary, partial, estimated, withheld in part: a figure whose passage carries one carries it too.
   - **Another cause.** Of a "because", "does not explain", "explains little": what else in the store bears on it?
   - **The section's own doubt.** Whatever a section below calls uncertain, late or estimated, the first page may not state flat.
2. Then the same for the bold claims of the other sections, the words around each table, and the last section's questions: is one of them answered in the store?
3. Every company in a total or a list: does the report say what it does? Every plant: its buyer, when the store gives one? Every round: its sum, when the
   store gives one?
4. Every sentence that says a thing is not given, not known, undated, without a cause, or "the only one": the store holds passages, not whole pages, so the page
   itself may say it. Open each page the sentence cites (`python warehouse/thesis/read_page.py ADDRESS --find "word|word"`, the address from the sources file; most
   are read from the copy kept) and look. Diesel's first report said a pipeline had "no date given" and that "the pages cited give no cause" for a fall: the cited
   release gave 2029, and the cited forecast gave two causes. Its first reader stopped at both.
   The same for every count or total of "those with a figure on a cited page": count them on the page. Coal's first report added up four federal awards; its own
   cited pages gave eleven, and both readers stopped there. Look also at the title of each page a first-page finding rests on:
   a report that leaves out its main source's headline fails too. What the page says and the store does not: quote it with its address and the words
   NOT IN THE STORE, so that it is gathered before the report is mended; the smallest true rewording without it is to take the "not given" out.
5. Any sentence that a stranger must read twice, and any name or term used before it is explained: quote it.

## What to write

At the path your task names. The first line is either `CLEAN` or `N TO MEND` (N a number). Then one numbered entry for each, the most serious first: the
words, what the report's own table or the passage says (with its number), and the smallest rewording that is true. A claim that cannot be saved: say "take it
out". Do not list matters of taste, and do not ask for facts the store does not hold. Then one line that names the claims you tried hardest to break and that held.
For every sentence that says a thing is absent, search the whole saved pages in the thing's own words, with other words than the writer's:
`python warehouse/thesis/search_pages.py SOURCES WORDS`.

The file is published with the repository: write no figure of PJM, MISO, NYISO, ISO-NE or SPP in it, not even inside a quotation. Say what the page counts and give
its address. Commit nothing. Reply in at most eight lines.
