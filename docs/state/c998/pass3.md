# Pass 3: what is gathered after the second three readers (chain 998, session 42033)

Version 2 was read by three new strangers, each alone: 6.5, 6.5, 6.5. Every sum they did again held; what failed is what the headline sum leaves out, and what is not in the report. Four gatherers work at once, each on one part.
Each reads `docs/state/c998/filler.md` first (its rules hold: primary pages, the page's own words, no wire, no refusal gone round), then the three verdicts (`agent/aipower/aipower_v2_a.md`, `_b.md`, `_c.md`) for the points of its part, then
`agent/aipower/store2.md` by search, not whole. Write `docs/state/c998/fills/PART.json` and `docs/state/c998/fills/PART_cards.json`, `by` "filler, aipower PART". To complete an event the store holds, write it whole with `gap` set to its first
eight to twelve words, copied, from an event of the store as it now stands (`warehouse/thesis/lists/store/events/aipower.json`). In every event `parties` is one string and `law` is true or false. Ranks 1, 2 or 3. `fill.py check` and `cards.py check` clean.
At most 25 web searches each (the allowance is shared; when refused, go to pages directly and say so). Never take a figure from a verdict: open the page. **What only the press tells** goes, with address, day and one plain sentence without its figures, in
`docs/state/c998/fills/PART_press.md`. A cell never claims more than its page; a hope, a target or a sample is called that. No price or figure of the grids PJM, MISO, NYISO, ISO-NE or SPP. Own scratch folder `runs/c998/PART/`. No commit.

## p3_money: what the plant costs, whole, and what each party earns

1. **Solaris' worked sample, whole** (its deck of November 2026, S38, page 17 by a reader): outlay up front, outlay over the life with overhauls, operating profit over the term, the return before debt, the assumptions printed beside it.
2. **Williams**: Apollo's and Aquila's cost and yearly earnings (S279); the partners' target return, its cap, Williams' right to buy them out and when (S170, S165 or the filed agreement); what part of the 5,340 builds and what part is paid to Williams; Argo's first and full power and when its 20 years begin (S34).
3. **CoreWeave's third quarter 2026** (S54): revenue, adjusted EBITDA, adjusted operating income, operating income, net result; does it say what "active power" counts.
4. **A megawatt-hour from gas engines and turbines, all in**: heat rate, service cost, availability or spare machines, from makers' and owners' own pages or filings (Caterpillar, Jenbacher, Wartsila, Bergen, GE Vernova, Baker Hughes, ERock, Solaris, Kodiak, ProPetro, Atlas), and any contract that states a price for power on site. The report will work out the sum; you bring the inputs, each with its page.
5. **Spare machines**: what a maker, an owner or a filing says of N+1 or N+2, the reliability promised, and how much is installed for each megawatt served, wherever a page tells it.
6. **Who stands behind the buyer**, contract by contract, for the rows of section 4 of `aipower_v2.md`: is a parent guarantee, a letter of credit or a prepayment told? Stateline's owners (S59, note 2: who holds 49.9 percent). What Solaris' 820 MW and 3,200 MW are (S296, S59).
7. **Project debt on on-site plants**: lender, sum, term, rate, from the borrower's or lender's own page or filing (Stateline, New Albany by PowerConneX or EdgeConneX, VoltaGrid, Joulent, ERock, Crusoe).
8. **VoltaGrid's closing** (5 October 2026): new money and money to existing holders, only from a page that may be read (the company's, Blackstone's, Halliburton's filing or its 10-Q).
9. **COLOSSUS II's grid tie of 29 November 2026** and Stateline's lease: the Tennessee Valley Authority's, the local utility's, SpaceX's or Solaris' own pages.

## p3_rules: what Texas and Washington may do next, and the plants the report missed

1. **Being cut off in Texas**: Senate Bill 6's text on curtailing large loads and on backup generation; the state commission's rules under it; ERCOT's notice of 22 December 2026 (M-A122226-01): who, how fast, how much, from when. What it means for a load behind its own plant is told only as far as the pages do.
2. **The dates ahead in Texas**: 29 January 2027 in ERCOT's first study (S11) and what may be done by it; the legislature's session, first and last day; the governor-elect's own stated plan for datacenter approvals, in the person's own words from their own page, or the text of a filed bill; the law firm's page the store already holds (S94). Facts and dates, no opinion of anyone.
3. **The legal risk in the fast permit**: the notice of July 2026 by three groups to VoltaGrid and Vantage over San Antonio (the groups' own paper); what the state agency or the company answered.
4. **Vantage's Frontier campus, Shackelford County**: the air permit of November 2026 from the state agency's own record; megawatts, engines, applicant, days from application to issue; what runs there now, by Oracle's, Vantage's or VoltaGrid's own page.
5. **Google and Crusoe, Armstrong County**: Crusoe's page; the gas plant's application in the state's record; the wind farm.
6. **Federal air rules of 2026**: the Environmental Protection Agency's proposal on what may be built before a permit, and its Title V rule, from the agency or the Federal Register: what each would change for an on-site gas plant, and its state now.
7. **Gas supply as the cause of a delay**: Jupiter's pipeline (New Mexico State Land Office, the federal commission's own order), and any other on-site plant whose page or filing tells that a pipeline sets the date.
8. **GW Ranch**: its page's dates (first power, 1 GW, 5 GW) in the right places. **Kilby**: any word of Chevron's own that the decision may slip.

## p3_startups: the cards, brought to the autumn

1. New cards, when the firm's own pages bear at least four facts: **Torus** (its newsroom: USD 500 million of November 2026, how much of it equity), **Aston Power**, **Branch Energy**, **Intrinsic Power**, **Mavria**, **ReflowX**, and up to five more young firms at pre-seed, seed or Series A that sell into this niche.
2. Mended cards: Radiant (the Army contract of August 2026), VoltaGrid (with p3_money's page), Mainspring (any later round on a page that may be read), Rune, Arbor (its round of October 2025 from an investor's page or a Form D), Crusoe (its turbine orders of 2026), Form Energy (its lead).
3. For **every** card: `stage`, one of pre-seed, seed, Series A, Series B, Series C or later, corporate, not told; and `buys`, what the last round is for in the firm's or its investor's own words, where a page tells it. A card with `"mend": true` carries only what is new.
4. The year's rounds: search each month from January to December 2026 for rounds in this niche the capital table lacks (`charts/aipower_2026_capital.csv`), so that the report may say how it looked. List month, words searched, what was found, in `p3_startups_press.md`.

## p3_problems: where a first cheque could go

The seed investor's question: which problems of this niche are open, who works on each, and why the big makers do not solve them. For **six to eight problems**, each with at least three searches and the pages opened, write `docs/state/c998/fills/p3_problems.md`: the problem in one sentence; who has it, with a page of
a buyer, an owner or a maker that says so (a filing's risk section is best); what is sold today and by whom; the young firms on it, with stage and page; what a new firm would need (a permit, a factory, data, a first customer); what would show the problem is not worth a company; and what was searched. Candidates:
whole-plant controls across several makers' machines; spare machines and spare parts, sharing them between sites, resale of used machines and what they are worth; permits prepared and defended by software; predicting and insuring the delivery date; riding through the swings of a training load; turning a bridge plant into a grid
resource when the grid comes (metering, market rules); people to run and mend hundreds of engines; heat, noise and emissions at the fence; gas supply and storage for a site with no firm pipeline; finding and proving sites. Keep those the pages bear, drop the others and say why.
The events that carry these facts go in `p3_problems.json`; new young firms go to cards only when p3_startups does not have them (its list is above).
