* Reprint the figures of question q663 of chain 920 from q663.csv (Stata; not run here).
* How tight was California's grid on its tightest day of 2026, against 2022?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q663.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = peak_mw_2022; expected 51104.0
quietly summarize value if role == "p2022"
scalar f1 = r(max)
display "peak_mw_2022 = " %20.6f f1
* f2 = peak_day_2022; expected 2022-09-06
quietly summarize value if role == "p2022"
levelsof label if role == "p2022" & value == r(max), local(f2) clean
display "peak_day_2022 = `f2'"
* f3 = peak_mw_2023; expected 44007.0
quietly summarize value if role == "p2023"
scalar f3 = r(max)
display "peak_mw_2023 = " %20.6f f3
* f4 = peak_day_2023; expected 2023-08-16
quietly summarize value if role == "p2023"
levelsof label if role == "p2023" & value == r(max), local(f4) clean
display "peak_day_2023 = `f4'"
* f5 = peak_mw_2024; expected 47571.0
quietly summarize value if role == "p2024"
scalar f5 = r(max)
display "peak_mw_2024 = " %20.6f f5
* f6 = peak_day_2024; expected 2024-09-05
quietly summarize value if role == "p2024"
levelsof label if role == "p2024" & value == r(max), local(f6) clean
display "peak_day_2024 = `f6'"
* f7 = peak_mw_2025; expected 43860.0
quietly summarize value if role == "p2025"
scalar f7 = r(max)
display "peak_mw_2025 = " %20.6f f7
* f8 = peak_day_2025; expected 2025-08-21
quietly summarize value if role == "p2025"
levelsof label if role == "p2025" & value == r(max), local(f8) clean
display "peak_day_2025 = `f8'"
* f9 = peak_mw_2026; expected 49959.0
quietly summarize value if role == "p2026"
scalar f9 = r(max)
display "peak_mw_2026 = " %20.6f f9
* f10 = peak_day_2026; expected 2026-09-09
quietly summarize value if role == "p2026"
levelsof label if role == "p2026" & value == r(max), local(f10) clean
display "peak_day_2026 = `f10'"
* f11 = eea_alerts_2022; expected 11.0
quietly summarize value if role == "eea2022"
scalar f11 = r(sum)
display "eea_alerts_2022 = " %20.6f f11
* f12 = eea3_2022; expected 1.0
quietly summarize value if role == "eeathree2022"
scalar f12 = r(sum)
display "eea3_2022 = " %20.6f f12
* f13 = eea_alerts_2023; expected 1.0
quietly summarize value if role == "eea2023"
scalar f13 = r(sum)
display "eea_alerts_2023 = " %20.6f f13
