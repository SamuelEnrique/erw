* Reprint the figures of question q59 of chain 920 from q59.csv (Stata; not run here).
* Did the dams make more or less electricity this year than last?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q59.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hydro26_mwh; expected 196414790.6
quietly summarize value if role == "h26"
scalar f1 = r(sum)
display "hydro26_mwh = " %20.6f f1
* f2 = hydro25_mwh; expected 188615185.4
quietly summarize value if role == "h25"
scalar f2 = r(sum)
display "hydro25_mwh = " %20.6f f2
* f3 = hydro24_mwh; expected 191287279.26
quietly summarize value if role == "h24"
scalar f3 = r(sum)
display "hydro24_mwh = " %20.6f f3
* f4 = hydro_26_vs_25_pct; expected 4.135194726479319
scalar f4 = (f1/f2-1)*100
display "hydro_26_vs_25_pct = " %20.6f f4
* f5 = hydro_25_vs_24_pct; expected -1.3969009702772928
scalar f5 = (f2/f3-1)*100
display "hydro_25_vs_24_pct = " %20.6f f5
