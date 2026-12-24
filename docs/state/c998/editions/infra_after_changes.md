# The mending of `infra.md` after its two strangers (chain 998, session 42116, 24 December 2026)

`1` and `2` are the points of `infra_1.md` and `infra_2.md`. New facts: `fills/p6_infra.json`, ids i61 to i65. All but i61 stand on pages the store holds: i62 is S188, i63 is S59, i64 is S112, i65 is S165. Eight of the 15 web searches were used.

## What is missing

- **1.2, 2.1 The price of power.** Taken in: point 1 and "What the buyer pays". USD 1.03 million a megawatt a year or 85 a kilowatt-month on 200 MW, 0.74 or 61 on half of 556.
- **1.1, 2.2 Williams' slide.** Taken in: "The slide draws the buyout price as a multiple", and the part's heading. The slide has the four multiples as both strangers say [i65]. A yearly EBITDA is refused: a fit of our own gives 1.5 to 2.7 billion a year, because the slide does not say how it counts years, what part of EBITDA is paid out, or which contracts are extended (below).
- **2.3, 1 (wrong) Argo.** Mended under "What the money buys" as an inference, USD 7.5 to 8.5 billion; out of the list of what is not known. Analysts "came out lower" is told by the press, with no figure.
- **1.3 The Texas halt.** Taken in after the table of contracts, from S93 and S94. The order's words are "pause the issuance of permits". Kilby's approval in December and a possible slip of its decision are told by the press; the pages that carry them are closed to the reader, or are blogs.
- **1.4 A price for used turbines.** Taken in without its figure: only search results tell it.
- **1.5 The rents behind 13 to 32 months.** Taken in: part 3, both rents printed.
- **2.4 Return on equity.** Refused. Stateline's rents are not filed, and its loan put on Socrates South's payments mixes a seven-year contract on machines with a ten-year one on plant and pipe; the proof took that sum out before. Solaris' sample is hypothetical. The loan's rate, share and term are in the table.
- **2.5 Other sellers' returns.** Solaris' mid-to-high teens taken in [S38]. Chevron's target left out: search results only.

## What is wrong

- **1 MZX Tech.** Mended: "wholly owned by SpaceX", in SpaceX's own words [i62]. The permit upheld in November is in "The fee also depends on who owes it" [i61]. S567, the appeal, is out.
- **1 Solaris' published return.** Mended. The stranger's 12 to 15 percent is not what we get: the totals spread evenly give 18 if the money is spent on the first day of service, 14 to 17 if over the one or two years before. So "does not follow unless front-loaded" is refused; it depends on when the money is spent.
- **1 Stonebriar's rate.** Mended in the table: 10.25 percent or more while it floats, 9.85 once converted, adjustable once [i63].
- **2 "Undiscounted".** Mended: point 2 and its own paragraph; 69 percent, done again.
- **2 "13 to 32 months".** Mended: point 3 is one sentence; part 3 says that one lease runs 20 years and that the rent is taken whole. On its full 20 years the 13 becomes 12.
- **2 Socrates South's megawatts.** Mended, said once in "What the buyer pays": 200 or half of 556, USD 5.0 or 3.6 million a megawatt, and the pipe.
- **2 The October buyer.** Mended: "an existing customer" [S59]. That this is concentration is left to the reader.
- **2 The Baker Hughes order.** Mended: over 500 MW, at most 1.25 million a megawatt, at most 0.39 for the place [i64].
- **2 "Rent credits but no exit".** Mended in the table: damages, rent credits, self-help, no exit [S134].

## What dragged, and what they called machine-made

- Point 3: one sentence. Jupiter: three sentences with its heading's. The ERCOT paragraph: two; the two Texas orders on datacenters beside a wind plant are out.
- "A fee is worth what its payer is worth", "The rival capital...", "it had yet found no load that fits", "A shorter contract changes the answer", "The kinder clause has limits": all rewritten or out.
- **2 The contract to back, the one to refuse, the price that would change it.** Refused as advice. The text says which filed term protects an owner best (Stateline's first three years) and least (service contracts a customer may end at will, by ERock), and the same for the late-utility clauses (Ohio's, Nscale's).

## Cut for room, by the mender's choice

Liberty's equipment orders [S84] and its 1.2 GW start date; the rows of Neuberger [S81] and Brookfield [S740], neither with a price; Wärtsilä's delivery word [S738]; AEP's repayment of January, which its later report no longer names [S259]; the sum with half the plant's cost back (19 to 35 months); the dates of Riot's lease, of ERCOT's first joint study [S11] and of July 2033; the banks' construction loans, by Bloomberg; the 10 percent "promote".

## The new sums (`infra_after.md`), so that each can be done again

Money in USD million unless told; rates yearly and effective, from monthly payments, as in `infra_sums.md`, whose sums stand but for those the edition no longer prints. The scripts are `runs/c998/mend_infra/sums.py`, `fit.py`, `fit2.py` (not in git).

- **Price of power** [S65, S285]. 205 / 200 MW = 1.025 a megawatt a year (told as 1.03), 85.4 a kilowatt-month (told as 85). 205 / 278 MW (half of 556) = 0.737 (0.74), 61.45 (61). Cost: 1,000 / 200 = 5.0; 1,000 / 278 = 3.6.
- **A fee of half, not discounted** [S112]. Ten years, left after 3: half of 7 years = 3.5 years' payments at once; 7 years of monthly payments at 10 percent a year are worth 5.09 years' payments today; 3.5 / 5.09 = 69 percent. After 1 year 75, after 5 years 63.
- **The rents** [S191, S179]. 5,200 / 210 / 15 = 1.65; 19,000 / 401 / 20 = 2.37, a megawatt of computing a year. With 1.4 x 1.34 of plant and the high rent, 13.2 months; with 2.0 x 1.46 and the low one, 31.7. The high rent on its full 20 years: 11.7, told as 12.
- **Solaris' sample** [S38]. As section 4 of `infra_sums.md`: 135 a year for 15 years, 125 in years 5 and 10, 600 at the start: 18.35. The 600 spent half a year before and half on the day, 16.5; in three equal parts over two years, 15.0; in halves two years and one year before, 14.0. Told as 14 to 17.
- **Stonebriar while it floats** [S59]: 5.94 + at least 4.31 = 10.25 percent.
- **Baker Hughes' order** [S59, S112]. 626.3 / 500 = 1.25 at most (the filing says over 500 MW); 197.1 / 500 = 0.39 at most.
- **Argo, an inference** [S34, S170]. 17,000 less 4,400 / 0.49 (8,980) = 8,020. With 17 read as 16.5 to 17.5 and 4.4 as 4.35 to 4.45: 7,420 to 8,620, told as 7.5 to 8.5 billion; over 2,500 MW, 3.0 to 3.4 a megawatt.
- **The fit to Williams' slide, done and not printed** [S165, S65]. The partners' balance grows at 6.35 percent and falls by a share d of their EBITDA. Money in as S65: 3,740 in July 2026, 1,000 in October, 600 by March 2027. EBITDA split by cost, from each plant's date in S65, with the dates moved by minus 6 to plus 12 months; the balance read at the start or at the end of a year; Socrates kept or gone after its ten years. For all four multiples to fall within 0.15 of the slide's, EBITDA of the whole five is 1,500 to 2,700 a year, and d 0.75 to 1.08; within 0.05, 1,800 to 2,550. That is 3.3 to 6 times the cost of about 9,000. The slide does not tell how it counts its years, what part of EBITDA is paid out, or whether any contract is extended. Too wide, so only the four multiples are printed. The two strangers' 1.4 to 1.8 billion take all EBITDA as paid out.
