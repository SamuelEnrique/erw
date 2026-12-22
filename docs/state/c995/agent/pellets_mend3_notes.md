# Third mend of the pellets report: note

Report: `pellets_agent4.md`, 7,475 words before the references, 98 sources (94 pages, 4 tables). Searches answered: 21, none refused. Check: `runs/c995/agent/pellets4_check.out` (11 flags, all words inside titles or "NWE"/"RWE").

## Half one: claims of the last version that a later page changed
| Claim as it stood | Page opened | What changed |
|---|---|---|
| Lynemouth and Tees: "burn not found" | Elexon B1610 (S110); UK customs by port (S109) | metered output by station for 2025 and January to November 2026; tonnes landed at Tyne and Middlesbrough by origin |
| Lynemouth and Tees lose "under 0.1 Mt" | S110, S23 | Lynemouth ran at 71% in 2025; the cap is 62% lower: about 0.8 Mt less from all origins, at least 0.35 Mt of US pellets |
| Tees takes about 1 Mt a year | S109 | 0.72 Mt landed in 2025, all but 0.2 thousand t American |
| Contract average 25% above the spot netback | HMRC method (S112), Federal Reserve H.10 (S111) | EIA's average sits with delivered values, not port values; spot is now set against customs averages of the same basis, in USD |
| "The pages hold no exchange rate" | S111 | every pellet price in USD |
| UK use of 9.95 Mt "quoted by the trade press" | USDA UK2026-0017 itself (S108) | cited direct; it also gives the 2023 trough and "maximize output ahead of" March 2027 |
| TTEP: "no sum of money" | EPH, 17 November 2025 (S118) | enterprise value EUR 10.6 billion |
| Enviva's credit terms have no price | commitment letter, 30 August 2024 (S113) | USD 750 m + 250 m, SOFR + 5.5 to 9 points, due December 2029 |
| Forisk's 9.0 Mt "potentially affected" read as a count | S28 again | it is close to 67% of 14 Mt; no mill named; the report now lists the 30 mills |

## The two newest verdicts' faults (R5 = solo5, R6 = solo6)
| Fault | Outcome |
|---|---|
| R5-1 contract average against the wrong spot measure; R5-7 no exchange rate | mended (section 3, finding 5) |
| R5-2 UK share starts in a trough year; R6-3 why the share rose | mended (finding 2, series 1, section 5) |
| R5-3, R6-5 forward step as present fact with a cause | mended: "as they stood on 1 July", "consistent with", Baltic step, no seasonal step in January |
| R5-4 "debt was priced twice" | mended (finding 7, section 7) |
| R5-5, R6-9 Drax's Canadian supply; Defra 23 June; NORDEN | mended |
| R5-6, R6-4 Enviva on a 2018 list, the 34% | mended in part: re-based to 1.45 Mt (26%), outcomes found stated; the book past April 2027 not found |
| R5-8 USD 175 cost; R5-9, R6-7 profit share's upper tier; R5-10 reading 1 | mended |
| R5-11, R6-11 TTEP value, bond rating | TTEP mended; rating stays: only the copy S104 is open and gives none |
| R5-12, R6-12 texture | mended: round figures on page one, titles of 40 references, Mitsubishi's index page dropped, Highland's two ceilings explained. Stays: the bond copy. Not settled: Drax's GBP 548 million figure, read on no page |
| R6-1 producers' target, monthly averages, 2027 forward up 8.5% | mended |
| R6-2 Lynemouth and Tees as unchanged; R6-6 Epes; R6-8 two solar figures; R6-10 the 5.4 Mt | mended (the 5.4 Mt sentence is cut) |
19 faults named: 16 mended, 3 in part.

## Pages added
S108 USDA report; S109 UK customs by port (api.uktradeinfo.com, no robots file); S110 Elexon (robots read, empty); S111 Federal Reserve; S112 HMRC method; S113 Enviva commitment letter (sec.gov/Archives); S114 Dry Bulk; S115, S116 Argus news; S117 Biomass Magazine; S118 EPH; S119 Drax 2020; S120 Enviva ports. Passages: `runs/c995/agent/pellets4_half1.txt`. Dropped: S13, S17, S18, S52, S74, S76, S77, S102, S107.
S109 and S110 were fetched by scripts of this pass (`pellets4_ukports.py`, `pellets4_elexon.py`) under a generic client name, 1.5 s apart.

## Not opened
norden.com, theguardian.com, portoftyne.co.uk, bdaily.co.uk (robots name ClaudeBot); efts.sec.gov, engx.theiet.org, lowcarboncontracts.uk (robots unreadable, 403); businesswire.com (timeout); Argus's April sample (redirect loop); api.census.gov (robots address rejected, not queried).
Not given: Enviva's output, revenue, drawn debt, rating and contracts past April 2027; a spot price after 1 July 2026; a mill's cash cost; Lynemouth's tonnes by origin other than as a reckoning.
