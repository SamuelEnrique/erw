* Reprint the figures of question q1126 of chain 920 from q1126.csv (Stata; not run here).
* Which state's nuclear plants reported the most events to the NRC from 7 May 2025 to 16 October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1126.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
