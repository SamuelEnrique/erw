# Severance tax: method

Built in session 40 for the severance tax engine v0 (`/severance`): Texas, Louisiana and New Mexico, for oil, gas and condensate where a state taxes condensate apart.

**Where the rules live.** The rules are a versioned site data file, `site/data/severance_rules.json` (version `2026-12-29.1`; it was `2026-09-30.2` until chain 1010, whose changes of 29 December 2026 the file lists under `changes`; session 41 added the Texas Tax Code sections, the Comptroller's certified prices and New Mexico's 2026 rates). They are not a warehouse table and are not in Supabase. The arithmetic is `site/lib/severance.ts`.

**Every rate cites a page.** Every rate, exemption, threshold and effective date cites a statute or state agency page whose text states it. Each was read as text on 2026-09-30, and the rule keeps the passage (`quote`) that states it. A check matched all 72 passages (46 in session 40, 26 more in session 41) against the pages' text. A figure no page stated is not in the file; see "Left out" below.

**An estimate for education and planning, not tax advice.**

## Sources

| Id | Page |
|---|---|
| `tx_cpa_oil` | Texas Comptroller, Crude Oil Production Tax, https://comptroller.texas.gov/taxes/crude-oil/ |
| `tx_cpa_gas` | Texas Comptroller, Natural Gas Production Tax, https://comptroller.texas.gov/taxes/natural-gas/ |
| `tx_cpa_hist` | Texas Comptroller, History of Natural Gas and Crude Oil Tax Rates, https://comptroller.texas.gov/taxes/natural-gas/cong-rate-history.php |
| `tx_cpa_lp_gas` | Texas Comptroller, Tax Credit for Qualifying Low-Producing Gas Wells, https://comptroller.texas.gov/taxes/natural-gas/low-producing-wells.php |
| `tx_cpa_lp_oil` | Texas Comptroller, Tax Credit for Qualifying Low-Producing Oil Leases, https://comptroller.texas.gov/taxes/crude-oil/low-producing-leases.php |
| `tx_cpa_stacked` | Texas Comptroller, High-Cost Gas Exemption for Stacked Lateral Wells, https://comptroller.texas.gov/taxes/natural-gas/stacked-lateral-wells.php |
| `la_rs_47_633` | La. R.S. 47:633, Severance tax; rates; administration (as amended through Acts 2025, No. 373), https://legis.la.gov/Legis/Law.aspx?d=102399 |
| `la_rib_26_013` | Louisiana Department of Revenue, RIB No. 26-013 (June 2, 2026), the gas rate for July 1, 2026 to June 30, 2027 |
| `la_rib_26_014` | Louisiana Department of Revenue, RIB No. 26-014 (August 3, 2026), the horizontal well prices for FY 2027 |
| `nm_trd_taxes` | New Mexico Taxation and Revenue Department, Oil & Gas Production Taxes |
| `nm_trd_rates` | TRD, New Mexico Oil and Gas Production tax rates for 11/01/2021 through 08/31/2022 by county and suffix (spreadsheet) |
| `nm_trd_calc` | TRD, OGT Return Tax Due Calculation Method (Rev. 1, 2017-10-06) |
| `tx_code_201`, `tx_code_202` | Texas Tax Code chapters 201 (gas) and 202 (oil), https://statutes.capitol.texas.gov/Docs/TX/htm/TX.201.htm and TX.202.htm (session 41). The site's pages are a script viewer; the text is the file it loads, https://tcss.legis.texas.gov/resources/TX/htm/TX.201.htm and TX.202.htm |
| `nm_trd_rates_2026` | TRD, New Mexico Oil and Gas Production tax rates for 09/01/2026 through 08/31/2027 by county and suffix (spreadsheet, https://www.tax.newmexico.gov/businesses/wp-content/uploads/sites/4/2026/10/2026-2027-OG-Ad-ValoremTRT-Effective-09-01-2026-08-31-2027.xlsx, kept on 26 November 2026; chain 1010). Until 29 December 2026 this was the table for 04/01/2026 through 08/31/2026 (session 41) |
| `la_faq_gas_rate`, `la_r9036i_2026` | Louisiana Department of Revenue, "What is the severance tax rate for natural gas?" (https://revenue.louisiana.gov/tax-education-and-faqs/faqs/severance-taxes/what-is-the-severance-tax-rate-for-natural-gas/, kept on 26 November 2026), and Form R-9036i (7/26), the instructions for its gas severance return, https://dam.ldr.la.gov/taxforms/9036i-7-26.pdf (read 29 December 2026): the gas rates by period (chain 1010) |
| `la_rib_26_016` | Louisiana Department of Revenue, Revenue Information Bulletin No. 26-016 (4 August 2026), Oilfield Site Restoration Fee Rate, July 1, 2026 to June 30, 2027, https://dam.ldr.la.gov/lawspolicies/Oilfield%20Restoration%20Fee%20RIB.vF%208.4.26_1.pdf (read 29 December 2026, chain 1010) |
| `la_r9015i_2026` | Louisiana Department of Revenue, Form R-9015i (7/26), the instructions for its oil and condensate severance return, https://dam.ldr.la.gov/taxforms/9015i-7-26.pdf (read 29 December 2026, chain 1010) |

**The Texas Tax Code itself** (chapters 201 and 202) could not be read in session 40, because the statute site is a script viewer. Session 41 read the files it loads. Each Texas rule now cites its section beside the Comptroller's page (`code` in the JSON).

## Texas

**What the code adds (session 41):**

| Rule | Section | What the code states |
|---|---|---|
| Oil | Sec. 202.052(a) | 4.6 percent of market value or 4.6 cents a barrel, whichever is greater. The calculator applies the greater. |
| Gas | Sec. 201.052(a) | 7.5 percent of market value |
| Condensate | Sec. 201.055(b) | the oil rate of Sec. 202.052. The calculator applies 4.6 percent and not the per-barrel alternative, which the Comptroller's page does not state for condensate. The section's own words carry the floor, so this is the page's choice, not the law; the floor acts only below USD 1 a barrel, and the decisions fold says so (session 10207, `docs/reviews/severance-model-audit-2026-11-26.md`, finding 5). |
| EOR | Secs. 202.052(b), 202.054(g) | 2.3 percent, for 10 years from the month after the Railroad Commission certifies a positive production response |
| EOR with anthropogenic CO2 | Sec. 202.0545(a), (b) | an additional 50 percent reduction until the 30th anniversary of the Comptroller's first approval, prorated to the anthropogenic share of the CO2 |
| Two-year inactive wells | Sec. 202.056(b); gas by Sec. 201.053(4) | a five-year exemption |
| High-cost gas | Sec. 201.057(c) | 7.5 percent less 7.5 percent times the well's drilling and completion costs over twice the prior fiscal year's median, never below zero, for 120 consecutive months or until the reduction equals 50 percent of those costs. The calculator takes the cost ratio. |
| Restimulation | Sec. 202.062(c) | exempt until the earlier of 36 consecutive months or the lesser of restimulation costs or $750,000 in exempted tax |
| Flared gas from oil wells | Sec. 201.053(2) | not taxed |
| Gas otherwise vented or flared, consumed within 1,000 feet | Sec. 201.061(b) | not taxed |
| Low-producing credits | Secs. 201.059(b), 202.058(c) | the Comptroller certifies each month the average taxable price over the previous three months, **adjusted to 2005 dollars** |

**Why the certified prices look low.** They are in 2005 dollars: gas at $1.17 to $1.97 per Mcf through 2025 and 2026. That is what session 40 found odd.

**The "date inconsistency."** Session 40 saw rows for September to December 2026 on the Comptroller's pages. In the page source those four rows sit inside an HTML comment (`<!-- ... -->`), so a browser never shows them. They are placeholders, copied row for row from September to December 2025.

**The certified prices in the rules file.** The file keeps the published rows only, January 2025 to November 2026, for gas and oil. The latest, November 2026, is gas $1.36 per Mcf (100 percent credit) and oil $53.83 per barrel (no credit). Chain 1010 read the Comptroller's two pages again on 29 December 2026 and added September, October and November 2026 (gas $1.23, $1.24 and $1.36, each a 100 percent credit; oil $48.59, $50.29 and $53.83, each no credit); until then the lists ended at August 2026 (gas $1.36, oil $53.55), read on 30 September. The December 2026 rows stood only inside an HTML comment on the pages that day and are not here. A test reads the clock and fails once the latest period held is more than two calendar months before the month of the day (`tests/test_c1010_tax11.py`): the mend is to read the two pages and add the months they publish. The calculator picks the credit tier from the certified price of the report period the reader chooses.

**Base rates, by market value:**

| Product | Rate | Since | Source |
|---|---|---|---|
| Oil | 4.6 percent | 1951-09-01 | `tx_cpa_oil`, `tx_cpa_hist` |
| Gas | 7.5 percent | 1969-10-01 | `tx_cpa_gas`, `tx_cpa_hist` |
| Condensate | 4.6 percent | 1953-08-27 | `tx_cpa_gas`, `tx_cpa_hist` |

**Fees, shown apart from the tax and the savings:**

- Oil Field Clean-Up Fee: $0.00625 per barrel, for report periods from September 2015.
- Oil-Field Cleanup Regulatory Fee on Natural Gas: $.000667 per Mcf.

**Oil:**

- **Enhanced Oil Recovery (Exempt Type 05):** 2.3 percent.
- **EOR using anthropogenic CO2 (Type 14):** "up to an additional 50 percent reduction in the tax rate". The calculator applies the reduction chosen to the 2.3 percent.
- **Two-Year Inactive Well:** 0.0 percent.
- **Restimulation wells (`tx_oil_restim`, and `tx_cond_restim` for condensate; chain 1010, 29 December 2026):** 0.0 percent, with the limits the gas rule has: until the earlier of the last day of the 36th consecutive month after the well first produces following the treatment, or the date the exempted taxes reach the lesser of the restimulation costs or $750,000. The file held this exemption for gas alone, cited to Sec. 202.062(c), which stands in the oil chapter, speaks of the well's hydrocarbons and counts the taxes exempted "under Chapter 201 and this chapter". The two options cite that section in the words session 41 read; no page was read again for them, and the calculator does not track the 36 months or the USD 750,000.
- **Low-producing lease credit (Type 11):**
  - It qualifies below 15 barrels per well per day over 90 days, or below 5 percent recoverable oil per barrel of produced water.
  - The credit is 25, 50 or 100 percent, set by the Comptroller-certified average oil price: over $30 none; over $25 to $30, 25 percent; over $22 to $25, 50 percent; $22 or less, 100 percent.
  - It combines with Types 05 and 14.

**Gas (one incentive per well per report period):**

- **High-cost gas (Type 5):**
  - 0.0 to 7.5 percent, set per well by drilling and completion costs against the prior fiscal year's median.
  - Capped by the statutory limit of 50 percent of drilling and completion costs in accumulated savings.
- **Low-producing well credit:**
  - It qualifies at 90 Mcf per day or less over the prior three months. Casinghead gas and condensate are not eligible.
  - The credit is 25, 50 or 100 percent by the certified average gas price: over $3.50 none; over $3 to $3.50, 25 percent; over $2.50 to $3, 50 percent; $2.50 or less, 100 percent.
- **0.0 percent rates:**
  - flared gas (Type 4);
  - gas that would otherwise be vented or flared, consumed within 1,000 feet;
  - restimulation wells (Type 17), until the exempted taxes reach the lesser of restimulation costs or $750,000;
  - two-year inactive wells (Type 16).

## Louisiana

**Base rates (`la_rs_47_633`):**

- **Oil:**
  - 12.5 percent of value for a well completed before July 1, 2025;
  - 6.5 percent for a well completed on or after that date;
  - the value is the higher of the first purchaser's gross receipts less trucking, barging and pipeline fees, or the posted field price.
- **Condensate:** 12.5 percent of gross value from a well completed before July 1, 2025, and 6.5 percent from a well first completed on or after it (chain 1010, 29 December 2026).
  - Paragraph (A)(4) of the statute still reads "twelve and one-half percent" for all condensate. The 6.5 percent is the rate on the Department of Revenue's return: Form R-9015i (7/26) has one rate code for oil and condensate together, code 1 at 12.5 percent of value for wells completed before July 1, 2025 and code 1N at 6.5 percent for wells completed after it, and says that only wells newly completed on or after July 1, 2025 take code 1N and that recompleted wells do not (`la_r9015i_2026`).
  - The page taxed every barrel of condensate at 12.5 percent until then. It says both things beside the completion list: "Condensate from a well first completed on or after 1 July 2025 is taxed here at 6.5 percent, the rate on the Department of Revenue's return (code 1N). Paragraph (A)(4) of the statute still reads 12.5 percent."
  - A lease file's `completion_date` sets the rate for condensate as it does for oil; with no date the 12.5 percent is taken.
- **Gas:**
  - **15.14 cents per Mcf** for July 1, 2026 to June 30, 2027 (`la_rib_26_013`);
  - the 7-cent base times the gas base rate adjustment of 2.163, reset each July 1 (47:633(A)(5)(d)).

**Louisiana's rates by period (chain 1010, 29 December 2026).** The rules file holds each rate that changes with the calendar as rows of months (`periods`), from July 2022 to June 2027. The lease tool takes the row that covers the production month; the calculator, which asks for no month, uses the last row. The gas rows are typed from the Department of Revenue's page "What is the severance tax rate for natural gas?" (`la_faq_gas_rate`, the copy kept on 26 November 2026), which the instructions of its gas return of 7/26 repeat in cents (`la_r9036i_2026`); the oil rows from the instructions of its oil return of 7/26 (`la_r9015i_2026`).

| Months | Gas, cents per Mcf | Inactive gas | Orphan gas | Horizontal gas | Horizontal oil, well completed before July 1, 2025 |
|---|---|---|---|---|---|
| July 2022 to June 2023 | 17.7 | 8.85 | 4.425 | 3.54 (80 percent exempt) | 5.0 percent of value (60 percent exempt) |
| July 2023 to June 2024 | 25.1 | 12.55 | 6.275 | 5.02 (80 percent exempt) | 5.0 percent (60 percent exempt) |
| July to September 2024 | 9.8 | 4.9 | 2.45 | 0 (100 percent exempt) | 2.5 percent (80 percent exempt) |
| October 2024 to June 2025 | 9.8 | 2.45 | 1.225 | 0 | 2.5 percent |
| July 2025 to June 2026 | 10.52 | 2.63 | 1.315 | 0 | 2.5 percent |
| July 2026 to June 2027 | 15.14 | 3.785 | 1.8925 | 0 | 2.5 percent |

- The inactive and orphan gas rates were a half and a quarter of the full rate until 30 September 2024, and are a quarter and an eighth of it since 1 October 2024.
- Oil from an inactive well: 6.25 percent of value before 1 October 2024 and 3.125 percent since. Oil from an orphan well: 3.125 percent before 1 October 2024, 1.5625 percent from then to 30 June 2025, and 1.565 percent since. The return's instructions give no first month for the earliest rate; the rows here start in July 2022, where the gas rows start.
- The horizontal shares are worked from the Department's horizontal rate against its full rate: 3.54 cents of 17.7 and 5.02 of 25.1 are each a fifth, and 5.0 percent of value against 12.5 leaves 60 percent exempt. For a well completed on or after 1 July 2025 the oil return gives 1.3 percent of value, 80 percent off the 6.5 percent rate, which the share gives too.
- A Louisiana gas month outside July 2022 to June 2027 shows no dollars in the lease tool, and the rows to check name it. An oil month outside those years is taxed at the base rate; a rule above that has no row for the month is not flagged and, if ticked, is not applied.
- The check: 10,000 Mcf owe $1,770.00 in March 2023, $2,510.00 in January 2024, $980.00 in January 2025, $1,052.00 in January 2026 and $1,514.00 in August 2026.

**Fee, shown apart from the tax and the savings (chain 1010, 29 December 2026):** the Oilfield Site Restoration Fee (La. R.S. 30:87), $0.04 per barrel of crude oil and of condensate and $0.004 per Mcf of natural gas and casing head gas for July 1, 2026 to June 30, 2027 (`la_rib_26_016`).

- The state sets the fee again each July 1, on the prices of the year before, so the rules file holds only the year the bulletin covers. A Louisiana month outside it is taxed as before and its fee says "not held": the lease tool's fee figure leaves that month out and names it, and a file with no other fee shows "not held" in place of a figure.
- This is the full rate. Since 1 July 2026 the fee of reduced-rate production is a share of it (incapable oil wells 50 percent, stripper oil wells 25 percent, low pressure oil wells 40 percent of the gas fee, incapable gas wells 17.5 percent of the gas fee); those shares are not computed.
- Until that day no Louisiana fee was held, and the tool's note said so.
- The check: the sample lease's fees are $405.24, of which $331.44 are Louisiana's (6,520 barrels of oil and 78 of condensate at $0.04, and 16,880 Mcf at $0.004) and $73.80 Texas's.

**Oil:**

- **Incapable well:** 6.25 percent. It qualifies at 25 barrels a day or less with at least 50 percent salt water, and every well on a multiple-well lease must be certified.
- **Stripper well:**
  - 3.125 percent at 10 barrels a day or less;
  - exempt in any month the average value is below $20 per barrel;
  - it stays certified until the well averages more than 10 barrels a day for a calendar month.
- **Inactive and orphan wells returned to production:**
  - production commencing before October 1, 2028: 3.125 and 1.565 percent;
  - on or after that date: 6.25 and 3.125 percent;
  - each for ten years, with certification applications from July 1, 2018 to June 30, 2028.
- **Horizontal wells:**
  - For FY 2027, 80 percent exempt, on an oil price of $73.28 (`la_rib_26_014`). The statutory tiers run from 100 percent at $70 or less to none above $110.
  - The exemption lasts 24 months or until payout.
- **Deep wells** (true vertical depth over 15,000 feet, production from August 1994): exempt for 24 months or until payout.
- **Orphan well enhancements** (production commencing October 1, 2021 to June 30, 2031): exempt, with the tax-equivalent amount remitted to the well's trust account from the fourth month.

**Gas:**

- **Low-pressure oil well** (50 psig or less): 3 cents per Mcf.
- **Incapable gas well** (under 250,000 cubic feet a day): 1.3 cents.
- **Inactive and orphan wells:** 3.785 and 1.8925 cents for FY 2027 (`la_rib_26_013`).
- **Horizontal wells:** 100 percent exempt for FY 2027 ($3.63 per MMBtu). The exemption runs 24 months or until payout for wells completed before July 1, 2025, and 18 months for wells completed on or after.
- **Deep wells:** exempt, as for oil.
- **Gas that is not taxed at all** (47:633(A)(5)(e)): gas injected for storage, gas vented or flared and not sold, lease and drilling fuel, gas used in producing natural resources in Louisiana, and gas used for carbon black. These volumes are listed, not computed: enter only taxable volume.

**Condensate:** the deep well exemption ("natural gas, gas condensate, and oil").

## New Mexico

**Four production taxes, named as TRD names them:**

- the Oil and Gas Severance Tax;
- the Oil and Gas Conservation Tax;
- the Oil and Gas Emergency School Tax;
- the Oil and Gas Ad Valorem Production Tax.

**The base.** All four are levied on taxable value: the price at the production unit, less royalties paid the United States, New Mexico or a tribe or pueblo, and less reasonable trucking to the first place of market (`nm_trd_taxes`). The calculator subtracts the royalty share and trucking the user enters.

**The rates** come from TRD's latest published table, effective September 1, 2026 through August 31, 2027 (`nm_trd_rates_2026`, the workbook for 09/01/2026 through 08/31/2027, which TRD published in October 2026). Chain 1010 put it in on 29 December 2026, from the copy kept on 26 November 2026. Until then the file held the table for April 1 through August 31, 2026 (session 41), and said no later one was found when TRD's page was read on 2026-09-30. Session 40's link filter missed that one and used the 2021-22 table. Eleven of the 35 district rates differ between the two tables: Rio Arriba district 53 (suffix 3920) is 1.4652 percent, where the file held 1.2395, and Roosevelt district 02 is 0.6855, where it held 0.7855. Every month of a lease file is taxed on this one table, so a month before September 2026 may have owed at another district rate.

| Tax | Oil | Gas |
|---|---|---|
| Severance | 3.75 percent | 3.75 percent |
| Emergency school | 3.15 percent | 4 percent |
| Conservation | 0.24 percent | 0.19 percent |
| Ad valorem production | the district's rate, 0.6855 to 1.7247 percent (35 county, district and suffix rows) | the same |

The three rates that do not vary by district are the same in the two tables. The range was 0.7105 to 1.7249 percent on the table before.

- **Why AD /2 is the production rate.** The table's "AD /2" column is the ad valorem production rate: SEV + SCHOOL + CONS + AD /2 equals its Total Rate on every oil and gas row. Its "AD VAL" is twice that on every row: the full ad valorem rate, of which the production tax comes to half on taxable value. AD VAL is not the equipment tax on the value of production, which this note said until chain 1010. TRD's page says the equipment tax is on the assessed value of the equipment, and that "the assessed value of the equipment is a percentage of its value as established under the Ad Valorem Production Tax multiplied by the uniform assessment ratio"; the table does not give that percentage, and no figure for the equipment tax beside the production tax is printed here.
- **The reader picks the district** from the table's list.
- **The TRD calculation note** (`nm_trd_calc`) shows the same oil rates in a 2017 example, and says each tax is rounded to the cent separately. The calculator does not round per tax.
- **The Oil and Gas Production Equipment Ad Valorem Tax** is annual (due November 30) and is not computed.
- **A local levy in the total.** The ad valorem production tax is levied at the rate of the production unit's county district, so a New Mexico total with its district holds a local levy, and a Texas or Louisiana total holds none (no local tax of those states is read). Left out by default, it puts a New Mexico total 13.6 to 19.5 percent low against the median and the highest district. The calculator's lead says so (session 10207, `docs/reviews/severance-model-audit-2026-11-26.md`, finding 4).

## The calculator

- **Tax at the base rate:** the taxable value times each base rate, or the volume times a per-unit rate.
- **Tax with the exemptions chosen:**
  - One rate-group option (a reduced rate, a per-unit rate, an exemption share, or a credit) replaces the first base component.
  - A credit-group option (Texas's low-producing oil lease credit) then reduces the total.
- **Savings** is the difference. Fees are shown apart.
- **Default prices:** the mean of the latest complete calendar month of the warehouse's EIA daily spot prices (`eia_fuel_spot_prices`), labelled as an assumption and editable.
  - Oil and condensate use WTI Cushing.
  - Gas uses Henry Hub, quoted per MMBtu, times 1.034 MMBtu per Mcf: EIA's heat content of natural gas delivered to electric power in 2024, 1,034 Btu a cubic foot ("Heat Content of Natural Gas Consumed", https://www.eia.gov/dnav/ng/ng_cons_heat_dcu_nus_a.htm, read 13 November 2026; `site/data/forecast/gas.json`, `btu_per_cf`, the one place, which `/impact` reads too). Decided by chain 795 on 29 November 2026 for the calculator, the Lease tab and the lease finder together; one Mcf was priced as one MMBtu until then. One well's 46,500 Mcf of Texas gas at Henry Hub's USD 2.99: tax USD 10,427.63 before, 10,782.16 after; New Mexico's three taxes on it 11,039.38 before, 11,414.72 after; Louisiana's, per Mcf, 7,040.10 both ways. The box, and a price a reader or a file gives, are per Mcf (USD 2.99 per MMBtu reads 3.09166).
  - A hub price is not the value at the well.
  - With a Texas low-producing credit ticked, the box holds the mean of the report period's own month (the latest period held until another is chosen), as the Lease tab prices the month, so the tax and the credit are of one month; a month the warehouse does not hold leaves the default. It follows the period only while it holds a price the page put there: a price the reader typed, an emptied box included, is never replaced by the period, nor by a new state; a change between oil and gas, or Reset, brings the page's price back. Decided by chain 795 on 29 November 2026; until then the box kept the latest complete month whatever the period (August 2026's 1,860 Mcf of Texas gas at the base rate: USD 417.11 on the calculator, 389.21 on the Lease tab). The page as it opens does not move.
- **Tests:** `site/scripts/test-severance.mjs` checks 26 hand-computed cases, run by `tests/test_session40.py`: 19 from session 40 and 7 from session 41 (the per-barrel floor, high-cost gas by cost ratio, the certified tiers and New Mexico's 2026 rates). Session 41 replaced one case, since high-cost gas now takes a cost ratio.

## The lease tool (session 45, v0.2)

`/severance/lease` (since session 239 the Lease tab of `/severance`, `/severance?tab=lease`; the old address redirects) takes a lease file: one row per well and month, with `state`, `well_id`, `month` and the month's oil (bbl), gas (Mcf) and condensate (bbl), and optional prices and well facts (the template lists each column and the rule that uses it). The file is read with the browser's File API and computed in the page (`site/lib/lease.ts` on `site/lib/severance.ts`); it is never sent to the server, and the results download is made in the page. A sample of clearly fictional wells shows each flag.

**Prices.** A blank price is the month's mean of the warehouse's EIA daily spot prices (`eia_fuel_spot_prices`): WTI Cushing for oil and condensate, Henry Hub for gas (USD per MMBtu, times 1.034 MMBtu per Mcf, as the calculator), each labeled with the number of days averaged. A hub price is not the value at the well. A month the warehouse does not hold is not computed until a price is entered.

**Per well, month and product:** the base tax (Louisiana's oil rate from the completion date: 6.5 percent on or after July 1, 2025, else 12.5 percent, and 12.5 percent when no date is given; New Mexico's ad valorem rate from the district), the tax with the rules the reader ticks (one reduced rate per well and product, and the Texas low-producing oil credit beside it, as the calculator allows), and the regulatory fees apart.

**Which month's rates.** A Louisiana month is taxed at the rates of its own period since chain 1010 (29 December 2026): the gas rate (17.7 cents per Mcf in fiscal 2023, 25.1, 9.8, 10.52, then 15.14 for July 2026 to June 2027), the horizontal well shares of its fiscal year, and the inactive and orphan well rates on each side of October 2024 (the table under Louisiana above). A Louisiana gas month outside July 2022 to June 2027 shows no dollars. Every New Mexico month is still taxed on the one table the rules file holds, for September 2026 to August 2027, and a month outside it may have owed at another rate; the tab's lead says both. The month also sets the default price and the Texas certified price. Until that day every month of a file was taxed at the rates the rules file held for July 2026 to June 2027, whatever the month (session 10207, `docs/reviews/severance-model-audit-2026-11-26.md`, finding 3): a January 2024 month of 10,000 Mcf showed $1,514.00 where $2,510.00 was owed.

**"May qualify" flags.** A flag means the well's own numbers meet the rule's thresholds. The state still certifies or designates the well; the flag says so. Each flag cites its rule and states the numbers:

| Rule | The test on the file's numbers |
|---|---|
| TX low-producing oil lease (`tx_lp_oil`) | The lease's oil wells (the file's Texas wells) average less than 15 bbl per well per day over the three months before the month, when the file holds oil in each of them (otherwise the month itself, and the flag says so), or less than 5 percent oil per barrel of produced water (water from `water_cut_pct`). The barrels of those months are divided by their well days: each well's `days_produced`, or the calendar days of the month where the file leaves them blank. Chain 1010 (29 December 2026) made it so, from the Comptroller's words ("dividing the sum of lease production during the three-month period by the sum of the number of well-days, where a well-day is one well producing for one day") and its example, whose nine rows for December, January and February give 2,250 barrels over 198 well days, 11.36 a day; the tool took the month and the two before it, over calendar days, until then. The credit is from the Comptroller's certified price of the production month (2005 dollars); a month not published gives no credit |
| TX low-producing gas well (`tx_lp_gas`) | No more than 90 Mcf a day over the three months before, as the file holds them, when the well produced gas in each of them (otherwise the month itself: session 57, so a new well's zeros or short first month before it ramps up do not count), over the well's `days_produced`, or the calendar days where blank (chain 1010; calendar days always, until then); not for a well whose `well_type` is oil (casinghead gas); the certified price of the month sets the credit |
| TX high-cost gas (`tx_hcg`) | A cost ratio is given, and the month is within 120 months of completion when a date is given; the rate by Sec. 201.057(c) |
| TX and LA two-year inactive wells | 24 months or more without production before the month: `inactive_months`, or the file's own run of zero months |
| LA stripper (`la_stripper`) | 10 bbl or less per producing day (`days_produced`, else the calendar days) |
| LA incapable oil (`la_incapable`) | 25 bbl or less per producing day with 50 percent salt water or more (`water_cut_pct`); not assessed without a water cut, and the row says so |
| LA incapable gas (`la_gas_incapable`) | Under 250 Mcf a day over the month's calendar days, for a well not designated an oil well |
| LA deep wells | True vertical depth over 15,000 feet, completed after July 31, 1994 when a date is given, within 24 months of completion (commercial production is assumed to begin then; payout is not in the file) |
| LA horizontal wells | `horizontal` yes, within 24 months of completion (18 for gas from a well completed on or after July 1, 2025); payout is not in the file |
| NM district (`nm_district`) | Not a reduction: the district's ad valorem production rate applied, or, without a district, the tax left out and the range of the 2026 districts stated. No reduced New Mexico rate is flagged (see below) |

**Potential savings** of a flag are the base tax less the tax with that rule alone. A well's potential savings take, for each month and product, the one flagged rule that saves the most, since reduced rates do not stack; the lease's are the sum over its wells, and the list shows the largest first. Not assessed from a file: Louisiana's low-pressure oil well gas (wellhead pressure), Texas enhanced recovery, flared and restimulated gas (Railroad Commission certification), and payout of any well.

**Tests:** `site/scripts/test-lease.mjs`, run by `tests/test_session45.py`: a three-well, two-month lease for each state worked by hand (base, with ticks, potential savings, fees and flags), each threshold from both sides, and no network call (fetch, XMLHttpRequest, WebSocket, EventSource and sendBeacon trapped while the sample is parsed, analysed and written; the page's sources name none of them).

## The refund finder (session 57, internal)

**Who it is for.** A severance tax consultant asks one question: which Texas leases may be paying more severance tax than the rules require, and how much might they save? The page is `/severance/finder`, behind the internal token (404 without it).

**The data.**
- The Railroad Commission of Texas's Production Data Query dump, already on disk from session 49 (no new download).
- Its table OG_COUNTY_LEASE_CYCLE, streamed once and split by county for the latest 48 production months (`warehouse/connectors/rrc_statewide.py`).
- `rrc_lease_production_statewide` holds the latest 24 months, partitioned by county. It also carries the wells the RRC lists on each lease (OG_WELL_COMPLETION) and those with no shut-in date at the extract.
- **License: internal** (the RRC grants no reuse in writing). It is not in git, the public database, public Redivis or any committed JSON.

**The tests** (`warehouse/derived/severance_screen.py`). Each lease is tested month by month over the 24 months, with the rules and citations of `site/data/severance_rules.json`. A lease reported in several counties is tested once, on its sum.

| Rule | The test the data can make | The money |
|---|---|---|
| Low-producing oil lease credit (`tx_lp_oil`) | under 15 bbl per well per day, divided by the wells listed and not shut in (at least one), at calendar days (the Railroad Commission files no days produced). The table shown was built on the month and the two before it (the months with oil); since chain 1010 (29 December 2026) the finder's code takes the three months before the month when the lease filed and produced oil in each (else the month itself), and the table follows when it is next built | the certified price's credit; no certified price in the rules file, no credit |
| Low-producing gas well credit (`tx_lp_gas`) | a gas lease (one gas well) at 90 Mcf a day or less over the three months before when it produced gas in each of them (otherwise the month itself, so a new well's zeros or short first month before it ramps up do not count) | the certified price's credit |
| Two-year inactive well (`tx_oil_inactive`, `tx_gas_inactive`) | producing after 24 months or more without production, having produced before; see the two cases below | 0 percent of value |

**The two cases of the two-year inactive test:**
- **Seen:** the production before the gap is in the 48 months read. The saving is estimated on at most the lease's average producing month of the 12 before the gap, because new wells drilled on the lease are not exempt.
- **Older:** the gap runs back past the 48 months, and the RRC's first month for the lease (OG_SUMMARY_ONSHORE_LEASE) is at least 12 months older. The lease is flagged with no saving estimated.

A lease whose first RRC month falls inside the gap is new, not inactive. The first run flagged such leases (new Permian leases report zeros before their first well produces) and was corrected.

**Prices.** Monthly means of EIA's daily spot prices: WTI Cushing per barrel for oil and condensate, and Henry Hub per MMBtu for gas, times 1.034 MMBtu per Mcf (as the calculator and the Lease tab; `severance_screen.py` reads the same `gas.json`). These are labeled, and they are not the operator's prices. Base rates: 4.6 percent of value for oil and condensate, 7.5 percent for gas.

**How the finder differs from the lease tool:**
- The oil test divides by the RRC's well count, where the lease tool reads a real lease as one well.
- The inactive run counts unfiled months as months without production.

`site/scripts/test-finder.mjs` runs a gas lease and a one-well oil lease through the lease tool. Their months, base tax and saving agree with the finder to the cent.

**What no flag can see:**
- certification and the forms: AP-216 and AP-217, and the Commission's designation;
- filings already made: a credit already claimed is not in the dump;
- per-well volumes: the RRC reports leases;
- water (the oil test's other branch), flared gas, and high-cost gas already reported;
- the operator's own prices.

A flag means a lease **may** qualify, never that it qualifies. Not tax advice.

**Louisiana (Part B of session 57) was not built.**
- **The terms:** the SONRIS disclaimer of the Department of Conservation and Energy (formerly DENR) states the data is "for general informational purposes only" and disclaims warranty and liability. It grants no reuse, so the license would be internal.
- **The access:** SONRIS's parish and lease production reports sit behind a CAPTCHA. The CAPTCHA-free legacy report takes one field, one operator and one month per request. A parish's 24 months would mean thousands of requests, in effect working around the CAPTCHA, so no request was made for production data.
- **Next step:** a bulk extract from the department.

## Left out: no page read states them

**Texas:**

- the Railroad Commission's certification terms (its rules, Title 16 of the Texas Administrative Code, were not read);
- the late-application cut in high-cost gas (Sec. 201.057(f), a 10 percent reduction for a late filing), which the calculator does not model;
- the Comptroller's marketing-cost policy for gas (the page "Audit Policy on Natural Gas Marketing Costs" was not read), so no deduction is computed;
- the statute text of Tax Code chapters 201 and 202.

**Louisiana:**

- the oilfield site restoration fee of any year but July 2026 to June 2027, and its reduced shares for stripper, incapable and low pressure wells (the full fee of that year is computed since chain 1010: see Louisiana above);
- the posted field price comparison;
- the natural gas liquids rules beyond the gas rate.

**New Mexico:**

- the district rates of a month before September 2026: the file holds one table, TRD's for September 2026 to August 2027 (chain 1010; this line said the 2026-27 table was not yet published);
- the rule that sets the conservation tax at 0.19 or 0.24 percent (the table shows 0.24 for oil from April 2026);
- any price-based change in the emergency school or severance tax;
- New Mexico's reduced rates for stripper wells, enhanced recovery or well workovers (the NMSA text, on NMOneSource, could not be read as text);
- products H and C of TRD's table, which the table does not name;
- the equipment ad valorem tax.

## The pages as they stand (session 334, 20 October 2026)

- **Two tabs**: the calculator and the lease tool (`?tab=lease`); the refund finder is internal.
- **The default prices** (WTI Cushing for oil and condensate, Henry Hub for gas: monthly means of `eia_fuel_spot_prices`)
  are written beside the price box as an assumption to edit, with their months, and Reset puts every input back to the
  defaults the calculator names.
- **Downloads** (session 334): under both tabs, `eia_fuel_spot_prices` as the live set's CSV with a Python and a Stata
  reader of that CSV (session 328's shared line). The tax rules are the site's own file
  (`site/data/severance_rules.json`), each with the statute or agency page it cites; the lease tool's files are built in
  the reader's browser from what the reader enters, as before.

## The tool as a reader meets it (session 7502, 16 November 2026)

This section completes the note for the done line of chain 304: every view, every figure with its table and rule, every choice with its default and source, and what the tool does not hold. The replication (`replication/severance/replicate.py`) is written from this section and the rules file.

### The views

| Address | What it shows | Who sees it |
|---|---|---|
| `/severance` | The calculator: one month of one product in one state. Under it, "The rules this page holds, with their sources" (until chain 1010, 29 December 2026: "Every rule, with its source") | in review, like every page |
| `/severance?tab=lease` | The lease tool: a file of wells and months, read in the browser | the same |
| `/severance/lease/real` | "Load a real lease": the lease tool opened on one lease of `rrc_lease_production_monthly`, or on one lease of the statewide table when the finder opens it | internal (404 without the token or the cookie) |
| `/severance/finder` | The refund finder: totals of `severance_screen_summary.json` | internal |

Both tabs end with the downloads of `eia_fuel_spot_prices` and, since session 7502, a fold "Decisions on this page".

### How to read the rules file

`site/data/severance_rules.json` holds, for each state and product:

- `unit`: bbl or Mcf.
- `base`: the taxes at the base rate, in the order the page lists them. Each has a `basis` (`pct_value`: a share of the taxable value; `per_unit`: dollars a unit of volume) and a `rate`: a number; `variant` (Louisiana oil: the rate of the well's completion, from `variants`, the first when none is chosen); or `district` (New Mexico's ad valorem production rate, from the district chosen, 0 when none is). `min_per_unit` (Texas oil, 0.046) is a floor in dollars a unit.
- `fees`: dollars a unit, shown apart. A fee with `periods` (Louisiana's, chain 1010) takes the row that covers the production month, as a rate held by period does; with no month, `per_unit`.
- `options`: the reduced rates and exemptions (`group` `rate`, one at a time) and the credit that stacks (`group` `credit`, Texas oil only). The `kind` says how each changes the tax (below).
- `value_deduction` (a state's): the products whose value takes a deduction, and `royalty` true for New Mexico.

### How a figure is computed (the calculator, and each line of the lease tool)

1. **Gross value** = volume x price.
2. **Taxable value.** Louisiana oil: gross less volume x the transport fee per barrel; Louisiana condensate: the same deduction as oil since chain 1010 (29 December 2026, an item put to the owner for his ruling). Paragraph (A)(4) of La. R.S. 47:633 taxes condensate on "gross value", and its second sentence says how that value is found: "For the levy of this tax, gross value shall be determined in accordance with the provisions of Subparagraph (3)(a) of this Subsection." Subparagraph (3)(a) is oil's rule, the receipts less trucking, barging and pipeline fees, or the posted field price. From 29 November 2026 to that day condensate was taxed gross, with no deduction (severance audit of 26 November 2026, finding 2; decided by chain 795 on 29 November 2026, on the paragraph's first sentence alone), and before that it took the oil's deduction. With USD 2 a barrel of fees, 1,000 barrels at USD 89.38 from a well completed before July 1, 2025 owe 10,922.50, not 11,172.50. New Mexico oil and gas: gross less gross x the royalty percent, less volume x trucking per unit. Elsewhere: gross. Never below zero. The page shows the taxable value only when it differs from the gross. Louisiana's statute values oil at the higher of the receipts less those fees or the posted field price; no posted price is held, so the floor is not applied and the decisions fold says so (session 10207, `docs/reviews/severance-model-audit-2026-11-26.md`, finding 1).
3. **Each base tax** = taxable value x rate (`pct_value`) or volume x rate (`per_unit`). Texas oil takes the greater of that and volume x 0.046.
4. **Tax at the base rate** = the sum of the base taxes. A hover by it says, since chain 795 (29 November 2026), what the cross-check below found for all of Texas's oil: 22 to 25 percent above what Texas collected (`site/data/severance_collections.json`, held to `replication/severance/crosscheck.json`).
5. **One reduced rate** replaces the first base tax only, by its `kind`:
   - `rate`: taxable value x the option's rate; zero when the option has `exempt_below_price` and the taxable value per unit is below it (Louisiana's stripper well under USD 20 a barrel);
   - `per_unit`: volume x the option's rate (Louisiana gas);
   - `rate_param`: taxable value x the option's rate x (1 less the parameter percent); the parameter's default when none is typed (Texas enhanced recovery with anthropogenic CO2: 2.3 percent x (1 less 50 percent));
   - `exempt_pct`: the first base tax x (1 less `pct` percent);
   - `hcg_ratio`: taxable value x the greater of zero and (base rate less base rate x ratio / 2), the ratio's default 1.0;
   - `credit_tier`: the first base tax x (1 less the credit percent).
6. **The credit percent** of a Texas low-producing credit is read from the certified price of the report period in `certified.prices`: the first of `bounds` whose `above` the price is over sets the percent, and the last bound has no floor. A period the file does not hold earns no credit. The calculator's default period is the first the file lists, its latest.
7. **The credit** (Texas low-producing oil lease) multiplies the tax after the reduced rate by (1 less its percent).
8. **Savings** = tax at the base rate less tax with the exemptions chosen. **Fees** = volume x each fee, apart; a fee held by period is that of the production month, and a month no row covers has no fee figure ("not held").

Nothing is rounded before display. A dollar figure is shown to the cent, a rate to four decimals of a percent or of a cent.

### Default prices

- **The calculator:** the daily rows of `eia_fuel_spot_prices` (`variable` `spot_price`; `eia:wti_cushing` for oil and condensate, `eia:henry_hub` for gas) are read from the first day of the month three months before the month the page is drawn in. The default is the mean of the latest complete month, rounded to the cent, half up. A month is complete once a later month is held. With no complete month in that window the page says "not held: enter a price" and computes nothing until one is typed. (Until session 7502 the read began 75 days before the day drawn; see the faults file, row 1.)
- **The lease tool:** the mean of each calendar month since January 2023, rounded to the cent, the latest month held included and labelled as possibly partial. A line whose month has no mean and no price in the file is not computed and is listed under "Rows to check".
- The calculator opens on Texas, oil, 1,000 bbl, the default price, nothing ticked, no deduction, Louisiana's completion "before July 1, 2025", no New Mexico district.

### The lease file

- One row a state, well and month; a second row of the same three is reported and not used.
- A well fact given on any row of a well holds for its other rows: `completion_date`, `depth_ft`, `horizontal`, `well_type`, `inactive_months`, `hcg_cost_ratio`, `nm_district`, `royalty_pct`, `trucking_per_unit`, `transport_per_bbl`. A row's own `days_produced`, `water_cut_pct`, volumes, prices and `exemptions` are that row's alone.
- A line is drawn for each product of a row with a volume over zero. Its base tax is step 4 with the well's facts (Louisiana's oil rate from the completion date; New Mexico's district, royalty and trucking; Louisiana's transport).
- A flag's saving is the base tax less the tax with that rule alone, the rule's report period being the production month and the high-cost ratio the well's. The line's best is the largest saving of its flags; a well's potential is the sum of its lines' bests; the lease's is the sum of its wells'.
- "Tick the best flagged rule of each well" ticks, for each well and product, the flagged reduced rate with the largest total saving over the file (and the credit when it saves anything). A rule that saves nothing is not ticked.
- The Louisiana windows count whole months from the month of completion (that month is month 0): deep wells under 24; horizontal wells under 24, or under 18 for gas from a well completed on or after July 1, 2025. Texas high-cost gas: under 120. With no completion date a window is not checked and the rule is flagged.

### Load a real lease (internal)

- `rrc_lease_production_monthly`: one Permian county (Martin), August 2024 to July 2026, months with a filed report only. **License: internal.**
- The page states the county's counts: leases (distinct `entity`) and operators (distinct `x_operator_no`).
- A lease becomes the tool's file: Texas, one well, one row a month held; oil = `oil_bbl`; gas = `gas_mcf` plus `casinghead_gas_mcf`; condensate = `condensate_bbl`; `well_type` gas when the RRC's code is G, else oil; no price, so each month takes the warehouse's mean.
- So an oil lease's casinghead gas is taxed as gas and is never flagged as a low-producing gas well, and the low-producing oil test reads the lease as one well.
- **The replication's four real leases** are picked by rule, and named by the rule only: A, the oil lease with the most oil over the table; B, the gas lease with the most gas; C, among oil leases with one well listed and oil in each of 24 months, the one with the least oil; D, among gas leases with gas in each of 24 months, the one with the least gas. A tie goes to the smaller lease id. Only each lease's totals are written. On 29 December 2026 (chain 1010), when the kept figures were written again on rules version `2026-12-29.1`, no gas lease of the table met rule D: the kept files hold A, B and C, and for D the words "no lease meets the rule", from the replication and from the page's own functions alike.

### The refund finder (internal): not replicated here

`severance_screen_summary.json`, `severance_screen_flags.csv.gz` and `rrc_lease_production_statewide` are built on the data machine and are not on the machine of session 7502. The page draws the summary's totals as they are (whole dollars, counts); it computes nothing from them. Its replication waits on those files (the faults file, row 4).

### The choices that move a figure

The page's fold "Decisions on this page" lists these 14, each with its default and its source on hover (`site/app/severance/Decisions.tsx`). Each is changed in place, in the box or list named.

| Choice | Default | Source | Changed where |
|---|---|---|---|
| A hub price stands for the value at the well | the latest complete month's mean: WTI Cushing, Henry Hub | EIA daily spot prices | the price box; a file's price columns |
| One Mcf is priced as 1.034 MMBtu | 1,034 Btu a cubic foot, 2024 | EIA, Heat Content of Natural Gas Consumed, U.S., Electric Power, 2024 (`site/data/forecast/gas.json`) | the price box |
| Texas oil's floor of 4.6 cents a barrel; none for condensate | the greater of the two for oil | Tax Code Sec. 202.052(a); Sec. 201.055(b) | not a setting |
| One reduced rate a well and month; the oil credit stacks | none ticked | the Comptroller's pages | the list of rules |
| A low-producing credit follows the certified price (2005 dollars) | the latest period held, November 2026 | the Comptroller's certified prices; Secs. 201.059(b), 202.058(c) | the report period list, which the price box follows unless a price was typed |
| High-cost gas by cost ratio; the 50 percent cap not tracked | ratio 1.0, so 3.75 percent | Sec. 201.057(c) | the ratio box; `hcg_cost_ratio` |
| Louisiana oil by completion date | before July 1, 2025: 12.5 percent | La. R.S. 47:633 | the completion list; `completion_date` |
| Louisiana gas by volume at the year's rate | 15.14 cents per Mcf, fiscal 2027 | RIB No. 26-013, RIB No. 26-014 | not a setting |
| Deductions only where the rule states them (Louisiana's on oil and, since chain 1010, on condensate) | 0 | La. R.S. 47:633(A)(3)(a) and (A)(4); TRD | the deduction boxes |
| New Mexico's ad valorem rate by district | not chosen: left out | TRD's table, September 2026 to August 2027 | the district list; `nm_district` |
| No tax rounded on its own | none | TRD's calculation note says New Mexico rounds each | not a setting |
| Texas's two fees apart, and since chain 1010 Louisiana's oilfield site restoration fee of July 2026 to June 2027 | apart | the Comptroller's pages; Louisiana's RIB No. 26-016 | not a setting |
| A flag is the file's numbers meeting a threshold; the best one a line | nothing ticked | each rule's cited page | the ticks under a well |
| A gas well's three months before, when it produced in each | three months | the Comptroller's page; session 57 | not a setting |

### The cross-check (16 November 2026)

`replication/severance/crosscheck.py` and `crosscheck.json`. The robots file and the terms of each host were read first: `comptroller.texas.gov` allows `/taxes/` and `/transparency/` and its policies pages state no bar on automated reading; `www.eia.gov` allows `/dnav/` and states its publications are in the public domain; `legis.la.gov` has no robots file; `www.tax.newmexico.gov` allows every path. Each request carried the User-Agent "ERW research project, github.com/SamuelEnrique/erw". No figure was adjusted.

| What | Ours | Theirs | Publisher, document, date | Difference and why |
|---|---|---|---|---|
| Texas oil, gas and condensate rates; the two fees; the enhanced recovery rate | 4.6, 7.5, 4.6 percent; USD 0.00625 and 0.000667; 2.3 percent | the same | Texas Comptroller, Crude Oil Production Tax and Natural Gas Production Tax pages, read 16 November 2026 | none |
| Texas certified prices, January 2025 to August 2026 | 20 periods each for oil and gas | the same 20, to the cent | Texas Comptroller, low-producing oil leases and gas wells pages, read 16 November 2026 | none |
| The latest certified period | August 2026 | September 2026: oil USD 48.59 (no credit), gas USD 1.23 (100 percent credit) | the same pages | the rules file was read on 30 September 2026; one period is newer (faults file, row 2). Mended on 29 December 2026 by chain 1010: the file holds to November 2026 |
| Louisiana oil 12.5 percent before July 1, 2025, incapable 6.25, stripper 10 barrels and USD 20, the gas base of 7 cents, horizontal 24 and 18 months | as the rules file | the statute's words | La. R.S. 47:633, legis.la.gov, read 16 November 2026 | none |
| Texas oil production tax, fiscal 2025 | USD 6,621,844,278 (4.6 percent of EIA's Texas production, August 2024 to July 2025, at EIA's Texas first purchase price) | USD 5,383,668,225 | Texas Comptroller, Historical All Funds (Excluding Trusts) Revenue, fiscal 2025; EIA, Texas Field Production of Crude Oil (released 30 October 2026) and Texas Crude Oil First Purchase Price (released 2 November 2026) | ours is 23 percent above. Not measured here: EIA's crude holds lease condensate (taxed under the gas tax), enhanced recovery pays 2.3 percent, exempt royalty pays nothing, collections are cash |
| The same, fiscal 2026 | USD 7,175,971,817 | USD 5,876,551,070 | the same documents, fiscal 2026 | ours is 22 percent above, for the same reasons |
| The same at the tool's default price (WTI Cushing monthly means) | USD 6,729,074,711 (2025); 7,215,622,875 (2026) | as above | as above | 25 and 23 percent above: the hub price is above the first purchase price |
| Texas natural gas production tax | USD 2,749,852,795 (2025); 3,531,268,715 (2026): 7.5 percent of EIA's marketed production at Henry Hub | USD 2,479,282,624; 2,434,406,070 | Texas Comptroller, the same workbook; EIA, Texas Natural Gas Marketed Production (released 30 October 2026) | 11 and 45 percent above. Not measured here: Henry Hub is not the price at a Texas well, high-cost gas and the low-producing credit, marketing costs; theirs also holds the condensate tax |
| New Mexico's rates | TRD's table | none to stand against | TRD's page states no rate in words; the table is the only source read | said so |
| Louisiana collections, New Mexico collections | not computed | not read | | no published production and collections were set side by side for these two states in this session |

**The gas line since 29 November 2026.** The lines above are those of 16 November, with one Mcf priced as one MMBtu; at 1.034 MMBtu per Mcf (chain 795) the two gas figures are 3.4 percent higher: USD 2,843,347,790 (2025) and 3,651,331,851 (2026), 15 and 50 percent above the Comptroller's. `crosscheck.py` computes them so; `crosscheck.json` is the run of 16 November until it is run again.

**What the collections lines say.** The base rule on a hub or first purchase price gives a ceiling, not a forecast of what a state collects: 22 to 25 percent above for Texas oil in two fiscal years. A reader estimating a state's revenue from this tool should expect that gap.

### The sentences of 29 December 2026

Chain 1010 drew eight sentences of the owner's list of that day on `/severance`. Each is listed with where it is drawn, what was read for it, and what was not. A figure of ERW's own is worked out when the page is drawn; a publisher's figure is typed from its page, with the link.

| Where | The sentence | Read for it | Not read, or not reproduced |
|---|---|---|---|
| Beside the price, Texas gas | "Texas taxes gas at its value at the well. The Comptroller's statewide averages for January 2026 were USD 4.50 per Mcf for gas wells and 3.77 for casinghead gas, where this page's hub price gives 7.98. In July 2025 the hub price was 5 to 16 percent under them. Find your county at the Comptroller's page." | The Comptroller's County Average Natural Gas Sale Values, https://comptroller.texas.gov/taxes/natural-gas/county-average/01-2026.php (posted May 20, 2026: casinghead gas 3.77, gas well gas 4.50) and https://comptroller.texas.gov/taxes/natural-gas/county-average/07-2025.php (posted Sept. 30, 2025: 3.94 and 3.50), read 29 December 2026. The hub figures are the page's: the mean of the month's Henry Hub days at 1.034 MMBtu per Mcf, 7.98 for January 2026 and 3.31 for July 2025, which is 5.5 percent under 3.50 and 16.0 percent under 3.94. A month the price table does not hold drops its clause | none |
| The hover by "Tax at the base rate" | "On Texas gas: 7.5 percent of EIA's marketed production at the Henry Hub monthly mean, one Mcf priced as 1.034 MMBtu, is 14.7 percent above the whole natural gas production tax collected in fiscal 2025 and 50.0 percent above ... in fiscal 2026." The oil rows of the hover stay | The cross-check's two gas rows above, times 1.034: 2,843,347,790 over 2,479,282,624 and 3,651,331,851 over 2,434,406,070 | The list also gave a figure for crude from oil wells alone, without condensate: not reproduced (no production of crude apart from condensate was read), so it is not drawn |
| The opening note | "Texas gas is taxed on receipts less marketing costs: compression, dehydration, sweetening and delivery (Tax Code Sec. 201.101). Type a price net of them." | The Comptroller's page on marketing costs, which on 29 December 2026 says only that its audit policy is being replaced by a rule | The section's text: the sentence and its citation are the owner's |
| The volume's hover | "Take the royalties of the United States, Texas and its counties, schools and universities off the volume first. In Louisiana, the United States' only." | none | The sentence is the owner's; no page stating it was read |
| The volume's hover | "Every owner bears the tax on his share, royalty owners included; the purchaser or operator withholds it (Tax Code Secs. 201.205 and 202.156; La. R.S. 47:632 and 47:636). A lease may say otherwise." For New Mexico the hover still says the rule is not one this page has read | The Comptroller's natural gas page: "Natural gas taxes are primarily paid by a producer. Depending on the contract between producer and purchaser, both parties can agree that a purchaser will pay the natural gas taxes." | The four sections' text: the sentence and its citations are the owner's |
| Under the calculator | The list's title is "The rules this page holds, with their sources" (it was "Every rule, with its source"), and a line names what is not held: in Texas, wells back from orphan status, casinghead gas sold after flaring, output with geothermal energy; in Louisiana, tertiary recovery before payout, produced water injection, reclaimed oil; in New Mexico, stripper, enhanced recovery and workover rates | "Left out" above | none |
| The lease file's column help (oil and condensate), a New Mexico row with condensate, and beside New Mexico on the calculator | "In New Mexico condensate is taxed as oil: put it in the oil column." | TRD's table lists no condensate product (see New Mexico above) | The sentence is the owner's; no page stating it was read |
| Beside the volume, Louisiana gas, and the gas column's help | "Louisiana's Mcf is measured at 15.025 pounds per square inch. Multiply a volume measured at 14.65, as in Texas, by 0.975 first." | La. R.S. 47:633(5)(a)(i): "measured at a base pressure of 15.025 pounds per square inch absolute and at the temperature base of sixty degrees Fahrenheit". The factor is 14.65 over 15.025, 0.975 | That a Texas volume is measured at 14.65: the owner's; no page stating it was read |
