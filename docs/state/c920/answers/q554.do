* Reprint the figures of question q554 of chain 920 from q554.csv (Stata; not run here).
* How much oil does Canada's pipeline to the Pacific carry now, against before it was expanded?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q554.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = _k2025; expected 1116110.0
quietly summarize value if role == "k2025"
scalar f1 = r(sum)
display "_k2025 = " %20.6f f1
* f2 = keystone_m3d_2025; expected 93009.16666666666
scalar f2 = f1*0.08333333333333333
display "keystone_m3d_2025 = " %20.6f f2
* f3 = keystone_bpd_2025; expected 585009.0565
scalar f3 = f2*6.2898
display "keystone_bpd_2025 = " %20.6f f3
* f4 = _k2015; expected 1058290.0
quietly summarize value if role == "k2015"
scalar f4 = r(sum)
display "_k2015 = " %20.6f f4
* f5 = keystone_m3d_2015; expected 88190.83333333333
scalar f5 = f4*0.08333333333333333
display "keystone_m3d_2015 = " %20.6f f5
* f6 = keystone_bpd_2015; expected 554702.7035
scalar f6 = f5*6.2898
display "keystone_bpd_2015 = " %20.6f f6
* f7 = keystone_change_pct; expected 5.46353079023707
scalar f7 = (f2/f5-1)*100
display "keystone_change_pct = " %20.6f f7
