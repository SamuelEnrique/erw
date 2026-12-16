* Reprint the figures of question q342 of chain 920 from q342.csv (Stata; not run here).
* How full are Norway's hydropower lakes going into this winter, against the usual?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q342.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now; expected 69.25853
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now = " %20.6f f1
* f2 = mean_wk; expected 81.88438628125
quietly summarize value if role == "wk"
scalar f2 = r(mean)
display "mean_wk = " %20.6f f2
* f3 = min_wk; expected 63.75397
quietly summarize value if role == "wk"
scalar f3 = r(min)
display "min_wk = " %20.6f f3
* f4 = min_wk_year; expected 1996
quietly summarize value if role == "wk"
levelsof label if role == "wk" & value == r(min), local(f4) clean
display "min_wk_year = `f4'"
* f5 = max_wk; expected 94.763875
quietly summarize value if role == "wk"
scalar f5 = r(max)
display "max_wk = " %20.6f f5
* f6 = n_years; expected 32.0
quietly summarize value if role == "wk"
scalar f6 = r(N)
display "n_years = " %20.6f f6
* f7 = now_vs_mean; expected -12.625856281250009
scalar f7 = f1-f2
display "now_vs_mean = " %20.6f f7
