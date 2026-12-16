* Reprint the figures of question q603 of chain 920 from q603.csv (Stata; not run here).
* Which American grid came closest to the limit of its capacity at its peak this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q603.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = peak_to_capacity_caiso; expected 0.4857
quietly summarize value if role == "ptc_caiso"
assert r(N) == 1
scalar f1 = r(mean)
display "peak_to_capacity_caiso = " %20.6f f1
* f2 = peak_to_capacity_ercot; expected 0.5076
quietly summarize value if role == "ptc_ercot"
assert r(N) == 1
scalar f2 = r(mean)
display "peak_to_capacity_ercot = " %20.6f f2
* f3 = peak_to_capacity_isone; expected 0.7316
quietly summarize value if role == "ptc_isone"
assert r(N) == 1
scalar f3 = r(mean)
display "peak_to_capacity_isone = " %20.6f f3
* f4 = peak_to_capacity_miso; expected 0.6157
quietly summarize value if role == "ptc_miso"
assert r(N) == 1
scalar f4 = r(mean)
display "peak_to_capacity_miso = " %20.6f f4
* f5 = peak_to_capacity_nyiso; expected 0.7446
quietly summarize value if role == "ptc_nyiso"
assert r(N) == 1
scalar f5 = r(mean)
display "peak_to_capacity_nyiso = " %20.6f f5
* f6 = peak_to_capacity_pjm; expected 0.7621
quietly summarize value if role == "ptc_pjm"
assert r(N) == 1
scalar f6 = r(mean)
display "peak_to_capacity_pjm = " %20.6f f6
* f7 = peak_to_capacity_spp; expected 0.5614
quietly summarize value if role == "ptc_spp"
assert r(N) == 1
scalar f7 = r(mean)
display "peak_to_capacity_spp = " %20.6f f7
* f8 = highest_grid; expected pjm
quietly summarize value if role == "ptc"
levelsof label if role == "ptc" & value == r(max), local(f8) clean
display "highest_grid = `f8'"
* f9 = lowest_grid; expected caiso
quietly summarize value if role == "ptc"
levelsof label if role == "ptc" & value == r(min), local(f9) clean
display "lowest_grid = `f9'"
* f10 = peak_mw_pjm; expected 160560.0
quietly summarize value if role == "pjm_peak_demand_mw"
assert r(N) == 1
scalar f10 = r(mean)
display "peak_mw_pjm = " %20.6f f10
* f11 = capacity_mw_pjm; expected 210667.4
quietly summarize value if role == "pjm_capacity_mw"
assert r(N) == 1
scalar f11 = r(mean)
display "capacity_mw_pjm = " %20.6f f11
* f12 = capacity_over_peak_pct_caiso; expected 105.89
quietly summarize value if role == "caiso_cop"
assert r(N) == 1
scalar f12 = r(mean)
display "capacity_over_peak_pct_caiso = " %20.6f f12
