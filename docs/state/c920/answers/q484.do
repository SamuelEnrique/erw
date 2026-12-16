* Reprint the figures of question q484 of chain 920 from q484.csv (Stata; not run here).
* How much of America's oil comes from one basin in Texas and New Mexico, the Permian?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q484.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = months_2026; expected 7.0
quietly summarize value if role == "us_2026"
scalar f1 = r(N)
display "months_2026 = " %20.6f f1
* f2 = permian_kbd_2026; expected 6747.586744428571
quietly summarize value if role == "permian_2026"
scalar f2 = r(mean)
display "permian_kbd_2026 = " %20.6f f2
* f3 = us_kbd_2026; expected 13760.857142857143
quietly summarize value if role == "us_2026"
scalar f3 = r(mean)
display "us_kbd_2026 = " %20.6f f3
* f4 = share_pct_2026; expected 49.0346398801985
scalar f4 = f2/f3*100
display "share_pct_2026 = " %20.6f f4
* f5 = months_2016; expected 7.0
quietly summarize value if role == "us_2016"
scalar f5 = r(N)
display "months_2016 = " %20.6f f5
* f6 = permian_kbd_2016; expected 2007.5441034285716
quietly summarize value if role == "permian_2016"
scalar f6 = r(mean)
display "permian_kbd_2016 = " %20.6f f6
* f7 = us_kbd_2016; expected 8927.857142857143
quietly summarize value if role == "us_2016"
scalar f7 = r(mean)
display "us_kbd_2016 = " %20.6f f7
* f8 = share_pct_2016; expected 22.486292861828947
scalar f8 = f6/f7*100
display "share_pct_2016 = " %20.6f f8
