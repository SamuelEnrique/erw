* Reprint the figures of question q500 of chain 920 from q500.csv (Stata; not run here).
* Did the country use more energy this year than in any year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q500.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jan_aug_2026; expected 64250.488
quietly summarize value if role == "y2026"
scalar f1 = r(sum)
display "jan_aug_2026 = " %20.6f f1
* f2 = jan_aug_2025; expected 64505.363
quietly summarize value if role == "y2025"
scalar f2 = r(sum)
display "jan_aug_2025 = " %20.6f f2
* f3 = jan_aug_2007; expected 66439.916
quietly summarize value if role == "y2007"
scalar f3 = r(sum)
display "jan_aug_2007 = " %20.6f f3
* f4 = change_26_25; expected -0.3951221854220144
scalar f4 = (f1/f2-1)*100
display "change_26_25 = " %20.6f f4
