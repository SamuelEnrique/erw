# The stranger from an AI lab (chain 995, part D, 22 December 2026)

Read at second hand: the audit, 40 of its 72 reads, and the pages' words in `site/app` and `site/lib`. No picture, no live
site, no web. Short paths below: `reads/x.md` is `runs/c995/c990/docs/state/c990/reads/x.md`; `app/` and `lib/` are under
`site/`.

Two things to know before the list. (1) I opened three files outside the folders the brief allows, to see the figures
two components print: `site/data/large_load_status.json`, `site/data/datacenter/utility_filings.json` and
`site/public/datacenter/erw_2026_utility_large_load_filings.csv`. Items 1, 4 and 8 rest partly on them. (2) What I
checked "by heart" is what I know up to about the middle of 2026. Figures dated later (Oncor's 293,000 MW, AEP's
84,000 MW, ERCOT's pause of 3 August 2026) I could not confirm or refute and did not look up.

## 1. Who I am and which pages I would open

I lead energy strategy at a frontier AI lab: sites, power contracts, utilities, ERCOT and CAISO, load and generator queues.
I would open, in this order: `/cost-of-power` and its grid-by-grid view, `/datacenters?view=grids`, `/queues`,
`/map?tab=queues`, `/queues/places`, `/cost-of-power/battery`, `/prices/compare`, `/grid?grid=ercot`, `/ai-energy`, then
the home page. Those are the pages that claim to answer my job: what a large load pays, where it can connect, how long it
waits, and what a battery beside it earns. I would not open the games, the bill, severance, policy or the problem sets.

**What I checked and found right.** The page says ERCOT ended its reserve adder on 4 December 2025 (the day before
real-time co-optimization), that USD 1,000 is the Order 831 offer cap and ERCOT's own cap is USD 5,000, that four
summer 15-minute peaks set next year's transmission charge, that ERCOT has no capacity charge, that large load means 75
MW or more, and that the headline is "wholesale energy only, before delivery and fees" (`app/cost-of-power/page.tsx`,
`LoadAnswers.tsx`). ERCOT's average demand of 43,798 MW in 2019, Google's 0.24 Wh and OpenAI's 0.34 Wh, Uptime's 1.56
and the DGX H100's 10.2 kW are all as I know them. I found no wrong number. What follows is naive framing, holes and
workshop words, which for a reader like me do the same damage.

## 2. My ranked list: what would embarrass ERW on its first public day

1. **Datacenters: large load by grid, `/datacenters?view=grids`. "Where can a gigawatt go?"** The table "One customer of
   1,000 MW or more, signed" has five rows (NIPSCO, DTE twice, Consumers, Kentucky Power) and one admitted gap: "Missing:
   Google signed with Black Hills in Cheyenne, Wyoming" (`app/datacenters/UtilityFilings.tsx`, lines 75 to 97). The
   filings file holds no row at all for Entergy, Xcel, NV Energy or TVA, and its 105 WEC rows (Vantage 1,300 MW, Oracle
   1,300 MW) reach no line of the page. Why it embarrasses: the best-known single-customer gigawatt deal in the country,
   Meta with Entergy Louisiana, is absent from a table whose title promises a siting answer, and the page names one
   other gap as if it were the only one. Audit: C990-21 calls this the page's "best part" and moves it to the top; I
   disagree until it is retitled to what it is (utilities whose SEC filings state one signed customer of 1 GW) and says
   which large utilities state no figure. **Mend before 4 January; blocks the page if it is moved up unmended.**

2. **Batteries, `/cost-of-power/battery`, and the battery film on `/demos`.** "Over the last twelve months a {size}
   battery in {gridName} earned USD ... per kW, ... percent of it from ancillary services, and ... covered its debt ...
   times" (`app/cost-of-power/battery/Scenarios.tsx`, lines 214 to 215; the figures are 80.40, 33 and 2.58 in
   `reads/cost_of_power_battery.md`). Lower down: "the model is 5.71 times the awards", and "NPV is USD -58.39 million"
   (same read). Why: everyone in storage knows what ERCOT batteries were really paid last year, and a flat "earned USD
   80.40 per kW" will be quoted against the site; "covered its debt 2.58 times" on a project with a negative NPV reads
   as a lender's mistake. The home page already says it properly: "would have earned with perfect foresight of prices"
   (`app/page.tsx`, line 121). Audit: no row (C990-2 and C990-5 are other faults); the read saw it. The film has been
   public since 30 November with the same sentence. **Mend before 4 January: the home page's words in the headline, and
   the awards beside it.**

3. **Datacenters: grid by grid, `/cost-of-power?view=grids`.** "three heat maps all titled 'ERCOT HB_HUBAVG', with
   different numbers" and "The top chart's three 'ERCOT' bars cannot be told apart" (`reads/cost_of_power_view_grids.md`).
   Why: I know a load zone is not the hub average, so I read this as a plain labelling error on the first chart and stop
   trusting the rest. Audit: C990-25, rightly among the first four. **Blocks opening the page.**

4. **Datacenters: large load by grid, first table.** "ERCOT ... 2 sites, 191.26 MW" with the note "their megawatts are
   the generation or storage each asks to connect" (`reads/datacenters_view_grids.md`; `app/datacenters/GridsView.tsx`,
   lines 51 to 54), then "a wall of 'license needed'" in every facility cell. Why: the first figure a "datacenter power
   tracker" shows for Texas is two sites and 191 MW of somebody's generation, in a grid whose own report on the same site
   says 8,927 MW is approved to energize; that is the naive large-load figure that ends my visit. Audit: C990-21 moves it
   down; it should not be shown at all on the day. **Mend before 4 January: remove the one-row table and the all-held
   table.**

5. **Map: queues, `/map?tab=queues`, California.** "of 361 CAISO positions entered in 2021, 2 operate"; then "'2' and
   '4' entries after 361, with a withdrawn share of 1.00 and no explanation"; and a median wait of "1.20" years for 2021
   resting on one project (`reads/map_tab_queues.md`). The tab's only caution is "A recent year's positions have had less
   time ... its shares are not final" (`app/map/QueuesView.tsx`, line 74). Why: California's 2023 cluster window took in
   several hundred requests, so "4 entered in 2023" is wrong to anyone who files there, and a wait of 1.2 years drawn as
   a trend is a survivor's figure. The sister page admits the hole in a fold ("it holds no CAISO request after 17 April
   2023", `app/queues/page.tsx`, line 300). Audit: its line notes the waits, its only row is C990-5; the 2022 and 2023
   counts are missed. **Mend before 4 January (mark or drop the years after 2021 and any median under the minimum
   count), or hold the tab.**

6. **Datacenters: what one pays, `/cost-of-power`. The default overhead ratio.** "pue: { value: 1.56 ... Uptime
   Institute, Global Data Center Survey 2024: the industry's average" and "gpu: { value: 1.275 ... NVIDIA DGX H100"
   (`lib/datacenter.ts`, lines 45 to 46), feeding the headline card "Power per GPU-hour" and "{size} powers ... GPUs"
   (`app/cost-of-power/LoadHeadline.tsx`, lines 57 to 59). Why: nobody builds a new 100 MW AI site at 1.56 (new liquid
   cooled halls are designed near 1.1 to 1.25) or fills it with 2023 air-cooled H100 systems, so the overhead alone
   overstates the facility's power per GPU by about a quarter, and the H100 dates the tool. Both are cited and can be changed, which is why
   this is a mend and not a fault. Audit: missed. **Mend before 4 January: a new-build default, the survey average
   beside it.**

7. **Queues, `/queues`. The headline wait.** "Those that were built took a median of ... years from request to
   operation" (`app/queues/page.tsx`, line 221; 3.58 in `reads/queues.md`), pooled over every operation year since 2000,
   with the last three years' figure only inside a card's note (line 235). Why: the figure my trade quotes is the wait
   of recently built plants, which is far longer, so "3.58 years" will be repeated as today's wait and is not. Audit:
   missed (its rows are C990-3, C990-5, C990-6). **Mend before 4 January: lead with the recent years' median.**

8. **Datacenters: large load by grid, the filings tables.** Oncor "On now" 10,000 MW ("large load already energized")
   under a column headed "Signed" that also holds letters of agreement, "agreements to repay its costs" and "development
   agreements" (`lib/datacenter/filings.ts`, STAGE_HEADS; the lines in `utility_filings.json`), while the tracker's own
   ERCOT section says 3,900 MW "Observed running" for the whole grid (`app/datacenters/LargeLoad.tsx`, line 65). Why: one
   utility's 10,000 MW on beside the operator's 3,900 MW for all of Texas, with no sentence on why both can be true,
   reads as the site not having noticed. Audit: missed. **Mend before 4 January: one sentence beside Oncor's row, and
   "Signed" split or renamed.**

9. **Grid, one grid (ERCOT), `/grid?grid=ercot`.** "'Other 9,567' is the second-largest source"; "'other -187,550' MWh
   and 'Other -0.3%' are negative generation with no explanation"; "'Today so far: demand' shows Dec 20 when the top says
   Dec 22"; "The 7-day chart swings below zero in red" (`reads/grid_grid_ercot.md`). Why: in Texas an "Other" of nearly
   10 GW in an evening hour can only be batteries, and a page that calls the fastest-growing resource on the grid "Other"
   and paints its charging as an error looks like it does not know what it is plotting. I could not confirm from the
   words which series sit in "Other". Audit: C990-1 for the chart; the label and the three dates are in its line but in
   no row. **Mend before 4 January.**

10. **Datacenters: grid by grid, California.** "ERCOT LZ_NORTH is dearest at 45.15 USD/MWh and CAISO cheapest at 38.52"
    (`reads/cost_of_power_view_grids.md`), CAISO read at "TH_SP15_GEN-APND", with the northern hub dropped
    (`app/cost-of-power/GridsView.tsx`, line 62). Why: a load in California settles at its utility's load aggregation
    point, not the generators' trading hub, and Silicon Valley is in the north; "California is the cheapest grid for a
    datacenter" is the wrong conclusion a reader will carry off. The page does say "Wholesale energy only, at the ISO's
    main hub". Audit: missed (C990-25 is the names only). **Can wait if one sentence says a load does not pay the hub.**

11. **Home, `/`, and Power prices, `/prices`.** "'license needed' three times (NYISO, MISO, ISO-NE)"
    (`reads/home.md`); "every ERCOT, CAISO and SPP row says 'no data: this hour is not in iso_dam_hub_prices'" and
    "'six ISOs' delivers three" (`reads/prices.md`). Why: PJM, where most of the country's datacenter load is, appears
    nowhere, and half the price table is refusals; I would conclude the site covers Texas and little else. Audit: C990-9
    and C990-12. **Mend before 4 January.**

12. **Energy per AI query, `/ai-energy`.** "There are 23 rows and only one is 'energy per query'"; two Google figures,
    0.24 Wh and 0.10 Wh, "labelled 'energy per prompt' for the same prompt, and nothing in the row says why they
    differ"; quotes such as "Electricity 10,770,714 13,621,517 ..." and "(p. the post (one page))" (`reads/ai_energy.md`).
    Why: this is the page about my own industry, I know the two Google figures are two accounting boundaries, and table
    scraps shown as a publication's "own words" are easy to mock. Audit: C990-22 (the phone); the quotes and the two
    figures are missed. **Mend before 4 January.**

13. **Workshop words on the pages I open.** "(session 67)", "chain 795", "the owner's ruling of 12 October 2026"
    (`reads/cost_of_power_battery.md`); "Decisions on this page (each with the session that made it, and the ruling where
    one exists)" (`reads/cost_of_power.md`); "This page is in review", "version 1 pending release"; on `/states`, "S.B. 6
    was found but is withheld ... robots file ... (session 5304)" (`reads/states.md`). Why: I see the inside of the shop,
    and the one Texas law I care most about is announced as found and not shown. Audit: C990-5 and C990-20. **Mend before
    4 January.**

14. **Where power is cheap, `/prices/compare`.** "SPP South is cheapest, USD 28.95/MWh" under a title that "doesn't
    admit" four grids are missing, with "about 30 rows of repeated refusals" (`reads/prices_compare.md`). Why: the title
    answers a siting question for the country from three grids. Audit: C990-5 only. **Mend before 4 January: the three
    grids in the title.**

15. **Generators, `/cost-of-power/seller`.** "'The last twelve months (default): 59.85' against a headline of 58.54";
    "9 months held ... 47.04" against "52 for '10 months'"; a footnote NPV of "-76.66 million" against -53.41
    (`reads/cost_of_power_seller.md`). Why: three pairs of figures for one thing on one page. Audit: C990-10. **Mend
    before 4 January.**

16. **ERCOT large load is six months old, and "How soon?" gives no wait.** "By {grid}'s own report of {day}, the newest
    the ERW holds" (`app/cost-of-power/LoadAnswers.tsx`, line 305); the newest report held is of 19 June 2026, and the
    datacenters page explains a pause since 3 August. Why: on 4 January the one large-load series on the site is half a
    year stale; the page says why, which saves it. Audit: missed. **Can wait, if the date stands in the headline.**

17. **Companies, `/companies`.** "40,818 + 969 + 0 = 41,787" against a Footprint of 42,015 (`reads/companies.md`).
    Audit: C990-13. **Mend before 4 January.**

18. **ERW forecast, `/forecast`.** "the ERW's error is 4.93% against the operator's 2.06%, and you have to dig"
    (`reads/forecast.md`). Why: a forecast that does not say it loses looks like hiding it. Audit: C990-19. **Mend before
    4 January.**

19. **Local impact, `/impact`.** "Taxes, present value USD 19.9 million" with property tax "not held"
    (`reads/impact.md`). Why: for a datacenter, property tax and its abatement are the whole local argument. Audit:
    C990-17. **Mend before 4 January.**

20. **Queues outside the seven grids, `/queues/places`.** "'North Carolina ... APS, Duke, TVA'. If APS is the Arizona
    utility, this looks like a coding error" (`reads/queues_places.md`). I could not check it. Audit: its line has the
    codes, not this. **Can wait; check the row.**

## 3. Pages I would not open on 4 January though the audit calls them ready

- `/datacenters?view=grids`: items 1, 4 and 8 are all on its first two screens.
- `/cost-of-power?view=grids`: until C990-25 lands it shows a labelling error first.
- `/map?tab=queues`: California's 2022 and 2023 counts (item 5).
- `/demos` and `/demos/battery` (audit: Ready now): the film states the battery headline of item 2 with no caveat, and
  after the tools open it still has no link to the tool.
- `/prices`: half refusals, and nothing I cannot read at the operator in less time.
- `/battery/customer`: empty boxes and no tariff behind them.
- `/ask` and `/ask/ercot`: no answer before the key reopens, and the one stored answer is of 19 October.
- `/research`: a "today's finding" 18 days old, and a card headed "barely moved" over a chart that moves from 33 to 52.

**A page the audit holds back that I think could open:** `/datacenters`, cut down to its ERCOT section (approved to
energize against observed running, report by report, with ERCOT's self-contradicting report flagged). It is the most
useful thing on the site for me, it is sourced to the operator, and its caveats are the right ones. Retitle it "ERCOT
large load" and reduce the held facility list to one sentence at the foot.

## 4. What I would say to a colleague after ten minutes

The prices and the ERCOT mechanics are right as far as I could check, and the calculator is honest that it is wholesale
energy only, which is more than most of what gets written about us. The large-load side claims more than it holds: a
"where can a gigawatt go" table of five rows without Entergy, a Texas datacenter count of two sites, and a battery
headline of USD 80 per kW that their own page says is several times what the fleet was paid. Use it for hub and zone
price history and the ERCOT approved-against-running series, quote nothing else yet, and look again in a month.

## 5. What I could not judge without pictures

- Whether "Other" on the ERCOT mix is batteries (item 9): I inferred it from the negative values and the audit's C990-1.
- Whether the battery page's caveat ("Optimistic, not a forecast") is visible near the headline or only in a hover.
- How the "wholesale energy only" label reads beside USD 29.72 million: prominent or small print.
- Whether the gigawatt table's cautions (state approval pending, "the filing says more than 1 GW") can be seen without
  opening a fold or scrolling sideways.
- Every chart: I judged no drawing, scale or colour, only what the reads said of them.
- The recent-years wait on `/queues`, the 2023 count for California in Berkeley Lab's file, and anything in the method
  notes: I did not open those files.
- Any figure dated after the middle of 2026.
