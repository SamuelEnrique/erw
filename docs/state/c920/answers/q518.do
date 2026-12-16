* Reprint the figures of question q518 of chain 920 from q518.csv (Stata; not run here).
* How much crude oil flows by pipeline from the middle of the country to the Gulf Coast, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q518.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = south_kbbl_2025; expected 693829.0
quietly summarize value if role == "south_2025"
scalar f1 = r(sum)
display "south_kbbl_2025 = " %20.6f f1
* f2 = south_kbbl_2015; expected 331694.0
quietly summarize value if role == "south_2015"
scalar f2 = r(sum)
display "south_kbbl_2015 = " %20.6f f2
* f3 = south_kbd_2025; expected 1900.9013698630138
scalar f3 = f1*0.0027397260273972603
display "south_kbd_2025 = " %20.6f f3
* f4 = south_kbd_2015; expected 908.7506849315068
scalar f4 = f2*0.0027397260273972603
display "south_kbd_2015 = " %20.6f f4
* f5 = south_kbbl_jan_sep_2026; expected 491185.0
quietly summarize value if role == "south_js_2026"
scalar f5 = r(sum)
display "south_kbbl_jan_sep_2026 = " %20.6f f5
* f6 = south_kbbl_jan_sep_2025; expected 519089.0
quietly summarize value if role == "south_js_2025"
scalar f6 = r(sum)
display "south_kbbl_jan_sep_2025 = " %20.6f f6
* f7 = north_kbbl_2025; expected 258217.0
quietly summarize value if role == "north_2025"
scalar f7 = r(sum)
display "north_kbbl_2025 = " %20.6f f7
* f8 = north_kbbl_2015; expected 302907.0
quietly summarize value if role == "north_2015"
scalar f8 = r(sum)
display "north_kbbl_2015 = " %20.6f f8
* f9 = north_kbd_2025; expected 707.4438356164384
scalar f9 = f7*0.0027397260273972603
display "north_kbd_2025 = " %20.6f f9
* f10 = north_kbd_2015; expected 829.8821917808219
scalar f10 = f8*0.0027397260273972603
display "north_kbd_2015 = " %20.6f f10
* f11 = north_kbbl_jan_sep_2026; expected 202899.0
quietly summarize value if role == "north_js_2026"
scalar f11 = r(sum)
display "north_kbbl_jan_sep_2026 = " %20.6f f11
* f12 = north_kbbl_jan_sep_2025; expected 192426.0
quietly summarize value if role == "north_js_2025"
scalar f12 = r(sum)
display "north_kbbl_jan_sep_2025 = " %20.6f f12
