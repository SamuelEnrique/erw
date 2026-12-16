* Reprint the figures of question q557 of chain 920 from q557.csv (Stata; not run here).
* How much crude oil does America ship abroad each week, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q557.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = avg_kbd_2026; expected 4185.408163265306
quietly summarize value if role == "w2026"
scalar f1 = r(mean)
display "avg_kbd_2026 = " %20.6f f1
* f2 = weeks_2026; expected 49.0
quietly summarize value if role == "w2026"
scalar f2 = r(N)
display "weeks_2026 = " %20.6f f2
* f3 = avg_kbd_2016; expected 476.61224489795916
quietly summarize value if role == "w2016"
scalar f3 = r(mean)
display "avg_kbd_2016 = " %20.6f f3
* f4 = weeks_2016; expected 49.0
quietly summarize value if role == "w2016"
scalar f4 = r(N)
display "weeks_2016 = " %20.6f f4
* f5 = ratio_26_16; expected 8.781579172732723
scalar f5 = f1/f3
display "ratio_26_16 = " %20.6f f5
* f6 = max_week_kbd; expected 6438.0
quietly summarize value if role == "allw"
scalar f6 = r(max)
display "max_week_kbd = " %20.6f f6
* f7 = _max_week; expected 2026-04-24
quietly summarize value if role == "allw"
levelsof label if role == "allw" & value == r(max), local(f7) clean
display "_max_week = `f7'"
