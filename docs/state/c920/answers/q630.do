* Reprint the figures of question q630 of chain 920 from q630.csv (Stata; not run here).
* Which state leans most on power plants that stand in other states?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q630.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_bcfd_in; expected 48.230000000000004
quietly summarize value if role == "top"
scalar f1 = r(sum)
display "top_bcfd_in = " %20.6f f1
* f2 = top_state_in; expected Louisiana
quietly summarize value if role == "top"
levelsof label if role == "top" & value == r(max), local(f2) clean
display "top_state_in = `f2'"
