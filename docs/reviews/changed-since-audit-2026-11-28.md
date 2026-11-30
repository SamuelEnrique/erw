# What changed since the audits of 26 November, read again (28 November 2026)

Energy Research Warehouse (ERW). Session 11412, chain 770 part E, the old laptop, 28 November 2026 (read on `origin/main` at `bf75bb46e`). For every page audited on 26 November (`docs/reviews/*-model-audit-2026-11-26.md`, `small-pages-audit-2026-11-26.md`), and for the battery and generator audits of 20 November and the impact tool's read of 16 November, what changed in the page's files since its audit's commit, and a hostile reread of each real change in the form of its audit. Left out, audited today by chain 770: `/forecast`, `/equities`, datacenters on `/impact`, `/congestion` with `/conditions`, and the price board (so also the trader audit, whose ground is the board).

- No table written, no lock taken, no default moved, no model called, no live service asked, no build, no browser. Pages drawn to HTML with the site's own code where a word changed.
- Findings are numbered by branch: 1 to 5 `/impact`, 11 to 14 the battery, 21 the policy monitor, 31 and 32 `/companies`, 41 `/states`, 51 to 53 this session's own, 60 to 62 gate 3's (session 11417, at the foot), 70 and 71 gate 4's (session 11419, at the foot). Evidence: `docs/reviews/changed-since-audit-2026-11-28/` (one folder a page read; this session's own scripts, named below without a folder, in `session/`).

## In short

- **The arithmetic of what changed is right, everywhere it was re-done.** `/impact`'s three new plant types: 1,162 of 1,162 figures restated, the four older types unmoved. The battery's new window: 16 of 16 headline figures (USD 80.40 per kW), 12 of 12 of the note's table, the replication 22 of 22. The policy monitor with its large-load orders back: 541 of 542 keys (the one is the landed eight-day wording). `/companies` rebuilt: 204,019 keys, 8 gaps, all known roundings. `/states`' retail window: 15 of 15 to the digit, 52 of 52 index prices. The large-load rules file and `/storage/places`' October edition: every count and sum agrees.
- **`/impact`: coal, biopower and the trough take no state rule for a gas plant whose words reach every plant (finding 1, for Samuel).** At the defaults, coal's first-year property tax would be USD 38.3 million in California, 26.5 million in Washington and 38.4 million in West Virginia, where the page shows none. Coal's capacity factor, 0.85, is about twice the US fleet's 2025 figure, 0.46: Iowa's generation tax USD 2.90 million a year would be 1.55 to 1.58 million (finding 5, for Samuel).
- **`/companies` mixes two months of EIA-860M (finding 31, for Samuel).** Operating is October's, planned September's: 61 generators, 5,906.7 MW at 51 companies, count as operating and planned at once. The first 10 by footprint stay; 7 of the first 50 move. A rebuild fixes it; the page now says it in words (finding 32).
- **The battery page has offered CAISO's day-ahead case no efficiency or cycle steps since the daily run of 27 November (finding 11).** The steps file's builder takes a month at 90 percent of its days; the page waits for whole months. A builder fix, no default moves. ERCOT's reserve prices have not been pulled since 30 October, so ERCOT's November cannot enter the window (a data request).
- **Rhode Island's large-load order of 20 November is on no page, so that the literal "13 November 2026" on two pages stays true (finding 21, for Samuel).** Loading it: Rhode Island 0 to 1 change, 94 to 95 in all.
- **Seven word fixes, each with a test and its page drawn:** biopower's hovers named the wrong EIA study (2), the impact note and a replication case (3), the trough's capacity factor hover (4), the battery do-files' date (12), `/companies`' two months (32), `/states`' retail hovers named the prices' month for the sales table (41), and the Network view's note still said its files carry NYISO's and ISO-NE's prices (51).
- **No held or paused grid's figure entered with any change.** No public file on main carries NYISO or ISO-NE prices any more (`8fcf85de3`); 553 changed page files were swept. One held large-load row has no state, so the Kansas filter misses it (52, a data request); the research reader still does not bar evergy.com (53).
- **Left:** `/map`'s October edition (not drawn: memory) and `/storage/places`' against EIA's October tables (not on this machine); the two waiting problem sets' answers; coal's Georgia and Iowa jobs; the daily replays' figures beyond the held-grid sweep. The generator page's model is still of 4 October (October 2025 to September 2026), a month behind the battery page beside it (a data request).
- **(gate 3) Gate 3, landed at 16:47 UTC, read again (its section at the foot).** The arithmetic of what changed is right: the forecast's longer backtest (section 30 of its note) 301 of 320 and every median to the digit, the hubs' new `shown_for` agrees with the page's own rule at 11 of 11 hubs, the board's file holds no held grid's figure. Rows 144 to 149 landed as requested. No held or paused grid's figure entered. Three findings: the note's "four places" that start late are seven (60, words); the three generation-only wind and solar entries the new file says are shown beside the Northwest are drawn nowhere (61, for Samuel); a chart of twelve names now writes 6 of them at 760 px (62, structure). The dates under `/supply`'s storage charts did not land with gate 3.
- **(gate 4) Gate 4, landed at 18:30 UTC, changed no page file (its section at the foot).** Its replication of the forecast's longer backtest equals `long_ahead.json` to the digit (7,980 of 7,980; 3,830 of 3,830 hour counts and errors re-read here). No held or paused grid's figure entered. None of rows 150 to 160 landed with it, and no ready branch conflicts because of it (10 conflict since gate 3 or landing 2). Two findings, both about its weekly CO2 pull: the regions section would print a 12-month carbon intensity from 240 of 8,760 hours from December (70, for Samuel and the desk); three sentences still say the table holds the seven ISOs only (71, words).

## Every audited page, and what changed since its audit

"Commits since" counts commits on `origin/main` after the audit's commit that touch the files its ground names, without that audit's own word fixes (`since.py`, `since.out`). A commit that only lands another audit's word fix in a shared file (`site/lib/decisions.ts`, `site/lib/pages.ts`) is named as such and was read by that audit.

| Page | Audit (commit) | Commits since | What changed | Read |
|---|---|---:|---|---|
| `/impact?tech=coal` (coal, biopower, the CSP trough) | `impact-read-2026-11-16.md` (`c35f9e570`); the 28 November datacenter audit's "older types unchanged" | 17 (11 code and data, 6 note) | Three new plant types: parameter files, capacity factors, taxable shares, plant rules, hovers, lead and menu, replication cases | read |
| `/companies` | companies (`a2f52c11a`) | 2 | Files rebuilt from the tables of 26 November (12,708 listed, was 12,724; operating MW of October, planned of September); field names for a screen reader | read |
| `/cost-of-power/battery` | `battery-model-audit-2026-11-20.md` (`ebbea028d`) | 3 | Window November 2025 to October 2026 (USD 80.40 per kW, was 81.40): dispatch file, replication, do-files, cross-check, note; steps file rebuilt twice | read |
| `/policy?view=monitor` and the laws under it | policy (`644f18423`) | 5 | The fifteen large-load orders back in the monitor's file; four laws in effect; one public and one held rule added; the changes kept at 13 November | read |
| `/states` | states (`a32da6d66`) | 3 | Twelve retail months end at the newest month with sales (September 2025 to August 2026; prices to September); plants on EIA-860M October | read |
| `/network` (the replay) | grid (`fed930ae3`), prices (`9d3b84d58`) | 2 | No view draws NYISO's or ISO-NE's price (`4c3abc767`); the public files cleaned of them (`8fcf85de3`) | read |
| `/cost-of-power` (All grids, large-load rules) | datacenter (`f241121f8`) | 3 data, 7 others' word fixes, 4 regions files | The large-load rules file (as `/policy`); `site/data/siting/regions/` (chain 760's, read by no page yet: part D's) | read (the rules file) |
| `/storage/places` | storage (`932dd17b1`) | 2 replays (and 6 others' word fixes) | EIA-860M October edition: 56,772.2 MW, 1,168 units | read (sums) |
| `/cost-of-power/seller` | `generator-model-audit-2026-11-20.md` (`ce6d273b5`) | 3 | Capture file refreshed; NYISO's and ISO-NE's year files removed; the model's snapshot unchanged (4 October) | read |
| `/data` | data (`a6c8bdc18`) | 10 | Seven tables registered; daily row counts | read (the new tables) |
| `/learn/problems` | problems (`9d26fdfdc`) | 7 | Two waiting sets (in no index), the phone width, a replication input, a daily replay | read in part |
| `/map` | map (`c262d51de`) | 1 replay | EIA-860M October edition, the datacenter list of 27 November | read in part (not drawn) |
| `/curtailment` | curtailment (`b71774a57`) | 3 replays, 1 link underline, 6 others' word fixes | Same window; CAISO's October filled to 744 hours; November so far | refresh: held sweep |
| `/prices` (its map) | prices (`9d3b84d58`) | 2 replays, 2 fixes read above | The day moved to 26 November (Thanksgiving, no on-peak hour) | refresh: held sweep |
| Grid tool, `/demand`, `/events`, `/industry`, `/queues` | grid, demand, events, industry, queues | daily replays; others' word fixes | Newer days, same code; `/industry` one note's words; `/queues` nothing moved | nothing to read beyond the sweep |
| `/ai-energy` | ai-energy (`e12e72324`) | 2 | The tour's held stops for `/forecast` and `/equities` | nothing to read |
| `/analysis` | analysis (`ff0653502`) | 7 | `next.config.ts` routes of `/forecast`; the gallery's held hub charts removed (142) | nothing to read |
| `/ask` | ask (`0be0caf53`) | 7 | Evaluation keys follow new tables; `/about` word fixes of the small pages audit | nothing to read |
| `/contracts` | contracts (`8f013ad4e`) | 4 | Live-set registrations of other tables | nothing to read |
| `/deals`, `/tracker`, `/supply` | deals, tracker, supply | 6, 7, 4 | Others' word fixes in `decisions.ts`; the supply audit's own fix taking its date from one constant | nothing to read |
| `/digest` | digest (`658f0e163`) | 7 | `license_status.json` registrations | nothing to read |
| `/explore` | explore (`a29de62ef`) | 7 | The prices and map audits' word fixes; a back-button fix | nothing to read |
| Home, `/about`, `/data` pages, small pages | home (`c8e259897`), small pages (`60a86d4eb`) | 15, 4 | Menu lines for `/impact`'s new types (read with `/impact`), the small pages and data audits' own fixes | nothing to read |
| `/play` | play (`c2c4e7718`) | 1 | One link underlined | nothing to read |
| `/reports` | reports (`0c8d7c4dd`) | 20 | `check-values.mjs` addresses for the new pages | nothing to read |
| `/severance` | severance (`00d262806`) | 1 | A daily data commit only | nothing to read |
| The price board's trader view | trader (`98c1c6a31`) | 23 | The board and its equities group | left out: audited today |

## /impact: coal, biopower and the CSP trough (`https://erw-flame.vercel.app/impact?tech=coal`)

Read as a county fiscal analyst and a JEDI modeller who want the new plant types wrong. Ground: `site/lib/forecast.ts` (the run, `cfDefault`, the severance words), `site/lib/forecastdata.ts` (`params()`, which slims the files for the browser), `site/lib/forecastui.ts` (the hovers, `aeo()`, `TROUGH`), `site/lib/impact.ts` (`TECHS`), `site/app/impact/page.tsx` (lead, source line), `site/lib/pages.ts` (menu line); `site/data/forecast/coal.json`, `biopower.json`, `csp_trough.json`, `eia_capex.json`, `jedi_costs.json`, `jedi_taxable.json`, `property_rules.json`, `sales_exemptions.json`; `docs/methods/forecast.md` sections 2, 3 and 14 and decisions 25 and 26; `replication/impact/` (cases `coal_wy_tx`, `coal_ga_ia`, `biopower_nd_ga`, `csp_trough_nd_az`). Evidence: `docs/reviews/changed-since-audit-2026-11-28/impact/`.

### The arithmetic re-done

- `restate.py` (standard library; from the note and the files, not from `forecast.ts` or `replicate.py`) recomputes every default (size, capital cost from the state's cities' mean times the deflator ratio, build, life, capacity factor, sales rate, taxable share, exemption, levy) and every figure of the four new cases this machine can: JEDI's rows for coal in Georgia and Iowa are not held here (the fixture holds coal for Wyoming and Texas, biopower for North Dakota and Georgia, the trough for North Dakota and Arizona), so `coal_ga_ia` is restated for its defaults and its property and sales lines. **1,162 of 1,162 agree** (relative 1e-6) with the page's figures as `impact-figures.mjs` drew them (`restate.out`). By hand: Iowa's coal tax 650 x 8,760 x 0.85 x 0.60 = USD 2,903,940; North Dakota's biopower 50 x 500 + 50 x 8,760 x 0.8 x 1 = USD 375,400 a year, 15,016,000 over 40 years; Georgia's biopower 4,990.97 x 50,000 x 0.95 x 0.40 x 24.712 / 1,000 = USD 2,343,400; the trough's 9,861 x 128.90425 / 88.5565 = USD 14,353.83 a kW in every state.
- The parameter files against their own arithmetic: coal's taxable share 828 / 1,815 = 0.456198; biopower's 93.0845 / 187.052 = 0.497640; the trough's 34,250,861.26 / 0.075 / 627,029,650 = 0.728320; every state's capital cost the mean of its cities (asserted for each case's state). The rule counts the note gives (coal 23, biopower and the trough 25) are the file's.
- **The older types:** `older_unchanged.py` compares the seventeen earlier cases' 7,593 figures before coal (`1c7fcd7cc^`) and now: 7,499 equal, 90 differ, all in one case (Cape Station, Utah geothermal, income tax and its sums), 4 states-chart entries reordered. The 90 are not the new types' doing: `page_figures.json` had not been redrawn since Utah's credit fix of 16 November (`2bd52e91a`, session 7016), and the coal commit's redraw brought it to what the page already showed (USD 23.4 million). The page's older figures did not move.
- **Held grids:** the new types read no price; none of the eleven commits adds a NYISO, ISO-NE or MISO figure to a file, chart or download.
- **The 16 November read's word fixes:** the severance cell reads "none" for every plant that burns no gas and names the coal and biomass not modelled (row 6's distinction holds); the property hovers follow the rule's own words for the new types as for the old (row 7). Nothing of rows 1 to 13 is undone.

### Findings

1. **Seven states' rules for a gas plant, and sixteen states' machinery exemptions, are not given to the new types, though their words reach every generating plant.** Severity: high for a fiscal analyst in those states. Section 14 says coal takes "the rules whose words reach every generating plant" and leaves out "Texas, California, Tennessee or New Mexico, whose rules' words name the kinds of plant they were read for". The rules' own words: California's is Proposition 13's 1 percent of every property's value; Tennessee quotes the Comptroller on "Power companies, including hydroelectric, steam, and atomic power"; New Mexico's puts the plant in asset class 49.13 (steam production plant, the coal plant's own class); Texas's is Tax Code 23.01's market value of all taxable property. Two more states the note does not name are left out too: Washington ("Steam & Gas fired") and West Virginia (electric power generation, NAICS 2211, and the business and occupation tax on generating capacity, Code 11-13-2o). At the page's defaults (`measures.out`, each gas rule extended as it stands): California coal USD 38.3 million in the first operating year (1,533.4 million over 40 years, present value 446.4 million) where the page shows none, biopower 3.4 million, the trough 14.4 million; Washington coal 26.5, biopower 2.3, the trough 11.9; West Virginia coal 38.4 (property and the capacity tax), biopower 3.4, the trough 17.1. Tennessee, New Mexico and Texas hold no default levy: nothing moves there until the reader types one. Sales tax: of the generating-machinery exemptions held for gas in sixteen states (Georgia's letter ruling names NAICS 22111, electric power generation), none is given to the new types; their sales tax line reads "before exemptions" (the label is honest). Test `tests/test_audit_changed_1.py` on `wip/audit-changed-1` (passes on main). **For Samuel's ruling:** extend the seven states' gas rules (and the machinery exemptions) to coal, biopower and the trough? Default "left as it is"; effect at the defaults as above, California, Washington and West Virginia only.
2. **Biopower's size, cost and life hovers named EIA's study for AEO2025; its case is the AEO2020 study's.** Severity: medium (a source named wrongly on three hovers of every biopower view). `forecastui.ts`'s `aeo()` reads a technology's `source_url`, but `forecastdata.ts`'s `params()` dropped `source_url` when it slimmed `eia_capex.json`, so `aeo()` always fell back to AEO2025: drawn on main, "EIA's case size for this technology, 50 MW (capital cost study for AEO2025, case 13)" (`draw2_before_main.out`). Decision 25 says "The page names the study in each of the four hovers". With it: the page's source line named only the AEO2025 study for capital cost, construction time and life (biopower takes AEO2020's; the trough NREL's reference plant and JEDI's one construction year), and the Operating spending hover said JEDI's costs are "of 2010 to 2017" (the trough's model is in 2009 dollars). Fixed in words: `params()` keeps the address, the source line names the three studies, the hover gives each model's dollar year. Drawn with the site's own Forecast view for coal, the trough, biopower and wind (`draw2.out`). Test `tests/test_audit_changed_2.py`; the ten test files naming the changed files pass, `test-forecast.test.mjs` 55 of 55. `wip/audit-changed-2`, words, for landing.
3. **The method note and the replication's Georgia case said things the code does not do.** Severity: low (internal note). Section 1 listed four technologies; section 2 gave every capital cost as 2023 dollars from four tables (biopower's are the AEO2020 study's 2019 dollars, coal's Table 1-1); section 3 said JEDI's dollars are "wind 2017, the others 2010" (coal 2011, biopower 2012, the trough 2009); section 14 left Washington and West Virginia out of the states whose gas rules coal does not take. The case `biopower_nd_ga` was described, in the note, `impact-figures.mjs` and `page_figures.json`, as "B in Georgia at the reader's 1.2 percent over 30 years": Georgia's valuation is held for biopower, so the page neither offers nor uses that rate, and B's figures are Georgia's valuation (USD 2,343,400 in the first year). Fixed in words; test `tests/test_audit_changed_3.py`; the 14 test files naming the note, the replication or the method notes pass. `wip/audit-changed-3`, words, for landing. (Finding 1's test is written to hold before and after this lands.)
4. **The CSP trough's capacity factor hover printed 0.417478 while the field and the arithmetic use 0.4175, and did not say one California site's sun stands for every state.** Severity: low. `defaults()` rounds to four places (the page's inputs key for the trough carries 0.4175); the saved project's site is California at 7.65 kWh a square metre a day of direct sun, and North Dakota's production tax falls on the same 365,730 MWh a year as Arizona's. Fixed in words (the field's figure, the workbook's in brackets, "The same figure in every state: where the direct sun is weaker a trough makes fewer MWh than this"); drawn for the trough in North Dakota and Arizona and coal in Wyoming (`draw4.out`). Test `tests/test_audit_changed_4.py`. `wip/audit-changed-4`, words, for landing.
5. **Coal's capacity factor, 0.85 (JEDI's 2016 workbook default), is near twice what the US coal fleet ran at in 2025.** Severity: medium where a production or kWh tax applies (Iowa, Montana, South Carolina). EIA-923's 2025 US coal net generation, 734,928,492 MWh, over EIA-860M's coal nameplate (181,826.5 MW operating in September 2026, 2,626.0 MW more retired from January 2025) gives 0.455 to 0.461 (`coal_cf.out`). The hover says it is JEDI's default, so the page does not misstate it. Test `tests/test_audit_changed_5.py` on `wip/audit-changed-5` (passes on main; its fleet check skips where EIA-923's table is not beside the checkout). **For Samuel's ruling:** take the fleet's 2025 factor for coal's taxes? Default "left as it is"; effect on the page's Iowa case: USD 2,903,940 a year becomes 1,553,907 to 1,576,349.

### Open, for a machine that holds what this one does not (data requests)

- **JEDI's fuel in its operating effects.** The page says the coal and the biomass burned are "not modelled"; that holds for taxes, but JEDI's biopower operations show 1.37 to 1.73 supply-chain jobs a MW against 0.50 on site (North Dakota, Georgia; the gas model, with its local fuel at 0, shows 0.08 against 0.05), which suggests JEDI's feedstock purchases are in its operating jobs. Request: read in the biopower workbook (`01d-jedi-biopower-model-rel-b12-23-16.xlsm`) the feedstock cost and its local share at the saved project, and in the coal workbook the fuel cost and its local share; if either is above 0, the hover's "not modelled" needs a words fix (the fuel's jobs are in JEDI's operating figures, its taxes are not).
- **The trough's cost and sales tax.** The `TROUGH.capex` hover says NREL's USD 9,861 a kW "Excludes owner's costs, sales tax and financing"; the note quotes the report on owner's costs only. Request: read NREL/TP-550-47605's cost table (request 496's copy): if the USD 1.016 billion includes a sales tax line, the trough's sales tax (Arizona USD 89.3 million over construction) counts it twice and the hover's words are wrong.
- **The 2025 coal fleet** is bracketed here from the September 2026 inventory and the retired table's two years; the data machine could give the exact mean 2025 nameplate.

What was not done: `coal_ga_ia`'s jobs, earnings and income (JEDI's coal rows for Georgia and Iowa are not on this machine); the states chart (`states:*` figures) of the new cases; the external numbers each parameter cites (EIA's case 1 and case 13 tables, NREL's report) were not fetched, only checked against the files' own quotes.

## /companies, changed since its audit of 26 November

Read as the audit read it, a fund analyst who screens companies and quotes a company's MW or rank, on what changed: the page files rebuilt on 26 November at 22:06 UTC (`8bfc0cc50`, the audit's own data request 52), and `d6dc93397` (each field named for a screen reader, `autoComplete="off"`, no figure). The audit's seven word fixes (`15f65f3f3` to `553185f5e`, merged as `6a395e269`) are its own landing and are not re-read except to check they still hold.

### What changed in the files

| | Before (16 November) | After (26 November) |
|---|---|---|
| Listed, directory, held only | 12,724; 14,033; 1,309 | 12,708; 14,017; 1,309 |
| Held links | policy_actions 3,249; the other four unchanged | policy_actions 3,351 |
| Kinds | developer 1,192, other 2,707 | developer 1,175, other 2,708; the rest unchanged |
| Grids | ERCOT 2,073 | ERCOT 2,056 (the ERCOT queue of 23 November); CAISO, NYISO, PJM one more each |
| EIA-860M operating | as of September 2026 | **as of October 2026** |
| EIA-860M planned | as of September 2026 | as of September 2026 |
| Generators both operating and planned for one company | 0 | **61** (5,906.7 MW, 51 companies) |
| MW moved by 1 MW or more | | 105 companies (operating 62, owned 5, queue 38); 30 ids new, 46 gone |

(`overlap.py`, `overlap.out`; the rebuild's own report is `docs/reviews/answers-c701-2026-11-26/companies_report.txt`.)

### The arithmetic re-done

- The audit's restatement (`restate.py`, standard library, the links alone) and its comparison (`compare.py`) were run unchanged on the rebuilt files, with the default view and three company pages drawn again by the site's own code (`draw_companies.mjs`): **204,019 keys compared, 8 gaps** (`compare_now.out`): 3 footprints by 0.1 MW (the builder sums parts already rounded), 3 drawn cells by 1 MW (the page rounds a figure the file rounded), Florida Power and Light's owned share (1,148 against 1,147, the same double rounding), and the power-marketer choice the page does not offer (the audit's finding 5, for ruling). The audit found the same kinds of gap, 9 of them, on the old files.
- The rebuild report's double count (106 companies, 360 generators) is the files'; summed unrounded it is 62,735.8 MW, which the weekend page's "62,736 MW" still rounds to.
- Each held link count, kind count, grid count and the listed count above is the index's and the shards' own (`heldscan.out`).

### Each sentence that states a count or a date

Every count on `/companies` and a company's page is computed from the index at draw time (the hold's sentence, "8 of the 13 tables", the kinds not offered, the count line); none is typed. The method note's figures are each dated "in the page files of 16 November 2026" (62,736 MW, 651 of 5,680 owner rows, 1,015 of 2,031 addresses, 439 power marketers, 958 and 3,249 links): true as dated, and older than the files a visitor is served; on the rebuilt files they are 62,735.8 MW, 646 of 5,680 at 334 companies, 1,015 of 2,031, 439, and 958 and 3,351. Not a branch: each is dated.

### The audit's landed word fixes, still true

The seven `tests/test_audit_companies_*.py` pass on main with the rebuilt files. Policy actions are still held (3,351 links, every company 0, the choice finds none, the lead says so); the hold's sentence says links; the source line's "8 of the 13" is computed; the group hover, the kind hover (power marketer still unoffered, still named), the owned-share and address hovers and the companies tab's two sources still describe what the code does.

One older branch no longer shows what it says: `wip/audit-companies-8` (finding 2's ruling test, not for landing) asserts DTE Electric enters the first 10 without the double count; on the rebuilt files it is RWE Americas (the test fails at that line). The weekend page already says "RWE Americas in for PacifiCorp, not DTE as the audit said" and has `wip/ready-companies-footprint`; nothing to do but not to land `-8`.

### The hold

No link, name, kind basis or parent basis from the five held tables (datacenter facilities, datacenter projects, energy deals, the NYISO queue, policy actions) in the 12,708 companies; no deal, facility or policy figure above zero; held counts by table only (`heldscan.out`). No table of MISO or of the Virginia SCC is read (`warehouse/metadata/paused_sources.csv`). The NYISO grid tag is EIA's balancing-authority code, public, as before.

### Findings

| # | Severity | Finding | Effect | Fix | Branch |
|---|---|---|---|---|---|
| 31 | Medium | The rebuilt files read EIA-860M's operating inventory of October 2026 and its planned inventory of September 2026: a generator that began operating in between is operating and planned MW at once, and twice in the footprint | 61 generators, 5,906.7 MW at 51 companies; 29 companies' planned MW is all already operating; first 10 unchanged, 7 of the first 50 change places | figures: test only, for ruling; a rebuild | `wip/audit-changed-31` (`c0f7b527b`) |
| 32 | Low | The source line called EIA-860M one "monthly inventory" and a company's Planned hover said "planned generators it would operate", while the two sheets are of two months | words on every page | words | `wip/audit-changed-32` (`b2b1e5ea0`) |

#### 31. Operating and planned of two months (Medium)

- **Where.** `site/data/companies/` (index's `sources`; every shard's links), built by `warehouse/derived/companies_page.py` from `company_links`.
- **Why it is wrong.** The rebuild read `eia860m_operating_generators` as of October 2026 and `eia860m_planned_generators` as of September 2026 (the index's own source lines). Generators on September's planned list that EIA's October inventory shows operating are in both: Entergy Texas's three Orange County units (1,306 MW, operating from October), Orsted's Revolution Wind (715 MW), 174 Power Global's 300 MW and 58 more. Before the rebuild both sheets were of September and no generator was in both. The states page files of 28 November read a consistent pair: none of these 61 generators is in their planned MW (Texas's planned gas for 2026 is 9.9 MW; Rhode Island has no 2026 line), so the desktop now holds October's planned sheet and only the company files are behind.
- **The test.** `tests/test_audit_changed_31.py`: the two months, the 61 generators and 5,906.7 MW at 51 companies, the two largest, the 29, the order (passes on main; fails once the overlap is gone).
- **For Samuel's ruling.** Default "left as it is". The other choice: the desk rebuilds `site/data/companies/` from the current tables (`companies.py` under the lock, then `companies_page.py`), which takes 5,906.7 MW out of planned MW at 51 companies; the first 10 by footprint stay, 7 of the first 50 change places. Data request below.

#### 32. The two months said (Low, words)

- **Where.** `site/app/companies/page.tsx` (the source line), `site/app/companies/[id]/page.tsx` (the Planned headline's hover), `site/lib/companydb.ts`, `docs/methods/companies.md`.
- **The fix, words only.** `vintageWords` builds the sentence from the index's two source lines and is empty while they agree: "EIA-860M's operating inventory here is of October 2026 and its planned inventory of September 2026, so a generator that began operating between the two is counted in both, in operating and in planned MW." Printed after the source line and in the Planned hover; the method note gives the size. Once the files are rebuilt the sentence goes by itself.
- **Drawn and read.** `/companies`, `?has=policy`, Florida Power and Light, Google, Constellation and Orsted (`eia-66027`) drawn with the site's code (`draw_b32.out`, `draw_b32_index.txt`): the sentence read once in the source line and in Orsted's Planned hover; the index's drawing differs from main's by that sentence alone; no em dash. Tests: the new test and the 14 older files that read the changed files (the seven companies audit tests, `test_session11000_companies_fields`, `1878`, `3304_companies`, `5160`, `7001_companies`, `142`, `147`) pass, and `site/scripts/test-companies.mjs` 10 of 10.

### Landing, rulings and data (for the main session)

- For landing (words only): `wip/audit-changed-32` (`b2b1e5ea0`).
- For Samuel's ruling, default "left as it is": `wip/audit-changed-31` (`c0f7b527b`), not for landing: rebuild the company files so operating and planned are of one month: 5,906.7 MW out of planned at 51 companies, the first 10 unchanged, 7 of the first 50 move.
- Data request: rebuild `site/data/companies/` from the tables as they stand (EIA-860M operating and planned of the same month), and report the two source months, the generators in both (expected 0), the listed count and the first 10 by footprint.
- Not to land: `wip/audit-companies-8` (its DTE line is false on the rebuilt files; `wip/ready-companies-footprint` replaces it).

Evidence: `docs/reviews/changed-since-audit-2026-11-28/companies/` (`overlap.py`, `overlap_rank.py`, `heldscan.py` and their outputs; `compare_now.out`, `restate_now.out`, `draw_now.out`, `draw_b32.out`, `draw_companies.mjs` with the Orsted page added; the audit's `restate.py`, `compare.py` and `register.mjs` are in `docs/reviews/companies-model-audit-2026-11-26/`, run from `runs/c10228/` of a worktree).

## What a battery earns (`https://erw-flame.vercel.app/cost-of-power/battery`): the newer window

Read as the storage developer's analyst of the 20 November audit, against that audit. What changed since it (`ebbea028d`): `bc6412977` (the public dispatch file, the replication's figures, both do-files, the cross-check, the note's dated paragraph, the check script: the window November 2025 to October 2026, finding 11 of the audit), `bbc0fd205` (the note's section 11.2 and the review pack follow), and the daily run of 27 November replayed as `15511cb2e` (the steps file built again). No commit touched the page's code, the model (`warehouse/derived/battery_stack.py`), the finance (`site/lib/battery/finance.ts`) or `site/lib/batterystack.ts`. Evidence: `docs/reviews/changed-since-audit-2026-11-28/battery/`.

### The arithmetic of what changed, re-done

- `restate.py` (standard library; none of the site's or the model's code) reads `site/public/battery/erw_2026_battery_dispatch.csv`, recomputes each hour's revenue from its prices and decisions, sums the twelve months marked `in_last_twelve` (2025-11 to 2026-10), and writes the finance again from the note's section 11.1 (capital cost 1,110, fixed O&M 22, 20 percent debt at 8 percent over 20 years, degradation 2.6 percent, life 20, hurdle 12).
- **16 of 16 figures agree with `replication/battery/page_figures.json`** (`restate.out`): USD 80.40 per kW (80.401608 unrounded), 8,040,161 for 100 MW, energy 5,351,033, ancillary 2,689,128 (Regulation Up 648,994, Down 998,020, Responsive Reserve 382,598, ECRS 200,672, Non-Spin 458,845), 33 percent from ancillary services, debt payments 2,261,119, coverage 2.58, NPV USD -704.23 per kW, IRR -9.3 percent, breakeven toll 4.19, the bad month USD 475,477 (December 2024, the 4th of 36 by nearest rank).
- The do-files' NPV for 100 MW, USD -70,423,260, is the file's revenue column; from price times decision it is -70,423,264 (the decisions are printed to six decimals: the two sums differ by USD 0.005 per MW over the year). Both round to the page's -704.23 per kW.
- `restate2.py`, from the steps file and the same finance: every figure of the note's section 11.2 for the new window agrees: ERCOT day-ahead 72.59 and coverage 2.24; CAISO foresight 80.12; CAISO day-ahead 65.96 and 1.94; 50 percent contracted at USD 10: coverage 3.46, NPV USD -51.46 million; capital cost 620: NPV -23.77 million, IRR 1.8 percent; the sensitivity's first two rows (cycles a day: -10.93 and +1.37 million; capital cost: 9.52 million), degradation's larger move 2.98 million; 92 percent and 2 cycles 87.18; 1.5 cycles 82.54.
- `replication/battery/replicate.py` on today's files: 22 of 22 inside the tolerance (`replicate.out`).
- The steps file's default cell equals the dispatch file month by month, days included, in both the file of 26 November and the replay of 27 November (`restate.out`, last lines). The replay moved no ERCOT cell and no CAISO foresight cell; it moved CAISO day-ahead a month on (finding 11).
- **Held grids:** the dispatch file is ERCOT's alone (HB_HUBAVG) and the steps file holds ERCOT and CAISO only. No NYISO, ISO-NE or MISO value is in either.

### The words that changed

- The note's dated paragraph (`docs/methods/battery_earns_algorithm.md`, line 11) states the new figures correctly and keeps the old ones as the record of the old window; section 11.2's closing lines do the same. The cross-check's "ours" cells (`docs/methods/crosschecks/battery.md`) are the new figures and the gap to the ATB's coverage, +0.58, is right.
- The page's own words carry no figure of either window (no 81.40, 80.40 or window name in `site/app/cost-of-power/battery/` or the libraries): its headline and window come from the live table.
- **The battery audit's word fixes have not landed.** `wip/audit-battery-1` to `-11` are all off main, so none can have gone stale on the page; but see finding 13.

### Findings

**11. The steps file's builder takes a running month the page does not take (Medium; code, test only).**
- **Where.** `warehouse/derived/battery_dispatch_export.py`, `held` (from 90 percent of a month's days, "the page's rule"), `last_twelve` and `last_36`, which `warehouse/derived/battery_scenario_steps.py` uses. The page: `site/lib/batterystack.ts`, `lastTwelve` and `last36` (the newest month that is whole, every day solved or left out; sessions 195 and 1892), and `stepState` in `site/lib/battery/finance.ts`.
- **What happens.** The daily run's steps file of 2026-11-28T04:54:10Z (replayed as `15511cb2e`) holds CAISO's day-ahead cases for 2023-12 to 2026-11, November with 27 of 30 days solved. The page's window is still 2023-11 to 2026-10, so `stepState` finds 2023-11 missing and returns "months": at 2, 4 and 8 hours of CAISO day-ahead the round-trip efficiency and cycles controls offer only the model's own step, and the foot reads "The other steps are held for months to November 2026; the table now reaches October 2026", the wrong way round (`steps_months.out`).
- **How often.** On every month's last days, from the day the running month reaches 90 percent until it ends, for every case whose newest month gets there first (today CAISO day-ahead; ERCOT's November cannot, finding 14).
- **The test.** `tests/test_audit_changed_11.py` on `wip/audit-changed-11`: the builder's `last_twelve` on a 36-month history with a running month at 27 of 30 days must end at the newest whole month (it ends at the running month); and every case of the committed steps file must hold the months the page needs (CAISO day-ahead does not). Both fail.
- **Not fixed.** The fix is in the builder (apply the page's whole-month rule), then the data machine writes the file again. No default figure moves; the two controls come back for CAISO day-ahead. A row for the desk.

**12. The two do-files dated their new expected values 19 October 2026 (Low; words, fixed).**
- **Where.** `replication/battery/replicate.do` and `site/public/battery/erw_2026_battery_replication.do`, line 11: "the Python mirror beside it printed these lines on 19 October 2026", over the values `bc6412977` wrote on 26 November for the window November 2025 to October 2026 (80.40, 2.58, -70,423,260, -9.3). On 19 October the lines were those of the window October 2025 to September 2026.
- **The fix.** The line names the window and the day the values were written, and keeps the old day as the old window's. The session 304 heading `test_session304` pins is unchanged. A download, not a page: read once as the served text, not drawn.
- **The test.** `tests/test_audit_changed_12.py` on `wip/audit-changed-12` (3 passed), with `test_session304`, `263`, `178`, `1488`, `422`, `582`, `7504_battery_customer` and `7505_battery_awards`: all pass.

**13. The battery audit's unlanded word branches cite the old window in the note (Low; no branch, for the main session).**
- Branches `wip/audit-battery-1` to `-6`, `-8`, `-9` and `-10` each add one line to the note that quotes the window October 2025 to September 2026 (81.40 per kW, NPV -697.80 per kW, and with them 88.81, 83.02 or -845.78). The note's dated paragraph names 81.40, 8,140,219, 2.63, -69.78 and -8.8 as the old window's, but not -697.80 or the measured values. The weekend page asks Samuel to request all eighteen word branches with one word. When they are requested, each added line should say "on the window October 2025 to September 2026" (or be measured again on the new window); the page-side text of branches 5, 6 and 10 carries no figure of either window and needs nothing.

**14. ERCOT's reserve prices stopped on 30 October (data; a request, no branch).**
- `coverage.csv`: `ercot_as_prices` newest hour 2026-10-31T04:00Z (30 October 23:00 Central), retrieved 2026-10-30T15:03:44Z. `run_status.csv`: no successful pull after 30 October; one failure on 5 November (HTTP 503 from ERCOT's document list, report 13091), no run recorded since. Both steps files of 26 and 28 November name `ercot_as_prices 20261030T150344Z`.
- Effect on this page: 31 October 2026 is left out of the window (the dispatch file's header: "1: 2026-10-31 ancillary"), so October holds 30 solved days; ERCOT's November cannot enter the window when it ends, and the headline will stay at November 2025 to October 2026. The page's months CSV carries the left-out day ("days left out"). Other readers of `ercot_as_prices` were not checked here.

### What was checked and found right

- The window's months (2025-11 to 2026-10 marked in the file; 36 months 2023-11 to 2026-10, 1,095 days), the left-out day named in the file's header, the bad month's month and rank, the share, the debt payment and the toll (unchanged at 4.19, which depends on no revenue).
- The cross-check's coverage gap (+0.58 to the ATB's 2.0) and the note's section 11.2 table and closing line.
- No held grid's price in the dispatch file, the steps file or the replication.

## The policy monitor (`https://erw-flame.vercel.app/policy?view=monitor`): the large-load orders back

Read as the regulatory affairs lead of the 26 November audit, against that audit. What changed since it (`644f18423`), besides its own six word fixes (branches 1 to 6, landed through `wip/audit-policy-words`): `002a964cf` (the daily builder `warehouse/policy/monitor_site.py --daily` rebuilds `utility_large_load_rule_changes` from the archive when the runner lacks it; `monitor.json` rebuilt: the audit's data request 26); the daily file of 27 November (`830eec3c6`); `b94bb82aa` (six utilities read, one public and one held rule added); `0ccb66d3e` (four laws read again as in effect: the audit's data request 27); `bbc0fd205` (the changes kept at 13 November). Evidence: `docs/reviews/changed-since-audit-2026-11-28/policy/` (the file copies the scripts read are not kept: `git show <commit>:site/data/policy/monitor.json` for `644f18423`, `002a964cf` and `830eec3c6`, and `git show 644f18423:site/data/siting/large_load_rules.json`, written beside the scripts, give them again).

### The arithmetic of what changed, re-done

- **Counts of the file at the audit, after the fix and today** (`restate.py`, standard library, from the method note's words; `restate.out`):

| `monitor.json` | Built | Documents | Records | Large-load documents (records) | Shown as the view opens | Not scored |
|---|---|---:|---:|---|---:|---:|
| At the audit (`644f18423`) | 2026-11-25 | 2,127 | 1,568 | none | 295 | 56 |
| After the fix (`002a964cf`) | 2026-11-26 | 2,142 | 1,578 | 15 (12 records, 10 of them only large-load) | 295 | 66 |
| The daily run (`830eec3c6`, today's) | 2026-11-27 | 2,151 | 1,584 | 15 (the same 12 records) | 295 | 72 |

- The fix added exactly 15 documents and 10 records on the same inputs, as the audit's finding 2 measured. Of the 12 records holding a large-load order, two hold Federal Register documents too and take their score (FERC EL26-71, CAISO's, significance 5, shown before and after; EL26-67, 3); the ten others have no score and are hidden as the view opens, as the landed hover now says.
- **The page's own functions against an independent restatement, on today's files** (the audit's `page_figures.mjs`, run with the site's code through `site/scripts/tsx-register.mjs`, and its `restate.py`, both unchanged, page's day 28 November 2026; `page.json`, `restate_keys.json`, `compare.out`): **541 of 542 shared keys equal.** The page shows 295 of 1,584 records; the past week runs 20 to 27 November with 5 records shown; the month ahead holds 22 dated steps and the floor hides 102 (94 at the audit). The one difference is the week's first day: 20 November on the page, 21 in the restatement, which reads the old hover's seven days; the page's hover now says eight calendar days (word fix 2), so the page and its words agree. The restatement's 30 extra keys are its reading of "changes in the last 90 days" to the page's day, which the page no longer claims (word fix 3).
- **Large-load file** (`largeload.py`, `largeload.out`): `site/data/siting/large_load_rules.json` built 2026-11-26 14:56 UTC: rules 101 public and 23 held (100 and 22 at the audit), changes 94 and 4 (the same, every one dated 18 August to 13 November 2026), laws 27 and 1; laws in effect 14 and enacted 2 (10 and 6 at the audit: Maryland S.B. 937 and H.B. 1532, Minnesota H.F. 16, Kansas S.B. 98 moved).
- **Paused publishers and held grids.** No source address in the monitor's file is on a paused host (`misoenergy.org`, `scc.virginia.gov`) or on ISO-NE's or NYISO's; MISO, NYISO and ISO-NE appear only as grids named by FERC's and DOE's own public documents (4, 3 and 2 records, as at the audit). The large-load orders added are FERC's, PJM's, SPP's, ERCOT's, the PUCT's and the Pennsylvania PUC's. Nothing held entered.

### The landed word fixes, read again after the change

1. The floor and Reset hovers ("not scored at all ... the grid operators' and FERC's large-load orders, which are never scored"): true; the ten large-load-only records have no score. A record that also holds a scored Federal Register document takes that score (EL26-71, EL26-67); the hover speaks of the orders, which stay unscored.
2. The past week, eight calendar days: true (20 to 27 November).
3. The laws block's "in the 90 days to 13 November 2026": true, because the changes were held at 13 November for it (finding 21).
4. A status is its newest document's and stays final after its effective date (the note): unchanged code, true.
5. The figures by month add nothing (the note): unchanged code, true.
6. The laws' "enacted" hover: true for the two laws still enacted (Nebraska L.B. 1010 and Virginia's chapters 377 and 378, neither with an effective day printed).
- The note's section on the rule changes ("On 16 November they joined 12 records") is a dated statement and is still the count today: 12.

### Findings

**21. The large-load changes are held at 13 November because three places print that day as a literal (Low; for Samuel's ruling, test only).**
- **Where.** `site/app/policy/StateLaws.tsx` ("in the 90 days to 13 November 2026", the policy audit's word fix of finding 5), `site/app/cost-of-power/LargeLoadRules.tsx` (the table's caption) and `site/lib/largeloadrules.ts` (the changes' CSV header, "15 August to 13 November 2026"). `warehouse/connectors/large_load_research.py` reads `changes_2026-11-13.csv` "while the pages word their window so" (`bbc0fd205`).
- **What a reader misses.** Rhode Island Energy's extra-large load order of 20 November 2026 (RI PUC Report and Order No. 25873, `c701_changes-01`), read and filed in `docs/research/large_load/changes_2026-11-26.csv`, is in no page file; its rule (`c701_unreached-01`) is on the site, so Rhode Island shows one rule and no change.
- **Measured effect of loading it:** Rhode Island 0 to 1 change; the public changes 94 to 95; the window's words would have to read their end from the file (or move to 26 November) on both pages and in the CSV header. Nothing on the monitor's table moves (the change is a state commission's, not one of the fifteen operators' and FERC's).
- **For Samuel:** load the changes of 26 November and word the window from the file, or leave as it is. Default: left as it is.
- **The test.** `tests/test_audit_changed_21.py` on `wip/audit-changed-21`: the three literals and the connector's file name are pinned (pass), and every change of the newest research file must be in a page file (fails: `c701_changes-01`, RI, 2026-11-20).

### What was checked and found right

- The twelve records holding a restored order, by body: FERC 6, PA PUC 2, ERCOT 2, PUCT 1, CAISO 1 (EL26-71, whose newest document is CAISO's). Each body was not checked again against the note's docket rules.
- The daily run kept the fix on GitHub's runner: the file of 27 November names the table for 15 documents.
- The week view's dockets (`state_rules.json`, as of 27 November): one docket of Dominion (EL26-67) no longer marked in motion (91 of 120 in motion, 92 at the audit); a data refresh, not read further.

## /states, changed since its audit of 26 November

Read as the audit read it, a state energy office analyst checking his state's numbers, on what changed: `f86b669e0` (chain 701, 26 November): EIA's prices reached September 2026 while the sales stopped at August, so the twelve-month window ended on a month with no sales and every state's retail figures went blank; the window now ends at the newest month with sales in any of the page's sectors. And the daily replays of `site/data/states/` (`26b00d06b`, `15511cb2e`; files now built 2026-11-28T03:03Z): generation still to August 2026, plants now EIA-860M of October 2026. The audit's six word fixes (`17a83d6aa` to `767fc08e1`) are its own landing.

### The arithmetic re-done

- `restate_retail.py` (standard library, from the method note's arithmetic: revenue is sales times price for the same month and sector, rounded to the dollar; the twelve months' price is their revenue over their sales; the window the newest twelve months with sales), reading this machine's `eia_retail_sales_monthly` and `eia_retail_electricity_prices` (retrieved 5 November, to August 2026): **Texas, Vermont and the United States, five sectors each, 15 of 15 equal to the files to the digit** (sales to 0.1 MWh, revenue to the dollar, price to the cent). Window restated September 2025 to August 2026 in all three, as the files say (`restate_retail.out`).
- Texas as drawn (`draw_now.out`): homes 172.2 TWh, USD 27.52 bn, 15.98 cents; all sectors 534.2 TWh, USD 55.14 bn, 10.32 cents. Vermont: all sectors 5,486,007.8 MWh, 20.18 cents. The United States: 4,122,912,131.8 MWh, 14.15 cents.
- The index's twelve-month all-sector price equals its state file's in **52 of 52** places; none is null (before the fix all 52 were blank in the files of 26 November).
- The rule's edge, read in the code: the end is the newest month with a sales figure in any shown sector; a sector without that month is then blank for the twelve months, never filled. `tests/test_session10000_states_last12.py` holds it on made-up frames; not met in the 52 files.

### Each changed sentence against the code

| Sentence | Where | After the change | Verdict |
|---|---|---|---|
| "what each sector bought and paid, September 2025 to August 2026" | the sector table's caption | `last12.from` and `to`, the window with sales | right |
| "Average retail price, all sectors ... the last twelve months" | the headline | the same window; the generation headline's window is the same months | right |
| "... as the ERW's table eia_retail_sales_monthly holds it (newest: 2026-09)" | every retail hover (23 on the default view, 48 on Vermont with the United States) | `vintage` is `months[-1]`, the later of the two tables (the prices'); the sales table's newest is 2026-08 | **finding 41** |
| "The headline figures and the sector table are the newest twelve months the file holds" | the decision `twelve-months` | the file holds September (prices); the sector table ends in August | **finding 41** |
| "A twelve-month window is the newest twelve months the part holds" | `docs/methods/states_page.md`; the contract's "the newest twelve months" | not of retail now | **finding 41** |
| "Customers, August 2026" | the sector table's head | the sales table's newest customers month | right |

### The audit's landed word fixes, still true

`tests/test_audit_states_1`, `2`, `3`, `5`, `7`, `8` pass on main with the replayed files: trade out less in, hydro without pumped storage, pumped storage in Oil and other and no rooftop solar, EIA's estimates and revisions, Puerto Rico in EIA-860M, a small figure printed as zero (Texas's transportation sales still 0.0 TWh and USD 0.00 bn, as the decision says). The generation hovers' "summed over the months EIA prints" is untouched code.

### The hold

`f86b669e0` touched only the retail builder, the 53 state files and one test. Every retail figure is EIA's Form EIA-861M; the grids reach the page only as names in EIA's county table, as the audit found. The plants part (October's operating and, by the test below, October's planned) is EIA's. No operator's held table is read. The plants' pair is consistent: none of the 61 generators the company files count both operating and planned is in any state file's planned MW (Texas's planned gas for 2026 is 9.9 MW; Rhode Island has no 2026 line, where Revolution Wind would be).

### Findings

| # | Severity | Finding | Effect | Fix | Branch |
|---|---|---|---|---|---|
| 41 | Low | Since the window ends at the newest month with sales, the retail hovers name the sales table with the prices' month, and the decision, the method note and the contract still say the newest twelve months the file holds | 23 hovers on the default view say 2026-09 for a table whose newest month is 2026-08 | words | `wip/audit-changed-41` (`4f8f347e3`) |

#### 41. Each retail table with its own newest month (Low, words)

- **Where.** `site/app/states/page.tsx` (`srcOf` on the retail part: the headline price, the sector table, the two charts, the side-by-side prices), `site/app/states/Decisions.tsx`, `docs/methods/states_page.md`, `docs/state/page_files_states.md`.
- **Why it is wrong.** The builder's `vintage` is `months[-1]`, the later of the two tables' months. Before 26 November the two ended together; since EIA's prices ran a month ahead, the hover on every sales figure says `eia_retail_sales_monthly` holds September 2026, while it holds August and the twelve months end there.
- **The test.** `tests/test_audit_changed_41.py`: the files' window, vintage and the empty September sales (passes on main); the words (fails on main).
- **The fix, words only.** `retailNewest` (`site/lib/states.ts`) reads each table's newest month from the file's arrays; `retailSrcOf` names both: "as the ERW's tables eia_retail_sales_monthly (sales, newest: 2026-08) and eia_retail_electricity_prices (prices, newest: 2026-09) hold them." The decision says the sector table ends at the newest month with sales, a later month's price being on the price chart only; the note and the contract say the same.
- **Drawn and read.** `/states` and `/states?a=VT&b=US` with the site's code (`draw_b41.out`, `draw_b41_default.txt`): 202 and 444 figures equal to main's drawing, key and printed value; 21 and 48 hovers changed, the decision's words; the sentence read once; no em dash. Tests: the new test, the six states audit tests, `test_session5171`, `8014_states`, `142`, `147`, `158`, `160` pass.

### Landing, rulings and data (for the main session)

- For landing (words only): `wip/audit-changed-41` (`4f8f347e3`).
- Nothing for ruling; no data request.

Evidence: `docs/reviews/changed-since-audit-2026-11-28/states/` (`restate_retail.py` and `.out`, `overlap_states.py` and `.out`, `draw_now.out`, `draw_b41.out`, `draw_b41_default.txt`, the audit's `draw_states.mjs`, `register.mjs`, `brand-stub.mjs` as run from `runs/c10223/`).

## The Network view's replay: held prices (`https://erw-flame.vercel.app/network`)

Audits: the Grid tool's (`docs/reviews/grid-model-audit-2026-11-26.md`, at `fed930ae3`) and the price explorer's (`prices-model-audit-2026-11-26.md`, whose ground holds `site/app/network/Network.tsx`). What changed: `4c3abc767` (session 11000: no view draws a price of NYISO or ISO-NE; `HELD_PRICE` in `site/lib/networkV3.ts`) and `8fcf85de3` (done-line request 576: the builders skip a held grid; the hub prices of NYIS and ISNE taken out of 4 public files).

- **The code does what its commit says.** `priceOf`, the live week, the replay of a day and the stories each answer through `unheld`, so a held grid has no ring, no figure and no part in the heaviest ring or the range. Read in `site/app/network/Network.tsx`.
- **The files are clean.** Every `site/public/network/*.json` was read (`netprices.py`): the hub prices are ERCO's (2019 to 23 November 2026), CISO's and SWPP's (from 2 September 2024) and MISO's (from 2 September 2024 to 2 October 2026, kept by its pause and drawn by no view). No NYIS or ISNE key in any file.

### 51. The method note says the files still carry the held prices, and lists the held and paused grids among the rings drawn (minor, words)

- **Where.** `docs/methods/grid_network.md`, read by a visitor at `/data/methods/grid_network`: "That the files themselves still carry the prices is data request 576", and "in the replay, for CISO, ERCO, ISNE, MISO, NYIS, SWPP" as the grids whose outer ring is drawn. A comment in `site/lib/networkV3.ts` said the same of the files.
- **What the code and files do.** Since `8fcf85de3` the files carry no NYISO or ISO-NE price, and no view draws a ring for ISNE, NYIS (held) or MISO (paused). The rings drawn in the replay are CISO's, ERCO's and SWPP's.
- **The fix.** Words only: the two lines of the note and the comment say what the files hold and which rings are drawn; the older pin of session 11000 ("data request 576") still holds. Test `tests/test_audit_changed_51.py` (it also reads every public network file and fails if a NYIS or ISNE price comes back); the 22 test files that name the note or the library, and the five method-note sweeps, pass. The note drawn with the site's own renderer (`lib/markdown.ts`, `render`) and read once: both lines as written, no em dash. Branch `wip/audit-changed-51`.

## The large-load rules file: `/policy` (the laws under the monitor) and `/cost-of-power` (the All grids tab's large-load rules)

Audits: the policy tool's (`644f18423`) and what a datacenter pays (`f241121f8`). What changed in `site/data/siting/large_load_rules.json`: `b94bb82aa` (six utilities read; Rhode Island Energy's order of 20 November and Kansas Gas and Electric's Schedule LLPS added), `bbc0fd205` (the changes stay at 13 November, so the order of 20 November is not loaded as a change) and `0ccb66d3e` (four laws read again: enacted to in effect).

- **The counts are right** (restated twice, independently: `llr.py` here and `largeload.py` in the policy section, which agree): rules 100 to 101 (in effect 52, approved 21, proposed 25, ordered 1 to 2, denied 1), utilities 80 to 81, held rules 22 to 23, changes 94 both times (18 August to 13 November 2026), laws 27 (in effect 10 to 14, enacted 6 to 2). The file's own `counts` block agrees with its rows in every cell.
- **The words hold.** Every count the page prints is drawn from the file; the one fixed number in the note (27 laws and 1 held, `docs/methods/policy_monitor.md` section 18) is still true. The window's literal date is the policy section's finding 21.
- **No held or paused row's figures entered.** The new held row carries its name only; no row's source is the Virginia commission's site (paused).

### 52. The new held row has no state, so the State filter does not find it (minor, a data request)

- **Where.** `c701_unreached-02`, Kansas Gas and Electric Company (Evergy Kansas South), is in the file's `held_rules` with `state` "", `region` "" and `grid` "other". Every other held row carries its state (Tacoma Power's is WA).
- **Effect.** With every state chosen it is counted as the page says (held rules 23). The All grids tab's filter (`filterLines`, `site/lib/largeloadrules.ts`) matches a row's own state and grid, so with Kansas chosen, or SPP, the row is not drawn: a reader filtering on Kansas sees one held rule fewer than Kansas has. No figure of the row is printed either way.
- **Fix.** A data request: the research row's state (KS) and region (SPP) in `docs/research/large_load/utilities_2026-11-26.csv`, the table and page file written again on the data machine. No branch here: the file is the data machine's.

### 53. The research reader still does not bar evergy.com (a process row, not a page figure)

- `docs/research/large_load/notes/kansas_gas_and_electric.md` says evergy.com's terms, "read after the sheet", bar robots, and that `fetch_doc.py`'s barred list "should carry evergy.com; it was not edited in this step". It still does not (`docs/research/large_load/fetch_doc.py`, no "evergy"). The row was kept internal, as the rule asks. A request for the data machine: add evergy.com to the barred list before the next research pass, so the terms are not read only after a document has been fetched.

## `/storage/places`: EIA-860M's October edition (`https://erw-flame.vercel.app/storage/places`)

Audit: the storage audit (`932dd17b1`), which drew the view on the September edition. What changed: the daily replays `26b00d06b` and `15511cb2e` rebuilt `site/data/storage/places.json` on the October 2026 edition (built 28 November 03:20 UTC).

- **The arithmetic of the new file is right.** `places_check.py`: the US line (56,772.2 MW operating in 1,168 units, 156,494.1 MWh over units holding 56,749.8 MW, 64,667.0 MW planned in 482 units) equals the sum of the 44 authorities with "not named" and the sum of the 51 states in all six columns, and the sum of its own years of start. Up from September's 56,120.7 MW and 1,156 units (+651.5 MW, +12 units).
- **The words hold.** The month is the file's (`vintage` 2026-10); the note's line "On the edition of September 2026: 56,120.7 MW ..." is dated and true of that edition.
- **Not re-done.** The October figures against EIA-860M itself: this machine's `eia860m_*` tables are the September vintage. A data request: the October tables to this machine, or `docs/reviews/storage-model-audit-2026-11-26/restate.py` run on the desktop.
- **For Samuel, no finding.** The owners tab still reads `site/data/storage_owners.json`, September 2026, so two tabs of one tool now name two editions (each names its own month).

## `/map`: the October edition (`https://erw-flame.vercel.app/map`)

Audit: the map audit (`c262d51de`). What changed: the replay `15511cb2e` rebuilt `site/data/map.json` and `map_v2.json` on EIA-860M October 2026 and the datacenter vintage of 27 November (`refresh.out`: 627 entries added to the units, one status, "Not stated", gone from the datacenter list).

- **The decisions block's two counts are dated** ("In the inventory of 2026-09, 973 units have none", "net summer capacity is 7.5 percent lower"), so they stay true of the edition they name; a reader of the October map reads them as last month's.
- **Not re-done.** The map's restatement (`docs/reviews/map-model-audit-2026-11-26/restate_map.py`) needs a drawing of the new file; this machine had 356 MB free while three readers ran, so it was not drawn. Left, with the October tables (the same data request as `/storage/places`).

## What a generator earns (`https://erw-flame.vercel.app/cost-of-power/seller`)

Audit: `docs/reviews/generator-model-audit-2026-11-20.md` (`ce6d273b5`). What changed: the daily replays of `site/data/seller/capture.json` and `hybrid.json`, and `8fcf85de3`, which took NYISO's seven year files and ISO-NE's one out of `site/public/seller/prices/`.

- **No held price file is served.** `site/public/seller/prices/` holds CAISO 2024 and 2025, ERCOT 2019 to 2025 and SPP 2025; no public file on main carries NYISO or ISO-NE in its name. The page and both downloads (`tables.csv`, `months.csv`) answer "license needed" for a held grid (`licenseHeldGrid`), as before.
- **The headline's window did not move.** The model's snapshot, `site/data/merchant_snapshot.json`, was built on 4 October 2026, so the page's revenue and coverage are still October 2025 to September 2026, while the capture file holds October 2026 whole; the page cuts the capture figures to the model's months (`capCut`, session 1893), so one page shows one window. The battery page beside it now shows November 2025 to October 2026.
- **For Samuel, no finding.** A data request: the merchant snapshot rebuilt on the data machine for the newest whole month, so the two cost-of-power tools name the same twelve months.

## Daily replays of audited pages: what moved, and the held-grid check

The daily runs of 26 and 27 November rebuilt page files of pages audited on 26 November with the same code. Each was compared leaf by leaf with its audit's copy (`jdiff.py`, `refresh.out`), and every line the changes added to `site/data` and `site/public` (553 files outside the pages audited today) was searched for a held or paused grid beside a price word (`heldsweep.py`, `heldsweep.out`; 24 files hit, each read).

| Page | File | What moved |
|---|---|---|
| `/curtailment` | `free_energy.json` | Same window (twelve months to October 2026); CAISO's October now holds 744 hours, not 720 (a missing day filled), its means moved in the second decimal (218 leaves) |
| `/curtailment` | `where_when.json`, `worth.json`, `ercot.json` | CAISO's November so far (vintage 26 November), October's battery totals in the fifth figure, ERCOT's hours to 27 November |
| `/prices` (the map) | `regions/prices_map.json` | The day moved to 26 November, Thanksgiving: "the day has no on-peak hour (a weekend or a NERC holiday)", which is right for that day |
| `/storage` | `storage/places.json` | The October edition (above) |
| `/map` | `map.json`, `map_v2.json` | The October edition (above) |
| `/industry` | `industry.json` | One note's words (the industry audit's own fix reaching the file) |
| Grid tool, `/demand`, `/events` | `regions/authority`, `demand`, `forecast`, `mix`, `events`, `trade`, `grid_network.json` | Newer days, same code |
| `/queues` | `queue_places.json` | Rebuilt, nothing moved |

- **No held grid's figure entered with these changes.** Every hit was one of: a list of source table names; the held grids' own "license needed" or "paused" words; EIA-930 figures of the ISO-NE, NYISO and MISO areas (public); or price-derived figures of ISO-NE and NYISO in `curtailment/free_energy.json` and `seller/capture.json` that were there at both audits and that the pages hold back (the curtailment audit's finding 1 is the one place they reached a page, still for Samuel).
- **Outside any page today.** `site/data/siting/regions/` (chain 760's regions files for the All grids tab, landed 28 November) is read by no page yet; it is part D's. One thing for chain 760's reader: in `op-isone.json` the source `iso_prices_isone` says license "public" and `held` null while the file's price section holds every ISO-NE value as "license needed" (null values). No price value is in the file.

## `/data`: the tables registered since the audit

Audit: the data audit (`a6c8bdc18`). What changed: the release list and license files after each new table (`newtables.py`, `newtables.out`).

- Seven tables were added: `equity_fundamentals_quarterly`, `predict_demand_forecasts` and `predict_price_forecasts` marked in version 1 and public; `eia930_ba_wind_solar_hourly`, `eia930_subba_demand_hourly_2026`, `equity_universe` and `spp_mtlf_hourly` marked held for the package (not on Redivis), each with its reason. The price forecasts' table holds ERCOT's, SPP's and CAISO's hubs only (its description and `docs/methods/predict_price.md` section 1), none held. The rest of the diff is the daily row counts and dates.

## `/learn/problems`: two waiting sets

Audit: the problem sets' (`9d26fdfdc`). What changed: two sets built and waiting for the owner (`9ebf17a24`, `1116413df`): "the ERW forecast's report card" (from `site/data/predict/scores.json`) and "a producer beside the price of oil" (from `site/data/equities/`). Neither is in the index, the data file or the dated edition (`WAITING_SETS`, `site/lib/problems.ts`); each has a page at its address, in review like every page. Both read the files chain 770 audited today.

- **The report card's words on its cuts are the file's.** "The cut hour ... over the last two years" and "the last 730 days of the backtest" are `scores.json`'s own definitions (`cuts`); every figure is a cell of the file, read by place, method, cut and key, with a difference or a ratio.
- **The producer set's rule picks what it says** (`producer_check.py`, `producer_check.out`, from the page files alone): of the 87 companies of "Exploration and production", all with a file, EOG has the largest revenue for the three months to 30 September 2026 (USD 8,549 million; Devon 6,860, Occidental 6,567) and holds every period the set reads. WTI on its three days: USD 97.18, 70.56 and 63.17 a barrel (EIA's spot series, public).
- **Not re-done:** each question's answer end to end (left). The other changes are the phone width (`455961567`) and Pennsylvania's property rule in the replication's inputs (`4d285f28d`, the impact tool's).

## Gate 3 of 28 November (16:47 UTC)

Session 11417, chain 770 part E, the old laptop, read on `origin/main` at `a58515f77` (17:13 UTC). What landed after `8965d8b93` (15:44 UTC): one landing, gate 3 (`e3dad43b7`, "Merge task/c760-g3", the gate head `803a4501f`), and after it only notes, reports and progress files (no file under `site/`, `warehouse/`, `replication/` or `docs/methods/` changed after `e3dad43b7`). Gate 3 brought chain 780's All grids regions section and its six mends (the portable laptop's landing rows 68 to 74), chain 730's forecast files of version 9 (`wip/c730-predict-v9`), the desk's own fixes (`wip/c760-desk1`) and the old laptop's rows 144 to 149. Left out, audited at its gate head: the regions section (`docs/reviews/allgrids-model-audit-2026-11-28.md`); its files on main equal `803a4501f` (checked). Evidence: `docs/reviews/changed-since-audit-2026-11-28/gate3/`.

- No table written, no lock taken, no default moved, no model called, no live service asked, no build, no browser. Charts drawn to HTML with the site's own code.
- **Not landed:** the dates under `/supply`'s storage charts (the portable laptop's row 75, `ada0c9604`, still requested, not an ancestor of main). Nothing of `/supply` changed.

### Each page whose files changed, and what was read

The old laptop's own audit rows 144 to 149, landed exactly as requested, are left out of the table (their landing is checked below).

| Page | What changed | Read |
|---|---|---|
| `/forecast` (`https://erw-flame.vercel.app/forecast`) | Chain 730's version 9 files: `wind_solar.json` from 49 to 52 entries (three generation-only authorities of the Northwest), `shown_for` on every wind and solar entry and on every hub of `price_hubs.json` and `rt_price.json`; `long_ahead.json`, new, which no page reads; the method note's section 30 and its replication | read |
| `/board` (`https://erw-flame.vercel.app/board`) | The desk's: `test-board-1116.mjs` now passes on a file that carries no held grid's figure at all; `price_board.py` carries the spreads from the last run when EIA's fuel prices were not written (the builder only, named in the table's header) | read |
| `/congestion`, `/conditions` | Row 144 only (row 114 inside it) | nothing to read beyond the landing check |
| `/cost-of-power?view=allgrids` (`https://erw-flame.vercel.app/cost-of-power?view=allgrids`) | The back button: two effects hand the entry's own history state back, not null (row 69); the link to the section (part of the section) | nothing to read (no word or figure) |
| The Grid tool (`https://erw-flame.vercel.app/grid`, `/mix`) | The dashed note under a day it does not hold breaks anywhere, its column may shrink (row 70) | nothing to read (layout) |
| Every category chart of twelve columns or fewer (the policy monitor's two, `/cost-of-power`'s cost by year and rank, the seller tab's, and those of `/curtailment`, the board's workbench, the mix and the thesis charts when they hold twelve or fewer) | Names thinned to every k-th where two neighbours would stand on each other (row 71); `/forecast`'s charts pass their own step and do not move | read (drawn) |
| The heat charts (`/cost-of-power`, `/curtailment`, the Grid tool's Clean view) | Column labels 6 px apart, placed under the cells (row 71) | nothing to read (place only) |
| The grouped bars (`/companies/<id>`, the seller tab, `/datacenters?view=grids`, `/deals/capital`, `/explore/demand-growth`) | Each figure raised clear of a figure it would stand on (row 72); on a phone the chart keeps 600 px and scrolls (row 73, `tokens.css`) | read (drawn) |
| No page (the data machine) | A run's reason without a publisher's HTML error page (`iso_prices.py`, `health.py`), the nightly commit's metadata merge (`scripts/resolve_metadata.py`), the large-load research tables' run log in their header, `run_data_machine.sh` | nothing to read |

### The arithmetic of what changed, re-done

- **The longer backtest, section 30, from `long_ahead.json` alone** (`forecast_v9.py`, `long_ahead_detail.py`). 64 places, 320 place-horizons; the chosen method beats the week-ago hour in every year at **301**; the 19 that miss are PSCO at all five horizons (10 of 11 years) and 14 others each one year short (CHPD at 6 and 7 days, GCPD 7, GVL 7, LDWP 6, PACW 6 and 7, PSEI 4 to 7 with 9 of 10, SEC 5 to 7). Median mean absolute percentage error over the span: 7.10 against 9.80 at three days, 7.70 against 9.81 at five, 7.76 against 9.81 at seven; the band holds 76.6 to 80.4 percent, median 78.7. All to the digit. Each year's "beats" flag and count is the file's own comparison; the chosen method has the lower two-year error at 314 of 320, and the 6 others are ties at two decimals where the regression is taken; the ERW line equals the chosen method in every year. The late starts are finding 60. The replication (`replicate_long_ahead.py`, a refit of every window) was not run here: memory.
- **Wind and solar, version 9:** of the 64 places the page draws, **0** changed the entry it shows (the page's `windSolarFor`, rewritten in `forecast_v9.py`); the three new entries reach none (finding 61). AVRN, GRID and GWA carry EIA-930 output only.
- **The hubs:** `price_hubs.json` (4 hubs) and `rt_price.json` (7) hold the same hubs as before, of ERCOT, CAISO and SPP only. The new `shown_for` names exactly the places the page offers each hub on by its own rule (the grid in the hub's id): **11 of 11** (`hubs_shown_for.py`). The comment over `moreHubs` ("neither file says which places a hub is shown for") is now out of date; it is a comment, not a reader's word.
- **The board's file** (`board.json`, built 03:44 UTC): 65 rows name NYISO or ISO-NE, every one "licensed" with no value; the week (11 rows) and the spikes (20) hold none of them; no series file under `site/public/board/s/` is named for a held grid (`board_held.py`). So the desk's new reading of test 1116 ("the file carries none") is true of today's file.
- **The shared charts, drawn at 760 px** (the width a page is first drawn at; `draw_charts.mjs` with the copies of `8965d8b93` beside main's): twelve years, 12 of 12 written before and after; the grouped bars of the read's example (30.82, 37.54, 36.35 and two more groups), 9 of 9 figures, the same text at the same place before and after (the new rule moves a figure only where bars are narrow); the policy monitor's sectors, 12 of 12 names before and 6 of 12 after (finding 62). No figure of any chart is computed by the changed lines: they place names and figures only.

### Each new or changed sentence against the code

- Section 30 of `docs/methods/predict.md`: every count above holds; "Four places begin scoring later in 2016" does not (finding 60). "Nothing in `ahead.json` or `ahead_more.json` changes": neither file changed.
- `wind_solar.json`'s `generation_only` words, "shown on its region's place file beside the region's own entry": no page shows them (finding 61).
- The desk's `price_board.py`: the carried spreads are named in `price_board_spreads`' header through `carried`, as the ERCOT history's rows are; it stops with an error when there is nothing to carry. True as written.
- Chain 780's comments in `Conditions.tsx`, `svgchart.tsx`, `GroupedBars.tsx` and `tokens.css` say what their lines do. One edge the comment of `figureYs` does not name: a raised figure is held at the line under the series' names, so in a group of near-top bars two figures can still meet there (not met in the example).

### Held and paused grids

- **No held or paused grid's figure entered with gate 3 outside the section.** The lines gate 3 added outside the section and the forecast's files name no NYISO, ISO-NE or MISO price (0 hits). The forecast's price files hold ERCOT's, CAISO's and SPP's hubs only. `wind_solar.json` (its MISO entry was there before) and `long_ahead.json` (MISO's, NYISO's and ISO-NE's areas' demand) carry EIA-930's figures, public as every audit has read them. No changed file outside the section reads a datacenter table. Known, not new: the research card's NYISO control (the portable laptop's data request 591).

### Rows 144 to 149 of `docs/state/landing_request_oldlaptop.md`: landed as requested

| Row | Branch, head | Landed |
|---|---|---|
| 144 | `wip/audit-gridviews-words-all` `5f5ea7ec0` (row 114's `f52a015ed` inside) | yes |
| 145 | `wip/audit-board2-1` `ec3d0d0cf` | yes |
| 146 | `wip/audit-board2-2` `bb6c941b0` | yes |
| 147 | `wip/audit-board2-3` `0e4650e09` | yes |
| 148 | `wip/audit-board2-4` `f1806c8c2` | yes, in the builder; on the page at the next board build |
| 149 | `wip/audit-board2-5` `86590b834` | yes, in the builder; on the page at the next board build |

- Each head is an ancestor of `e3dad43b7` and equals its remote branch; every line each branch added is on main and no line it removed stands (`rows_landed.py`). Their 21 test files: 54 passed, 3 skipped (`pytest_rows.out`).
- Rows 148 and 149 change `board_page.py`: `board.json` on main was built at 03:44 UTC, before the landing, so the site's heat rate and retail electricity hovers keep the old words until the data machine builds the board again.
- **Still true:** the board's words (rows 145 to 147) describe `build_week`, `days_of`, `prev_of` and `weekStale`, none changed since; the grid views' words (row 144) read files of `/congestion` and `/conditions` that gate 3 did not touch.

### Findings

60. **Section 30 says four places start their longer backtest late; the file has seven.** Severity: low (the method note). GVL (24 August), the Northwest (7 September), Florida (23 September at six days ahead, 24 September at three) and the Mid-Atlantic (24 October) start by weeks; the Southwest (17 to 25 July), TEPC (5 to 8 July at three to six days ahead) and HST (2 July at seven days ahead) by days, and the section names none of them. Fixed in words, the desktop's note, on `wip/audit-changed-60` (`0ffcbdf8d`); test `tests/test_audit_changed_60.py` (its words part fails on main); the 10 test files that read the note pass (81 passed, 4 skipped). For landing.
61. **The three generation-only wind and solar entries are drawn by no page.** Severity: low. `wind_solar.json` gives AVRN, GRID and GWA `shown_for` `["region-nw"]` and says each is "shown on its region's place file beside the region's own entry"; the page's `windSolarFor` takes the first entry naming a place, the Northwest's own, so neither the Northwest's view nor its CSV holds them. Mean output over the file's history: AVRN wind 254.6 MW, GRID wind 213.6 MW and solar 31.4 MW, GWA wind 34.4 MW, beside the Northwest's 6,036.2 MW of wind and 2,354.0 MW of solar (whether EIA's Northwest total already holds the three was not checked here). Test `tests/test_audit_changed_61.py` on `wip/audit-changed-61` (`66cf4222c`), passes on main. **For Samuel's ruling:** draw the three on the Northwest's view of `/forecast`? Default "left as it is" (the three are in the file and drawn nowhere); the effect is three more wind lines and one solar line on that view, no figure of the Northwest's own moves. A row for the page's owner (the personal laptop) and the file's (the desktop): if left as it is, the file's words should say the page does not draw them.
62. **A chart of twelve names now writes every k-th name when any two neighbours clash.** Severity: low (structure, no word or figure). Row 71's rule takes k from the widest name and applies it along the whole axis: the policy monitor's "Records by the scorer's sector", at 760 px, wrote all 12 names before (Transmission, Transport and Grid conditions on each other) and writes 6 after (Policy, Renewables, Generation, Other, Storage, Transport); Nuclear, Gas, Oil, LNG, Transmission and Grid conditions are on hover and in the Table only. At 1,100 px all 12 are written, as before. Test `tests/test_audit_changed_62.py` on `wip/audit-changed-62` (`ec2626ab4`), passes on main. A row for the chart's mend (the portable laptop, row 71): on a names axis, thin only where names clash, or break a long name onto two lines. Not requested.

### For the main session

- Landing: `wip/audit-changed-60` `0ffcbdf8d` (words, `docs/methods/predict.md`, the desktop's note; no page reads the file).
- Not for landing: `wip/audit-changed-61` (for Samuel), `wip/audit-changed-62` (a row for the portable laptop).
- Data request (the desktop): is AVRN's, GRID's and GWA's wind and solar inside `eia930_region_fuel_hourly`'s Northwest total (the hourly sum of the three against the region less its other authorities, over the last two years)? It decides whether drawing them (finding 61) adds output or repeats it.
- Not done here: the longer backtest's replication; the section's own files (audited at its gate head); each chart page drawn whole (the shared components were drawn with the policy monitor's data and the read's examples).

## Gate 4 of 28 November (18:30 UTC)

Session 11419, chain 770 part E, the old laptop, read on `origin/main` at `4b009a27a` ("Merge task/c760-g4", GitHub run 46172541162; the gate head `011c5dcde`) and again at `cec0c3a90` (18:45 UTC: after it only the desk's answers, notes and progress; no file under `site/`, `warehouse/`, `replication/` or `docs/methods/` changed). What landed after gate 3 (`e3dad43b7`): three branches, `wip/c760-hubs` (the 2018 hub table's note), `wip/c730-predict-v9` (only `replication/predict/figures_long_ahead.csv`: the rest of v9 came with gate 3) and `wip/c760-emis` (EIA's CO2 workbooks of 17 more authorities and 13 regions, weekly, held out of the live set), with the desk's and this chain's documents. The desk's own log (`docs/state/progress_c760.md`): every check passed, 0 snapshot differences in 25 pages, "none acts before tomorrow". Evidence: `docs/reviews/changed-since-audit-2026-11-28/gate4/`.

- No table written, no lock taken, no default moved, no model called, no live service asked, no build, no browser.

### Each page whose files changed, and what was read

| Page | What changed | Read |
|---|---|---|
| Any page | No page file, component, page builder or file under `site/` changed | nothing to read |
| `/forecast` (`https://erw-flame.vercel.app/forecast`) | Only the replication's output, `figures_long_ahead.csv` (7,980 rows); `long_ahead.json`, which no page reads, unchanged since gate 3 | read |
| `/cost-of-power?view=allgrids#regions` (`https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions`) | No file of the section. The data machine gains a Sunday step, `eia930_emissions.py --more --days 10`, whose rows gate 3's regions builder already reads for the carbon column: no figure moves until the first build in December (the section's period ends with the last whole month) | read (finding 70) |
| The Grid tool's authority panel (`https://erw-flame.vercel.app/grid`) | No file. Its carbon line's "not held" reason names the table's coverage, which the weekly step widens | read (finding 71) |
| No page | `hub_history_2018.py`'s note names SPP South Hub from January 2021 (the table, read by no page, is not rewritten yet); `live_set.yaml` keeps the eight workbooks the site reads | read |

### The arithmetic of what changed, re-done

- **The longer backtest's replication against the file the page would read** (`check_long_ahead.py`, `.out`). `figures_long_ahead.csv`'s "file" column equals `long_ahead.json` on main key by key: 4,150 of 4,150 methods, "beats" flags and year counts; 3,830 of 3,830 hour counts, mean absolute errors and percentage errors, to the digit. 64 places, 320 place-horizons, 301 beating the week-ago hour in every year shown, as section 30 says. Every row's "recomputed" equals its "file" (7,980 of 7,980 "True"). The refit itself (three hours on the desktop's tables) was not run here: memory.
- **No figure of any page moved:** no page file changed, and the live set's rule for `eia930_all_emissions` keeps exactly the eight balancing authorities the site read before (`include: ba`, inside the 35-day window, `load.py` `filtered`).
- **Who reads the new rows:** `carbon_intensity.py` (the connector's `FILE` only), `authority_facts.py` (`EMISSIONS_BAS`, the seven), `event_window.py` and `caiso_join.py` (by authority) do not; only `siting_regions.py`'s `build_mix_carbon` does, by design (finding 70).

### Each new or changed sentence against the code

- `eia930_emissions.py`'s new comment ("held out of the live set ... carbon_intensity.py reads FILE only, so neither the live set nor the hourly intensity table grows"): true (above). The table's own header, first line, still says "the seven ISO balancing authorities and the Lower 48" (finding 71).
- `run_data_machine.sh`: the step runs on Sundays (`date -u +%u` = 7), after `dm_authority_facts` and before `dm_siting_regions`; true as its comment says.
- `live_set.yaml`'s comment: true.
- `hub_history_2018.py`'s note ("SPPSOUTH_HUB from January 2021"): the connector writes whatever its `--from` folder holds; the method note `docs/methods/hub_prices_history_2018.md` still names SPP North only, which is what the table holds today. A data request (below), not a fix: the note should change when the table is rewritten, not before.

### Held and paused grids

- **No held or paused grid's figure entered.** The replication file holds demand only (0 rows with a price); its NYIS, ISNE and MISO rows are EIA-930 demand, public as every audit has read them and already in `long_ahead.json`. The weekly workbooks include EIA's regions NY and NE: EIA's CO2 estimates, as for ISNE and NYIS since session 32, and the regions section takes New York's and New England's carbon from NYIS and ISNE (request 589), not from them. No changed file reads a datacenter table or MISO's prices.

### Rows 150 to 160 of `docs/state/landing_request_oldlaptop.md`: none landed

| Row | Branch, head | Landed |
|---|---|---|
| 150 | `wip/audit-changed-2` `e0a08c880` | no |
| 151 | `wip/audit-changed-3` `f7cfaed0a` | no |
| 152 | `wip/audit-changed-4` `3af51d294` | no |
| 153 | `wip/audit-changed-12` `6f727b794` | no |
| 154 | `wip/audit-changed-32` `b2b1e5ea0` | no |
| 155 | `wip/audit-changed-41` `4f8f347e3` | no |
| 156 | `wip/audit-changed-51` `1799c60ff` | no |
| 157 | `wip/audit-allgrids-2` `3e9f6df0f` | no |
| 158 | `wip/audit-allgrids-4` `18ae387c7` | no |
| 159 | `wip/audit-allgrids-5` `20979423d` | no (the desk took its finding "as written" on `wip/c760-regions2`, for the next gate: data request 90) |
| 160 | `wip/audit-changed-60` `0ffcbdf8d` | no |

- No head is an ancestor of main, each equals its remote branch, and no file any branch changed equals main's copy (`rows_and_ready.sh`, `.out`): gate 4 took none of them, and none was asked of it (the gate was cut at 17:21 UTC from the desk's own three branches).

### Ready branches and main

- All 127 `wip/ready-*` branches trial-merged onto main (`git merge-tree`, at gate 3's commit and at main): **gate 4 made no branch conflict.** Ten conflict, the same ten at gate 3, unrecorded until now: since gate 3, `ready-board-week-calendar` (`docs/methods/price_board.md`, `BoardView.tsx`, `Workbench.tsx`), `ready-trader-offpeak` (`BoardView.tsx`), `ready-conditions-screen-hours` (`grid_conditions.md`), `ready-conditions-alerts-by-notice` and `ready-conditions-adder-one` (`grid_conditions.md`, `conditions/page.tsx`), `ready-congestion-places` (`grid_congestion.md`), `ready-congestion-keys` (`congestion/page.tsx`), `ready-congestion-operator-clock` (`grid_congestion.md`, `congestion/Decisions.tsx`); since landing 2 (13:37 UTC), `ready-equities-year-revenue` (`docs/state/page_files_equities.md`) and `ready-board-equities-one-line` (`docs/methods/equities.md`). Each is marked "At landing" on the weekend page.

### Findings

70. **The regions section would print a 12-month carbon intensity from 240 of 8,760 hours.** Severity: medium (a figure, on a page in review). Gate 4's step writes ten days of 17 authorities' and 13 regions' CO2 each Sunday, from 29 November (the UTC days 19 to 28 November first); gate 3's `build_mix_carbon` turns them into the carbon intensity of the 27 places blank today (the 17 authorities and 10 regions: CAL, CAR, CENT, FLA, MIDA, MIDW, NW, SE, SW, TEN) and prints it as the period's ("2025-12-01..2026-11-30" from the first December build) with no floor, while the five years beside it need 80 percent of their hours. From 1 December each of the 27 would rest on at most 240 hours (2.7 percent), all of them late November. Test `tests/test_audit_changed_70.py` on `wip/audit-changed-70` (`033fb7ae4`): the measure passes on main, the finding fails on main. **For Samuel's ruling:** give the figure only at 80 percent of its hours, or have the history pulled whole once (`--more` without `--days`) before 1 December? Default "left as it is": 27 figures appear in December resting on 2.7 percent of their period. A data request for the desk (the builder and the step are its).
71. **Three sentences still say EIA's CO2 table holds the seven ISOs and the Lower 48 only.** Severity: low (words). The Grid tool's authority panel, on 78 authority files ("Carbon intensity not held: EIA's hourly CO2 estimates held by the ERW ... cover the seven ISOs and the Lower 48 only"), the table's header and `docs/methods/emissions.md`'s list of workbooks: each false once Sunday's pull has run. Fixed in words on `wip/audit-changed-71` (`b41f04348`), the desk's files (`authority_facts.py`, `eia930_emissions.py`, the method note); the panel now reads "this panel gives one for the seven ISOs only (...)", true before and after the pull, and no figure moves (`EMISSIONS_BAS` unchanged). Test `tests/test_audit_changed_71.py`: its words part fails on main (3 of 5), passes on the branch; the 15 test files that read the three files: 125 passed, 14 skipped. The panel is a client component that fetches its file, so it was not drawn; the sentence reaches the 78 files at the data machine's next build. For landing.

### For the main session

- Landing: `wip/audit-changed-71` `b41f04348` (words, the desk's files; reaches the authority files at the next build).
- Not for landing: `wip/audit-changed-70` (for Samuel).
- Data request (the desk, before 1 December): either pull `eia930_emissions.py --more` once over the whole history, or let `build_mix_carbon` give a period's figure only at 80 percent of its hours (finding 70); the effect on 1 December, otherwise, 27 places' figures from at most 240 of 8,760 hours.
- Data request (the desk): when `iso_hub_prices_history_2018` is rewritten with SPP South Hub, `docs/methods/hub_prices_history_2018.md`'s operator table should name SPPSOUTH_HUB from January 2021, as the connector's note now does.
- Not done here: the refit behind the replication (memory); the authority panel drawn (a client component).
