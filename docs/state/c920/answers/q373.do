* Reprint the figures of question q373 of chain 920 from q373.csv (Stata; not run here).
* How much taller is a wind turbine built in 2025 than one built in 2005?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q373.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = height_2005; expected 114.72518050541517
quietly summarize value if role == "h2005"
scalar f1 = r(mean)
display "height_2005 = " %20.6f f1
* f2 = rotor_2005; expected 80.61823104693141
quietly summarize value if role == "r2005"
scalar f2 = r(mean)
display "rotor_2005 = " %20.6f f2
* f3 = n_2005; expected 1108.0
quietly summarize value if role == "h2005"
scalar f3 = r(N)
display "n_2005 = " %20.6f f3
* f4 = height_2015; expected 133.55528341497552
quietly summarize value if role == "h2015"
scalar f4 = r(mean)
display "height_2015 = " %20.6f f4
* f5 = rotor_2015; expected 102.2922323303009
quietly summarize value if role == "r2015"
scalar f5 = r(mean)
display "rotor_2015 = " %20.6f f5
* f6 = n_2015; expected 4287.0
quietly summarize value if role == "h2015"
scalar f6 = r(N)
display "n_2015 = " %20.6f f6
* f7 = height_2025; expected 173.73528645833335
quietly summarize value if role == "h2025"
scalar f7 = r(mean)
display "height_2025 = " %20.6f f7
* f8 = rotor_2025; expected 144.40755208333334
quietly summarize value if role == "r2025"
scalar f8 = r(mean)
display "rotor_2025 = " %20.6f f8
* f9 = n_2025; expected 1536.0
quietly summarize value if role == "h2025"
scalar f9 = r(N)
display "n_2025 = " %20.6f f9
* f10 = height_2026; expected 180.0
quietly summarize value if role == "h2026"
scalar f10 = r(mean)
display "height_2026 = " %20.6f f10
* f11 = rotor_2026; expected 150.0
quietly summarize value if role == "r2026"
scalar f11 = r(mean)
display "rotor_2026 = " %20.6f f11
* f12 = n_2026; expected 1.0
quietly summarize value if role == "h2026"
scalar f12 = r(N)
display "n_2026 = " %20.6f f12
* f13 = height_2025_vs_2005; expected 51.436054136461195
scalar f13 = (f7/f1-1)*100
display "height_2025_vs_2005 = " %20.6f f13
* f14 = height_gain_m; expected 59.01010595291818
scalar f14 = f7-f1
display "height_gain_m = " %20.6f f14
