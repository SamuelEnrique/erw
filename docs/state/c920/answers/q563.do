* Reprint the figures of question q563 of chain 920 from q563.csv (Stata; not run here).
* When did the Texas grid set its four official peaks this year: which months and hours, and did any come in winter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q563.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = intervals; expected 28.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "intervals = " %20.6f f1
* f2 = start_16_or_17; expected 27.0
quietly summarize value if role == "h1617"
scalar f2 = r(N)
display "start_16_or_17 = " %20.6f f2
* f3 = start_before_16; expected 1.0
quietly summarize value if role == "hlt16"
scalar f3 = r(N)
display "start_before_16 = " %20.6f f3
* f4 = max_mw_2025; expected 83968.463332
quietly summarize value if role == "y2025"
scalar f4 = r(max)
display "max_mw_2025 = " %20.6f f4
* f5 = max_interval_2025; expected 2025-08-18 17:00
quietly summarize value if role == "y2025"
levelsof label if role == "y2025" & value == r(max), local(f5) clean
display "max_interval_2025 = `f5'"
* f6 = max_mw_2018; expected 73538.700008
quietly summarize value if role == "y2018"
scalar f6 = r(max)
display "max_mw_2018 = " %20.6f f6
* f7 = max_interval_2018; expected 2018-07-19 17:00
quietly summarize value if role == "y2018"
levelsof label if role == "y2018" & value == r(max), local(f7) clean
display "max_interval_2018 = `f7'"
* f8 = max_change_pct; expected 14.182686562130398
scalar f8 = (f4/f6-1)*100
display "max_change_pct = " %20.6f f8
