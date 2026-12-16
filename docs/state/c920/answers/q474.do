* Reprint the figures of question q474 of chain 920 from q474.csv (Stata; not run here).
* How much new gas pipeline capacity came into service this year, against last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q474.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_2023; expected 21.0
quietly summarize value if role == "cap2023"
scalar f1 = r(N)
display "n_2023 = " %20.6f f1
* f2 = mmcfd_2023; expected 6803.0
quietly summarize value if role == "cap2023"
scalar f2 = r(sum)
display "mmcfd_2023 = " %20.6f f2
* f3 = miles_2023; expected 609.12
quietly summarize value if role == "mi2023"
scalar f3 = r(sum)
display "miles_2023 = " %20.6f f3
* f4 = n_2024; expected 26.0
quietly summarize value if role == "cap2024"
scalar f4 = r(N)
display "n_2024 = " %20.6f f4
* f5 = mmcfd_2024; expected 18696.5
quietly summarize value if role == "cap2024"
scalar f5 = r(sum)
display "mmcfd_2024 = " %20.6f f5
* f6 = miles_2024; expected 1441.98
quietly summarize value if role == "mi2024"
scalar f6 = r(sum)
display "miles_2024 = " %20.6f f6
* f7 = n_2025; expected 17.0
quietly summarize value if role == "cap2025"
scalar f7 = r(N)
display "n_2025 = " %20.6f f7
* f8 = mmcfd_2025; expected 7921.8
quietly summarize value if role == "cap2025"
scalar f8 = r(sum)
display "mmcfd_2025 = " %20.6f f8
* f9 = miles_2025; expected 790.39
quietly summarize value if role == "mi2025"
scalar f9 = r(sum)
display "miles_2025 = " %20.6f f9
* f10 = n_2026; expected 5.0
quietly summarize value if role == "cap2026"
scalar f10 = r(N)
display "n_2026 = " %20.6f f10
* f11 = mmcfd_2026; expected 3661.0
quietly summarize value if role == "cap2026"
scalar f11 = r(sum)
display "mmcfd_2026 = " %20.6f f11
* f12 = miles_2026; expected 109.62
quietly summarize value if role == "mi2026"
scalar f12 = r(sum)
display "miles_2026 = " %20.6f f12
* f13 = mmcfd_2025_on_2024; expected -57.62950284812665
scalar f13 = (f8/f5-1)*100
display "mmcfd_2025_on_2024 = " %20.6f f13
