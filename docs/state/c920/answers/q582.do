* Reprint the figures of question q582 of chain 920 from q582.csv (Stata; not run here).
* How much more gas did the European Union bring in during the coldest month of last winter than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q582.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = extra_eu_mwh_2025-12; expected 293863082.779
quietly summarize value if role == "ex_2025-12"
scalar f1 = r(sum)
display "extra_eu_mwh_2025-12 = " %20.6f f1
* f2 = extra_eu_mwh_2026-01; expected 291388434.445
quietly summarize value if role == "ex_2026-01"
scalar f2 = r(sum)
display "extra_eu_mwh_2026-01 = " %20.6f f2
* f3 = extra_eu_mwh_2026-02; expected 283720860.834
quietly summarize value if role == "ex_2026-02"
scalar f3 = r(sum)
display "extra_eu_mwh_2026-02 = " %20.6f f3
* f4 = extra_eu_mwh_2025-06; expected 294516970.278
quietly summarize value if role == "ex_2025-06"
scalar f4 = r(sum)
display "extra_eu_mwh_2025-06 = " %20.6f f4
* f5 = extra_eu_mwh_2025-07; expected 304623544.999
quietly summarize value if role == "ex_2025-07"
scalar f5 = r(sum)
display "extra_eu_mwh_2025-07 = " %20.6f f5
* f6 = extra_eu_mwh_2025-08; expected 276762114.999
quietly summarize value if role == "ex_2025-08"
scalar f6 = r(sum)
display "extra_eu_mwh_2025-08 = " %20.6f f6
