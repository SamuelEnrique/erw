# Designer's brief: the geothermal thesis as composed pages (chain 996, part D, 24 December 2026)

For whoever builds these pages on the site. Nothing under `site/` was touched in this chain. The thesis is `docs/state/c996/thesis/geothermal_thesis_v3.md`; its data files are under `docs/state/c996/thesis/charts/` (every name below is short for `geothermal_2026_<name>.csv`); the proofs are under `docs/state/c996/thesis/figures/` (SVG and PNG, same names), all drawn by `docs/state/c996/thesis/figures.py`, which checks each headline against its file and exits 1 when a file no longer gives it.

## 1. What a composed page is

A composed page is one argument a reader takes in at a glance and can then check: a headline that is a claim with a figure in it ("Google is 446 MW of the 1,204 MW"), one visual that carries that claim and nothing beside it, three sentences that say what the visual cannot, a "For someone deciding" line that states facts and no view, and the sources, each id resolving to its page. The site today has, in the place of the visual, a table: every page of the thesis is a headline over a grid of cells, and every reader so far wrote that a folder named charts holds no chart. The table does not go away: it moves under the visual, as the brand asks ("whatever the card says is also reachable as a table under the chart"), and the visual takes the place the table had.

## 2. The pages

Columns of the data file are written as x, y, series, label, mark. "Proof" is the figure drawn here. Every proof still lacks the three things a still picture cannot have, so they are not repeated in each row: a hover card with the row's source id and date, a keyboard path to the same, and a layout drawn again for 390 pixels (not shrunk).

| Page | Claim | The one visual | Data file and columns | In cardinal | Proof | What the site should do better |
|---|---|---|---|---|---|---|
| 1 | One company holds 54.0% of the USD 1,876.0 million in the 15 core companies | three ranked bars, the first split in two | `niche_scoreboard`: y `what`, x `value`, series `tier` | Fervo's part of the core bar | `niche_scoreboard` | the other eight numbers of the file (MW contracted, MW running, cost a kW, share value) as a row of stat tiles beside the bars; the proof draws only the four money rows |
| 2 | Three readers, 19 pages, two tiers | table stays | `sources_list` | none | table stays | it is a guide, not a quantity: three cards, one a reader, each linking to its first page |
| 3 | 69.2% of the private money sits with those that build and run the wells | a grid of seven boxes in chain order, a count and a sum in each, a bar inside on one scale | `map_boxes`: box `segment`, label `companies`, `of_them_core`, bar `first_tier_all_usd_million`, outline `with_the_reported_tier_usd_million`, `share_of_first_tier_percent` | the box Build and run the wells | `map_boxes` | names of the companies in each box (from `map_segments`), the incumbents on hover, a switch to the other boxings of `map_sensitivity`; on a phone the boxes stack in chain order |
| 4 | 1,204 MW under contract against 1,453.2 MW started in 25 years | columns by year, the year under way hatched | `additions_annual`: x `year`, y `added_nameplate_mw`, label `units` | 2009, the largest year | `additions_annual` | the contract line: 1,204 MW and the 396 MW contract are in `contracts_buyers`, so the site should join the two files and draw them as reference lines; the queue table (`queue_entered`) as a second small chart |
| 5 | Five published flow tests, the longest 37 days | ranked bars of days, a row with no count shown without a bar | `wells_tests`: y `site`, x `days`, label `who_ran_and_reports_it`, `when`, `flow`, `temperature`, `result` | the 37-day test | `wells_tests` | a timeline by `when` with who reports as the row; the two accounts of Project Red (`projectred_claims`) stay a two-column table under it, the short seller's column marked as claims |
| 6 | USD 286.2 million, USD 7,939.7 million, USD 5,204.2 million | bars in order of time | `fervo_value`: y `when`, x `value_usd_million`, label `shares_thousand`, `price_usd`, `basis` | the three values of the headline | `fervo_value` | a true time axis with the daily closes of `fervo_shareprice` from 14 October 2026 and a broken axis for the five months no page gives |
| 7 | USD 3,221.4 million in twelve months, 80.6% of it Fervo's | ranked bars in two groups: in the total, and shown but not added (hatched) | `capital_category`: y `who`, x `usd_million`, series `in_niche_total`, label `category`, `date` | Fervo's two rows in the total | `capital_category` | one stacked bar of the total by category above the rows; the funding gap of `fervo_gap` as its own small subtraction chart |
| 8 | USD 2,210.9 million in the first tier, USD 586.5 million of it in 2026 | columns by year, a solid column and an outlined one a year | `rounds_year`: x `year`, y `of_which_fervo_usd_million` and `without_fervo_usd_million` stacked, outline `with_the_reported_tier_usd_million` | the 2026 column | `rounds_year` | each column opening to its rounds (`rounds_reported`, `rounds_class`); the count of rounds with no sum as a mark under the year |
| 9 | A drilling contractor in four; 12 names in two or more | ranked bars of companies, split by which door named the investor | `investors_multi`: y `investor`, x `of_them_by_a_round_page` and `of_them_by_its_own_list`, label `which_companies` | Nabors Industries | `investors_multi` | the reported tier and the oil and gas flag, from `rounds_investor`; a grid of investor by company would show the shared cap tables |
| 10 | 16 companies, USD 108.4 million among 6 | ranked bars, least first, solid for the first tier and outlined for the reported | `firstcheck_table`: y `company`, x `private_money_usd_million`, outline `private_money_with_the_reported_tier_usd_million`, label `public_awards_usd_million`, `reported_source` | the first-tier bars | `firstcheck_table` | each row opening to what it sells, to whom and who led (`firstcheck_leads`); public awards as a second mark |
| 11 | Wells from 177 to 400 C, ratings from 210 to 800 C | a temperature ladder: dots and ranges on one axis, the wells' span as a fog band | `tools_wells`: x `temperature_low_c` to `temperature_high_c`, y `company_or_site`, series `kind`, label `item` | the wells | `tools_wells` | depth and days to drill on hover; wells that have made power told from those that have not; the rig-days of `wells_market` as a second panel |
| 12 | Texas first among states; oil and gas first among the 14 origins | two ranked bar charts side by side | `origins_place`: counts of `place_group` and of `origin_group` | Texas, and oil and gas | `origins_place` | a small map of head offices from `companies_key` (`state`); the company names in each bar on hover |
| 13 | One table of 36 rows, 15 cards, 21 rows | table stays, with the card of section 3 | `companies_table`, `startups_card` | none | table stays | a table of companies is the right form: sortable, filter by box and by core or edge, the first-tier column with a small inline bar |
| 14 | Four operators hold 70.4% of 2,713.9 MW | ranked bars of 30 operators | `fleet_operators`: y `operator`, x `net_summer_mw`, label `units` | the four largest | `fleet_operators` | operator names joined to their owners (three Ormat names are separate rows); the table of exits (`exits_kind`) stays a table under it |
| 15 | Five sales at USD 2,519 to 4,435 per kW | ranked bars, each with its basis written under its name | `plant_sales`: y `sale`, x `usd_per_kw`, label `when`, `price_usd_million`, `mw`, `basis_of_the_mw` | the lowest and the highest | `plant_sales` | closed and not closed told by form (`status`); the two Coso rows joined as one range; the USD 7,000 of a new kilowatt (`cost_kw`) as a reference line |
| 16 | Google is 446 MW of the 1,204 MW | ranked bars: in the sum solid, shown and not added hatched | `contracts_buyers`: y `seller` and `buyer`, x `mw`, series `in_niche_sum`, label `what_it_is` | Google's two contracts in the sum | `contracts_buyers` | a single stacked bar of the 1,204 MW by buyer above the rows; the floors of `contracts_floor` as a dot ladder against the public contracts |
| 17 | 4.0% at USD 7,000 over 15 years with no credit, 14.2% at USD 5,500 over 30 with the production credit | a dot plot in two panels, a square and a circle a case | `unit_model`: y `case`, x `internal_rate_of_return_percent`, panel `years`, mark `cost_usd_per_kw` | the two returns of the headline | `unit_model` | the assumptions as fields a reader may change, each with its default and source (brand, section 7); the loan's cover (`unit_cover`) as a second chart |
| 18 | Seven beliefs for a developer's backer, five for a supplier's | table stays | `beliefs_table` | none | table stays | words, not quantities: two columns of cards, each with for, against and the date that settles it, linked to page 19 |
| 19 | The 11 dates that will tell | a calendar: one row a question, a dot on its day | `open_dates`: x `date`, label `question`, `source` | the dots | `open_dates` | a mark for today, and the four dates inside the next quarter set apart; each date linking to the belief it settles |

## 3. The company card

One component, used 15 times on page 13 and on hover wherever a company is named. Fields in this order, each with its source id beside it:

| Field | From | May be empty | When empty |
|---|---|---|---|
| name, with (edge) where it is | `startups_card.company`, `scope` | no | |
| one line of what it does | `startups_card.solution`, first sentence; for the seed list `firstcheck_table.what_it_sells` | no | |
| problem | `startups_card.problem` | yes | "not given on the pages read", in captions grey |
| solution | `startups_card.solution` | no | |
| founders, with earlier work | `startups_card.founders`; `origins_place.earlier_work_or_origin` | yes, either | "founders not named"; "earlier work not given" |
| founded | `startups_card.founded` | yes (4 of 15) | "year not given" |
| place | `startups_card.place` | yes (3 of 15) | "place not given" |
| people | `startups_card.people`, with `people_as_of` | yes (13 of 15) | "headcount not published", never 0 |
| raised | `companies_table.first_tier_usd_million`; beside it `with_the_reported_tier_usd_million` only where it differs; the company's own total from `own_stated_total` with `gap_to_first_tier_usd_million` | first tier may be 0 | "no round with a sum in USD on a page read" |
| last round, with lead | `companies_table.last_round_sum`, `last_round_date`, `last_round_lead` | yes | "none on a page open to us"; a lead "not named" |
| status, with its date | `startups_card.status`, `status_as_of` | yes (2 of 15) | "no status line; latest page" and the date |
| sources | every `*_source` of the row | no | |

The first tier is a figure in ink with a solid bar; the reported tier is a figure in captions grey with an outlined bar, the word "reported" and its R id. An empty field is words in captions grey, never a dash and never a zero. A date stands beside every status: a card is what the company's pages said on that day.

## 4. Rules on every page

- `docs/brand.md` governs: white page, ink text, cardinal for the one marked series and nothing else, grid lines in the rule color and horizontal only, direct labels, no legend box, axis text 12 px that does not shrink, a chart drawn again for a phone.
- Two tiers are told apart by form and not only by color: solid for the first tier, outlined for the reported tier, each named on the chart. Hatching means a third thing here, shown and not added (or a year under way), and is never used for a tier.
- Every number carries its source id, on hover and in a footnote or the table under the chart.
- No figure of a paused or held grid on any page (`warehouse/metadata/paused_sources.csv`).
- Nothing that reads as advice: no arrow, no trend line of ours, no forecast, no color for good and bad. "For someone deciding" states facts.
- Tokens, not hex values, in components. The proofs write the brand's values in one place at the head of `figures.py`.

## 5. Notes on the proofs, and what comes next

- Type: Source Serif 4 and IBM Plex are not on this machine. The proofs use DejaVu Serif for headlines (Georgia's figures are not lining) and Segoe UI for text; the site's own fonts will sit tighter.
- Two proofs draw vertical reference lines (the temperature ladder and the returns), which the brand's "horizontal only" does not foresee for a chart whose measure runs across. For Samuel's ruling: allow them on horizontal scales, or redraw both upright.
- Pages 12 and 6 mark more than one thing in cardinal (two firsts; three values), because their headlines name more than one.
- With more time: a share-price line for page 6 (`fervo_shareprice`); the funding gap (`fervo_gap`) and the capital stack (`fervo_stack`) for page 7; rounds by stage (`rounds_stage`); the rig-day market (`wells_market`); the contract floors (`contracts_floor`); the loan's cover (`unit_cover`); Ormat beside Fervo (`ormat_fervo`) as paired bars; a map of head offices.
- Data the pages lack for a better picture: a date for every round (six are undated), the reported tier and the oil and gas flag in `investors_multi`, megawatts for two contracts, a count of days for three of the seven test rows, operator names joined to owners, and the contracted megawatts in the file of page 4.
- Where a file and its page differ (not mended): `investors_multi` has 12 rows and no reported column, the page's table 16 rows with one; `capital_category` has 16 rows, the page's table 12; `rounds_year` has rows for 2012 and 2016 that the page leaves out, and its years add to 2,210.8 against the 2,210.9 of the total row; `wells_tests` has seven rows under a headline of five tests; `tools_wells` gives Ozark's rating from -180 C under a headline that starts the ratings at 210 C.
