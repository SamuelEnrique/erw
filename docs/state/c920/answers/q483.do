* Reprint the figures of question q483 of chain 920 from q483.csv (Stata; not run here).
* How much room is there in the country's gas storage fields, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q483.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = working_2026_07; expected 4819454.0
quietly summarize value if role == "working_2026_07"
assert r(N) == 1
scalar f1 = r(mean)
display "working_2026_07 = " %20.6f f1
* f2 = working_2016_07; expected 4814915.0
quietly summarize value if role == "working_2016_07"
assert r(N) == 1
scalar f2 = r(mean)
display "working_2016_07 = " %20.6f f2
* f3 = total_2026_07; expected 9371003.0
quietly summarize value if role == "total_2026_07"
assert r(N) == 1
scalar f3 = r(mean)
display "total_2026_07 = " %20.6f f3
* f4 = total_2016_07; expected 9236021.0
quietly summarize value if role == "total_2016_07"
assert r(N) == 1
scalar f4 = r(mean)
display "total_2016_07 = " %20.6f f4
* f5 = fields_2026_07; expected 408.0
quietly summarize value if role == "fields_2026_07"
assert r(N) == 1
scalar f5 = r(mean)
display "fields_2026_07 = " %20.6f f5
* f6 = fields_2016_07; expected 415.0
quietly summarize value if role == "fields_2016_07"
assert r(N) == 1
scalar f6 = r(mean)
display "fields_2016_07 = " %20.6f f6
* f7 = working_max; expected 4856996.0
quietly summarize value if role == "working_all"
scalar f7 = r(max)
display "working_max = " %20.6f f7
* f8 = working_max_month; expected 2017-10
quietly summarize value if role == "working_all"
levelsof label if role == "working_all" & value == r(max), local(f8) clean
display "working_max_month = `f8'"
* f9 = working_change; expected 0.09426957692919569
scalar f9 = (f1/f2-1)*100
display "working_change = " %20.6f f9
