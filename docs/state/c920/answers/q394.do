* Reprint the figures of question q394 of chain 920 from q394.csv (Stata; not run here).
* Does Europe have more public chargers for electric cars than America?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q394.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nl_2025; expected 209513.0
quietly summarize value if role == "eu25_NL"
assert r(N) == 1
scalar f1 = r(mean)
display "nl_2025 = " %20.6f f1
* f2 = fr_2025; expected 185501.0
quietly summarize value if role == "eu25_FR"
assert r(N) == 1
scalar f2 = r(mean)
display "fr_2025 = " %20.6f f2
* f3 = us_ports_2025; expected 271488.0
quietly summarize value if role == "us2025"
assert r(N) == 1
scalar f3 = r(mean)
display "us_ports_2025 = " %20.6f f3
* f4 = us_ports_2024; expected 229320.0
quietly summarize value if role == "us2024"
assert r(N) == 1
scalar f4 = r(mean)
display "us_ports_2024 = " %20.6f f4
* f5 = europe_reporting_2024; expected 970474.0
quietly summarize value if role == "eu2024"
scalar f5 = r(sum)
display "europe_reporting_2024 = " %20.6f f5
* f6 = n_reporting_2024; expected 30.0
quietly summarize value if role == "eu2024"
scalar f6 = r(N)
display "n_reporting_2024 = " %20.6f f6
* f7 = nl_over_us_2025; expected 77.17210337105139
scalar f7 = f1/f3*100
display "nl_over_us_2025 = " %20.6f f7
* f8 = europe_over_us_2024; expected 4.231964067678353
scalar f8 = f5/f4
display "europe_over_us_2024 = " %20.6f f8
