* ERW Research, queue_outcomes: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_queue_outcomes.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring mw hybrid unsplit queue_year, replace force

* a request has left the queue when it is operating (Berkeley Lab's "operational") or withdrawn

generate byte left = inlist(status, "operating", "withdrawn")

count if status == "operating"

scalar n_op = r(N)

count if status == "withdrawn"

scalar n_wd = r(N)

display "left=" n_op + n_wd

display "operating=" n_op

display "withdrawn=" n_wd

display "operating_share_pct=" %12.6f n_op / (n_op + n_wd) * 100

display "withdrawn_share_pct=" %12.6f n_wd / (n_op + n_wd) * 100

summarize mw if status == "operating"

scalar mw_op = r(sum)

summarize mw if status == "withdrawn"

scalar mw_wd = r(sum)

display "left_mw=" %16.3f mw_op + mw_wd

display "operating_mw=" %16.3f mw_op

display "withdrawn_mw=" %16.3f mw_wd

display "operating_mw_share_pct=" %12.6f mw_op / (mw_op + mw_wd) * 100

display "withdrawn_mw_share_pct=" %12.6f mw_wd / (mw_op + mw_wd) * 100

count if status == "active"

display "active=" r(N)

count if status == "suspended"

display "suspended=" r(N)

summarize mw if left == 0

display "still_mw=" %16.3f r(sum)
