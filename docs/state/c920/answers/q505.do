* Reprint the figures of question q505 of chain 920 from q505.csv (Stata; not run here).
* How much natural gas does Canada send the US, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q505.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = exports_mcf_2025; expected 3200286677.1317544
quietly summarize value if role == "y2025"
scalar f1 = r(sum)
display "exports_mcf_2025 = " %20.6f f1
* f2 = exports_mcf_2015; expected 2682080876.98815
quietly summarize value if role == "y2015"
scalar f2 = r(sum)
display "exports_mcf_2015 = " %20.6f f2
* f3 = change_25_15; expected 19.32103556569573
scalar f3 = (f1/f2-1)*100
display "change_25_15 = " %20.6f f3
