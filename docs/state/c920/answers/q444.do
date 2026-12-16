* Reprint the figures of question q444 of chain 920 from q444.csv (Stata; not run here).
* Did the country's coal power plants run harder this year than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q444.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cfr_coal_2023; expected 0.42425
quietly summarize value if role == "cf_coal_2023"
scalar f1 = r(mean)
display "cfr_coal_2023 = " %20.6f f1
* f2 = cf_coal_2023; expected 42.425000000000004
scalar f2 = f1*100
display "cf_coal_2023 = " %20.6f f2
* f3 = months_coal_2023; expected 12.0
quietly summarize value if role == "cf_coal_2023"
scalar f3 = r(N)
display "months_coal_2023 = " %20.6f f3
* f4 = cfr_coal_2024; expected 0.42566666666666664
quietly summarize value if role == "cf_coal_2024"
scalar f4 = r(mean)
display "cfr_coal_2024 = " %20.6f f4
* f5 = cf_coal_2024; expected 42.56666666666666
scalar f5 = f4*100
display "cf_coal_2024 = " %20.6f f5
* f6 = months_coal_2024; expected 12.0
quietly summarize value if role == "cf_coal_2024"
scalar f6 = r(N)
display "months_coal_2024 = " %20.6f f6
* f7 = cfr_coal_2025; expected 0.4876666666666667
quietly summarize value if role == "cf_coal_2025"
scalar f7 = r(mean)
display "cfr_coal_2025 = " %20.6f f7
* f8 = cf_coal_2025; expected 48.766666666666666
scalar f8 = f7*100
display "cf_coal_2025 = " %20.6f f8
* f9 = months_coal_2025; expected 12.0
quietly summarize value if role == "cf_coal_2025"
scalar f9 = r(N)
display "months_coal_2025 = " %20.6f f9
* f10 = cfr_natural_gas_2023; expected 0.5963333333333333
quietly summarize value if role == "cf_natural_gas_2023"
scalar f10 = r(mean)
display "cfr_natural_gas_2023 = " %20.6f f10
* f11 = cf_natural_gas_2023; expected 59.633333333333326
scalar f11 = f10*100
display "cf_natural_gas_2023 = " %20.6f f11
* f12 = months_natural_gas_2023; expected 12.0
quietly summarize value if role == "cf_natural_gas_2023"
scalar f12 = r(N)
display "months_natural_gas_2023 = " %20.6f f12
* f13 = cfr_natural_gas_2024; expected 0.605
quietly summarize value if role == "cf_natural_gas_2024"
scalar f13 = r(mean)
display "cfr_natural_gas_2024 = " %20.6f f13
* f14 = cf_natural_gas_2024; expected 60.5
scalar f14 = f13*100
display "cf_natural_gas_2024 = " %20.6f f14
* f15 = months_natural_gas_2024; expected 12.0
quietly summarize value if role == "cf_natural_gas_2024"
scalar f15 = r(N)
display "months_natural_gas_2024 = " %20.6f f15
* f16 = cfr_natural_gas_2025; expected 0.5866666666666667
quietly summarize value if role == "cf_natural_gas_2025"
scalar f16 = r(mean)
display "cfr_natural_gas_2025 = " %20.6f f16
* f17 = cf_natural_gas_2025; expected 58.666666666666664
scalar f17 = f16*100
display "cf_natural_gas_2025 = " %20.6f f17
* f18 = months_natural_gas_2025; expected 12.0
quietly summarize value if role == "cf_natural_gas_2025"
scalar f18 = r(N)
display "months_natural_gas_2025 = " %20.6f f18
* f19 = coal_max_r_2025; expected 0.628
quietly summarize value if role == "cf_coal_2025"
scalar f19 = r(max)
display "coal_max_r_2025 = " %20.6f f19
* f20 = coal_max_month_2025; expected 62.8
scalar f20 = f19*100
display "coal_max_month_2025 = " %20.6f f20
* f21 = coal_max_month_label; expected Coal, 2025-01
quietly summarize value if role == "cf_coal_2025"
levelsof label if role == "cf_coal_2025" & value == r(max), local(f21) clean
display "coal_max_month_label = `f21'"
