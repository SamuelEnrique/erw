* Reprint the figures of question q475 of chain 920 from q475.csv (Stata; not run here).
* Which part of the economy puts out the most greenhouse gas now, transport or power, against 2005?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q475.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = agriculture_2005; expected 634300000.0
quietly summarize value if role == "agriculture_2005"
assert r(N) == 1
scalar f1 = r(mean)
display "agriculture_2005 = " %20.6f f1
* f2 = agriculture_2022; expected 634000000.0
quietly summarize value if role == "agriculture_2022"
assert r(N) == 1
scalar f2 = r(mean)
display "agriculture_2022 = " %20.6f f2
* f3 = commercial_2005; expected 418900000.0
quietly summarize value if role == "commercial_2005"
assert r(N) == 1
scalar f3 = r(mean)
display "commercial_2005 = " %20.6f f3
* f4 = commercial_2022; expected 463700000.0
quietly summarize value if role == "commercial_2022"
assert r(N) == 1
scalar f4 = r(mean)
display "commercial_2022 = " %20.6f f4
* f5 = electric_power_industry_2005; expected 2457400000.0
quietly summarize value if role == "electric_power_industry_2005"
assert r(N) == 1
scalar f5 = r(mean)
display "electric_power_industry_2005 = " %20.6f f5
* f6 = electric_power_industry_2022; expected 1577500000.0
quietly summarize value if role == "electric_power_industry_2022"
assert r(N) == 1
scalar f6 = r(mean)
display "electric_power_industry_2022 = " %20.6f f6
* f7 = industry_2005; expected 1587300000.0
quietly summarize value if role == "industry_2005"
assert r(N) == 1
scalar f7 = r(mean)
display "industry_2005 = " %20.6f f7
* f8 = industry_2022; expected 1452500000.0
quietly summarize value if role == "industry_2022"
assert r(N) == 1
scalar f8 = r(mean)
display "industry_2022 = " %20.6f f8
* f9 = residential_2005; expected 371200000.0
quietly summarize value if role == "residential_2005"
assert r(N) == 1
scalar f9 = r(mean)
display "residential_2005 = " %20.6f f9
* f10 = residential_2022; expected 391300000.0
quietly summarize value if role == "residential_2022"
assert r(N) == 1
scalar f10 = r(mean)
display "residential_2022 = " %20.6f f10
* f11 = transportation_2005; expected 1965900000.0
quietly summarize value if role == "transportation_2005"
assert r(N) == 1
scalar f11 = r(mean)
display "transportation_2005 = " %20.6f f11
* f12 = transportation_2022; expected 1801500000.0
quietly summarize value if role == "transportation_2022"
assert r(N) == 1
scalar f12 = r(mean)
display "transportation_2022 = " %20.6f f12
* f13 = u_s_territories_2005; expected 59700000.0
quietly summarize value if role == "u_s_territories_2005"
assert r(N) == 1
scalar f13 = r(mean)
display "u_s_territories_2005 = " %20.6f f13
* f14 = u_s_territories_2022; expected 22700000.0
quietly summarize value if role == "u_s_territories_2022"
assert r(N) == 1
scalar f14 = r(mean)
display "u_s_territories_2022 = " %20.6f f14
* f15 = largest_2022; expected transportation
quietly summarize value if role == "all_2022"
levelsof label if role == "all_2022" & value == r(max), local(f15) clean
display "largest_2022 = `f15'"
* f16 = largest_2005; expected electric_power_industry
quietly summarize value if role == "all_2005"
levelsof label if role == "all_2005" & value == r(max), local(f16) clean
display "largest_2005 = `f16'"
* f17 = power_change; expected -35.806136567103444
scalar f17 = (f6/f5-1)*100
display "power_change = " %20.6f f17
* f18 = transport_change; expected -8.362582023500686
scalar f18 = (f12/f11-1)*100
display "transport_change = " %20.6f f18
