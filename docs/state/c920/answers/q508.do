* Reprint the figures of question q508 of chain 920 from q508.csv (Stata; not run here).
* Does Britain now buy more electricity from its neighbours than it sells them?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q508.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = imports_mwh_2025; expected 43929487.9
quietly summarize value if role == "imports_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "imports_mwh_2025 = " %20.6f f1
* f2 = exports_mwh_2025; expected 14199730.8
quietly summarize value if role == "exports_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "exports_mwh_2025 = " %20.6f f2
* f3 = net_imports_mwh_2025; expected 29729757.1
quietly summarize value if role == "net_imports_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "net_imports_mwh_2025 = " %20.6f f3
* f4 = imports_mwh_2015; expected 22960871.44
quietly summarize value if role == "imports_2015"
assert r(N) == 1
scalar f4 = r(mean)
display "imports_mwh_2015 = " %20.6f f4
* f5 = exports_mwh_2015; expected 1855312.622
quietly summarize value if role == "exports_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "exports_mwh_2015 = " %20.6f f5
* f6 = net_imports_mwh_2015; expected 21105558.818
quietly summarize value if role == "net_imports_2015"
assert r(N) == 1
scalar f6 = r(mean)
display "net_imports_mwh_2015 = " %20.6f f6
* f7 = net_imports_mwh_2025_belgium; expected 1990198.5
quietly summarize value if role == "link_belgium"
assert r(N) == 1
scalar f7 = r(mean)
display "net_imports_mwh_2025_belgium = " %20.6f f7
* f8 = net_imports_mwh_2025_denmark; expected 2542211.5
quietly summarize value if role == "link_denmark"
assert r(N) == 1
scalar f8 = r(mean)
display "net_imports_mwh_2025_denmark = " %20.6f f8
* f9 = net_imports_mwh_2025_france; expected 21936444.5
quietly summarize value if role == "link_france"
assert r(N) == 1
scalar f9 = r(mean)
display "net_imports_mwh_2025_france = " %20.6f f9
* f10 = net_imports_mwh_2025_ireland_northern_ireland; expected -1640883.4
quietly summarize value if role == "link_ireland_northern_ireland"
assert r(N) == 1
scalar f10 = r(mean)
display "net_imports_mwh_2025_ireland_northern_ireland = " %20.6f f10
* f11 = net_imports_mwh_2025_ireland_wales; expected -4499424.0
quietly summarize value if role == "link_ireland_wales"
assert r(N) == 1
scalar f11 = r(mean)
display "net_imports_mwh_2025_ireland_wales = " %20.6f f11
* f12 = net_imports_mwh_2025_netherlands; expected 440946.5
quietly summarize value if role == "link_netherlands"
assert r(N) == 1
scalar f12 = r(mean)
display "net_imports_mwh_2025_netherlands = " %20.6f f12
* f13 = net_imports_mwh_2025_norway; expected 8960263.5
quietly summarize value if role == "link_norway"
assert r(N) == 1
scalar f13 = r(mean)
display "net_imports_mwh_2025_norway = " %20.6f f13
* f14 = imports_over_exports_2025; expected 3.0936845577382353
scalar f14 = f1/f2
display "imports_over_exports_2025 = " %20.6f f14
