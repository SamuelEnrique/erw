* Reprint the figures of question q52 of chain 920 from q52.csv (Stata; not run here).
* Are there more public places to charge an electric car than a year ago?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q52.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ev_ports_2024; expected 458640.0
quietly summarize value if role == "ev_ports_2024"
scalar f1 = r(sum)
display "ev_ports_2024 = " %20.6f f1
* f2 = ev_ports_2025; expected 542976.0
quietly summarize value if role == "ev_ports_2025"
scalar f2 = r(sum)
display "ev_ports_2025 = " %20.6f f2
* f3 = ev_ports_pct; expected 18.38827838827839
scalar f3 = (f2/f1-1)*100
display "ev_ports_pct = " %20.6f f3
* f4 = ev_ports_dc_fast_2024; expected 102786.0
quietly summarize value if role == "ev_ports_dc_fast_2024"
scalar f4 = r(sum)
display "ev_ports_dc_fast_2024 = " %20.6f f4
* f5 = ev_ports_dc_fast_2025; expected 137198.0
quietly summarize value if role == "ev_ports_dc_fast_2025"
scalar f5 = r(sum)
display "ev_ports_dc_fast_2025 = " %20.6f f5
* f6 = ev_ports_dc_fast_pct; expected 33.47926760453759
scalar f6 = (f5/f4-1)*100
display "ev_ports_dc_fast_pct = " %20.6f f6
* f7 = ev_locations_2024; expected 159526.0
quietly summarize value if role == "ev_locations_2024"
scalar f7 = r(sum)
display "ev_locations_2024 = " %20.6f f7
* f8 = ev_locations_2025; expected 171384.0
quietly summarize value if role == "ev_locations_2025"
scalar f8 = r(sum)
display "ev_locations_2025 = " %20.6f f8
* f9 = ev_locations_pct; expected 7.433271065531644
scalar f9 = (f8/f7-1)*100
display "ev_locations_pct = " %20.6f f9
