* Reprint the figures of question q486 of chain 920 from q486.csv (Stata; not run here).
* How much of what the country counts as oil is natural gas liquids, against 2010?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q486.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ngl_kbd_2010; expected 2074.0
quietly summarize value if role == "ngl_2010"
scalar f1 = r(mean)
display "ngl_kbd_2010 = " %20.6f f1
* f2 = ngl_kbd_2025; expected 7512.916666666667
quietly summarize value if role == "ngl_2025"
scalar f2 = r(mean)
display "ngl_kbd_2025 = " %20.6f f2
* f3 = crude_kbd_2025; expected 13660.0
quietly summarize value if role == "crude_2025"
scalar f3 = r(mean)
display "crude_kbd_2025 = " %20.6f f3
* f4 = ngl_sum_2025; expected 90155.0
quietly summarize value if role == "ngl_2025"
scalar f4 = r(sum)
display "ngl_sum_2025 = " %20.6f f4
* f5 = both_sum_2025; expected 254075.0
quietly summarize value if role == "both_2025"
scalar f5 = r(sum)
display "both_sum_2025 = " %20.6f f5
* f6 = ngl_share_pct_2025; expected 35.48361704221195
scalar f6 = f4/f5*100
display "ngl_share_pct_2025 = " %20.6f f6
* f7 = ngl_kbd_2015; expected 3341.6666666666665
quietly summarize value if role == "ngl_2015"
scalar f7 = r(mean)
display "ngl_kbd_2015 = " %20.6f f7
* f8 = crude_kbd_2015; expected 9434.083333333334
quietly summarize value if role == "crude_2015"
scalar f8 = r(mean)
display "crude_kbd_2015 = " %20.6f f8
* f9 = ngl_sum_2015; expected 40100.0
quietly summarize value if role == "ngl_2015"
scalar f9 = r(sum)
display "ngl_sum_2015 = " %20.6f f9
* f10 = both_sum_2015; expected 153309.0
quietly summarize value if role == "both_2015"
scalar f10 = r(sum)
display "both_sum_2015 = " %20.6f f10
* f11 = ngl_share_pct_2015; expected 26.156324808067367
scalar f11 = f9/f10*100
display "ngl_share_pct_2015 = " %20.6f f11
* f12 = ngl_x_2010; expected 3.622428479588557
scalar f12 = f2/f1
display "ngl_x_2010 = " %20.6f f12
