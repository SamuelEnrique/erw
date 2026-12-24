# Directions for version 2 of the geothermal thesis (chain 996, 24 December 2026, the orchestrator)

Three investors read version 1, each alone, and each scored it 5.5 of 10 with "yes, I would pay, if". All three
reworked the sums and every sum stood; all three praised pages 6, 13, 14, 15 and 16 and the habit of saying what
could not be checked. Keep those. What follows is what the three verdicts have in common, turned into the work of
version 2. The editor's brief (`editor_brief.md`) and the writer's brief (`writer_brief.md`) hold; where this file
differs from them, this file governs. Read the three verdicts whole first: this file is a plan, not a summary that
replaces them.

## 1. What is new in hand since version 1

- `store/startups_checked.md` and `.json`, built again: the 29 companies with the rounds a fifth gatherer found
  on open primary pages, and the companies a sixth gatherer added. Use these files, not version 1's cards, as the
  ground for every card and every round. Its last parts list what was dropped and why (the "looked at and left
  out" list) and what needs permission.
- `store/facts_checked.md`: facts from Fervo Energy's four SEC filings (ids F...) and from agencies', laboratories'
  and companies' own pages (ids H...), each marked right by a second reader. Cite a fact of this file by a new
  source id for its page (continue the S numbers after the last one of the store; one id a page), and list in
  `thesis/v2_added.md` only what you add from pages you open yourself.
- `store/reported_checked.md`: what the press reported (ids P...), each row read on the paper's own page and marked
  right by a second reader. See part 3 below for the one place these may appear.
- `thesis/v1_added_marks.md`: the second reader's marks of version 1's added facts. Mend the four not marked right:
  the reverse split "was effected on 14 May 2026 in connection with the offering" (not "before the listing");
  Centaurus exercised its warrant in full on 28 April 2026 and holds none; the offering was completed on 14 May
  2026 at USD 27.00 under a prospectus dated 12 May 2026 (say priced, first traded and completed each with its own
  day, from the facts file); and the two closes of Fervo's stock stand on a data vendor's page that shows only 14
  October to 23 December 2026, so USD 7.79 is "the lowest close of the period that page shows", never "since the
  listing", and the page is named as a data vendor's.

**A row a second reader did not mark right.** The checked files list such rows at their end, with what the second
reader read on the page. A refused row may come back in one way only: stated in the second reader's own words of
what the page says, and listed in `thesis/v2_added.md` with its page, so that a fresh second reader marks the
sentence as you print it. This matters for one fact above all: the Form D of Quaise Energy, Inc. (rows X1 and X2
were refused for the issuer's name alone, which the filing gives as "Quaise Energy, Inc."; both second readers
found every date and sum on the filings: first sale 30 June 2026; USD 133,791,666 sold of USD 144,065,031 offered
at the notice signed 14 July 2026; USD 179,265,022 sold of USD 180,065,017 offered at the amendment signed 2
September 2026; equity; no series and no investor named). It is the largest venture round of 2026 outside Fervo
and it belongs in the first tier as a Form D offering, with the store's Nabors investment of USD 35 million
shown as part of the same raise only if a page read says so. The same holds for the store's refused cells (the
part "Cells a second reader refused" of `store/startups_checked.md`).

**Things the gatherers found that change what version 1 says.** Fervo's quarterly report says there are no material
legal proceedings, while version 1 cites a securities suit [S17]: read S17's passage in the market store again and
date both statements. The agency's page on the federal loan, as a gatherer read it today, gives USD 4.3 billion in title and text and no
"4.8"; version 1 prints "up to USD 4.8 billion" from S1 and S2. Read both passages in the market store again and
give each figure with the page that bears it; if only the press explains the difference (principal plus
capitalised interest), say that the press does, without building on it, and use in every sum the figure a primary
page bears.
The prospectus itemises the "USD 320.0 million" of project money as USD 320.6 million (USD 175.0 million of
project equity and USD 145.6 million of debt since repaid). Federal monthly output data in the warehouse (EIA-923)
end in December 2025, before Cape Station's first block started (September 2026), so no measured output can be
shown yet: say so, with the month the first data are due if a page gives it. The generator table (T4) gives the
block 43 MW of nameplate.

## 2. The faults all three named, and what version 2 does

**a. The rounds file cannot be quoted.** Rebuild `charts/geothermal_2026_rounds_class.csv` from the new store, then
pages 2, 7, 8 and 9 from it. Every round on a page open to us is in it, among them the ones version 1 missed
(Quidnet's Series B of 2020, Eavor's round of 2023 as a row with no USD sum, Fervo's Series A to C, Darcy's Series
B, GA Drilling's USD 44.1 million). A round whose page gives a sum and no date is counted in the all-years total
and shown in a row "undated on its page", never placed in a year. Define each of the seven classes in one line, and
class a cheque from Nabors by one rule everywhere. Any headline that follows only from how rounds are classed
("the toolmakers under a hundredth") goes or is reworded so that it survives the reclassing.

**b. The investors' table is inconsistent.** One rule, stated once and applied to every name: an investor counts
for a company when (1) a round's page names it, or (2) its own portfolio page lists the company; the table marks
which. Then Underground Ventures counts (three of the 29 on its page), Breakthrough Energy Ventures counts wherever
a page names it, and the Department of Energy's count agrees with the cards (the readers counted at least seven
more than the table's six). Helmerich & Payne and Nabors are described in their own words from the facts file, with
no hedge. The page's headline is rewritten from the rebuilt table.

**c. The map is not yet a map a client can use.** One scope rule, the same on page 1 and page 2 (version 1 says
"no natural reservoir" on page 1 and "a new way to find" on page 2, and counts Zanskar's hydrothermal megawatts in
the niche's contracts without a word). A count and a USD sum in every box. A segment by year matrix as a data file
and a small table. A list of the companies looked at and left out, one line each, from the store's dropped lists.
Buyers on the map agree with the buyers in the contracts table.

**d. The argument stops short of what the figures in hand allow.** Within the house rule (no advice, no forecast of
our own; every worked figure marked and shown in the appendix), do the sums a partner would do:
- the value of Fervo after each round, from the share counts and prices of its filings, if the facts file gives the
  counts (say what the sum leaves out: options, warrants, the split);
- page 14 as a unit model: for one kilowatt at USD 7,000 and at USD 5,500, revenue at the floor price of page 13,
  the modelled operating cost, the tax credit as the law's page gives it, and what is left before debt, as a yield
  on cost under stated assumptions, each assumption cited; nameplate against net megawatts remarked;
- the earlier contracts priced by the same sum as Google's, where both inputs are cited;
- Fervo's capital stack in one table (corporate equity by series, project preferred, the facility drawn and
  undrawn, the offering, the federal loan and what it would fund per kilowatt);
- the Coso sale on its whole consideration, not the base price alone; and a small table of exits and purchases by
  kind (a listing, a technology sale, a sale of old plants), so that "one exit" is said exactly;
- Google as buyer in two contracts, and whatever a primary page says of it as a shareholder, joined in one place.

**e. A seed investor finds no page that is theirs.** Add one page, "The first check": the companies from pre-seed to
Series A in one table (what it sells, to whom, last round with size, date and lead, grants as a share of the money
on open pages, the date of its status line); the market a supplier sells into, in wells and dollars a well, from
the facts file (wells per megawatt, cost per well, the split of cost), with the sum from megawatts under contract to
wells shown; and a second chain of beliefs, the supplier's, beside the developer's on the beliefs page, each with
its evidence both ways and the dated fact that would settle it. A drilling contractor on the cap table as customer,
investor and likely buyer is argued both ways.

**f. The cards are half the document and half of them list absences.** Put one table of every company in the body
(segment, stage, founded, place, last round with size, date and lead, total on open pages, megawatts contracted or
furthest project, the date of the status line). Keep full cards for the core companies and the new ones that
belong in the core, each with the founders' earlier work where the facts file has it and the date of its status
line printed. The companies at the edge get three lines each and their full record in the data file. At least
twenty full cards. A field no page gives is left off the card, and one line under the cards says how many cards
lack which field.

**g. The pages say "no page gives" where it is the pages read that do not.** Use the published well tests of the
facts file on page 5. Where the thesis says a thing is not given, say "on the pages read", and name the closed
host where that is the cause.

**h. Form.** After page 1, half a page: "By kind of reader: what here is yours" (a seed investor, a growth or
infrastructure investor, someone building a map), three lines each with the pages and the files. Reconcile in one
line the four figures for what Fervo raised (USD 830.3 million, 994.8, 1,022.9, about 1.2 billion). One line on why
a source titled "USD 4.3 billion" is cited for "up to USD 4.8 billion", from the facts file. Mend the slips the
readers list in part 5 of each verdict (the count of "nine numbers", the run-together sentence of page 2, "400 MW"
for 396 MW, the three ids the files cite and the references lack).

**i. The files must load without the markdown.** Add `charts/geothermal_2026_sources_list.csv` (id, publisher,
title, address, date, kind), `charts/geothermal_2026_companies_key.csv` (company, segment, core or edge, country,
state, domain, stage), and `charts/geothermal_2026_rounds_investor.csv` (one row an investor a round, names
normalised, lead marked). Every id in every file resolves in the sources file. The folder keeps its name.

## 3. The press, and the one place it may appear

The house rule holds in the thesis: no figure of the press in any page, table, card, total or data file of the
thesis. Where the press reports a sum, a lead or a later turn that the thesis lacks, the thesis says so in a plain
sentence without the figure and points to the annex.

The annex is a separate file that you write, `thesis/geothermal_thesis_v2_annex_reported.md`, with its data file
`charts/geothermal_2026_rounds_reported.csv`: "As reported in the press, not on the round's own page". One table: the
round, what the thesis's first tier holds (sum, lead, its source id), what a named paper reported (sum, lead,
investors, the paper, its day, a source id of its own series R1, R2, ...), and a line under it giving the venture
totals both ways: the first tier as the thesis prints it, and the first tier with the reported sums put in place
of blanks and floors, by year and for the companies that change rank. It uses only rows of
`store/reported_checked.md`. It opens with three sentences on what it is and is not: the thesis's figures are read
on the round's own page; these are what the press said; a reader who quotes one quotes the paper. Whether the annex
ships is the owner's ruling; the thesis must stand without it.

## 4. Length and order

Up to 13,000 words before the references, the annex apart. Suggested order: the niche on one page; what here is
yours; the map; the trends (contracts ahead of plant, the queue, the wells with their published tests); the one
exit and the public market; the capital of twelve months with Fervo's stack; venture rounds by year and company;
the investors; the first check; where the companies come from; the company table and the cards; incumbents and
exits; buyers and contract terms; the unit model; the beliefs, two chains; what is not known and what could not be
read; references; the appendix of sums. Every page still ends on "For someone deciding" and its sources. Headlines
stay claims with a figure in them, and each must survive its own page's table.

## 5. The voice

The readers called the voice "an auditor's, and a good one" and "someone who reads filings better than anyone I
know and has not sat with a driller". Keep the dryness and the wit; lose the tells of not knowing the field: call a
drilling contractor one (the facts file gives its own words), name the federal test site at Milford beside the two
projects next to it, and never present a gap in our reading as a finding about the niche.
