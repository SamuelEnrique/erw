* Reprint the figures of question q162 of chain 920 from q162.csv (Stata; not run here).
* When did a gallon of diesel last cost less than a gallon of regular gasoline?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q162.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = d_last; expected 2.561
quietly summarize value if role == "d_last"
assert r(N) == 1
scalar f1 = r(mean)
display "d_last = " %20.6f f1
* f2 = g_last; expected 2.637
quietly summarize value if role == "g_last"
assert r(N) == 1
scalar f2 = r(mean)
display "g_last = " %20.6f f2
* f3 = n_cheaper; expected 322.0
quietly summarize value if role == "d_cheaper"
scalar f3 = r(N)
display "n_cheaper = " %20.6f f3
* f4 = n_all; expected 1708.0
quietly summarize value if role == "d_all"
scalar f4 = r(N)
display "n_all = " %20.6f f4
* f5 = cheaper_share; expected 18.852459016393443
scalar f5 = f3/f4*100
display "cheaper_share = " %20.6f f5
* f6 = d26; expected 5.208469387755102
quietly summarize value if role == "d26"
scalar f6 = r(mean)
display "d26 = " %20.6f f6
* f7 = g26; expected 3.854428571428571
quietly summarize value if role == "g26"
scalar f7 = r(mean)
display "g26 = " %20.6f f7
* f8 = gap26; expected 1.3540408163265307
scalar f8 = f6-f7
display "gap26 = " %20.6f f8
* f9 = d_now; expected 5.286
quietly summarize value if role == "d_now"
assert r(N) == 1
scalar f9 = r(mean)
display "d_now = " %20.6f f9
* f10 = g_now; expected 3.464
quietly summarize value if role == "g_now"
assert r(N) == 1
scalar f10 = r(mean)
display "g_now = " %20.6f f10
* f11 = gap_now; expected 1.8219999999999996
scalar f11 = f9-f10
display "gap_now = " %20.6f f11
