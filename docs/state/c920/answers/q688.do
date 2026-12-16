* Reprint the figures of question q688 of chain 920 from q688.csv (Stata; not run here).
* In which month of 2026 did a Texas battery earn the most, and from what?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q688.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dayahead_top_month; expected 2026-01
quietly summarize value if role == "dayahead_t"
levelsof label if role == "dayahead_t" & value == r(max), local(f1) clean
display "dayahead_top_month = `f1'"
* f2 = dayahead_top_usd_per_mw; expected 11329.8106
quietly summarize value if role == "dayahead_t"
scalar f2 = r(max)
display "dayahead_top_usd_per_mw = " %20.6f f2
* f3 = dayahead_year_usd_per_mw; expected 41330.2082
quietly summarize value if role == "dayahead_t"
scalar f3 = r(sum)
display "dayahead_year_usd_per_mw = " %20.6f f3
* f4 = foresight_top_month; expected 2026-01
quietly summarize value if role == "foresight_t"
levelsof label if role == "foresight_t" & value == r(max), local(f4) clean
display "foresight_top_month = `f4'"
* f5 = foresight_top_usd_per_mw; expected 11334.0013
quietly summarize value if role == "foresight_t"
scalar f5 = r(max)
display "foresight_top_usd_per_mw = " %20.6f f5
* f6 = foresight_year_usd_per_mw; expected 47702.807
quietly summarize value if role == "foresight_t"
scalar f6 = r(sum)
display "foresight_year_usd_per_mw = " %20.6f f6
