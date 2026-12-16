* Reprint the figures of question q740 of chain 920 from q740.csv (Stata; not run here).
* Which state has the most power from small generators that are not net metered, and of what kind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q740.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_state; expected TX
quietly summarize value if role == "tot"
levelsof label if role == "tot" & value == r(max), local(f1) clean
display "top_state = `f1'"
* f2 = top_mw; expected 2711.36
quietly summarize value if role == "tot"
scalar f2 = r(max)
display "top_mw = " %20.6f f2
* f3 = us_mw; expected 6922.488
quietly summarize value if role == "tot"
scalar f3 = r(sum)
display "us_mw = " %20.6f f3
* f4 = states; expected 51.0
quietly summarize value if role == "tot"
scalar f4 = r(N)
display "states = " %20.6f f4
