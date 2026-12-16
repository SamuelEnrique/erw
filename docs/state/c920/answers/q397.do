* Reprint the figures of question q397 of chain 920 from q397.csv (Stata; not run here).
* How much of the lithium, graphite and other minerals that batteries need does America get from abroad?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q397.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nir_graphite; expected 100.0
quietly summarize value if role == "c_graphite"
assert r(N) == 1
scalar f1 = r(mean)
display "nir_graphite = " %20.6f f1
* f2 = nir_cobalt; expected 79.0
quietly summarize value if role == "c_cobalt"
assert r(N) == 1
scalar f2 = r(mean)
display "nir_cobalt = " %20.6f f2
* f3 = nir_nickel; expected 41.0
quietly summarize value if role == "c_nickel"
assert r(N) == 1
scalar f3 = r(mean)
display "nir_nickel = " %20.6f f3
* f4 = nir_manganese; expected 100.0
quietly summarize value if role == "c_manganese"
assert r(N) == 1
scalar f4 = r(mean)
display "nir_manganese = " %20.6f f4
* f5 = n_minerals_newest; expected 13.0
quietly summarize value if role == "all"
scalar f5 = r(N)
display "n_minerals_newest = " %20.6f f5
* f6 = n_at_100; expected 5.0
quietly summarize value if role == "full"
scalar f6 = r(N)
display "n_at_100 = " %20.6f f6
