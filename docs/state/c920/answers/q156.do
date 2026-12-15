* Reprint the figures of question q156 of chain 920 from q156.csv (Stata; not run here).
* How old is the average wind farm still running?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q156.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = am; expected 1672296.3
quietly summarize value if role == "am"
scalar f1 = r(sum)
display "am = " %20.6f f1
* f2 = mw; expected 166461.3
quietly summarize value if role == "mw"
scalar f2 = r(sum)
display "mw = " %20.6f f2
* f3 = age; expected 10.046156674254016
scalar f3 = f1/f2
display "age = " %20.6f f3
* f4 = old; expected 9877.4
quietly summarize value if role == "old"
scalar f4 = r(sum)
display "old = " %20.6f f4
* f5 = old_sh; expected 5.933751568682932
scalar f5 = f4/f2*100
display "old_sh = " %20.6f f5
* f6 = new; expected 48035.0
quietly summarize value if role == "new"
scalar f6 = r(sum)
display "new = " %20.6f f6
* f7 = new_sh; expected 28.856557049596514
scalar f7 = f6/f2*100
display "new_sh = " %20.6f f7
* f8 = oldest; expected 1981.0
quietly summarize value if role == "year"
scalar f8 = r(min)
display "oldest = " %20.6f f8
* f9 = oldest_at; expected Victory Garden (Tehachapi); CA
quietly summarize value if role == "year"
levelsof label if role == "year" & value == r(min), local(f9) clean
display "oldest_at = `f9'"
* f10 = units; expected 1582.0
quietly summarize value if role == "mw"
scalar f10 = r(N)
display "units = " %20.6f f10
