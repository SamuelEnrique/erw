* Reprint the figures of question q02 of chain 920 from q02.csv (Stata; not run here).
* When is the busiest hour on Christmas Day: the morning of the presents, the dinner, or the evening?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q02.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_peak_hour; expected 2025-12-25 19:00 ET
quietly summarize value if role == "xmas"
levelsof label if role == "xmas" & value == r(max), local(f1) clean
display "xmas_peak_hour = `f1'"
* f2 = xmas_peak_mw; expected 444355.0
quietly summarize value if role == "xmas"
scalar f2 = r(max)
display "xmas_peak_mw = " %20.6f f2
* f3 = xmas_low_hour; expected 2025-12-25 04:00 ET
quietly summarize value if role == "xmas"
levelsof label if role == "xmas" & value == r(min), local(f3) clean
display "xmas_low_hour = `f3'"
* f4 = thu_2025-12-04_peak_hour; expected 2025-12-04 19:00 ET
quietly summarize value if role == "thu_2025-12-04"
levelsof label if role == "thu_2025-12-04" & value == r(max), local(f4) clean
display "thu_2025-12-04_peak_hour = `f4'"
* f5 = thu_2025-12-04_peak_mw; expected 563589.0
quietly summarize value if role == "thu_2025-12-04"
scalar f5 = r(max)
display "thu_2025-12-04_peak_mw = " %20.6f f5
* f6 = thu_2025-12-11_peak_hour; expected 2025-12-11 19:00 ET
quietly summarize value if role == "thu_2025-12-11"
levelsof label if role == "thu_2025-12-11" & value == r(max), local(f6) clean
display "thu_2025-12-11_peak_hour = `f6'"
* f7 = thu_2025-12-11_peak_mw; expected 547992.0
quietly summarize value if role == "thu_2025-12-11"
scalar f7 = r(max)
display "thu_2025-12-11_peak_mw = " %20.6f f7
* f8 = thu_2025-12-18_peak_hour; expected 2025-12-18 19:00 ET
quietly summarize value if role == "thu_2025-12-18"
levelsof label if role == "thu_2025-12-18" & value == r(max), local(f8) clean
display "thu_2025-12-18_peak_hour = `f8'"
* f9 = thu_2025-12-18_peak_mw; expected 518461.0
quietly summarize value if role == "thu_2025-12-18"
scalar f9 = r(max)
display "thu_2025-12-18_peak_mw = " %20.6f f9
