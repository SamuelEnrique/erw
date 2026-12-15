* Reprint the figures of question q183 of chain 920 from q183.csv (Stata; not run here).
* Does the country spend more on electricity at home than on gasoline?
* The csv's first 15 lines are its provenance comment; its header is line 16.
import delimited using "q183.csv", clear varnames(16) rowrange(17) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = es17; expected 794725568.15
quietly summarize value if role == "es17"
scalar f1 = r(sum)
display "es17 = " %20.6f f1
* f2 = es26; expected 892348586.11
quietly summarize value if role == "es26"
scalar f2 = r(sum)
display "es26 = " %20.6f f2
* f3 = gq17; expected 1970527.0
quietly summarize value if role == "gq17"
scalar f3 = r(sum)
display "gq17 = " %20.6f f3
* f4 = gq26; expected 1858505.0
quietly summarize value if role == "gq26"
scalar f4 = r(sum)
display "gq26 = " %20.6f f4
