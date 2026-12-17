* Reprint the figures of question q601 of chain 920 from q601.csv (Stata; not run here).
* Did Texas buy more or less power held in reserve in 2026 than in 2023?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q601.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_mw_rrs; expected 2517.4333333333334
quietly summarize value if role == "rrs"
scalar f1 = r(mean)
display "mean_mw_rrs = " %20.6f f1
* f2 = mean_mw_ecrs; expected 1676.125
quietly summarize value if role == "ecrs"
scalar f2 = r(mean)
display "mean_mw_ecrs = " %20.6f f2
* f3 = mean_mw_nspin; expected 2553.925
quietly summarize value if role == "nspin"
scalar f3 = r(mean)
display "mean_mw_nspin = " %20.6f f3
* f4 = mean_mw_regup; expected 477.19166666666666
quietly summarize value if role == "regup"
scalar f4 = r(mean)
display "mean_mw_regup = " %20.6f f4
* f5 = mean_mw_regdn; expected 450.99583333333334
quietly summarize value if role == "regdn"
scalar f5 = r(mean)
display "mean_mw_regdn = " %20.6f f5
* f6 = hours_rrs; expected 960.0
quietly summarize value if role == "rrs"
scalar f6 = r(N)
display "hours_rrs = " %20.6f f6
