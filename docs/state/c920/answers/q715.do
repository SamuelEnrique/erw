* Reprint the figures of question q715 of chain 920 from q715.csv (Stata; not run here).
* How cold does the newest forecast held say the days ahead will be where the grids measure their weather, against the same days of last year?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q715.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = fc_mean_f_KLGA; expected 46.940000000000005
quietly summarize value if role == "fc_KLGA"
scalar f1 = r(mean)
display "fc_mean_f_KLGA = " %20.6f f1
* f2 = obs2025_mean_f_KLGA; expected 36.807500000000005
quietly summarize value if role == "ob_KLGA"
scalar f2 = r(mean)
display "obs2025_mean_f_KLGA = " %20.6f f2
* f3 = fc_mean_f_KBOS; expected 45.364999999999995
quietly summarize value if role == "fc_KBOS"
scalar f3 = r(mean)
display "fc_mean_f_KBOS = " %20.6f f3
* f4 = obs2025_mean_f_KBOS; expected 35.480000000000004
quietly summarize value if role == "ob_KBOS"
scalar f4 = r(mean)
display "obs2025_mean_f_KBOS = " %20.6f f4
