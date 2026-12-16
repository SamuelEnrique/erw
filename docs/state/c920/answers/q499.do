* Reprint the figures of question q499 of chain 920 from q499.csv (Stata; not run here).
* What does a power plant pay in fuel for each megawatt-hour it makes, gas against coal against nuclear?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q499.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = fossil_steam_2015; expected 26.67
quietly summarize value if role == "fossil_steam_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "fossil_steam_2015 = " %20.6f f1
* f2 = fossil_steam_2025; expected 30.62
quietly summarize value if role == "fossil_steam_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "fossil_steam_2025 = " %20.6f f2
* f3 = gas_turbine_and_small_scale_2015; expected 28.29
quietly summarize value if role == "gas_turbine_and_small_scale_2015"
assert r(N) == 1
scalar f3 = r(mean)
display "gas_turbine_and_small_scale_2015 = " %20.6f f3
* f4 = gas_turbine_and_small_scale_2025; expected 24.61
quietly summarize value if role == "gas_turbine_and_small_scale_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "gas_turbine_and_small_scale_2025 = " %20.6f f4
* f5 = nuclear_2015; expected 7.7
quietly summarize value if role == "nuclear_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "nuclear_2015 = " %20.6f f5
* f6 = nuclear_2025; expected 6.64
quietly summarize value if role == "nuclear_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "nuclear_2025 = " %20.6f f6
* f7 = gas_over_nuclear_2025; expected 3.7063253012048194
scalar f7 = f4/f6
display "gas_over_nuclear_2025 = " %20.6f f7
