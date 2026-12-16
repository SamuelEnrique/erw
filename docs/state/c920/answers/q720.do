* Reprint the figures of question q720 of chain 920 from q720.csv (Stata; not run here).
* How much of Canada's electricity is lost on the way to its users, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q720.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = available_mwh_2015; expected 574388760.0
quietly summarize value if role == "total_electricity_available_for_use_within_specific_geographic_border_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "available_mwh_2015 = " %20.6f f1
* f2 = unallocated_mwh_2015; expected 15156838.0
quietly summarize value if role == "unallocated_electricity_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "unallocated_mwh_2015 = " %20.6f f2
* f3 = unallocated_pct_2015; expected 2.6387769147850317
scalar f3 = f2/f1*100
display "unallocated_pct_2015 = " %20.6f f3
* f4 = sales_mwh_2015; expected 488979196.0
quietly summarize value if role == "total_sales_of_electricity_to_ultimate_customers_2015"
assert r(N) == 1
scalar f4 = r(mean)
display "sales_mwh_2015 = " %20.6f f4
* f5 = used_by_producers_mwh_2015; expected 70252726.0
quietly summarize value if role == "electricity_used_by_producers_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "used_by_producers_mwh_2015 = " %20.6f f5
* f6 = available_mwh_2025; expected 633063861.0
quietly summarize value if role == "total_electricity_available_for_use_within_specific_geographic_border_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "available_mwh_2025 = " %20.6f f6
* f7 = unallocated_mwh_2025; expected 56131542.0
quietly summarize value if role == "unallocated_electricity_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "unallocated_mwh_2025 = " %20.6f f7
* f8 = unallocated_pct_2025; expected 8.866647657210052
scalar f8 = f7/f6*100
display "unallocated_pct_2025 = " %20.6f f8
* f9 = sales_mwh_2025; expected 516285690.0
quietly summarize value if role == "total_sales_of_electricity_to_ultimate_customers_2025"
assert r(N) == 1
scalar f9 = r(mean)
display "sales_mwh_2025 = " %20.6f f9
* f10 = used_by_producers_mwh_2025; expected 60646629.0
quietly summarize value if role == "electricity_used_by_producers_2025"
assert r(N) == 1
scalar f10 = r(mean)
display "used_by_producers_mwh_2025 = " %20.6f f10
