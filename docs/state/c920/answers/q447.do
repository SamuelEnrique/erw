* Reprint the figures of question q447 of chain 920 from q447.csv (Stata; not run here).
* How much energy did Texas's batteries sell a day ahead this year, against last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q447.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = energy_sold_mwh; expected 1973005.6
quietly summarize value if role == "energy_sold_mwh"
scalar f1 = r(sum)
display "energy_sold_mwh = " %20.6f f1
* f2 = energy_bought_mwh; expected 1403869.9
quietly summarize value if role == "energy_bought_mwh"
scalar f2 = r(sum)
display "energy_bought_mwh = " %20.6f f2
* f3 = revenue_total_usd; expected 145959477.88
quietly summarize value if role == "revenue_total_usd"
scalar f3 = r(sum)
display "revenue_total_usd = " %20.6f f3
* f4 = revenue_energy_usd; expected 89564792.39999999
quietly summarize value if role == "revenue_energy_usd"
scalar f4 = r(sum)
display "revenue_energy_usd = " %20.6f f4
* f5 = revenue_ancillary_usd; expected 56394685.480000004
quietly summarize value if role == "revenue_ancillary_usd"
scalar f5 = r(sum)
display "revenue_ancillary_usd = " %20.6f f5
* f6 = mw_sep; expected 20815.8
quietly summarize value if role == "mw_sep"
assert r(N) == 1
scalar f6 = r(mean)
display "mw_sep = " %20.6f f6
* f7 = ancillary_share; expected 38.637220617056926
scalar f7 = f5/f3*100
display "ancillary_share = " %20.6f f7
