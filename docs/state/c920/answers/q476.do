* Reprint the figures of question q476 of chain 920 from q476.csv (Stata; not run here).
* Which state cut its CO2 from energy the most since 2005, and did any rise?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q476.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = states; expected 51.0
quietly summarize value if role == "ch"
scalar f1 = r(N)
display "states = " %20.6f f1
* f2 = most_cut_pct; expected -40.38795331060151
quietly summarize value if role == "ch"
scalar f2 = r(min)
display "most_cut_pct = " %20.6f f2
* f3 = most_cut_state; expected MD
quietly summarize value if role == "ch"
levelsof label if role == "ch" & value == r(min), local(f3) clean
display "most_cut_state = `f3'"
* f4 = most_rise_pct; expected 31.233789612126284
quietly summarize value if role == "ch"
scalar f4 = r(max)
display "most_rise_pct = " %20.6f f4
* f5 = most_rise_state; expected ID
quietly summarize value if role == "ch"
levelsof label if role == "ch" & value == r(max), local(f5) clean
display "most_rise_state = `f5'"
* f6 = all_2005; expected 5979956207.0
quietly summarize value if role == "y2005"
scalar f6 = r(sum)
display "all_2005 = " %20.6f f6
* f7 = all_2022; expected 4934407554.0
quietly summarize value if role == "y2022"
scalar f7 = r(sum)
display "all_2022 = " %20.6f f7
* f8 = all_change; expected -17.4842192284971
scalar f8 = (f7/f6-1)*100
display "all_change = " %20.6f f8
