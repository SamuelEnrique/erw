# What is on an electricity bill

The learning page `/learn/bill`. Written by session 335 (20 October 2026) from the page's code (`site/app/learn/bill/`,
`site/lib/bill.ts`) and its rules file; until then the page's citations were its only note.

## The five bills

Five homes on five published tariffs: a PG&E home on time-of-use rate E-TOU-C, an SCE home on TOU-D-4-9PM and an
SDG&E home on TOU-DR1 in California; a home in Oncor's area and one in CenterPoint's area (Houston) of ERCOT. Every
rate, credit and fixed charge is in the site's own file, `site/data/bill_rules.json`, each with the tariff passage it
is read from (the schedule and its sheet), and each line of a bill opens to say what the charge is, why it exists and
that passage. A bill's defaults (its monthly use, its territory, its season) are in the same file, each with its own
words (every default home uses 600 kWh a month, an assumption the file says is one).

## The numbers

- **A default bill** is computed on the server from the file (`defaultBill` in `site/lib/bill.ts`), and every figure of
  it is a checked number: `check-values` computes it again from the same file (`bill|...` keys).
- **The wholesale share**: the load-weighted real-time price of the latest complete month in `cost_of_power_monthly`
  (the ERW's cost of power, `cost_of_power.md`), else the latest month held, said to be partial; the share is what that
  price, times the bill's kilowatt-hours, makes of the bill's total.
- **Build a bill**: the same rules in the reader's browser, with the reader's use and choices; "Reset this bill to its
  defaults" puts every input back to the file's.
- The words of the glossary and of each line are written for this site with their sources named, marked "written,
  cited" (not data).

## Downloads

At the foot of the page, `cost_of_power_monthly` as the live set's CSV with a Python and a Stata reader of that CSV
(session 328's shared line). The rates are the site's own file, not a table of the warehouse.

## The figures on the page and their keys

Each number `/learn/bill` shows carries its key (`site/components/Num.tsx`), which `site/scripts/check-values.mjs` checks against the live set and `site/scripts/check-methods.mjs` against this note (session 409). The keys the sections above do not name:

- `cost_of_power_monthly`, `rt_load_weighted`: the wholesale price each default bill is set against, USD/MWh, the load-weighted real-time price of the bill's zone (`wholesale_entity` in `site/data/bill_rules.json`) in the latest complete month (one whose `rt_hours` equal its `hours_in_month`), else the latest month held, marked "a partial month". It stands beside the bill's wholesale energy in USD and its share of the bill.

## The tool as a reader meets it (session 7533, chain 304, 16 November 2026)

Session 7533 took the page to the done line: this note completed (the sections above are kept as written), a
replication written from it and from the rules file alone (`replication/bill/`), a cross-check against EIA's published
figures and the tariffs as posted on 16 November 2026, a decisions fold on the page, and a faults file
(`docs/reviews/bill-faults-2026-11-16.md`). The page reads one ERW table, `cost_of_power_monthly` (its own note:
`cost_of_power.md`); everything else on it is tariff arithmetic on `site/data/bill_rules.json`.

### The views

1. **The five cards** ("The default bills (600 kWh a month, an assumption)"): for each bill its name, its total in USD
   for its kWh, and, when the bill's wholesale price is held, the wholesale energy in USD, its share of the bill in
   percent and the price in USD/MWh with its month (", a partial month" when it is not complete); under them the bill's
   default words (season, shares, territory or region, tier, days, or the Texas energy charge). Each number is a checked
   number (`bill|<bill>|total`, `bill|<bill>|wholesale|<ts>`, `bill|<bill>|share|<ts>`, and the price's
   `series|cost_of_power_monthly|<entity>|rt_load_weighted|<ts>`).
2. **Build a bill**: five buttons, one a bill; the bill's note; its fields (below); "Reset this bill to its defaults";
   the bill line by line in groups (each line's name opens its words: what it is, why, the kWh and rates it is made of,
   its effective date and the tariff passage, linked); the total; "Per kWh, all in"; a bar and its sentence: the
   wholesale energy in USD and its share in whole percent, the kWh, the price and its month, and "Everything else" in
   USD, in two parts where the bill has its own lines for power: the charge for power above the wholesale price, and
   the rest.
3. **Ten terms**: written for the site, each with its source named, no number but "4 to 9 p.m.".
4. **Decisions on this page** (session 7533): a fold, closed to start, 14 lines, each with its default and source on
   hover or focus (`site/app/learn/bill/Decisions.tsx`).
5. **Downloads**: `cost_of_power_monthly` as CSV with its readers.

### The fields of Build a bill

| Bill | Fields (default) |
|---|---|
| PG&E (`CA`) | kWh (600); share of use from 4 to 9 p.m. (20 percent); season (winter); baseline territory (T, San Francisco); income tier (3); the climate credit box (off) |
| SCE (`SCE`) | kWh (600); share from 4 to 9 p.m. (20 percent); share in super off-peak hours (33.33 percent); season (winter); baseline region (9); the climate credit box (off) |
| SDG&E (`SDGE`) | kWh (600); share from 4 to 9 p.m. (20 percent); share in super off-peak hours (46.43 percent); season (winter); the climate zone of the baseline allowance (coastal); the reader's own allowance (empty: the zone's) |
| Oncor (`TX`), CenterPoint (`TXC`) | kWh (600); the plan's energy charge (USD 0.0870 and 0.0853 per kWh) |

The days (30) and SCE's share of weekdays (5 of 7) are not fields. The two shares of a time-of-use bill hold at most 100
percent together: the one just typed is held to what the other leaves, and a line under the fields says so (Samuel's
ruling 10b of 14 October 2026). Since session 7533 the SCE share in super off-peak hours carries a line in summer: SCE's
summer has none, so the share moves nothing until the season is winter.

### The arithmetic, line by line

- **PG&E (E-TOU-C).** Each unbundled component of Sheet 3 is a line. A time-of-use component is kWh x (peak share x
  its peak rate + (1 - peak share) x its off-peak rate), the season's (Sheet 1's pro-rating: the peak share applies to
  all use, inside the baseline and above it). The baseline is the territory's daily quantity (Sheet 5, Code B, basic)
  for the season times the days, never more than the use. The Conservation Incentive Adjustment is the baseline kWh at
  its baseline rate (a credit) plus the kWh above at its over-baseline rate. Every other component is kWh x its rate.
  Then the Base Services Charge: the days x the income tier's rate a day; then the climate credit, once, when chosen.
  The lines add up to the same bill by Sheet 2's total rates: kWh x the TOU totals, plus the baseline kWh x the baseline
  credit, plus the daily charge (the replication checks this for every PG&E case).
- **SCE (TOU-D-4-9PM) and SDG&E (TOU-DR1).** Each period's share of the month: SCE in summer, the share of 4 to 9 p.m.
  times the share of weekdays on-peak and times the share of weekend days mid-peak, the rest off-peak; SCE in winter,
  4 to 9 p.m. mid-peak, the super off-peak share, the rest off-peak; SDG&E, 4 to 9 p.m. on-peak, the super off-peak
  share, the rest off-peak. A per-period component is the sum over periods of kWh x share x the period's rate (SCE's
  delivery and generation lines; SDG&E's one total line); SCE's Fixed Recovery Charge is kWh x its rate. The baseline
  credit: SCE's region's daily quantity (Preliminary Statement Part H) for the season times the days, no more than the
  use; SDG&E's 130 percent of the allowance, no more than the use (the allowance is the climate zone's daily quantity
  times the days, Schedule DR, Special Condition 3, or the reader's own when entered); times the credit rate. Then the Base
  Services Charge, days x the rate a day, and SCE's climate credit when chosen.
- **Oncor and CenterPoint.** kWh x the plan's energy charge; each fixed monthly charge; kWh x each per-kWh charge and
  rider.
- **The total** is the sum of the lines; **per kWh, all in** is the total over the kWh (blank at 0 kWh).
- **In a line's words**, a computed kWh is printed to a tenth (since session 7533: in floating point 16.9 x 30 is
  506.99999999999994, and SCE's Region 9 in summer printed that); a rate as the tariff prints it, a credit as
  "-$0.08140".
- **The wholesale share.** The price is the bill's `wholesale_entity` in `cost_of_power_monthly`, variable
  `rt_load_weighted`, in the latest month whose `rt_hours` equal its `hours_in_month`, else the latest month held,
  marked partial. The wholesale energy is kWh x price / 1000. On a card the share is that over the default bill's total,
  times 100, printed to two decimals; on the bar it is held between 0 and 100 percent and printed as a whole percent;
  "Everything else" is the total less the wholesale energy. Since chain 1010 (29 December 2026) it is given in two
  parts. The charge for power above the wholesale price is the bill's own lines for power (a Texas retailer's energy
  charge; PG&E's generation line with its indifference adjustment; SCE's generation line) less the wholesale energy:
  what the power costs the utility or the retailer above the wholesale price (its contracts and hedges, the grid's
  reserves, the energy lost on the wires, its margin). The rest is the total less those lines: wires, fixed charges,
  programs and credits. SDG&E's table gives one total rate for delivery and power together, so its bill has no such
  split, and says so. The bar draws the part above wholesale in a lighter shade of the wholesale colour.

### The choices that move a figure

The fold's 14 lines, by their keys in `Decisions.tsx`: `kwh` (600 kWh), `peak-share` (20 percent), `super-share` (SCE
33.33, SDG&E 46.43 percent), `weekdays` (5 of 7), `season` (winter), `baseline` (PG&E T, SCE 9, SDG&E coastal),
`income-tier` (3), `days` (30), `climate-credit` (off), `texas-energy` (USD 0.0870 and 0.0853 per kWh), `wholesale-zone`
(NP15; SP15; ERCOT's hub average), `wholesale-month` (the latest complete month), `wholesale-energy` (metered kWh times
the price, no losses) and `left-out` (taxes, local fees, SCE's Modified Cost Allocation Mechanism charge, SCE's Regions
15 and 16). Each line says where to change it on the page, or that it is not a field. The default and source of each are
in the fold's tips; the Texas default's arithmetic is in the rules file (`energy_default.arithmetic`) and printed by
`replicate.py --texas-default`.

### The cross-check (16 November 2026)

Robots files and terms read first: `www.eia.gov` (robots allows the pages read; EIA's publications are public domain,
an acknowledgment with the date asked), `www.pge.com` (robots disallows only its mobile folders),
`assets.centerpointenergy.com` (robots allows `/api/public/`, where the tariff is). Not read: `www.oncor.com` (its robots
file did not answer in 60 seconds, so no request was made to its tariff), SCE's and SDG&E's tariff hosts (not tried this
session). No figure of the page was adjusted.

| Figure | Ours | Theirs (publisher, document, date) | Difference | Why |
|---|---|---|---|---|
| PG&E default bill, all in | 38.27 cents/kWh (229.63 USD, 600 kWh, winter) | 39.62: EIA, Electric Sales, Revenue, and Average Price 2024, Table 6, PG&E bundled residential (released October 2025) | -1.35 | Ours is one winter month on today's rates; EIA's is 2024's revenue over sales, all seasons, CARE households included |
| SCE default bill, all in | 37.46 | 32.43: the same table, SCE | +5.03 | The same: one winter month on the rates of June 2026 against 2024 revenue over sales; its average home used 506 kWh, not 600 |
| SDG&E default bill, all in | 47.97 (55.48 until 29 December 2026) | 43.63: the same table, SDG&E | +4.34 (was +11.85) | Until 29 December 2026 the default allowance was 0 kWh, so the default bill carried no baseline credit; it now carries the coastal zone's (see "San Diego's allowance and hours" below). What is left: 600 kWh against the utility's average month of 365, and rates of August 2026 against a 2024 average |
| California default bills, all in | 37.46 to 47.97 (to 55.48 until 29 December 2026, before SDG&E's baseline credit) | 29.75: EIA, Electric Power Monthly, Table 5.6.A, California residential, August 2026 (released October 23, 2026) | +7.71 to +18.22 (was to +25.73) | EIA's state average includes the municipal utilities (Los Angeles, Sacramento) and the CARE and FERA households |
| PG&E bill at EIA's 2024 California average month, 503 kWh | 193.39 USD | 160.86: EIA, ESRAP 2024, Table 5A, California average monthly residential bill | +32.53 | The same reasons; at PG&E's own 2024 price (39.62 cents) 503 kWh is USD 199.29 |
| Oncor and CenterPoint default bills, all in | 15.88 cents/kWh | 15.91: EIA EPM Table 5.6.A, Texas residential, August 2026 | -0.03 | By construction: the default energy charges are set so the 600 kWh bill equals EIA's July 2026 Texas average (158.8 USD/MWh); August's is 159.1 |
| Oncor bill at EIA's 2024 Texas average month, 1,096 kWh | 170.70 USD (170.68 until 29 December 2026) | 163.72: EIA, ESRAP 2024, Table 5A, Texas average monthly residential bill | +6.98 | Today's rates against 2024's; EIA's 2024 Texas price was 14.94 cents |
| EIA's figures in the ERW table | California 297.5, Texas 159.1 USD/MWh, August 2026 (`eia_retail_electricity_prices`) | 29.75 and 15.91 cents/kWh (EPM Table 5.6.A) | 0 | The table is EIA's own series |
| PG&E E-TOU-C as posted | the rules file's Sheet 2 totals, baseline credit, Base Services Charge and climate credit | the tariff as posted on 16 November 2026: Sheet 2 Advice 7921-E effective June 1, 2026, the same figures; Sheets 1, 3 to 5 Advice 7846-E effective March 1, 2026 | 0 | Unchanged since the read of 30 September |
| CenterPoint tariff as posted | TC5 Refund -0.000278 USD/kWh (6th revision, effective 5/18/2026) | 0.000000: Rider TC5 Refund, 7th revision, effective 11/13/2026 | +0.000278 (USD 0.17 on 600 kWh) | The refund ended three days before this read; the page says its rates are as read on 2026-10-01 (faults file, row 6). The other residential rates read the same; the DCRF page is now its 17th revision (effective 9/30/26) at the same 0.006137 |

What the page's figures cannot be checked against: no publisher prints a bill for a named home on these five tariffs, so
the totals are checked by the arithmetic (the replication) and against averages only.

### The replication

`replication/bill/replicate.py` reads the rules file, this note's arithmetic and `replication/bill/source_rows.csv` (the
rows of `cost_of_power_monthly` the page reads, from the live set with the anon key on 16 November 2026; `--in-dir`
reads another copy of the table) and recomputes every figure the page prints: the page as it opens (the five cards,
the calculator on PG&E, the option lists) and the calculator for 19 cases (`cases.json`: the five defaults, EIA's 2024
average month in California and Texas, and cases that move each field). The page's figures are read off the page drawn
to HTML (`site/scripts/bill-figures.mjs`, into `page_figures.json` and `.csv`). Since 29 December 2026 (chain 1010) the
cases are 20, with SDG&E's inland zone, and 701 of 701 figures are inside (the two parts of "Everything else" among them; 717 before Oncor's two riders left the monthly lines). On 16 November 2026: **669 of 669** figures inside half the
page's last shown digit, the numbers inside each line's words included, and the PG&E lines equal Sheet 2's totals in
every PG&E case. On the page as origin/main drew it the same morning, 652 of 669: the 15 card figures printed "license
needed" and two lines printed floating-point kWh (`replicate_on_origin_main.txt`). `replicate.do` rebuilds the five
default bills (229.63, 224.76, 287.84, 95.28, 95.28 USD) and their shares (11.72, 10.28, 8.03, 24.88, 24.88 percent);
SDG&E's were 332.91 USD and 6.94 percent, and Oncor's bill 95.27 USD, until 29 December 2026.

### San Diego's allowance and hours (chain 1010, 29 December 2026)

Two things on the SDG&E bill were not the tariff's as it stands, and both made the bill too high.

- **The baseline allowance.** The bill opened with an allowance of 0 kWh, so with no baseline credit. It now opens with
  SDG&E's basic allowance for the coastal zone, and the calculator offers the four zones: coastal 9.0 kWh a day in
  summer and 9.2 in winter, inland 10.4 and 9.6, mountain 13.6 and 12.9, desert 15.9 and 10.9 (Schedule DR, Special
  Condition 3, "Baseline Allowance For Climatic Zones", summer June 1 to October 31 and winter November 1 to May 31, on
  the sheet SDG&E posts, dated effective Dec 1, 2017:
  <https://www.sdge.com/sites/default/files/elec_elec-scheds_dr.pdf>). The allowance is the daily quantity times the
  bill's days; the credit is on use up to 130 percent of it. A reader's own allowance, entered, is used instead. The
  all-electric allowances on the same sheet are not offered.
- **The super off-peak hours.** The share of use in those hours was 58 of the week's 168 hours (midnight to 6 a.m. on
  weekdays, midnight to 2 p.m. on weekends), the hours of the TOU-DR1 sheet as posted, dated 2018, which gives the
  weekday hours of 10 a.m. to 2 p.m. for March and April only. SDG&E's page on the extended hours says: "Weekdays: 12
  a.m. to 6 a.m. 10 a.m. to 2 p.m. Weekends: 12 a.m. to 2 p.m.", the midday hours "previously only available in March
  and April" (<https://www.sdge.com/super-off-peak-residential>); its pricing plans page gives the same hours for
  TOU-DR1. The change took effect on 1 April 2026: "Pursuant to D.25-09-006, the change to SDG&E's super off-peak
  hours will be implemented on April 1, 2026" (SDG&E's response of 27 February 2026 to the California commission's
  energy division, 2026 SB 695 report). The share is now 78 of 168 hours, 0.4643: an assumption as before, use spread
  evenly over the hours.

The default bill: 600 x (0.2 x 0.61471 + 0.4643 x 0.43719 + 0.3357 x 0.53060) - 358.8 x 0.10702 + 30 x 0.79343 = USD
287.84, where 358.8 kWh is 130 percent of 9.2 x 30. It was USD 332.91. The hours alone bring it to 326.23; the credit
is the rest. Not changed: the rates, which are SDG&E's total rates effective August 1, 2026. SDG&E's pricing plans
page showed prices "effective November 1, 2026" on the day of the read; the rules file has not been re-read against
a later total rates table.

The read, on 29 December 2026: `www.sdge.com`'s robots file first (it closes its administrative and search paths, not
the tariff files or these pages), then the two tariff files, the total rates table, the two pages, and its terms of
use: eight requests and one redirect. The terms were read after the tariff files; they should have been read first.
They allow the site's content "solely for your personal, internal, noncommercial use" and no republication without
written permission, and say nothing of automated reading. What this page takes from SDG&E is what it has taken since
session 52: the figures of tariffs filed with the state commission, each with a short passage and a link. Whether the
quoted passages stay is put to the owner in the chain's report. Two requests to `www.cpuc.ca.gov`: its robots file
(the answer was 404, so it sets no rule) and the one document.

### Three tariffs and two average bills; the share over a year (chain 1010, 29 December 2026)

The page's first paragraph said it builds "five real bills line by line from the utilities' own tariffs". Three are:
PG&E's, SCE's and SDG&E's. The two Texas bills are not a real home's bill: their delivery lines are Oncor's and
CenterPoint's tariffs, but no tariff sets the energy charge, because a Texas home buys its power from a retailer it
chooses, and the default is the charge at which the bill equals the average price Texas homes paid (above). The
paragraph now says "five bills line by line, three from the utilities' own tariffs and two on Texas's average price",
and each Texas card says the same of its energy charge.

Under each card's share stands a second sentence: "Over the last twelve months the same bill's share ran from a to b
percent, c on average." It is the same default bill, at today's rates, against the load-weighted real-time price of
each of the twelve months that end with the card's month (`cost_of_power_monthly`, the card's entity): the
lowest and the highest of the twelve shares, and their plain mean. The rates are not the rates of those months, so
it is how far the wholesale price alone moves the share, not what the share was. A month of the twelve need not be
complete to the hour: it must hold a price for at least nine tenths of its hours, and the card says how many of the
twelve lack hours and the most hours one lacks (on the kept rows, six of California's twelve lack up to 48 hours,
and one of Texas's lacks 48). The sentence is left out when the card's own month is partial or one of the twelve
holds less than that. `replication/bill/replicate.py` recomputes the
three numbers of each card from `source_rows.csv`, and `site/scripts/check-values.mjs` from the live set (keys
`bill|<bill>|year_low`, `year_high`, `year_mean`). The calculator's own bar does not carry the sentence.

### Edison's links (chain 1010, 29 December 2026)

The two Edison sources, Schedule TOU-D and Preliminary Statement Part H, were linked at the sheets' own files on SCE's
document host. That host answered 403 to the ERW's reader on 29 December 2026, and a visitor's browser may be refused
the same way. The links now go to two pages of SCE's tariff book on `www.sce.com` that opened on that day:

- Schedule TOU-D: `/regulatory/regulatory-information/tariff-books/rates-pricing-choices`, where the reader opens
  Residential Rates and then the file ELECTRIC_SCHEDULES_TOU-D;
- Part H (baseline allocations): `/regulatory/regulatory-information/tariff-books`, where the reader opens Preliminary
  Statements and then the file ELECTRIC_PRELIM_H.

The words after each link on the page say so. The sheet in force did not open, so it was not read again: SCE's rates
stay as read on 1 October 2026 (Sheet No. 91197-E, effective June 1, 2026) and the default bill is unchanged.
No price was typed. SCE's page for its time-of-use plans shows rounded prices; none of them is used.

The read: `www.sce.com`'s robots file (it leaves these pages open), its legal page and its website terms of use (use
for "non-commercial personal or internal business use"; automated methods are refused where they load or disturb
the site), then five pages: eight requests. One of them, the address of the Preliminary Statements, was redirected
by SCE to its document host, which answered 403; that host's own robots file had not been read, and no further
request went to it.

### Oncor's delivery lines (chain 1010, 29 December 2026)

Oncor's Tariff for Retail Delivery Service, the file the rules cite, was read again on 29 December 2026. Four things
had moved since the read of 30 September.

- **Rider TCRF**, residential: 0.021669 USD a kWh from October 4, 2026 (0.019046 from August 1).
- **Rider DCRF**, residential: 0.005755 from October 4, 2026 (0.000000 from June 1, after the rate review).
- **Rider MG** (mobile generation, 0.001027): "Rider MG shall be effective each December calendar month." It is charged
  once a year, on December's use, so it is not a line of a month's bill. The page had billed it every month.
- **Rider IS** (the interim surcharge, 0.003633): "Rider IS shall remain in effect through December 2026." The lines are
  a bill for use from 1 January 2027, so it is out. A page landed before that day would be early on this one line
  (USD 2.18 at 600 kWh).

The two riders are named under the calculator's table, each with its reason and the tariff's sentence. The other lines
read the same: customer 1.48 and metering 2.58 a month, distribution 0.036043, EECRF 0.001487, RCE 0.000086, NDC 0.
Delivery at 600 kWh is 4.06 + 600 x 0.065040 = USD 43.08 (40.85 before).

The default energy charge is derived, not read: EIA's July 2026 Texas average less the delivery charges at 600 kWh, so
that the default bill equals that average. On the new lines it is 0.1588 - 0.065040 - 4.06 / 600 = 0.086993, held as
0.0870 (0.0907 before), and the default bill is USD 95.28 (95.27 before). Left at 0.0907 the bill would be USD 97.50
and the page's own sentence about the average would be untrue. Whether the default follows its derivation, as here, or
stays at 0.0907 is put to the owner in the chain's report.

The read: `www.oncor.com`'s robots file (it answered this time; it closes other folders, not the tariff's), its terms
(its content may be used "for personal, noncommercial, and, as applicable, educational purposes only"; nothing on
automated reading), then the tariff: three requests.

### What the tool does not hold

No tax, franchise fee or local charge; no community choice aggregator's generation rate (every California bill is
bundled); no tiered (non-time-of-use) California rate; no all-electric baseline; SCE's Regions 15 and 16; SDG&E's
climate credit and its total rates after August 1, 2026 (its baseline allowances by climate zone are held since 29 December 2026); any Texas retail plan's price (the energy
charge is the reader's to type); ERCOT's load-zone prices (the wholesale reference is the hub average); line losses in
the wholesale share; a demand charge (none of the five tariffs has one for a home); any bill after the rates read
(PG&E 2026-09-30; SCE, SDG&E and CenterPoint 2026-10-01; Oncor 2026-12-29).

### Tests

`site/scripts/test-bill.mjs` (the hand-computed bills, session 43), `site/scripts/test-bill-render.mjs` (session 7533:
the faults fixed and the fold, drawn to HTML), `site/scripts/bill-figures.mjs --check`, `tests/test_session7533_bill.py`.
