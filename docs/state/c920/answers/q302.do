* Reprint the figures of question q302 of chain 920 from q302.csv (Stata; not run here).
* On last winter's coldest days, how much less power did the sun give the lower 48 than in the week before, and what made up for it?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q302.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coal_b_sum; expected 9912700.0
quietly summarize value if role == "coal_b"
scalar f1 = r(sum)
display "coal_b_sum = " %20.6f f1
* f2 = coal_c_sum; expected 7152889.0
quietly summarize value if role == "coal_c"
scalar f2 = r(sum)
display "coal_c_sum = " %20.6f f2
* f3 = coal_b_day; expected 1416100.0
scalar f3 = f1*0.14285714285714285
display "coal_b_day = " %20.6f f3
* f4 = coal_c_day; expected 1788222.25
scalar f4 = f2*0.25
display "coal_c_day = " %20.6f f4
* f5 = coal_chg_day; expected 372122.25
scalar f5 = f4-f3
display "coal_chg_day = " %20.6f f5
* f6 = coal_pct; expected 26.277964126827193
scalar f6 = (f4/f3-1)*100
display "coal_pct = " %20.6f f6
* f7 = hydro_b_sum; expected 2191336.0
quietly summarize value if role == "hydro_b"
scalar f7 = r(sum)
display "hydro_b_sum = " %20.6f f7
* f8 = hydro_c_sum; expected 1293721.0
quietly summarize value if role == "hydro_c"
scalar f8 = r(sum)
display "hydro_c_sum = " %20.6f f8
* f9 = hydro_b_day; expected 313048.0
scalar f9 = f7*0.14285714285714285
display "hydro_b_day = " %20.6f f9
* f10 = hydro_c_day; expected 323430.25
scalar f10 = f8*0.25
display "hydro_c_day = " %20.6f f10
* f11 = hydro_chg_day; expected 10382.25
scalar f11 = f10-f9
display "hydro_chg_day = " %20.6f f11
* f12 = hydro_pct; expected 3.316504178272983
scalar f12 = (f10/f9-1)*100
display "hydro_pct = " %20.6f f12
* f13 = natural_gas_b_sum; expected 24446487.0
quietly summarize value if role == "natural_gas_b"
scalar f13 = r(sum)
display "natural_gas_b_sum = " %20.6f f13
* f14 = natural_gas_c_sum; expected 16719732.0
quietly summarize value if role == "natural_gas_c"
scalar f14 = r(sum)
display "natural_gas_c_sum = " %20.6f f14
* f15 = natural_gas_b_day; expected 3492355.2857142854
scalar f15 = f13*0.14285714285714285
display "natural_gas_b_day = " %20.6f f15
* f16 = natural_gas_c_day; expected 4179933.0
scalar f16 = f14*0.25
display "natural_gas_c_day = " %20.6f f16
* f17 = natural_gas_chg_day; expected 687577.7142857146
scalar f17 = f16-f15
display "natural_gas_chg_day = " %20.6f f17
* f18 = natural_gas_pct; expected 19.688080336450795
scalar f18 = (f16/f15-1)*100
display "natural_gas_pct = " %20.6f f18
* f19 = nuclear_b_sum; expected 12355136.0
quietly summarize value if role == "nuclear_b"
scalar f19 = r(sum)
display "nuclear_b_sum = " %20.6f f19
* f20 = nuclear_c_sum; expected 7091609.0
quietly summarize value if role == "nuclear_c"
scalar f20 = r(sum)
display "nuclear_c_sum = " %20.6f f20
* f21 = nuclear_b_day; expected 1765019.4285714284
scalar f21 = f19*0.14285714285714285
display "nuclear_b_day = " %20.6f f21
* f22 = nuclear_c_day; expected 1772902.25
scalar f22 = f20*0.25
display "nuclear_c_day = " %20.6f f22
* f23 = nuclear_chg_day; expected 7882.821428571595
scalar f23 = f22-f21
display "nuclear_chg_day = " %20.6f f23
* f24 = nuclear_pct; expected 0.44661386163618033
scalar f24 = (f22/f21-1)*100
display "nuclear_pct = " %20.6f f24
* f25 = other_b_sum; expected 935733.0
quietly summarize value if role == "other_b"
scalar f25 = r(sum)
display "other_b_sum = " %20.6f f25
* f26 = other_c_sum; expected 1639592.0
quietly summarize value if role == "other_c"
scalar f26 = r(sum)
display "other_c_sum = " %20.6f f26
* f27 = other_b_day; expected 133676.14285714284
scalar f27 = f25*0.14285714285714285
display "other_b_day = " %20.6f f27
* f28 = other_c_day; expected 409898.0
scalar f28 = f26*0.25
display "other_c_day = " %20.6f f28
* f29 = other_chg_day; expected 276221.85714285716
scalar f29 = f28-f27
display "other_chg_day = " %20.6f f29
* f30 = other_pct; expected 206.63511920601286
scalar f30 = (f28/f27-1)*100
display "other_pct = " %20.6f f30
* f31 = solar_b_sum; expected 2888905.0
quietly summarize value if role == "solar_b"
scalar f31 = r(sum)
display "solar_b_sum = " %20.6f f31
* f32 = solar_c_sum; expected 1579924.0
quietly summarize value if role == "solar_c"
scalar f32 = r(sum)
display "solar_c_sum = " %20.6f f32
* f33 = solar_b_day; expected 412700.71428571426
scalar f33 = f31*0.14285714285714285
display "solar_b_day = " %20.6f f33
* f34 = solar_c_day; expected 394981.0
scalar f34 = f32*0.25
display "solar_c_day = " %20.6f f34
* f35 = solar_chg_day; expected -17719.71428571426
scalar f35 = f34-f33
display "solar_chg_day = " %20.6f f35
* f36 = solar_pct; expected -4.293599131850989
scalar f36 = (f34/f33-1)*100
display "solar_pct = " %20.6f f36
* f37 = storage_b_sum; expected -49156.0
quietly summarize value if role == "storage_b"
scalar f37 = r(sum)
display "storage_b_sum = " %20.6f f37
* f38 = storage_c_sum; expected -1503.0
quietly summarize value if role == "storage_c"
scalar f38 = r(sum)
display "storage_c_sum = " %20.6f f38
* f39 = storage_b_day; expected -7022.285714285714
scalar f39 = f37*0.14285714285714285
display "storage_b_day = " %20.6f f39
* f40 = storage_c_day; expected -375.75
scalar f40 = f38*0.25
display "storage_c_day = " %20.6f f40
* f41 = storage_chg_day; expected 6646.535714285714
scalar f41 = f40-f39
display "storage_chg_day = " %20.6f f41
* f42 = storage_pct; expected -94.64917812678004
scalar f42 = (f40/f39-1)*100
display "storage_pct = " %20.6f f42
* f43 = wind_b_sum; expected 6464127.0
quietly summarize value if role == "wind_b"
scalar f43 = r(sum)
display "wind_b_sum = " %20.6f f43
* f44 = wind_c_sum; expected 2835278.0
quietly summarize value if role == "wind_c"
scalar f44 = r(sum)
display "wind_c_sum = " %20.6f f44
* f45 = wind_b_day; expected 923446.7142857142
scalar f45 = f43*0.14285714285714285
display "wind_b_day = " %20.6f f45
* f46 = wind_c_day; expected 708819.5
scalar f46 = f44*0.25
display "wind_c_day = " %20.6f f46
* f47 = wind_chg_day; expected -214627.2142857142
scalar f47 = f46-f45
display "wind_chg_day = " %20.6f f47
* f48 = wind_pct; expected -23.241970648163313
scalar f48 = (f46/f45-1)*100
display "wind_pct = " %20.6f f48
* f49 = hdd_cold; expected 40.5
quietly summarize value if role == "hdd_c"
scalar f49 = r(mean)
display "hdd_cold = " %20.6f f49
* f50 = hdd_before; expected 31.0
quietly summarize value if role == "hdd_b"
scalar f50 = r(mean)
display "hdd_before = " %20.6f f50
