* Reprint the figures of question q823 of chain 920 from q823.csv (Stata; not run here).
* How much distillate (diesel and heating oil) did America ship abroad each week in November 2026, against November 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q823.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
