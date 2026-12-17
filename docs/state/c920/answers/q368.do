* Reprint the figures of question q368 of chain 920 from q368.csv (Stata; not run here).
* How many new kinds of reactor are talking to the government's nuclear regulator, and what do they run on?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q368.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = active; expected 41.0
quietly summarize value if role == "active"
scalar f1 = r(N)
display "active = " %20.6f f1
* f2 = micro; expected 9.0
quietly summarize value if role == "micro"
scalar f2 = r(N)
display "micro = " %20.6f f2
* f3 = t_high; expected 11.0
quietly summarize value if role == "t_high"
scalar f3 = r(N)
display "t_high = " %20.6f f3
* f4 = t_light; expected 10.0
quietly summarize value if role == "t_light"
scalar f4 = r(N)
display "t_light = " %20.6f f4
* f5 = t_liquid; expected 6.0
quietly summarize value if role == "t_liquid"
scalar f5 = r(N)
display "t_liquid = " %20.6f f5
* f6 = t_molten; expected 5.0
quietly summarize value if role == "t_molten"
scalar f6 = r(N)
display "t_molten = " %20.6f f6
* f7 = t_other; expected 9.0
quietly summarize value if role == "t_other"
scalar f7 = r(N)
display "t_other = " %20.6f f7
