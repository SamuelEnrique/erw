# The utilities' own filings on data centers, by grid

Energy Research Warehouse (ERW). Session 30010, 21 December 2026. The block "What the utilities' own filings say" and the
list "Where can a gigawatt go?" on the Datacenters page, by grid, and the file behind them.

Tables: none. The page reads one file, and a reader can download every figure as CSV.

## What it is

No public table says how much data-center load has asked each utility for power, how much has signed, and how much is on.
The utilities' parent companies say it, in their own words, in what they file with the U.S. Securities and Exchange
Commission. Each figure here is one such statement, with a link to its filing.

## What was read

- **Whose filings:** the investor-owned electric utilities' parents that file with the SEC, 52 of them, and the Texas wires
  companies' own reports.
- **Which filings:** quarterly and annual reports, and the earnings and investor slides filed with a Form 8-K, from
  1 January 2022 to early December 2026.
- **Not read:** figures inside pictures, and forms 8-K that list no document but their cover.

## How a figure is taken

- A sentence is read when it gives a figure in MW or GW and speaks of data centers or large loads.
- Generation, transmission capacity, size limits of a tariff and changes from an earlier figure are left out.
- A figure in GW is multiplied by 1,000. Of a range, the upper figure is kept.
- The stage is the filing's own words, put in one of four:

| On the page | What the filing says |
|---|---|
| Asked for | a request, a pipeline, interest, a letter of intent |
| Being studied | a study or engineering is under way |
| Signed | an agreement is signed: for service, for connection, or for its costs. The words under the table say which |
| On now | the load is connected |

## How the page's figures were chosen

- One figure a company and stage, chosen by reading the filing. A rule that took the newest filing's largest figure was
  wrong in 53 of 102 places: it took a small new contract over a large one still in force, or a total over its parts.
- A second reader, who had not seen the first reading, checked each chosen figure against its filing.
- The choice is read again when a new quarter's filings are in. Nothing picks it by rule.

## What to know before using it

- **Never add two figures.** One project can stand in two filings, in two stages or under two companies.
- **The utilities do not count alike.** One counts signed letters, another only contracts for service. So there is no
  ranking across grids.
- **A signature is not a connection.** Few of the signed loads are on.
- **47 of the 926 rows are marked not sure,** and the page says so beside a figure it draws: the filing does not make clear
  what is counted. They are 42 of NorthWestern's, four of AES's and one of NextEra's.
- **Figures of other bodies are left out** (a grid operator's forecast that a utility quotes), and so are loads that are not
  data centers.
- New York's and New England's utilities state no data-center figure in the filings read.

## The file

One row a figure: `id`, `company`, `parent`, `state`, `grid`, `stage`, `mw` (megawatts), `filed` (the filing's date), `form`,
`measure` (the filing's words for what is counted), `not_sure` (why, or empty) and `source_url`. A stage that no words of the
filing give reads "not stated". License: public, under the SEC's website dissemination policy.
