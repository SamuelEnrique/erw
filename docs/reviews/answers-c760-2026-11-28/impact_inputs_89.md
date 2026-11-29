# Five-tools data request 89: three of `/impact`'s plant inputs (session 11200, chain 760, 28 November 2026)

Asked by the changed-since-audit review of 28 November (`docs/reviews/changed-since-audit-2026-11-28.md`, request 7). Read
on the data machine; no model was called. The figures below are quoted from the files named; nothing is estimated.

## 1. JEDI's fuel in its operating effects

Read in the two workbooks the ERW holds, `warehouse/raw/nlr_jedi/`, sheet `ProjectData`, at each workbook's saved
project (openpyxl, cached values). The operating cost table's columns are Cost, Cost, Percent of, Local Share (row 64 of
the biopower workbook, row 58 of the coal one).

| Workbook | Row | Line | Annual cost | Per MWh | Share of operating cost | Local Share |
|---|---|---|---|---|---|---|
| `01d-jedi-biopower-model-rel-b12-23-16.xlsm` | 88 | Feedstock Cost | USD 11,933,066.67 | 34.06 | 0.757 | 1 |
| `01d-jedi-coal-model-rel-c12-23-16.xlsm` | 71 | Fuel Cost | USD 60,280,433.28 | 13.49 | 0.666 | 0 |

The biopower feedstock (corn stover, 324,444 dry tons a year at USD 36.78 a dry ton, rows 23 to 26) is counted as wholly
local, so its purchases are inside JEDI's operating supply-chain jobs, earnings and output: that is the 1.37 to 1.73
supply-chain jobs a MW the review saw. The coal is counted as wholly outside the state, so its purchases add nothing to
the local effects. The page's "not modelled" holds for coal and for taxes; for biopower's jobs it does not: a words fix
for the desk (the hover could say the feedstock's local purchases are in JEDI's operating jobs at JEDI's default local
share of 100 percent, and the taxes on the feedstock are not modelled). No figure changes.

## 2. The trough's cost and sales tax

NREL/TP-550-47605 (Turchi, July 2010), fetched once from `docs.nlr.gov/docs/fy10osti/47605.pdf` (www.nlr.gov's robots
file allows every path; docs.nlr.gov serves no robots file of its own; the lab's data notice is in
`warehouse/metadata/license_verdicts.csv`; 7,443,794 bytes, kept in `runs/c760/nlr/`, not committed):

- The executive summary's figure, "Total installed capital cost for the 103MWe net reference plant with 6.3 hours of
  thermal storage in Daggett is $1.016 Billion ($9,861/kW net)", is WorleyParsons' estimate on an EPCM basis: its
  appendix table ends "TOTAL ESTIMATE - EPCM BASIS $1,015,661,000 ... $9,861 per KW", and its line "09 %DC's Sales Tax
  Applies" is blank.
- Section 2: "WorleyParsons did not include sales tax in their analysis. These categories are accounted for in SAM under
  Indirect Capital Costs". SAM's own installed cost in Table 3 (USD 8,950 a kWe for the wet-cooled design) is a different
  figure, with a 7.75 percent sales tax among its indirect costs.

So USD 9,861 a kW excludes sales tax, and the page's trough sales tax (Arizona USD 89.3 million over construction) is not
counted twice. The `TROUGH.capex` hover ("Excludes owner's costs, sales tax and financing") is right; the method note
quotes the report on owner's costs only and could add the sales tax sentence.

## 3. The 2025 coal fleet

`coal_2025.csv` and `coal_2025.py` beside this file: EIA-860M's operating and retired inventories as on this machine
(vintage 2026-10), coal by energy source (BIT, SUB, LIG, RC, ANT, WC, SGC); a generator counts in a month when it began
operating by then and, if retired, retired after it. January 2025 184,774.0 MW; December 182,158.0 MW; the mean of the
twelve months 183,651.2 MW. With EIA-923's 2025 coal net generation as the review quotes it (734,928,492 MWh) the fleet's
2025 capacity factor is 0.457 (734,928,492 / (183,651.2 x 8,760)), inside the review's bracket of 0.455 to 0.461. Taking
it in place of JEDI's 0.85 is Samuel's ruling (the review's finding 5, default left as it is).
