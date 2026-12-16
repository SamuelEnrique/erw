* Reprint the figures of question q675 of chain 920 from q675.csv (Stata; not run here).
* In which month of 2026 did the central plains' grid buy the most power a day ahead?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q675.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = s2026-01; expected 28658282.2
quietly summarize value if role == "m2026-01"
scalar f1 = r(sum)
display "s2026-01 = " %20.6f f1
* f2 = s2026-02; expected 23931149.9
quietly summarize value if role == "m2026-02"
scalar f2 = r(sum)
display "s2026-02 = " %20.6f f2
* f3 = s2026-03; expected 25939273.3
quietly summarize value if role == "m2026-03"
scalar f3 = r(sum)
display "s2026-03 = " %20.6f f3
* f4 = s2026-04; expected 24547945.7
quietly summarize value if role == "m2026-04"
scalar f4 = r(sum)
display "s2026-04 = " %20.6f f4
* f5 = s2026-05; expected 26085032.3
quietly summarize value if role == "m2026-05"
scalar f5 = r(sum)
display "s2026-05 = " %20.6f f5
* f6 = s2026-06; expected 29149748.0
quietly summarize value if role == "m2026-06"
scalar f6 = r(sum)
display "s2026-06 = " %20.6f f6
* f7 = s2026-07; expected 34153217.2
quietly summarize value if role == "m2026-07"
scalar f7 = r(sum)
display "s2026-07 = " %20.6f f7
* f8 = s2026-08; expected 34081902.3
quietly summarize value if role == "m2026-08"
scalar f8 = r(sum)
display "s2026-08 = " %20.6f f8
* f9 = s2026-09; expected 31275651.7
quietly summarize value if role == "m2026-09"
scalar f9 = r(sum)
display "s2026-09 = " %20.6f f9
* f10 = s2026-10; expected 26980064.5
quietly summarize value if role == "m2026-10"
scalar f10 = r(sum)
display "s2026-10 = " %20.6f f10
* f11 = s2026-11; expected 26125843.0
quietly summarize value if role == "m2026-11"
scalar f11 = r(sum)
display "s2026-11 = " %20.6f f11
