* ERW Research, caiso_curtailment_hours: reproduces the card's numbers from its CSV

* one row for each clock hour (Pacific standard time) with a curtailment above zero

clear all

import delimited "erw_2026_research_caiso_curtailment_hours.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring mwh local_mwh system_mwh unspecified_mwh threshold_mwh at_least counted hours_in_period rows_behind, replace force

* the hours counted: above the threshold, or at or above it when the question said at least

generate byte c = cond(at_least == 1, mwh >= threshold_mwh, mwh > threshold_mwh)

count if c == 1

scalar n_hours = r(N)

display "hours=" n_hours

display "share_hours_pct=" %12.6f n_hours / hours_in_period[1] * 100

summarize mwh if c == 1

display "mwh=" %16.3f r(sum)

display "hours_any=" _N

summarize mwh

display "mwh_all=" %16.3f r(sum)

display "top_hour_mwh=" %16.6f r(max)

count if mwh > 1

display "hours_over_1_mwh=" r(N)

summarize local_mwh if c == 1

display "local_mwh=" %16.3f r(sum)

summarize system_mwh if c == 1

display "system_mwh=" %16.3f r(sum)

summarize unspecified_mwh if c == 1

display "unspecified_mwh=" %16.3f r(sum)
