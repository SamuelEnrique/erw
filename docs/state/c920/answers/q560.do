* Reprint the figures of question q560 of chain 920 from q560.csv (Stata; not run here).
* Which Texas county produced the most oil this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q560.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = martin_bbl_jj_2026; expected 147584482.0
quietly summarize value if role == "m2026"
scalar f1 = r(sum)
display "martin_bbl_jj_2026 = " %20.6f f1
* f2 = martin_bbl_jj_2025; expected 148560931.0
quietly summarize value if role == "m2025"
scalar f2 = r(sum)
display "martin_bbl_jj_2025 = " %20.6f f2
* f3 = martin_change_pct; expected -0.6572717291331465
scalar f3 = (f1/f2-1)*100
display "martin_change_pct = " %20.6f f3
* f4 = martin_bpd_jj_2026; expected 696153.216981132
scalar f4 = f1*0.0047169811320754715
display "martin_bpd_jj_2026 = " %20.6f f4
