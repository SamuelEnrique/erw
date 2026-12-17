* Reprint the figures of question q1397 of chain 920 from q1397.csv (Stata; not run here).
* In how many states are generators totalling 100 MW or more planned to begin operating in December 2026, in EIA's list of December 2026, and what share of the megawatts planned for 2026 in that list is due in December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1397.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
