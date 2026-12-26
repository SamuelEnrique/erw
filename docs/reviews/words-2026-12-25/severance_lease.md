# 19. Severance tax for a lease (`/severance?tab=lease`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What tax do my wells owe the state, and which of them may owe less?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 19.1 | **Title** | Severance tax for a lease: every well, every month | State tax on all the wells of a lease | |
| 19.2 | **Under the title** | For each well and month the tool computes the state production tax at the base rate and with the reduced rates you tick, and flags each rule whose thresholds the well's own numbers meet, with the statute or agency page that states it. | Taxed in full, Texas's oil would have brought the state USD 7.18 billion in the fiscal year 2026; it took in USD 5.88 billion, partly because some wells owe less or nothing. | |
| 19.3 | **Try first** | (nothing) | Press Try it with made-up wells and see which of them may owe less tax. | |
| 19.4 | over the title, the way back to the first tab | Severance tax calculator | The calculator for one month of oil or gas | |
| 19.5 | over the tool | Your lease | Give your wells' numbers | |
| 19.6 | the large dashed box | Drop a CSV here, or click to choose one. It is read in this tab only. | Drop your file here, or click to choose one (CSV, from any spreadsheet) | |
| 19.7 | in the dashed box, once a file is in | Loaded: | Reading from {file name} | |
| 19.8 | under it, a large text box | Or paste the rows (a header line first) | Or paste the rows here, with the column names in the first line | |
| 19.9 | a button | Try the sample (fictional wells) | Try it with made-up wells | |
| 19.10 | a button | Download the template | Download an empty file to fill in (CSV) | |
| 19.11 | a button | Download the sample | Download the made-up wells (CSV) | |
| 19.12 | a button, once there are rows | Clear | Clear and start again | |
| 19.13 | a fold beside the boxes | state, well_id and month are required | What each column means; needed: state, well_id, month, and oil or gas | |
| 19.14 | the fold, beside oil_price | USD per bbl; blank: the month's WTI Cushing mean from the warehouse | USD per barrel; if blank, the month's average WTI price, at Cushing, Oklahoma | |
| 19.15 | the fold, beside gas_price | USD per Mcf; blank: the month's Henry Hub mean (USD per MMBtu, times 1.034 MMBtu per Mcf) | USD per thousand cubic feet; if blank, the month's average at Henry Hub, Louisiana | |
| 19.16 | the fold, beside completion_date | YYYY-MM-DD; Louisiana's oil rate, and the windows of the horizontal, deep and high-cost gas rules | The day the well was completed, YYYY-MM-DD; several rules count from it | |
| 19.17 | the fold, beside days_produced | producing days in the month (Louisiana stripper and incapable oil wells); blank: the calendar days | Days the well ran in the month; if blank, every day | |
| 19.18 | the fold, beside water_cut_pct | produced water as a percent of oil and water (TX low-producing oil lease, LA incapable oil well) | Water, as a percent of all the oil and water that came up | |
| 19.19 | the fold, beside well_type | oil or gas, as the state designates the well (TX low-producing and high-cost gas, LA incapable gas) | Oil or gas, as the state has the well on its books | |
| 19.20 | the fold, beside inactive_months | months without production before the well's production resumed (two-year inactive wells) | How many months the well stood idle before it produced again | |
| 19.21 | the fold, beside hcg_cost_ratio | drilling and completion costs over the median for high-cost gas wells (TX high-cost gas) | Texas gas: the well's cost divided by the median for high-cost gas wells | |
| 19.22 | the fold, beside nm_district | New Mexico: the TRD suffix (e.g. 2510) or the county, district and suffix label | New Mexico's local tax: a number such as 2510, or county and tax district | |
| 19.23 | the fold, beside exemptions | rule ids you claim, separated by ';' (e.g. tx_eor;tx_lp_oil); you can also tick them on the page | Reductions you already claim; easier to choose on this page, well by well | |
| 19.24 | the result, first figure | Base tax, the lease | Tax at the full rate, all wells | |
| 19.25 | the result, second figure | With the rules you ticked | Tax with the reductions you chose | |
| 19.26 | the result, third figure | Potential savings, flagged rules | What these wells might save | |
| 19.27 | the result, fourth figure | Regulatory fees (not in the tax) | Texas cleanup fees, on top of the tax | |
| 19.28 | under the figures, a button | Tick the best flagged rule of each well | Choose the largest reduction for every well | |
| 19.29 | under the figures, a button | Untick all | Take all reductions away | |
| 19.30 | the first table, its title | May qualify: the largest potential savings first | Wells that may owe less, largest saving first | |
| 19.31 | the first table, its columns | Savings | Well; Reduction; Months; Might save; Law | |
| 19.32 | the list of wells, its title | Each well: totals and the rules you tick | Well by well: choose a reduction and see the tax | |
| 19.33 | for each well and product, a menu | reduced rate or exemption | {Oil}: choose a reduction | |
| 19.34 | the first line of that menu | None: the base rate | None: the full rate | |
| 19.35 | in that menu, before a reduction the well's numbers fit | May qualify: | Seems to fit: | |
| 19.36 | the last table, its title | Every well, month and product | Every line of your file, with its tax | |
| 19.37 | the last table, columns 6 and 7 | With ticks | Tax at the full rate; Tax with your choice | |
| 19.38 | the last table, the last column | May qualify (the well's numbers against the rule) | Reductions that may fit, and why | |
| 19.39 | the last table, the small word under each price | warehouse | from your file; average for the month | |
| 19.40 | Message: under the title, first of all | Your file stays on your computer. It is read and computed in this browser tab. Nothing in it is sent to this site's server or anywhere else, and nothing is stored: close the tab and it is gone. | Your file stays on your computer. It is worked out in your own browser: nothing is sent, nothing is stored. Close the page and the results are gone; your file is untouched. | |
| 19.41 | Message: under the title, what to give | Drop a CSV of your wells' monthly production, or paste the rows. | Give the state, a name and the month for each well, with the oil or gas it brought up. We look for reductions in Texas and Louisiana; for New Mexico we work out the full tax only. | |
| 19.42 | Message: beside the results, on the rates used | Every month of a file is taxed at the rates the rules file holds today: Louisiana's gas rate and horizontal well shares for July 2026 to June 2027, New Mexico's table for April to August 2026. A month outside those may have owed at another rate; only Texas's certified prices are read month by month. | Every month is taxed at one set of rates: in Louisiana those for {July 2026 to June 2027}, in New Mexico those for {April to August 2026}. A month outside them may have owed more or less. | |
| 19.43 | Message: a Texas well's month is later than the last price the state certified that we have | no credit computed | The credit for {month} is not worked out: we have the state's certified prices up to {last month}. This well may owe less than shown. | |
| 19.44 | Message: beside the results, what 'may' means | flag means the numbers in your file meet the rule's thresholds; the state still has to certify or designate the well, and some tests (payout, pressure, the Railroad Commission's designation) are not in the file. | An estimate, not tax advice. 'May owe less' means the well's numbers fit the rule. The state must still approve the well, and some rules ask for things your file does not have. | |
| 19.45 | Message: under the buttons, on the made-up wells | The sample's wells, FICTIONAL-TX-1 to FICTIONAL-NM-3, are made up: not real wells, operators or production. They are there to show what each flag looks like. | The made-up wells stand for no real well, company or output. They show what the result looks like. | |
| 19.46 | Message: some lines of the file cannot be used | Rows to check | {n} lines need another look. The rest are worked out below. | |
| 19.47 | Message: the file has columns we do not use | Columns not used: | We did not use these columns: {names}. | |
| 19.48 | Message: the file is empty | The file is empty | This file has nothing in it. Choose another, or try the made-up wells. | |
| 19.49 | Message: a needed column is missing | The header has no | The first line of the file must name a column called {column}. The empty file has every name. | |
| 19.50 | Message: a line names another state | is not one of | Line {n}: we know the rules of Texas (TX), Louisiana (LA) and New Mexico (NM) only, not {state}. | |
| 19.51 | Message: a month is written another way | is not YYYY-MM | Line {n}: write the month as year and month, for example 2026-08. | |
| 19.52 | Message: the same well and month stand twice | appears twice; only the first row is used | Line {n}: {well} already has a line for {month}. We used the first one. | |
| 19.53 | Message: a number cannot be read | is not a number of zero or more | Line {n}: {column} should be a number, zero or more. It says "{typed}". | |
| 19.54 | Message: two reductions were chosen for one well and month | both ticked: only | Two reductions are chosen for the {oil} of {well}, and only one counts in a month. We used {name}. | |
| 19.55 | Message: a Louisiana oil well has no completion date | completion_date not given: | No completion date given, so we took the rate for wells completed before 1 July 2025: {rate} percent. | |
| 19.56 | Message: no well fits any reduction | No rule's thresholds are met by the numbers in the file. | None of these wells fits a reduction by its numbers. More columns, such as the completion date, may show one. | |
| 19.57 | Message: beside the buttons, on what the wells might save | Potential savings take, for each well, month and product, the one flagged rule that saves the most (reduced rates do not stack). | We count only the largest reduction for each well, month and product: the states allow one reduced rate at a time. | |
| 19.58 | Message: the hover beside the fees, when no well is in Texas | The rules file holds regulatory fees for Texas only: its two cleanup fees, on oil and on gas. This file has no Texas well, so no fee is computed. | We have the cleanup fees of Texas only, and none of these wells is there. Louisiana has a fee of its own that is not counted here. | |
| 19.59 | Message: beside the fees, when the file has wells in Texas and in another state | (nothing) | These are Texas's two cleanup fees alone. Louisiana has a fee of its own, which is not counted here. | |
| 19.60 | Message: under the last table, on the prices | are the month's hub means (hover for the label), not the value at the well, which is what the states tax. | Where your file gives no price we took the month's average: WTI for oil, Henry Hub in Louisiana for gas. The price at your own well may be lower. Put it in the file: all but Louisiana's gas tax depends on it. | |
| 19.61 | Message: the source line under the tool | Default prices only: monthly means of EIA daily spot prices, WTI Cushing (oil, condensate; | Average prices from EIA, the federal energy statistics office, {first} to {last}. Tax rules from each state's laws and tax office, as they stood on 30 September 2026. | |

**Kept as they are:** Download the results (CSV).

**Defined on this page, on pointing at the word:**

- severance tax: a state tax on oil, gas, coal and other minerals taken from the ground
- lease: the right to drill on someone's land, and the wells drilled under it
- CSV: a plain table file that every spreadsheet can save and open
- exemption: a rule that frees a well from the tax, often for some years
- reduction: any rule that lowers the tax: an exemption, a lower rate or a credit
- low-producing well: a well whose daily output is under the limit a state's rule sets
- stripper well: the trade's name for a well with a very small daily output
- high-cost gas well: a gas well the Railroad Commission of Texas has certified as costly to drill
- completed (a well): drilled and made ready to produce
- cleanup fee (Texas): a small Texas charge on oil and gas, named for cleaning up oil fields
- condensate: a very light oil that comes up with natural gas
- thousand cubic feet: the unit gas is measured in at the well; the trade writes Mcf
- WTI: West Texas Intermediate, the main US crude oil price
- Henry Hub: the Louisiana pipeline junction whose gas price the country quotes
- EIA: U.S. Energy Information Administration, the federal government's energy statistics office

**Where the figure comes from:**

- 7.18, 2026, from `site/data/severance_collections.json`. The full rate of 4.6 percent on all the oil EIA counts in Texas, at the price EIA counts at the well (Texas first purchase price), in the state's fiscal year 2026. The page's first tab prints it in the hover beside the tax at the full rate.
- 5.88, 2026, from `site/data/severance_collections.json`. What the Texas Comptroller counted in. 'Partly': oil from enhanced recovery pays 2.3 percent and some wells nothing, but EIA's oil also holds condensate, which Texas taxes as gas, and the money counts refunds and late reports (the file's 'not_measured'). How much each explains is not measured.

**To know:**

- The tool tests a well's numbers against 15 of the 24 reductions in our list by itself; the others can only be chosen by hand (site/lib/lease.ts, flagsFor). The words say 'may owe less' and never 'all'.
- The student asked for the list of the reductions, each with its state and its law. It stands at the foot of the first tab: a link to it here would serve whoever owns no well. Code.
- The first press needs its button near the top. Today it stands under the dashed box and the paste box, below the first screen on a phone.
- The names of the reductions come from severance_rules.json in the states' own words, as on the first tab.
- The terms 'severance tax' and 'lease' are repeated from the first tab, since a visitor may land here.
- Texas's certified prices for September to November 2026 and New Mexico's table from September 2026 are out and not in our file (C1003-166 and 167). Until they are, a file with autumn months shows some Texas wells a tax they do not owe; the new message says so.

**What its last readers took it for:**

- The venture partner, who would click: Someone who runs oil or gas wells in Texas, Louisiana or New Mexico loads a spreadsheet of monthly output and sees the state production tax on each well, and which wells could be paying less.
- The graduate student, who would click: It works out how much tax the owner of oil or gas wells pays to Texas, Louisiana or New Mexico, and points to the tax breaks that could make the bill smaller.
- The grid engineer, who would not click: A calculator for people who own oil or gas wells: from each well's output for a month it works out the state production tax in Texas, Louisiana or New Mexico, and points to wells that might be due a lower rate.
