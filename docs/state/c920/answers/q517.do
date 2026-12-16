* Reprint the figures of question q517 of chain 920 from q517.csv (Stata; not run here).
* How much natural gas does the country keep as a liquid in tanks for the coldest days?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q517.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lng_withdrawals_mmcf_2024; expected 45435.0
quietly summarize value if role == "lng_withdrawals_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "lng_withdrawals_mmcf_2024 = " %20.6f f1
* f2 = lng_additions_mmcf_2024; expected 44470.0
quietly summarize value if role == "lng_additions_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "lng_additions_mmcf_2024 = " %20.6f f2
* f3 = lng_withdrawals_mmcf_2014; expected 64056.0
quietly summarize value if role == "lng_withdrawals_2014"
assert r(N) == 1
scalar f3 = r(mean)
display "lng_withdrawals_mmcf_2014 = " %20.6f f3
* f4 = lng_additions_mmcf_2014; expected 64615.0
quietly summarize value if role == "lng_additions_2014"
assert r(N) == 1
scalar f4 = r(mean)
display "lng_additions_mmcf_2014 = " %20.6f f4
* f5 = underground_withdrawals_mmcf_2024; expected 3668387.0
quietly summarize value if role == "ug_2024"
scalar f5 = r(sum)
display "underground_withdrawals_mmcf_2024 = " %20.6f f5
* f6 = ug_months; expected 12.0
quietly summarize value if role == "ug_2024"
scalar f6 = r(N)
display "ug_months = " %20.6f f6
