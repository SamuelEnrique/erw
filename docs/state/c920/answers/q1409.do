* Reprint the figures of question q1409 of chain 920 from q1409.csv (Stata; not run here).
* In how many states did the federal government collect less in royalties on oil and gas from federal onshore land in the twelve months September 2025 to August 2026 than in the twelve months before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1409.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
