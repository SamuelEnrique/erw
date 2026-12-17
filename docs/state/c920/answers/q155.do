* Reprint the figures of question q155 of chain 920 from q155.csv (Stata; not run here).
* For how many hours can the batteries built this year run, against those built five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q155.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw2026; expected 13099.0
quietly summarize value if role == "mw2026"
scalar f1 = r(sum)
display "mw2026 = " %20.6f f1
* f2 = mwh2026; expected 35520.7
quietly summarize value if role == "mwh2026"
scalar f2 = r(sum)
display "mwh2026 = " %20.6f f2
* f3 = h2026; expected 2.7117108176196654
scalar f3 = f2/f1
display "h2026 = " %20.6f f3
* f4 = n2026; expected 156.0
quietly summarize value if role == "mw2026"
scalar f4 = r(N)
display "n2026 = " %20.6f f4
* f5 = mw2021; expected 3131.8
quietly summarize value if role == "mw2021"
scalar f5 = r(sum)
display "mw2021 = " %20.6f f5
* f6 = mwh2021; expected 9031.6
quietly summarize value if role == "mwh2021"
scalar f6 = r(sum)
display "mwh2021 = " %20.6f f6
* f7 = h2021; expected 2.8838367711858997
scalar f7 = f6/f5
display "h2021 = " %20.6f f7
* f8 = n2021; expected 128.0
quietly summarize value if role == "mw2021"
scalar f8 = r(N)
display "n2021 = " %20.6f f8
* f9 = grow_mw; expected 4.182578708729804
scalar f9 = f1/f5
display "grow_mw = " %20.6f f9
