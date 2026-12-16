* Reprint the figures of question q377 of chain 920 from q377.csv (Stata; not run here).
* How many Americans claimed an energy tax credit on their tax return, and for how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q377.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = energy_efficient_home_improvement_credit_amount_2023; expected 2324249000.0
quietly summarize value if role == "energy_efficient_home_improvement_credit_amount_2023"
assert r(N) == 1
scalar f1 = r(mean)
display "energy_efficient_home_improvement_credit_amount_2023 = " %20.6f f1
* f2 = energy_efficient_home_improvement_credit_returns_2023; expected 2612610.0
quietly summarize value if role == "energy_efficient_home_improvement_credit_returns_2023"
assert r(N) == 1
scalar f2 = r(mean)
display "energy_efficient_home_improvement_credit_returns_2023 = " %20.6f f2
* f3 = residential_clean_energy_credit_amount_2023; expected 7791024000.0
quietly summarize value if role == "residential_clean_energy_credit_amount_2023"
assert r(N) == 1
scalar f3 = r(mean)
display "residential_clean_energy_credit_amount_2023 = " %20.6f f3
* f4 = residential_clean_energy_credit_returns_2023; expected 1518210.0
quietly summarize value if role == "residential_clean_energy_credit_returns_2023"
assert r(N) == 1
scalar f4 = r(mean)
display "residential_clean_energy_credit_returns_2023 = " %20.6f f4
* f5 = residential_energy_credit_amount_2015; expected 2169448000.0
quietly summarize value if role == "residential_energy_credit_amount_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "residential_energy_credit_amount_2015 = " %20.6f f5
* f6 = residential_energy_credit_amount_2016; expected 2411733000.0
quietly summarize value if role == "residential_energy_credit_amount_2016"
assert r(N) == 1
scalar f6 = r(mean)
display "residential_energy_credit_amount_2016 = " %20.6f f6
* f7 = residential_energy_credit_amount_2017; expected 2189071000.0
quietly summarize value if role == "residential_energy_credit_amount_2017"
assert r(N) == 1
scalar f7 = r(mean)
display "residential_energy_credit_amount_2017 = " %20.6f f7
* f8 = residential_energy_credit_amount_2018; expected 2396771000.0
quietly summarize value if role == "residential_energy_credit_amount_2018"
assert r(N) == 1
scalar f8 = r(mean)
display "residential_energy_credit_amount_2018 = " %20.6f f8
* f9 = residential_energy_credit_amount_2019; expected 3443881000.0
quietly summarize value if role == "residential_energy_credit_amount_2019"
assert r(N) == 1
scalar f9 = r(mean)
display "residential_energy_credit_amount_2019 = " %20.6f f9
* f10 = residential_energy_credit_amount_2020; expected 3572223000.0
quietly summarize value if role == "residential_energy_credit_amount_2020"
assert r(N) == 1
scalar f10 = r(mean)
display "residential_energy_credit_amount_2020 = " %20.6f f10
* f11 = residential_energy_credit_amount_2021; expected 5029606000.0
quietly summarize value if role == "residential_energy_credit_amount_2021"
assert r(N) == 1
scalar f11 = r(mean)
display "residential_energy_credit_amount_2021 = " %20.6f f11
* f12 = residential_energy_credit_amount_2022; expected 7983695000.0
quietly summarize value if role == "residential_energy_credit_amount_2022"
assert r(N) == 1
scalar f12 = r(mean)
display "residential_energy_credit_amount_2022 = " %20.6f f12
* f13 = residential_energy_credit_returns_2015; expected 2605570.0
quietly summarize value if role == "residential_energy_credit_returns_2015"
assert r(N) == 1
scalar f13 = r(mean)
display "residential_energy_credit_returns_2015 = " %20.6f f13
* f14 = residential_energy_credit_returns_2016; expected 2722810.0
quietly summarize value if role == "residential_energy_credit_returns_2016"
assert r(N) == 1
scalar f14 = r(mean)
display "residential_energy_credit_returns_2016 = " %20.6f f14
* f15 = residential_energy_credit_returns_2017; expected 1593770.0
quietly summarize value if role == "residential_energy_credit_returns_2017"
assert r(N) == 1
scalar f15 = r(mean)
display "residential_energy_credit_returns_2017 = " %20.6f f15
* f16 = residential_energy_credit_returns_2018; expected 726440.0
quietly summarize value if role == "residential_energy_credit_returns_2018"
assert r(N) == 1
scalar f16 = r(mean)
display "residential_energy_credit_returns_2018 = " %20.6f f16
* f17 = residential_energy_credit_returns_2019; expected 1938410.0
quietly summarize value if role == "residential_energy_credit_returns_2019"
assert r(N) == 1
scalar f17 = r(mean)
display "residential_energy_credit_returns_2019 = " %20.6f f17
* f18 = residential_energy_credit_returns_2020; expected 2270260.0
quietly summarize value if role == "residential_energy_credit_returns_2020"
assert r(N) == 1
scalar f18 = r(mean)
display "residential_energy_credit_returns_2020 = " %20.6f f18
* f19 = residential_energy_credit_returns_2021; expected 2625570.0
quietly summarize value if role == "residential_energy_credit_returns_2021"
assert r(N) == 1
scalar f19 = r(mean)
display "residential_energy_credit_returns_2021 = " %20.6f f19
* f20 = residential_energy_credit_returns_2022; expected 3220260.0
quietly summarize value if role == "residential_energy_credit_returns_2022"
assert r(N) == 1
scalar f20 = r(mean)
display "residential_energy_credit_returns_2022 = " %20.6f f20
* f21 = usd_per_return_hi_2023; expected 889.6272310065414
scalar f21 = f1/f2
display "usd_per_return_hi_2023 = " %20.6f f21
* f22 = usd_per_return_ce_2023; expected 5131.716956152311
scalar f22 = f3/f4
display "usd_per_return_ce_2023 = " %20.6f f22
* f23 = usd_per_return_2022; expected 2479.2082005800776
scalar f23 = f12/f20
display "usd_per_return_2022 = " %20.6f f23
