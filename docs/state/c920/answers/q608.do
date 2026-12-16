* Reprint the figures of question q608 of chain 920 from q608.csv (Stata; not run here).
* How much of the electricity American utilities handle is lost on the way to their customers?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q608.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = losses_mwh_2015; expected 190442688.0
quietly summarize value if role == "energy_losses_2015"
scalar f1 = r(sum)
display "losses_mwh_2015 = " %20.6f f1
* f2 = utilities_with_losses_2015; expected 1931.0
quietly summarize value if role == "energy_losses_2015"
scalar f2 = r(N)
display "utilities_with_losses_2015 = " %20.6f f2
* f3 = retail_mwh_2015; expected 3717621159.0
quietly summarize value if role == "retail_sales_2015"
scalar f3 = r(sum)
display "retail_mwh_2015 = " %20.6f f3
* f4 = disp_mwh_2015; expected 7357934605.0
quietly summarize value if role == "total_disposition_2015"
scalar f4 = r(sum)
display "disp_mwh_2015 = " %20.6f f4
* f5 = losses_of_disposition_pct_2015; expected 2.58826285124343
scalar f5 = f1/f4*100
display "losses_of_disposition_pct_2015 = " %20.6f f5
* f6 = rep_losses_2015; expected 190442688.0
quietly summarize value if role == "rep_energy_losses_2015"
scalar f6 = r(sum)
display "rep_losses_2015 = " %20.6f f6
* f7 = rep_retail_2015; expected 3127161053.0
quietly summarize value if role == "rep_retail_sales_2015"
scalar f7 = r(sum)
display "rep_retail_2015 = " %20.6f f7
* f8 = losses_mwh_2025; expected 192321238.0
quietly summarize value if role == "energy_losses_2025"
scalar f8 = r(sum)
display "losses_mwh_2025 = " %20.6f f8
* f9 = utilities_with_losses_2025; expected 1349.0
quietly summarize value if role == "energy_losses_2025"
scalar f9 = r(N)
display "utilities_with_losses_2025 = " %20.6f f9
* f10 = retail_mwh_2025; expected 3931687560.0
quietly summarize value if role == "retail_sales_2025"
scalar f10 = r(sum)
display "retail_mwh_2025 = " %20.6f f10
* f11 = disp_mwh_2025; expected 7119096999.0
quietly summarize value if role == "total_disposition_2025"
scalar f11 = r(sum)
display "disp_mwh_2025 = " %20.6f f11
* f12 = losses_of_disposition_pct_2025; expected 2.7014836014597754
scalar f12 = f8/f11*100
display "losses_of_disposition_pct_2025 = " %20.6f f12
* f13 = rep_losses_2025; expected 192321238.0
quietly summarize value if role == "rep_energy_losses_2025"
scalar f13 = r(sum)
display "rep_losses_2025 = " %20.6f f13
* f14 = rep_retail_2025; expected 3190458463.0
quietly summarize value if role == "rep_retail_sales_2025"
scalar f14 = r(sum)
display "rep_retail_2025 = " %20.6f f14
