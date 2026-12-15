* Reprint the figures of question q104 of chain 920 from q104.csv (Stata; not run here).
* How many public chargers for electric cars does each state have, and which added the most this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q104.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ports25; expected 271488.0
quietly summarize value if role == "p25"
scalar f1 = r(sum)
display "ports25 = " %20.6f f1
* f2 = ports24; expected 229320.0
quietly summarize value if role == "p24"
scalar f2 = r(sum)
display "ports24 = " %20.6f f2
* f3 = added; expected 42168.0
scalar f3 = f1-f2
display "added = " %20.6f f3
* f4 = ports_pct; expected 18.38827838827839
scalar f4 = (f1/f2-1)*100
display "ports_pct = " %20.6f f4
* f5 = places; expected 51.0
quietly summarize value if role == "p25"
scalar f5 = r(N)
display "places = " %20.6f f5
* f6 = TX_25; expected 13539.0
quietly summarize value if role == "TX_p25"
scalar f6 = r(sum)
display "TX_25 = " %20.6f f6
* f7 = TX_24; expected 11926.0
quietly summarize value if role == "TX_p24"
scalar f7 = r(sum)
display "TX_24 = " %20.6f f7
* f8 = TX_added; expected 1613.0
scalar f8 = f6-f7
display "TX_added = " %20.6f f8
* f9 = TX_share25_pct; expected 4.986960749646393
scalar f9 = f6/f1*100
display "TX_share25_pct = " %20.6f f9
* f10 = NY_25; expected 20363.0
quietly summarize value if role == "NY_p25"
scalar f10 = r(sum)
display "NY_25 = " %20.6f f10
* f11 = NY_24; expected 17716.0
quietly summarize value if role == "NY_p24"
scalar f11 = r(sum)
display "NY_24 = " %20.6f f11
* f12 = NY_added; expected 2647.0
scalar f12 = f10-f11
display "NY_added = " %20.6f f12
* f13 = NY_share25_pct; expected 7.500515676567657
scalar f13 = f10/f1*100
display "NY_share25_pct = " %20.6f f13
* f14 = CA_25; expected 74599.0
quietly summarize value if role == "CA_p25"
scalar f14 = r(sum)
display "CA_25 = " %20.6f f14
* f15 = CA_24; expected 62740.0
quietly summarize value if role == "CA_p24"
scalar f15 = r(sum)
display "CA_24 = " %20.6f f15
* f16 = CA_added; expected 11859.0
scalar f16 = f14-f15
display "CA_added = " %20.6f f16
* f17 = CA_share25_pct; expected 27.47782590759076
scalar f17 = f14/f1*100
display "CA_share25_pct = " %20.6f f17
* f18 = FL_25; expected 15377.0
quietly summarize value if role == "FL_p25"
scalar f18 = r(sum)
display "FL_25 = " %20.6f f18
* f19 = FL_24; expected 12822.0
quietly summarize value if role == "FL_p24"
scalar f19 = r(sum)
display "FL_24 = " %20.6f f19
* f20 = FL_added; expected 2555.0
scalar f20 = f18-f19
display "FL_added = " %20.6f f20
* f21 = FL_share25_pct; expected 5.663970414898633
scalar f21 = f18/f1*100
display "FL_share25_pct = " %20.6f f21
* f22 = most25; expected 74599.0
quietly summarize value if role == "p25"
scalar f22 = r(max)
display "most25 = " %20.6f f22
* f23 = most25_state; expected CA
quietly summarize value if role == "p25"
levelsof label if role == "p25" & value == r(max), local(f23) clean
display "most25_state = `f23'"
