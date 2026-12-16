* Reprint the figures of question q539 of chain 920 from q539.csv (Stata; not run here).
* Where does Europe's nuclear fuel come from?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q539.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = enrichment_swu_DE; expected 3500000.0
quietly summarize value if role == "en_DE"
assert r(N) == 1
scalar f1 = r(mean)
display "enrichment_swu_DE = " %20.6f f1
* f2 = enrichment_swu_EU27_2020; expected 16000000.0
quietly summarize value if role == "en_EU27_2020"
assert r(N) == 1
scalar f2 = r(mean)
display "enrichment_swu_EU27_2020 = " %20.6f f2
* f3 = enrichment_swu_FR; expected 7500000.0
quietly summarize value if role == "en_FR"
assert r(N) == 1
scalar f3 = r(mean)
display "enrichment_swu_FR = " %20.6f f3
* f4 = enrichment_swu_NL; expected 5000000.0
quietly summarize value if role == "en_NL"
assert r(N) == 1
scalar f4 = r(mean)
display "enrichment_swu_NL = " %20.6f f4
* f5 = fresh_fuel_t_EU27_2020; expected 1652.96
quietly summarize value if role == "ff_eu"
assert r(N) == 1
scalar f5 = r(mean)
display "fresh_fuel_t_EU27_2020 = " %20.6f f5
* f6 = fr_share_pct; expected 46.875
scalar f6 = f3/f2*100
display "fr_share_pct = " %20.6f f6
