* Reprint the figures of question q391 of chain 920 from q391.csv (Stata; not run here).
* How much power have the big new users, data centres among them, asked Texas's grid for, against the most Texas has ever used at once?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q391.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = approved_to_energize_mw_newest; expected 8927.0
quietly summarize value if role == "n_approved_to_energize_mw"
assert r(N) == 1
scalar f1 = r(mean)
display "approved_to_energize_mw_newest = " %20.6f f1
* f2 = observed_nonsimultaneous_peak_mw_newest; expected 3900.0
quietly summarize value if role == "n_observed_nonsimultaneous_peak_mw"
assert r(N) == 1
scalar f2 = r(mean)
display "observed_nonsimultaneous_peak_mw_newest = " %20.6f f2
* f3 = observed_simultaneous_peak_mw_newest; expected 3675.0
quietly summarize value if role == "n_observed_simultaneous_peak_mw"
assert r(N) == 1
scalar f3 = r(mean)
display "observed_simultaneous_peak_mw_newest = " %20.6f f3
* f4 = new_submissions_mw_newest; expected 140000.0
quietly summarize value if role == "n_new_submissions_mw"
assert r(N) == 1
scalar f4 = r(mean)
display "new_submissions_mw_newest = " %20.6f f4
* f5 = new_submissions_count_newest; expected 137.0
quietly summarize value if role == "n_new_submissions_count"
assert r(N) == 1
scalar f5 = r(mean)
display "new_submissions_count_newest = " %20.6f f5
* f6 = approved_to_energize_mw_first; expected 6874.0
quietly summarize value if role == "ap_first"
assert r(N) == 1
scalar f6 = r(mean)
display "approved_to_energize_mw_first = " %20.6f f6
* f7 = approved_to_energize_mw_reports; expected 12.0
quietly summarize value if role == "ap_all"
scalar f7 = r(N)
display "approved_to_energize_mw_reports = " %20.6f f7
* f8 = observed_simultaneous_peak_mw_first; expected 3441.0
quietly summarize value if role == "sim_first"
assert r(N) == 1
scalar f8 = r(mean)
display "observed_simultaneous_peak_mw_first = " %20.6f f8
* f9 = observed_simultaneous_peak_mw_reports; expected 12.0
quietly summarize value if role == "sim_all"
scalar f9 = r(N)
display "observed_simultaneous_peak_mw_reports = " %20.6f f9
* f10 = approved_change; expected 29.866162350887393
scalar f10 = (f1/f6-1)*100
display "approved_change = " %20.6f f10
* f11 = simultaneous_change; expected 6.800348735832618
scalar f11 = (f3/f8-1)*100
display "simultaneous_change = " %20.6f f11
* f12 = ercot_record_mw; expected 91133.727696
quietly summarize value if role == "peak"
assert r(N) == 1
scalar f12 = r(mean)
display "ercot_record_mw = " %20.6f f12
* f13 = submissions_over_record; expected 153.62040326826752
scalar f13 = f4/f12*100
display "submissions_over_record = " %20.6f f13
* f14 = approved_over_record; expected 9.7954952855416
scalar f14 = f1/f12*100
display "approved_over_record = " %20.6f f14
