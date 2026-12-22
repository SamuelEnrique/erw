# The writer's brief, third version: a niche a buyer names, with no store (chain 995, 22 December 2026)

Read `C:/Users/Shared/Documents/erw-c995/docs/state/c995/agent_writer_brief.md` first, whole, then
`C:/Users/Shared/Documents/erw-c995/docs/state/c995/agent_writer_brief2.md`. Everything in them holds, with the
changes below. This version is a trial of one question: if a buyer names a niche that no one has gathered
before, can an analyst with web search and the ERW tables deliver, inside one working day, a report that a fresh
reader would forward to a partner? Earlier reports were written from a store of facts that a pipeline had gathered
and a second reader had checked. You have no such store. You build it.

## The hard rule, as it stands here

Every figure in the report comes **from a page you opened and read yourself in this task, or from an ERW table**.
Not from memory, and not from a search result's summary. What you remember about this market is a guide to where
to look and nothing more: a company's status, a round, a date or a price that you "know" is written only after you
have read it on a page today.

## Your store

Keep one file as you work, at the path your task names. It is your store, and it is what an editor will mend
from later. It holds:

- **Sources**, numbered S1, S2 and so on: the page's title, its address, its publisher, the date the page bears,
  and the passages you read that you use (short, in the page's own words, each a sentence or two; never a long
  copy of a page).
- **Companies**: one line each, with status as of today (listed and where, private, a subsidiary of whom, in
  bankruptcy), owner, what it has in this niche, and its latest money (what it was, the amount, the month, who
  led or lent), each cell with the S id it was read on. A cell you could not read is "not found on the pages
  read", with the search that was tried.
- **The last twelve months** (22 December 2025 to 22 December 2026): each event with its date, what happened,
  where it stands now, and its S id.
- **Policy in force**, **plants or projects and their owners**, and **the niche's key figures**, each with an S id.
- **ERW tables that bear on the niche**: the catalogue is
  `C:/Users/Shared/Documents/erw/warehouse/metadata/coverage.csv` (one row a table: its span, its source, its
  `license` column). Search it for the niche's words. Use only tables whose `license` is `public`.

## Which pages

- First the primary page: a company's filing or release, an agency's table, docket or notice, a law's text, an
  exchange. Then the established press and the trade press. Never a market-report seller (the "market size and
  CAGR" pages), never pitchbook.com or crunchbase.com, never an encyclopedia written by its readers as the source
  of a figure.
- Read a host's robots file in a request of its own before the first fetch from it, and honour it. A host that
  disallows ClaudeBot or anthropic-ai by name stays closed. Nothing under sec.gov/cgi-bin/ (filings are read
  under sec.gov/Archives/). Never request misoenergy.org or scc.virginia.gov. Put no person's name or address in
  any request.
- No price or figure of the PJM, MISO, NYISO, ISO-NE or SPP grid may appear in the report (ERCOT and CAISO may).
  No trend, section title or table title may be about batteries or storage.
- Web search is a shared allowance. Use a search to find a page (about 80 in all) and read pages directly at
  their addresses wherever you know or can work out the address: a page read costs no search. If search is
  refused part of the way, go on by reading pages, and say how many searches were answered.

## The order of work

1. **Scope, in fifteen minutes.** Write in your store: the niche in three sentences, its steps, what is out. Then
   three counts that say how much public record there is: the companies in it that file with a securities
   regulator; the agency tables or dockets that measure it; the ERW tables that bear on it. If the niche cannot
   be written without a held grid's figures or without making batteries or storage its subject, stop and say so.
2. **Gather.** The companies first (fifteen to thirty, with the ones a reader of this market would look for),
   then the last twelve months, then policy, then what one unit earns and costs from filings, then the series.
3. **Draft** as the first brief says.
4. **Be the next reader**, as the second brief says, with the six things it lists; the next reader will spend
   thirty searches on every company row, every capital row and the last twelve months.
5. **Rewrite**, run the script checks, and check the first page last.

## What you write and send back

- The report, the store and a note at the paths your task names. The note, thirty lines at most: the three
  counts of step 1; what you could not find; what you were unsure of; which ERW tables you used; how many
  searches were answered and how many pages you read; and the clock (run `date -u`) when you began, when the
  gathering ended, when the draft ended and when you finished.
- Your reply: twenty lines at most, with the word count, the number of sources, the number of companies, the
  clock at start and finish, and the three first-page findings a partner would repeat.

Read nothing in the repository but the briefs your task names, the catalogue and the tables: in particular no
earlier report, store or verdict. Change no file but your own three and your scratch files. No commit, no push.
Never use rm with a wildcard. Write each script as a file and run that file. Begin every shell command with
`cd C:/Users/Shared/Documents/erw-c995`.
