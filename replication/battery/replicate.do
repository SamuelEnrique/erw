* ERW, What a battery earns (/cost-of-power/battery): the headline numbers of the default case, rebuilt from erw_2026_battery_dispatch.csv.

* The default case: ERCOT, a 4-hour battery, perfect foresight, 100 MW. Method: docs/methods/battery_earns_algorithm.md.

* Session 263: the defaults are the page's since the owner's ruling of 12 October 2026 (20 percent debt, a hurdle rate of 12 percent), and the file rebuilds scenario A's column too (NPV at the hurdle rate, IRR, breakeven toll, merchant tail), line for line with site/lib/battery/finance.ts. Not run: Stata is not on the machine that wrote it; its Python mirror was run.

* The file has 14 comment lines; the column names are on line 15 and the hours start on line 16.

* Expected values (session 304, 19 October 2026): what this file displays at the page's defaults, equal to the page value by value;

* the Python mirror beside it printed these lines for the window November 2025 to October 2026, as written on 26 November 2026 (session 10000; the lines of 19 October 2026 were those of the window October 2025 to September 2026):

*   last twelve months, all streams, USD per kW: 80.40

*   share from ancillary services, percent: 33

*   annual debt payments, USD: 2,261,119

*   debt coverage, last twelve months, times: 2.58

*   scenario A, NPV at the hurdle rate, USD per kW: -583.94

*   scenario A, NPV at the hurdle rate, USD for 100 MW: -58,393,606

*   scenario A, IRR, percent a year: none

* (chain 795, 29 November 2026: after federal income tax at 21 percent, two rates set the NPV to zero, so no IRR; -70,423,260 and -9.3 before tax)

*   scenario A, breakeven toll, USD per kW-month: 4.19

*   calendar year 2024, months held: 12, energy USD per kW: 62.70, ancillary USD per kW: 84.98

*   calendar year 2025, months held: 12, energy USD per kW: 57.39, ancillary USD per kW: 30.05

clear all

import delimited using "../../site/public/battery/erw_2026_battery_dispatch.csv", varnames(15) rowrange(16) stringcols(_all) clear

destring hour_of_day, replace force

destring in_last_twelve, replace force

destring switch_used, replace force

destring price_energy_usd_mwh, replace force

destring price_regup_usd_mw, replace force

destring price_regdn_usd_mw, replace force

destring price_rrs_usd_mw, replace force

destring price_ecrs_usd_mw, replace force

destring price_nspin_usd_mw, replace force

destring charge_mw, replace force

destring discharge_mw, replace force

destring soc_mwh, replace force

destring award_regup_mw, replace force

destring award_regdn_mw, replace force

destring award_rrs_mw, replace force

destring award_ecrs_mw, replace force

destring award_nspin_mw, replace force

destring revenue_energy_usd, replace force

destring revenue_regup_usd, replace force

destring revenue_regdn_usd, replace force

destring revenue_rrs_usd, replace force

destring revenue_ecrs_usd, replace force

destring revenue_nspin_usd, replace force

destring revenue_ancillary_usd, replace force

destring revenue_total_usd, replace force

replace price_regup_usd_mw = . if price_regup_usd_mw == -999

replace price_regdn_usd_mw = . if price_regdn_usd_mw == -999

replace price_rrs_usd_mw = . if price_rrs_usd_mw == -999

replace price_ecrs_usd_mw = . if price_ecrs_usd_mw == -999

replace price_nspin_usd_mw = . if price_nspin_usd_mw == -999

replace award_regup_mw = . if award_regup_mw == -999

replace award_regdn_mw = . if award_regdn_mw == -999

replace award_rrs_mw = . if award_rrs_mw == -999

replace award_ecrs_mw = . if award_ecrs_mw == -999

replace award_nspin_mw = . if award_nspin_mw == -999

replace revenue_regup_usd = . if revenue_regup_usd == -999

replace revenue_regdn_usd = . if revenue_regdn_usd == -999

replace revenue_rrs_usd = . if revenue_rrs_usd == -999

replace revenue_ecrs_usd = . if revenue_ecrs_usd == -999

replace revenue_nspin_usd = . if revenue_nspin_usd == -999

* The reader's inputs, from this folder's assumptions.csv (the page's defaults; assumptions.json holds the same values with their sources). Change a value there to see what it moves.

preserve

import delimited using "assumptions.csv", varnames(1) stringcols(_all) clear

destring value, replace force

forvalues i = 1/`=_N' {
    local n = name[`i']
    scalar s_`n' = value[`i']
}

restore

* The term of the debt, cut to the project life; the level payment per dollar borrowed; the payments in USD for the size and per kW.

scalar s_debt_years_used = min(s_debt_years, s_life_years)

scalar s_crf = s_debt_rate / (1 - (1 + s_debt_rate)^(-s_debt_years_used))

scalar s_debt_service = round(s_capex_usd_kw * 1000 * s_debt_share * s_crf * s_mw)

scalar s_debt_kw = s_capex_usd_kw * s_debt_share * s_crf

* The NPV to equity, USD per kW, at the rate in s_rate_pct: equity paid in at year 0, then each year's revenue (cut by the degradation each year after the first) less fixed O&M less the debt payment while the debt lasts less the federal income tax (finance.ts, flows and npv; no contract).

* Chain 795 (29 November 2026): the tax is s_tax_rate of revenue less fixed O&M, the debt's interest (the level loan's opening balance times the rate) and depreciation (the 5-year MACRS shares, half-year convention, of the capital cost; no credit); a year's loss is used as it arises (a negative tax).

capture program drop erw_npv

program define erw_npv

    scalar s_npv = -s_capex_usd_kw * (1 - s_debt_share)

    scalar s_balance = s_capex_usd_kw * s_debt_share

    forvalues t = 1/`=s_life_years' {
        scalar s_interest = cond(`t' <= s_debt_years_used, s_balance * s_debt_rate, 0)
        scalar s_macrs = cond(`t' == 1, 0.2, cond(`t' == 2, 0.32, cond(`t' == 3, 0.192, cond(`t' == 4 | `t' == 5, 0.1152, cond(`t' == 6, 0.0576, 0)))))
        scalar s_before = s_rev_kw * (1 - s_degradation)^(`t' - 1) - s_fom_usd_kw_year
        scalar s_tax_t = s_tax_rate * (s_before - s_interest - s_capex_usd_kw * s_macrs)
        scalar s_npv = s_npv + (s_before - cond(`t' <= s_debt_years_used, s_debt_kw, 0) - s_tax_t) / (1 + s_rate_pct / 100)^`t'
        scalar s_balance = s_balance - cond(`t' <= s_debt_years_used, s_debt_kw - s_interest, 0)
    }

end

* Check of the file against itself: revenue is price times megawatts, hour by hour (the largest difference is printed; rounding only).

gen check_energy = abs(revenue_energy_usd - price_energy_usd_mwh * (discharge_mw - charge_mw))

quietly summarize check_energy

display "largest difference, energy revenue against price times megawatts, USD: " %12.8f r(max)

foreach k in regup regdn rrs ecrs nspin {
    gen check_`k' = abs(revenue_`k'_usd - price_`k'_usd_mw * award_`k'_mw)
    quietly summarize check_`k'
    display "largest difference, `k' revenue against price times megawatts, USD: " %12.8f r(max)
}

* One row a local month: the sums of its hours, per MW of rated power, and the days it holds.

gen local_date = date(local_day, "YMD")

gen month = mofd(local_date)

format month %tm

egen day_tag = tag(local_day)

collapse (sum) revenue_energy_usd revenue_regup_usd revenue_regdn_usd revenue_rrs_usd revenue_ecrs_usd revenue_nspin_usd revenue_ancillary_usd revenue_total_usd (sum) days_held = day_tag (max) in_last_twelve, by(month)

gen days_in_month = day(dofm(month + 1) - 1)

gen held = days_held / days_in_month >= 0.9 - 1e-9

gen calendar_year = year(dofm(month))

* The last twelve months: the first headline number, the summary sentence and the first column of Income by stream.

foreach k in energy regup regdn rrs ecrs nspin ancillary total {
    quietly summarize revenue_`k'_usd if in_last_twelve == 1 & held == 1
    scalar s_l12_`k' = r(sum)
    display "last twelve months, `k', USD for 100 MW: " %15.0fc round(s_l12_`k' * s_mw)
}

quietly count if in_last_twelve == 1 & held == 1

display "months in the last twelve that are held: " r(N)

display "last twelve months, all streams, USD per kW: " %9.2f s_l12_total / 1000

display "share from ancillary services, percent: " %3.0f round(100 * s_l12_ancillary / s_l12_total)

display "annual debt payments, USD: " %15.0fc s_debt_service

display "debt coverage, last twelve months, times: " %9.2f (s_l12_total * s_mw - s_fom_usd_kw_year * 1000 * s_mw) / s_debt_service

* Scenario A at its defaults: the last twelve months' revenue every year of the life (finance.ts, resultOf).

scalar s_rev_kw = s_l12_total / 1000

display "scenario A, debt coverage, times: " %9.2f (s_rev_kw - s_fom_usd_kw_year) / s_debt_kw

scalar s_rate_pct = s_hurdle_pct

erw_npv

scalar s_npv_kw = s_npv

display "scenario A, NPV at the hurdle rate, USD per kW: " %9.2f s_npv_kw

display "scenario A, NPV at the hurdle rate, USD for 100 MW: " %15.0fc round(s_npv_kw * 1000 * s_mw)

* The IRR (finance.ts, irr): bisection between -99 and 1,000 percent, at most 200 halvings or until the bracket is 1e-10 wide; none when the NPV has the same sign at both ends.

scalar s_lo = -99

scalar s_hi = 1000

scalar s_rate_pct = s_lo

erw_npv

scalar s_flo = s_npv

scalar s_rate_pct = s_hi

erw_npv

scalar s_fhi = s_npv

scalar s_irr = .

scalar s_done = 0

* The search runs only when the NPV is not zero at either end and changes sign between them (s_go).

scalar s_go = (s_flo != 0) & (s_fhi != 0) & ((s_flo > 0) != (s_fhi > 0))

if s_flo == 0 scalar s_irr = s_lo

if s_flo != 0 & s_fhi == 0 scalar s_irr = s_hi

forvalues i = 1/200 {
    if s_go == 1 & s_done == 0 & s_hi - s_lo > 1e-10 {
        scalar s_mid = (s_lo + s_hi) / 2
        scalar s_rate_pct = s_mid
        erw_npv
        scalar s_same = (s_npv > 0) == (s_flo > 0)
        if s_npv == 0 {
            scalar s_irr = s_mid
            scalar s_done = 1
        }
        if s_npv != 0 & s_same == 1 {
            scalar s_lo = s_mid
            scalar s_flo = s_npv
        }
        if s_npv != 0 & s_same == 0 {
            scalar s_hi = s_mid
        }
    }
}

if s_go == 1 & s_done == 0 scalar s_irr = (s_lo + s_hi) / 2

if s_irr == . display "scenario A, IRR, percent a year: none"

if s_irr != . display "scenario A, IRR, percent a year: " %9.1f s_irr

display "scenario A, breakeven toll, USD per kW-month: " %9.2f (s_toll_target * s_debt_kw + s_fom_usd_kw_year) / 12

* The merchant tail: the years of the life after the debt's, and the present value at the hurdle rate of their revenue less fixed O&M, after the federal income tax (no debt is left; the depreciation of years 1 to 6 counts only where the tail begins before year 7).

scalar s_tail_years = max(0, s_life_years - s_debt_years_used)

scalar s_tail = 0

forvalues t = 1/`=s_life_years' {
    scalar s_macrs = cond(`t' == 1, 0.2, cond(`t' == 2, 0.32, cond(`t' == 3, 0.192, cond(`t' == 4 | `t' == 5, 0.1152, cond(`t' == 6, 0.0576, 0)))))
    scalar s_before = s_rev_kw * (1 - s_degradation)^(`t' - 1) - s_fom_usd_kw_year
    if `t' > s_debt_years_used scalar s_tail = s_tail + (s_before - s_tax_rate * (s_before - s_capex_usd_kw * s_macrs)) / (1 + s_hurdle_pct / 100)^`t'
}

display "scenario A, merchant tail, years: " s_tail_years ", USD for 100 MW: " %15.0fc round(s_tail * 1000 * s_mw)

* The chart's full calendar years inside the file, USD per kW.

foreach y in 2024 2025 {
    quietly summarize revenue_energy_usd if calendar_year == `y' & held == 1
    scalar s_year_energy = r(sum)
    quietly summarize revenue_ancillary_usd if calendar_year == `y' & held == 1
    display "calendar year `y', months held: " r(N) ", energy USD per kW: " %9.2f s_year_energy / 1000 ", ancillary USD per kW: " %9.2f r(sum) / 1000
}

* A bad month: the 10th percentile of the held months of the 36, by total revenue, nearest rank.

keep if held == 1

sort revenue_total_usd month

scalar s_n36 = _N

scalar s_rank = max(1, ceil(0.1 * s_n36))

display "months held of the 36: " s_n36

display "a bad month: " %tm month[s_rank] ", USD for 100 MW: " %15.0fc round(revenue_total_usd[s_rank] * s_mw)

* Not in this file: the average of every year held, the last three full years, the column without February 2021 and the stress days need the years before the file's first month.

* Session 1488: each figure the page shows for these months (page_figures.csv) beside the replication, with the difference.

display "the page shows, for the months of the public file:"

display "last twelve months, all streams, USD per kW: replication " %9.2f s_l12_total / 1000 ", the page 80.40, difference " %9.4f s_l12_total / 1000 - 80.40

display "annual debt payments, USD: replication " %15.0fc s_debt_service ", the page 2,261,119, difference " %9.0f s_debt_service - 2261119

display "scenario A, NPV at the hurdle rate, USD per kW: replication " %9.2f s_npv_kw ", the page -583.94, difference " %9.4f s_npv_kw - (-583.94)

display "scenario A, IRR, percent a year: replication " %9.1f s_irr " (. is none), the page none"

display "months held of the 36: replication " s_n36 ", the page 36"

display "a bad month, USD for 100 MW: replication " %15.0fc round(revenue_total_usd[s_rank] * s_mw) ", the page 475,477"

display "the other figures of page_figures.csv are displayed above in the page's own words; replicate.py compares every one"
