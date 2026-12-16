* Reprint the figures of question q317 of chain 920 from q317.csv (Stata; not run here).
* Which large utility's customers spent the most hours without power in 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q317.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = saidi_max; expected 3547.28
quietly summarize value if role == "saidi"
scalar f1 = r(max)
display "saidi_max = " %20.6f f1
* f2 = saidi_max_at; expected Puerto Rico Electric Pwr Authority; PR
quietly summarize value if role == "saidi"
levelsof label if role == "saidi" & value == r(max), local(f2) clean
display "saidi_max_at = `f2'"
* f3 = saidi_min; expected 46.91
quietly summarize value if role == "saidi"
scalar f3 = r(min)
display "saidi_min = " %20.6f f3
* f4 = saidi_min_at; expected Florida Power & Light Co; FL
quietly summarize value if role == "saidi"
levelsof label if role == "saidi" & value == r(min), local(f4) clean
display "saidi_min_at = `f4'"
* f5 = n_large; expected 64.0
quietly summarize value if role == "saidi"
scalar f5 = r(N)
display "n_large = " %20.6f f5
* f6 = saidi_wo_max; expected 2151.06
quietly summarize value if role == "saidi_wo"
scalar f6 = r(max)
display "saidi_wo_max = " %20.6f f6
* f7 = saidi_wo_max_at; expected Puerto Rico Electric Pwr Authority; PR
quietly summarize value if role == "saidi_wo"
levelsof label if role == "saidi_wo" & value == r(max), local(f7) clean
display "saidi_wo_max_at = `f7'"
