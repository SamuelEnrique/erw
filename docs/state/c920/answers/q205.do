* Reprint the figures of question q205 of chain 920 from q205.csv (Stata; not run here).
* How many times more do homes pay for natural gas than power plants do?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q205.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = res_2026; expected 19.054285714285715
quietly summarize value if role == "res26"
scalar f1 = r(mean)
display "res_2026 = " %20.6f f1
* f2 = res_2025; expected 18.63083333333333
quietly summarize value if role == "res25"
scalar f2 = r(mean)
display "res_2025 = " %20.6f f2
* f3 = com_2026; expected 12.282857142857143
quietly summarize value if role == "com26"
scalar f3 = r(mean)
display "com_2026 = " %20.6f f3
* f4 = com_2025; expected 11.435
quietly summarize value if role == "com25"
scalar f4 = r(mean)
display "com_2025 = " %20.6f f4
* f5 = ind_2026; expected 5.547142857142857
quietly summarize value if role == "ind26"
scalar f5 = r(mean)
display "ind_2026 = " %20.6f f5
* f6 = ind_2025; expected 5.1725
quietly summarize value if role == "ind25"
scalar f6 = r(mean)
display "ind_2025 = " %20.6f f6
* f7 = pow_2026; expected 4.68
quietly summarize value if role == "pow26"
scalar f7 = r(mean)
display "pow_2026 = " %20.6f f7
* f8 = pow_2025; expected 4.064166666666667
quietly summarize value if role == "pow25"
scalar f8 = r(mean)
display "pow_2025 = " %20.6f f8
* f9 = res_over_pow_2026; expected 4.071428571428572
scalar f9 = f1/f7
display "res_over_pow_2026 = " %20.6f f9
* f10 = res_over_ind_2026; expected 3.4349729590522795
scalar f10 = f1/f5
display "res_over_ind_2026 = " %20.6f f10
* f11 = res_over_pow_2025; expected 4.584170596678285
scalar f11 = f2/f8
display "res_over_pow_2025 = " %20.6f f11
* f12 = res_over_ind_2025; expected 3.6019010794264537
scalar f12 = f2/f6
display "res_over_ind_2025 = " %20.6f f12
* f13 = res_01; expected 13.96
quietly summarize value if role == "res_01"
assert r(N) == 1
scalar f13 = r(mean)
display "res_01 = " %20.6f f13
* f14 = pow_01; expected 10.5
quietly summarize value if role == "pow_01"
assert r(N) == 1
scalar f14 = r(mean)
display "pow_01 = " %20.6f f14
* f15 = ratio_01; expected 1.3295238095238096
scalar f15 = f13/f14
display "ratio_01 = " %20.6f f15
* f16 = res_02; expected 14.95
quietly summarize value if role == "res_02"
assert r(N) == 1
scalar f16 = r(mean)
display "res_02 = " %20.6f f16
* f17 = pow_02; expected 6.57
quietly summarize value if role == "pow_02"
assert r(N) == 1
scalar f17 = r(mean)
display "pow_02 = " %20.6f f17
* f18 = ratio_02; expected 2.2754946727549465
scalar f18 = f16/f17
display "ratio_02 = " %20.6f f18
* f19 = res_03; expected 16.16
quietly summarize value if role == "res_03"
assert r(N) == 1
scalar f19 = r(mean)
display "res_03 = " %20.6f f19
* f20 = pow_03; expected 3.22
quietly summarize value if role == "pow_03"
assert r(N) == 1
scalar f20 = r(mean)
display "pow_03 = " %20.6f f20
* f21 = ratio_03; expected 5.0186335403726705
scalar f21 = f19/f20
display "ratio_03 = " %20.6f f21
* f22 = res_04; expected 18.04
quietly summarize value if role == "res_04"
assert r(N) == 1
scalar f22 = r(mean)
display "res_04 = " %20.6f f22
* f23 = pow_04; expected 2.87
quietly summarize value if role == "pow_04"
assert r(N) == 1
scalar f23 = r(mean)
display "pow_04 = " %20.6f f23
* f24 = ratio_04; expected 6.285714285714286
scalar f24 = f22/f23
display "ratio_04 = " %20.6f f24
* f25 = res_05; expected 19.73
quietly summarize value if role == "res_05"
assert r(N) == 1
scalar f25 = r(mean)
display "res_05 = " %20.6f f25
* f26 = pow_05; expected 2.84
quietly summarize value if role == "pow_05"
assert r(N) == 1
scalar f26 = r(mean)
display "pow_05 = " %20.6f f26
* f27 = ratio_05; expected 6.94718309859155
scalar f27 = f25/f26
display "ratio_05 = " %20.6f f27
* f28 = res_06; expected 24.09
quietly summarize value if role == "res_06"
assert r(N) == 1
scalar f28 = r(mean)
display "res_06 = " %20.6f f28
* f29 = pow_06; expected 3.28
quietly summarize value if role == "pow_06"
assert r(N) == 1
scalar f29 = r(mean)
display "pow_06 = " %20.6f f29
* f30 = ratio_06; expected 7.344512195121951
scalar f30 = f28/f29
display "ratio_06 = " %20.6f f30
* f31 = res_07; expected 26.45
quietly summarize value if role == "res_07"
assert r(N) == 1
scalar f31 = r(mean)
display "res_07 = " %20.6f f31
* f32 = pow_07; expected 3.48
quietly summarize value if role == "pow_07"
assert r(N) == 1
scalar f32 = r(mean)
display "pow_07 = " %20.6f f32
* f33 = ratio_07; expected 7.600574712643678
scalar f33 = f31/f32
display "ratio_07 = " %20.6f f33
* f34 = gate_2026; expected 5.367142857142857
quietly summarize value if role == "gate26"
scalar f34 = r(mean)
display "gate_2026 = " %20.6f f34
