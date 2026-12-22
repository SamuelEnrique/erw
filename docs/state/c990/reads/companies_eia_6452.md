# A fresh reader on `/companies/eia-6452` (chain 990, 22 December 2026)

A subagent's own words, from four pictures of the local build and the page's text. Not checked: a reader can misread.

**First impression (first screen only):** a company profile of Florida Power & Light (NextEra) for analysts or developers, with 40,818 MW operating, 969 MW planned, 4 reactors and a fuel mix. The subtitle and "Match 0.90" read like database internals.

1. **Thirty seconds:** it is one utility's power plants, taken from EIA and NRC filings. I can scan capacity, open the underlying rows, or download CSV, Python or Stata.
2. **Take-away:** 40,818 MW operating, 65.9% gas. I would mostly trust it, since the fuel rows add to the total and sources are listed, but no data month shows beside the figure.
3. **Lost the thread:** "Owned share 1,148 MW" (a share of what, and is it inside the 40,818?), "Match 0.90" and "Seen 1958-11-01 to 2027-10-01 (planned)".
4. **Unfinished or broken:** the phone chart stops at "199…". "Reactors 4" sits alone on a second row of tiles. "Its names" repeats the same name seven times, so it looks like a debug dump.
5. **Machine or insider wording:** "utility, gas, in FL, TX, CA, GA. 475 public rows of 7 tables name it." Also "EIA utility id", "name of an EIA company", "company_directory, company_aliases, company_links…" and "docs/methods/companies.md". The lowercase "utility", "gas" and "solar" look like raw values.
6. **Phone:** the chart is cut at the 1990s, hiding 2000 onward (the biggest builds and all the planned bars) unless you guess to scroll sideways. The chart's "MW / Operating / Planned" labels are tiny. The long "This company" box pushes the headline number off the first screen.
7. **Stay or send:** yes for me, briefly, and I would send it to a developer or reporter who wants FPL's fleet and a download. The clean totals and fuel table are the reason.
8. **Biggest single change:** replace the subtitle with a plain sentence such as "Florida utility owned by NextEra: 40,818 MW operating, mostly gas; 969 MW planned (as of [data month])."
