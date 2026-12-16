* Reprint the figures of question q520 of chain 920 from q520.csv (Stata; not run here).
* How many new permits to drill for oil and gas did the government approve on federal land this year, against earlier years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q520.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = apds_fy2025; expected 5740.0
quietly summarize value if role == "fy2025"
scalar f1 = r(sum)
display "apds_fy2025 = " %20.6f f1
* f2 = apds_fy2024; expected 3322.0
quietly summarize value if role == "fy2024"
scalar f2 = r(sum)
display "apds_fy2024 = " %20.6f f2
* f3 = apds_fy2015; expected 3508.0
quietly summarize value if role == "fy2015"
scalar f3 = r(sum)
display "apds_fy2015 = " %20.6f f3
* f4 = change_25_24; expected 72.78747742323901
scalar f4 = (f1/f2-1)*100
display "change_25_24 = " %20.6f f4
