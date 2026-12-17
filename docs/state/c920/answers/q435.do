* Reprint the figures of question q435 of chain 920 from q435.csv (Stata; not run here).
* Are the money managers betting on the price of oil to rise or to fall, and how does that compare with a year ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q435.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wti_net_newest; expected 11962.0
quietly summarize value if role == "wtin"
assert r(N) == 1
scalar f1 = r(mean)
display "wti_net_newest = " %20.6f f1
* f2 = wti_net_year_before; expected -34768.0
quietly summarize value if role == "wtiy"
assert r(N) == 1
scalar f2 = r(mean)
display "wti_net_year_before = " %20.6f f2
* f3 = wti_long_newest; expected 143915.0
quietly summarize value if role == "wtilong"
assert r(N) == 1
scalar f3 = r(mean)
display "wti_long_newest = " %20.6f f3
* f4 = wti_short_newest; expected 131953.0
quietly summarize value if role == "wtishort"
assert r(N) == 1
scalar f4 = r(mean)
display "wti_short_newest = " %20.6f f4
* f5 = wti_weeks; expected 622.0
quietly summarize value if role == "wtiall"
scalar f5 = r(N)
display "wti_weeks = " %20.6f f5
* f6 = wti_net_max; expected 483829.0
quietly summarize value if role == "wtiall"
scalar f6 = r(max)
display "wti_net_max = " %20.6f f6
* f7 = wti_net_min; expected -38154.0
quietly summarize value if role == "wtiall"
scalar f7 = r(min)
display "wti_net_min = " %20.6f f7
* f8 = brent_net_newest; expected 3475.0
quietly summarize value if role == "brentn"
assert r(N) == 1
scalar f8 = r(mean)
display "brent_net_newest = " %20.6f f8
* f9 = brent_net_year_before; expected 15434.0
quietly summarize value if role == "brenty"
assert r(N) == 1
scalar f9 = r(mean)
display "brent_net_year_before = " %20.6f f9
* f10 = brent_long_newest; expected 3858.0
quietly summarize value if role == "brentlong"
assert r(N) == 1
scalar f10 = r(mean)
display "brent_long_newest = " %20.6f f10
* f11 = brent_short_newest; expected 383.0
quietly summarize value if role == "brentshort"
assert r(N) == 1
scalar f11 = r(mean)
display "brent_short_newest = " %20.6f f11
* f12 = brent_weeks; expected 622.0
quietly summarize value if role == "brentall"
scalar f12 = r(N)
display "brent_weeks = " %20.6f f12
* f13 = brent_net_max; expected 28410.0
quietly summarize value if role == "brentall"
scalar f13 = r(max)
display "brent_net_max = " %20.6f f13
* f14 = brent_net_min; expected -32415.0
quietly summarize value if role == "brentall"
scalar f14 = r(min)
display "brent_net_min = " %20.6f f14
