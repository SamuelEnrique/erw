* Reprint the figures of question q54 of chain 920 from q54.csv (Stata; not run here).
* Did the US send more natural gas abroad by ship this year than last?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q54.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lng2016_mmcf; expected 111342.0
quietly summarize value if role == "lng2016"
scalar f1 = r(sum)
display "lng2016_mmcf = " %20.6f f1
* f2 = lng2017_mmcf; expected 464061.0
quietly summarize value if role == "lng2017"
scalar f2 = r(sum)
display "lng2017_mmcf = " %20.6f f2
* f3 = lng2018_mmcf; expected 762296.0
quietly summarize value if role == "lng2018"
scalar f3 = r(sum)
display "lng2018_mmcf = " %20.6f f3
* f4 = lng2019_mmcf; expected 1229239.0
quietly summarize value if role == "lng2019"
scalar f4 = r(sum)
display "lng2019_mmcf = " %20.6f f4
* f5 = lng2020_mmcf; expected 1579410.0
quietly summarize value if role == "lng2020"
scalar f5 = r(sum)
display "lng2020_mmcf = " %20.6f f5
* f6 = lng2021_mmcf; expected 2609384.0
quietly summarize value if role == "lng2021"
scalar f6 = r(sum)
display "lng2021_mmcf = " %20.6f f6
* f7 = lng2022_mmcf; expected 2910593.0
quietly summarize value if role == "lng2022"
scalar f7 = r(sum)
display "lng2022_mmcf = " %20.6f f7
* f8 = lng2023_mmcf; expected 3147892.0
quietly summarize value if role == "lng2023"
scalar f8 = r(sum)
display "lng2023_mmcf = " %20.6f f8
* f9 = lng2024_mmcf; expected 3200144.0
quietly summarize value if role == "lng2024"
scalar f9 = r(sum)
display "lng2024_mmcf = " %20.6f f9
* f10 = lng2025_mmcf; expected 3892960.0
quietly summarize value if role == "lng2025"
scalar f10 = r(sum)
display "lng2025_mmcf = " %20.6f f10
* f11 = lng2026_mmcf; expected 4702327.0
quietly summarize value if role == "lng2026"
scalar f11 = r(sum)
display "lng2026_mmcf = " %20.6f f11
* f12 = lng_pct; expected 20.790529571328765
scalar f12 = (f11/f10-1)*100
display "lng_pct = " %20.6f f12
