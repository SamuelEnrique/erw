* Reprint the figures of question q463 of chain 920 from q463.csv (Stata; not run here).
* How many of the country's gas power plants can switch to oil when gas runs short?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q463.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_gas; expected 1820.0
quietly summarize value if role == "gas"
scalar f1 = r(N)
display "n_gas = " %20.6f f1
* f2 = mw_gas; expected 162097.9
quietly summarize value if role == "gas"
scalar f2 = r(sum)
display "mw_gas = " %20.6f f2
* f3 = n_switch; expected 1629.0
quietly summarize value if role == "switch"
scalar f3 = r(N)
display "n_switch = " %20.6f f3
* f4 = mw_switch; expected 147098.8
quietly summarize value if role == "switch"
scalar f4 = r(sum)
display "mw_switch = " %20.6f f4
* f5 = n_switch_1h; expected 1255.0
quietly summarize value if role == "switch_1h"
scalar f5 = r(N)
display "n_switch_1h = " %20.6f f5
* f6 = mw_switch_1h; expected 91653.1
quietly summarize value if role == "switch_1h"
scalar f6 = r(sum)
display "mw_switch_1h = " %20.6f f6
* f7 = n_gas_ne; expected 97.0
quietly summarize value if role == "gas_ne"
scalar f7 = r(N)
display "n_gas_ne = " %20.6f f7
* f8 = mw_gas_ne; expected 6625.0
quietly summarize value if role == "gas_ne"
scalar f8 = r(sum)
display "mw_gas_ne = " %20.6f f8
* f9 = n_switch_ne; expected 97.0
quietly summarize value if role == "switch_ne"
scalar f9 = r(N)
display "n_switch_ne = " %20.6f f9
* f10 = mw_switch_ne; expected 6625.0
quietly summarize value if role == "switch_ne"
scalar f10 = r(sum)
display "mw_switch_ne = " %20.6f f10
* f11 = n_switch_1h_ne; expected 76.0
quietly summarize value if role == "switch_1h_ne"
scalar f11 = r(N)
display "n_switch_1h_ne = " %20.6f f11
* f12 = mw_switch_1h_ne; expected 3824.3
quietly summarize value if role == "switch_1h_ne"
scalar f12 = r(sum)
display "mw_switch_1h_ne = " %20.6f f12
* f13 = n_switch_air; expected 1050.0
quietly summarize value if role == "switch_air"
scalar f13 = r(N)
display "n_switch_air = " %20.6f f13
* f14 = mw_switch_air; expected 99831.1
quietly summarize value if role == "switch_air"
scalar f14 = r(sum)
display "mw_switch_air = " %20.6f f14
* f15 = n_switch_storage; expected 742.0
quietly summarize value if role == "switch_storage"
scalar f15 = r(N)
display "n_switch_storage = " %20.6f f15
* f16 = mw_switch_storage; expected 69100.8
quietly summarize value if role == "switch_storage"
scalar f16 = r(sum)
display "mw_switch_storage = " %20.6f f16
* f17 = n_switch_neither; expected 406.0
quietly summarize value if role == "switch_neither"
scalar f17 = r(N)
display "n_switch_neither = " %20.6f f17
* f18 = mw_switch_neither; expected 32986.6
quietly summarize value if role == "switch_neither"
scalar f18 = r(sum)
display "mw_switch_neither = " %20.6f f18
* f19 = switch_share; expected 90.74688814599078
scalar f19 = f4/f2*100
display "switch_share = " %20.6f f19
* f20 = switch_1h_share; expected 56.54181824687428
scalar f20 = f6/f2*100
display "switch_1h_share = " %20.6f f20
