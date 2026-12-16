* Reprint the figures of question q482 of chain 920 from q482.csv (Stata; not run here).
* Does the grid expect enough power for this winter's coldest hour?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q482.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = caiso_capacity_surplus_mw; expected 2547.0
quietly summarize value if role == "caiso_capacity_surplus_mw"
assert r(N) == 1
scalar f1 = r(mean)
display "caiso_capacity_surplus_mw = " %20.6f f1
* f2 = caiso_peak_forecast_mw; expected 46844.0
quietly summarize value if role == "caiso_peak_forecast_mw"
assert r(N) == 1
scalar f2 = r(mean)
display "caiso_peak_forecast_mw = " %20.6f f2
* f3 = caiso_prm_achieved_pct; expected 30.8
quietly summarize value if role == "caiso_prm_achieved_pct"
assert r(N) == 1
scalar f3 = r(mean)
display "caiso_prm_achieved_pct = " %20.6f f3
* f4 = caiso_prm_required_pct; expected 25.0
quietly summarize value if role == "caiso_prm_required_pct"
assert r(N) == 1
scalar f4 = r(mean)
display "caiso_prm_required_pct = " %20.6f f4
* f5 = caiso_ra_prm_load_weighted_pct; expected 17.5
quietly summarize value if role == "caiso_ra_prm_load_weighted_pct"
assert r(N) == 1
scalar f5 = r(mean)
display "caiso_ra_prm_load_weighted_pct = " %20.6f f5
* f6 = eia411_us_winter_margin_2015; expected 30.87250800837281
quietly summarize value if role == "eia411_us_winter_margin_2015"
assert r(N) == 1
scalar f6 = r(mean)
display "eia411_us_winter_margin_2015 = " %20.6f f6
* f7 = eia411_us_winter_margin_2026; expected 32.570919052774784
quietly summarize value if role == "eia411_us_winter_margin_2026"
assert r(N) == 1
scalar f7 = r(mean)
display "eia411_us_winter_margin_2026 = " %20.6f f7
