* Reprint the figures of question q22 of chain 920 from q22.csv (Stata; not run here).
* Did the grid throw away more wind and solar power this year than last?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q22.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ca2024; expected 3400979.879
quietly summarize value if role == "ca2024"
scalar f1 = r(sum)
display "ca2024 = " %20.6f f1
* f2 = ca2025; expected 3736342.195
quietly summarize value if role == "ca2025"
scalar f2 = r(sum)
display "ca2025 = " %20.6f f2
* f3 = ca2026; expected 5599121.615999999
quietly summarize value if role == "ca2026"
scalar f3 = r(sum)
display "ca2026 = " %20.6f f3
* f4 = ca_pct; expected 49.85569639453218
scalar f4 = (f3/f2-1)*100
display "ca_pct = " %20.6f f4
* f5 = cur25; expected 3709151.781
quietly summarize value if role == "share_curtailed_mwh_2025"
scalar f5 = r(sum)
display "cur25 = " %20.6f f5
* f6 = out25; expected 71104185.558
quietly summarize value if role == "share_output_mwh_2025"
scalar f6 = r(sum)
display "out25 = " %20.6f f6
* f7 = cur26; expected 5288355.035
quietly summarize value if role == "share_curtailed_mwh_2026"
scalar f7 = r(sum)
display "cur26 = " %20.6f f7
* f8 = out26; expected 75853907.836
quietly summarize value if role == "share_output_mwh_2026"
scalar f8 = r(sum)
display "out26 = " %20.6f f8
* f9 = ca_share25; expected 5.216502730313152
scalar f9 = f5/f6*100
display "ca_share25 = " %20.6f f9
* f10 = ca_share26; expected 6.9717634672608995
scalar f10 = f7/f8*100
display "ca_share26 = " %20.6f f10
* f11 = spp2025; expected 12377069.378
quietly summarize value if role == "spp2025"
scalar f11 = r(sum)
display "spp2025 = " %20.6f f11
* f12 = spp2026; expected 12108313.939
quietly summarize value if role == "spp2026"
scalar f12 = r(sum)
display "spp2026 = " %20.6f f12
* f13 = spp_pct; expected -2.1713980167042513
scalar f13 = (f12/f11-1)*100
display "spp_pct = " %20.6f f13
