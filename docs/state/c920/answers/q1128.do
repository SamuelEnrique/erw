* Reprint the figures of question q1128 of chain 920 from q1128.csv (Stata; not run here).
* What kinds of reactor, and how many units, do the applications to build new reactors received from March 2025 to May 2026 propose?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1128.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
