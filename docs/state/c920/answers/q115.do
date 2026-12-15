* Reprint the figures of question q115 of chain 920 from q115.csv (Stata; not run here).
* Is more money going into building power plants and power lines this year than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q115.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pe26; expected 89700000000.0
quietly summarize value if role == "pe26"
scalar f1 = r(sum)
display "pe26 = " %20.6f f1
* f2 = pe25; expected 84577000000.0
quietly summarize value if role == "pe25"
scalar f2 = r(sum)
display "pe25 = " %20.6f f2
* f3 = pe_pct; expected 6.057202312685472
scalar f3 = (f1/f2-1)*100
display "pe_pct = " %20.6f f3
* f4 = pp26; expected 105990000000.0
quietly summarize value if role == "pp26"
scalar f4 = r(sum)
display "pp26 = " %20.6f f4
* f5 = pp25; expected 100295000000.0
quietly summarize value if role == "pp25"
scalar f5 = r(sum)
display "pp25 = " %20.6f f5
* f6 = pp_pct; expected 5.678249164963356
scalar f6 = (f4/f5-1)*100
display "pp_pct = " %20.6f f6
* f7 = pu26; expected 13176000000.0
quietly summarize value if role == "pu26"
scalar f7 = r(sum)
display "pu26 = " %20.6f f7
* f8 = pu25; expected 13585000000.0
quietly summarize value if role == "pu25"
scalar f8 = r(sum)
display "pu25 = " %20.6f f8
* f9 = pu_pct; expected -3.010673536989328
scalar f9 = (f7/f8-1)*100
display "pu_pct = " %20.6f f9
