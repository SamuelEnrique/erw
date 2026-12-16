* Reprint the figures of question q256 of chain 920 from q256.csv (Stata; not run here).
* What is the country's largest power plant, and how much electricity does it make?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q256.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = p0_mw; expected 6809.0
quietly summarize value if role == "p0"
scalar f1 = r(sum)
display "p0_mw = " %20.6f f1
* f2 = p0_units; expected 33.0
quietly summarize value if role == "p0"
scalar f2 = r(N)
display "p0_units = " %20.6f f2
* f3 = p1_mw; expected 4658.0
quietly summarize value if role == "p1"
scalar f3 = r(sum)
display "p1_mw = " %20.6f f3
* f4 = p1_units; expected 4.0
quietly summarize value if role == "p1"
scalar f4 = r(N)
display "p1_units = " %20.6f f4
* f5 = p2_mw; expected 4263.0
quietly summarize value if role == "p2"
scalar f5 = r(sum)
display "p2_mw = " %20.6f f5
* f6 = p2_units; expected 12.0
quietly summarize value if role == "p2"
scalar f6 = r(N)
display "p2_units = " %20.6f f6
* f7 = p3_mw; expected 4209.6
quietly summarize value if role == "p3"
scalar f7 = r(sum)
display "p3_mw = " %20.6f f7
* f8 = p3_units; expected 3.0
quietly summarize value if role == "p3"
scalar f8 = r(N)
display "p3_units = " %20.6f f8
* f9 = p4_mw; expected 4008.4
quietly summarize value if role == "p4"
scalar f9 = r(sum)
display "p4_mw = " %20.6f f9
* f10 = p4_units; expected 9.0
quietly summarize value if role == "p4"
scalar f10 = r(N)
display "p4_units = " %20.6f f10
* f11 = g0_mwh; expected 33871811.0
quietly summarize value if role == "g0"
assert r(N) == 1
scalar f11 = r(mean)
display "g0_mwh = " %20.6f f11
* f12 = g1_mwh; expected 32388118.0
quietly summarize value if role == "g1"
assert r(N) == 1
scalar f12 = r(mean)
display "g1_mwh = " %20.6f f12
* f13 = g2_mwh; expected 29403219.0
quietly summarize value if role == "g2"
assert r(N) == 1
scalar f13 = r(mean)
display "g2_mwh = " %20.6f f13
* f14 = g3_mwh; expected 21838861.0
quietly summarize value if role == "g3"
assert r(N) == 1
scalar f14 = r(mean)
display "g3_mwh = " %20.6f f14
* f15 = g4_mwh; expected 21698342.0
quietly summarize value if role == "g4"
assert r(N) == 1
scalar f15 = r(mean)
display "g4_mwh = " %20.6f f15
* f16 = us_mwh; expected 1482873585.88
quietly summarize value if role == "us_mwh"
scalar f16 = r(sum)
display "us_mwh = " %20.6f f16
* f17 = us_cus; expected 143144073.08333334
quietly summarize value if role == "us_cus"
scalar f17 = r(mean)
display "us_cus = " %20.6f f17
* f18 = mwh_home; expected 10.359308310423193
scalar f18 = f16/f17
display "mwh_home = " %20.6f f18
* f19 = g0_homes; expected 3269698.12896864
scalar f19 = f11/f18
display "g0_homes = " %20.6f f19
