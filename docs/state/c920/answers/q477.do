* Reprint the figures of question q477 of chain 920 from q477.csv (Stata; not run here).
* Which part of the country's grid gives off the most CO2 for each kilowatt-hour, and which the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q477.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rate_max; expected 699.926139
quietly summarize value if role == "co2_rate"
scalar f1 = r(max)
display "rate_max = " %20.6f f1
* f2 = rate_max_label; expected Puerto Rico Miscellaneous (PRMS)
quietly summarize value if role == "co2_rate"
levelsof label if role == "co2_rate" & value == r(max), local(f2) clean
display "rate_max_label = `f2'"
* f3 = rate_min; expected 109.809723
quietly summarize value if role == "co2_rate"
scalar f3 = r(min)
display "rate_min = " %20.6f f3
* f4 = rate_min_label; expected NPCC Upstate NY (NYUP)
quietly summarize value if role == "co2_rate"
levelsof label if role == "co2_rate" & value == r(min), local(f4) clean
display "rate_min_label = `f4'"
* f5 = subregions; expected 27.0
quietly summarize value if role == "co2_rate"
scalar f5 = r(N)
display "subregions = " %20.6f f5
* f6 = co2_all; expected 1458459438.825695
quietly summarize value if role == "co2_emissions"
scalar f6 = r(sum)
display "co2_all = " %20.6f f6
* f7 = gen_all; expected 4190970937.357
quietly summarize value if role == "net_generation"
scalar f7 = r(sum)
display "gen_all = " %20.6f f7
* f8 = rate_all_t_mwh; expected 0.34800037046915433
scalar f8 = f6/f7
display "rate_all_t_mwh = " %20.6f f8
* f9 = rate_all_kg_mwh; expected 348.00037046915435
scalar f9 = f8*1000
display "rate_all_kg_mwh = " %20.6f f9
* f10 = max_on_min; expected 6.37399057094425
scalar f10 = f1/f3
display "max_on_min = " %20.6f f10
