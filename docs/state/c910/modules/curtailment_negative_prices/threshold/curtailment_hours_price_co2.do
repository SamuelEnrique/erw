* ERW Research, curtailment_hours_price_co2: reproduces the card's numbers from its CSV

* one row for each hour of the day, Pacific standard time (UTC-8); sums are over the hours compared

* the marginal columns are in the file only when the question asked for a marginal rate; mw is empty when no load was named

clear all

import delimited "erw_2026_research_curtailment_hours_price_co2.csv", varnames(10) rowrange(11) stringcols(_all) clear

destring hour_of_day_pst hours_compared curtailment_hours curtailed_mwh other_hours, replace force

destring price_sum_curtailment rate_sum_curtailment price_sum_other rate_sum_other, replace force

destring curtailed_mwh_other_hours curtailment_hours_not_compared curtailed_mwh_not_compared, replace force

destring mw threshold_mwh at_least hours_in_period hours_with_price hours_with_rate, replace force

generate double mwh_all = curtailed_mwh + curtailed_mwh_not_compared

quietly summarize curtailment_hours

scalar hc = r(sum)

quietly summarize other_hours

scalar ho = r(sum)

quietly summarize price_sum_curtailment

scalar pc = r(sum)

quietly summarize price_sum_other

scalar po = r(sum)

quietly summarize rate_sum_curtailment

scalar rc = r(sum)

quietly summarize rate_sum_other

scalar ro = r(sum)

display "hours_period=" hours_in_period[1]

display "hours_compared=" hc + ho

display "curtailment_hours=" hc

display "other_hours=" ho

quietly summarize curtailed_mwh

display "curtailed_mwh=" %16.6f r(sum)

quietly summarize curtailment_hours_not_compared

display "curtailment_hours_not_compared=" r(sum)

display "share_compared_pct=" %12.6f (hc + ho) / hours_in_period[1] * 100

display "share_curtailment_hours_pct=" %12.6f hc / (hc + ho) * 100

display "price_curtailment_usd_mwh=" %12.4f pc / hc

display "price_other_usd_mwh=" %12.4f po / ho

display "price_apart_usd_mwh=" %12.4f pc / hc - po / ho

display "price_all_usd_mwh=" %12.4f (pc + po) / (hc + ho)

display "rate_curtailment_kg_mwh=" %12.4f rc / hc

display "rate_other_kg_mwh=" %12.4f ro / ho

display "rate_apart_kg_mwh=" %12.4f rc / hc - ro / ho

display "rate_all_kg_mwh=" %12.4f (rc + ro) / (hc + ho)

* a load of a stated MW: in the curtailment hours, and in every hour compared (missing when no load was named)

display "load_curtailment_mwh=" %16.3f mw[1] * hc

display "load_curtailment_usd=" %16.2f mw[1] * pc

display "load_curtailment_t=" %16.3f mw[1] * rc / 1000

display "load_all_mwh=" %16.3f mw[1] * (hc + ho)

display "load_all_usd=" %16.2f mw[1] * (pc + po)

display "load_all_t=" %16.3f mw[1] * (rc + ro) / 1000

* the hours of the day with the most curtailed MWh (every curtailment hour of the period; a tie by the earlier hour)

quietly summarize mwh_all

scalar mwh_total = r(sum)

display "curtailed_mwh_all=" %16.6f mwh_total

gsort -mwh_all hour_of_day_pst

list hour_of_day_pst mwh_all curtailment_hours in 1/3, noobs

quietly summarize mwh_all in 1/3

display "top_hours_mwh=" %16.6f r(sum)

display "top_hours_share_pct=" %12.6f r(sum) / mwh_total * 100

quietly summarize curtailment_hours in 1/3

scalar th = r(sum)

quietly summarize price_sum_curtailment in 1/3

display "top_hours_price_curtailment_usd_mwh=" %12.4f r(sum) / th

quietly summarize rate_sum_curtailment in 1/3

display "top_hours_rate_curtailment_kg_mwh=" %12.4f r(sum) / th

* the marginal rate, when the file holds its columns

capture confirm variable marginal_sum_curtailment

if _rc == 0 {
    destring marginal_sum_curtailment marginal_sum_other, replace force
    quietly summarize marginal_sum_curtailment
    scalar mc = r(sum)
    quietly summarize marginal_sum_other
    scalar mo = r(sum)
    display "marginal_curtailment_kg_mwh=" %12.4f mc / hc
    display "marginal_other_kg_mwh=" %12.4f mo / ho
    display "marginal_all_kg_mwh=" %12.4f (mc + mo) / (hc + ho)
    display "load_curtailment_t_marginal=" %16.3f mw[1] * mc / 1000
    display "load_all_t_marginal=" %16.3f mw[1] * (mc + mo) / 1000
}

* the hours by their day-ahead price, when the file holds their columns (the question asked about a price below zero)

* a price of exactly zero is not below zero; the hours with a price and no CO2 rate are not compared and are counted apart

capture confirm variable price_below_zero_hours

if _rc == 0 {
    destring price_below_zero_hours price_below_zero_curtailment_hours price_zero_hours price_zero_curtailment_hours, replace force
    destring price_below_zero_hours_not_compared price_below_zero_curtailment_hours_not_compared, replace force
    quietly summarize price_below_zero_hours
    scalar nb = r(sum)
    quietly summarize price_below_zero_curtailment_hours
    scalar nbc = r(sum)
    quietly summarize price_below_zero_hours_not_compared
    scalar nbn = r(sum)
    quietly summarize price_below_zero_curtailment_hours_not_compared
    scalar nbcn = r(sum)
    display "price_below_zero_hours=" nb
    display "price_below_zero_curtailment_hours=" nbc
    display "price_below_zero_other_hours=" nb - nbc
    display "price_below_zero_share_pct=" %12.6f nb / (hc + ho) * 100
    display "curtailment_share_of_price_below_zero_pct=" %12.6f nbc / nb * 100
    display "price_below_zero_share_of_curtailment_hours_pct=" %12.6f nbc / hc * 100
    display "price_below_zero_share_of_other_hours_pct=" %12.6f (nb - nbc) / ho * 100
    quietly summarize price_zero_hours
    display "price_zero_hours=" r(sum)
    quietly summarize price_zero_curtailment_hours
    display "price_zero_curtailment_hours=" r(sum)
    display "hours_with_price_not_compared=" hours_with_price[1] - (hc + ho)
    display "price_below_zero_hours_not_compared=" nbn
    display "price_below_zero_curtailment_hours_not_compared=" nbcn
    display "price_below_zero_hours_with_price=" nb + nbn
    display "price_below_zero_curtailment_hours_with_price=" nbc + nbcn
}
