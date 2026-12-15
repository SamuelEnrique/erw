* Reprint the figures of question q73 of chain 920 from q73.csv (Stata; not run here).
* Did America's reactors make more or less electricity this year than last?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q73.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nuc26; expected 595750466.0
quietly summarize value if role == "nuc26"
scalar f1 = r(sum)
display "nuc26 = " %20.6f f1
* f2 = nuc25; expected 589437167.0
quietly summarize value if role == "nuc25"
scalar f2 = r(sum)
display "nuc25 = " %20.6f f2
* f3 = nuc24; expected 589987812.0
quietly summarize value if role == "nuc24"
scalar f3 = r(sum)
display "nuc24 = " %20.6f f3
* f4 = nuc_pct; expected 1.07107243205109
scalar f4 = (f1/f2-1)*100
display "nuc_pct = " %20.6f f4
* f5 = nuc25_pct; expected -0.09333158902611327
scalar f5 = (f2/f3-1)*100
display "nuc25_pct = " %20.6f f5
