* Reprint the figures of question q462 of chain 920 from q462.csv (Stata; not run here).
* How much oil do power plants burn in the coldest month, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q462.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tbtu_us_01; expected 33.27405199999997
quietly summarize value if role == "tbtu_us_01"
scalar f1 = r(sum)
display "tbtu_us_01 = " %20.6f f1
* f2 = mwh_us_01; expected 3171569.276
quietly summarize value if role == "mwh_us_01"
scalar f2 = r(sum)
display "mwh_us_01 = " %20.6f f2
* f3 = tbtu_us_02; expected 18.246891999999974
quietly summarize value if role == "tbtu_us_02"
scalar f3 = r(sum)
display "tbtu_us_02 = " %20.6f f3
* f4 = mwh_us_02; expected 1726788.885
quietly summarize value if role == "mwh_us_02"
scalar f4 = r(sum)
display "mwh_us_02 = " %20.6f f4
* f5 = tbtu_us_03; expected 13.81320899999998
quietly summarize value if role == "tbtu_us_03"
scalar f5 = r(sum)
display "tbtu_us_03 = " %20.6f f5
* f6 = mwh_us_03; expected 1287580.563
quietly summarize value if role == "mwh_us_03"
scalar f6 = r(sum)
display "mwh_us_03 = " %20.6f f6
* f7 = tbtu_us_04; expected 13.63124999999998
quietly summarize value if role == "tbtu_us_04"
scalar f7 = r(sum)
display "tbtu_us_04 = " %20.6f f7
* f8 = mwh_us_04; expected 1282512.017
quietly summarize value if role == "mwh_us_04"
scalar f8 = r(sum)
display "mwh_us_04 = " %20.6f f8
* f9 = tbtu_us_05; expected 13.277869999999977
quietly summarize value if role == "tbtu_us_05"
scalar f9 = r(sum)
display "tbtu_us_05 = " %20.6f f9
* f10 = mwh_us_05; expected 1203567.345
quietly summarize value if role == "mwh_us_05"
scalar f10 = r(sum)
display "mwh_us_05 = " %20.6f f10
* f11 = tbtu_us_06; expected 18.449619999999975
quietly summarize value if role == "tbtu_us_06"
scalar f11 = r(sum)
display "tbtu_us_06 = " %20.6f f11
* f12 = mwh_us_06; expected 1662827.19
quietly summarize value if role == "mwh_us_06"
scalar f12 = r(sum)
display "mwh_us_06 = " %20.6f f12
* f13 = tbtu_us_07; expected 19.772186999999978
quietly summarize value if role == "tbtu_us_07"
scalar f13 = r(sum)
display "tbtu_us_07 = " %20.6f f13
* f14 = mwh_us_07; expected 1766826.067
quietly summarize value if role == "mwh_us_07"
scalar f14 = r(sum)
display "mwh_us_07 = " %20.6f f14
* f15 = tbtu_us_08; expected 16.40995899999998
quietly summarize value if role == "tbtu_us_08"
scalar f15 = r(sum)
display "tbtu_us_08 = " %20.6f f15
* f16 = mwh_us_08; expected 1474646.636
quietly summarize value if role == "mwh_us_08"
scalar f16 = r(sum)
display "mwh_us_08 = " %20.6f f16
* f17 = tbtu_us_09; expected 14.214660999999978
quietly summarize value if role == "tbtu_us_09"
scalar f17 = r(sum)
display "tbtu_us_09 = " %20.6f f17
* f18 = mwh_us_09; expected 1314341.901
quietly summarize value if role == "mwh_us_09"
scalar f18 = r(sum)
display "mwh_us_09 = " %20.6f f18
* f19 = tbtu_us_10; expected 17.50889499999998
quietly summarize value if role == "tbtu_us_10"
scalar f19 = r(sum)
display "tbtu_us_10 = " %20.6f f19
* f20 = mwh_us_10; expected 1626949.2989999999
quietly summarize value if role == "mwh_us_10"
scalar f20 = r(sum)
display "mwh_us_10 = " %20.6f f20
* f21 = tbtu_us_11; expected 16.166827999999974
quietly summarize value if role == "tbtu_us_11"
scalar f21 = r(sum)
display "tbtu_us_11 = " %20.6f f21
* f22 = mwh_us_11; expected 1477954.103
quietly summarize value if role == "mwh_us_11"
scalar f22 = r(sum)
display "mwh_us_11 = " %20.6f f22
* f23 = tbtu_us_12; expected 25.466560999999974
quietly summarize value if role == "tbtu_us_12"
scalar f23 = r(sum)
display "tbtu_us_12 = " %20.6f f23
* f24 = mwh_us_12; expected 2374601.561
quietly summarize value if role == "mwh_us_12"
scalar f24 = r(sum)
display "mwh_us_12 = " %20.6f f24
* f25 = tbtu_isne_01; expected 4.672849999999997
quietly summarize value if role == "tbtu_isne_01"
scalar f25 = r(sum)
display "tbtu_isne_01 = " %20.6f f25
* f26 = mwh_isne_01; expected 476157.093
quietly summarize value if role == "mwh_isne_01"
scalar f26 = r(sum)
display "mwh_isne_01 = " %20.6f f26
* f27 = tbtu_isne_02; expected 1.1045569999999976
quietly summarize value if role == "tbtu_isne_02"
scalar f27 = r(sum)
display "tbtu_isne_02 = " %20.6f f27
* f28 = mwh_isne_02; expected 106965.592
quietly summarize value if role == "mwh_isne_02"
scalar f28 = r(sum)
display "mwh_isne_02 = " %20.6f f28
* f29 = tbtu_isne_03; expected 0.0597049999999986
quietly summarize value if role == "tbtu_isne_03"
scalar f29 = r(sum)
display "tbtu_isne_03 = " %20.6f f29
* f30 = mwh_isne_03; expected 5047.62
quietly summarize value if role == "mwh_isne_03"
scalar f30 = r(sum)
display "mwh_isne_03 = " %20.6f f30
* f31 = tbtu_isne_04; expected 0.0522809999999979
quietly summarize value if role == "tbtu_isne_04"
scalar f31 = r(sum)
display "tbtu_isne_04 = " %20.6f f31
* f32 = mwh_isne_04; expected 4050.239
quietly summarize value if role == "mwh_isne_04"
scalar f32 = r(sum)
display "mwh_isne_04 = " %20.6f f32
* f33 = tbtu_isne_05; expected 0.2175119999999986
quietly summarize value if role == "tbtu_isne_05"
scalar f33 = r(sum)
display "tbtu_isne_05 = " %20.6f f33
* f34 = mwh_isne_05; expected 4476.264
quietly summarize value if role == "mwh_isne_05"
scalar f34 = r(sum)
display "mwh_isne_05 = " %20.6f f34
* f35 = tbtu_isne_06; expected 0.7407019999999976
quietly summarize value if role == "tbtu_isne_06"
scalar f35 = r(sum)
display "tbtu_isne_06 = " %20.6f f35
* f36 = mwh_isne_06; expected 61882.317
quietly summarize value if role == "mwh_isne_06"
scalar f36 = r(sum)
display "mwh_isne_06 = " %20.6f f36
* f37 = tbtu_isne_07; expected 0.9927559999999982
quietly summarize value if role == "tbtu_isne_07"
scalar f37 = r(sum)
display "tbtu_isne_07 = " %20.6f f37
* f38 = mwh_isne_07; expected 82161.262
quietly summarize value if role == "mwh_isne_07"
scalar f38 = r(sum)
display "mwh_isne_07 = " %20.6f f38
* f39 = tbtu_isne_08; expected 0.7309899999999973
quietly summarize value if role == "tbtu_isne_08"
scalar f39 = r(sum)
display "tbtu_isne_08 = " %20.6f f39
* f40 = mwh_isne_08; expected 59266.705
quietly summarize value if role == "mwh_isne_08"
scalar f40 = r(sum)
display "mwh_isne_08 = " %20.6f f40
* f41 = tbtu_isne_09; expected 0.0549989999999986
quietly summarize value if role == "tbtu_isne_09"
scalar f41 = r(sum)
display "tbtu_isne_09 = " %20.6f f41
* f42 = mwh_isne_09; expected 4924.8640000000005
quietly summarize value if role == "mwh_isne_09"
scalar f42 = r(sum)
display "mwh_isne_09 = " %20.6f f42
* f43 = tbtu_isne_10; expected 0.099876999999998
quietly summarize value if role == "tbtu_isne_10"
scalar f43 = r(sum)
display "tbtu_isne_10 = " %20.6f f43
* f44 = mwh_isne_10; expected 10131.642
quietly summarize value if role == "mwh_isne_10"
scalar f44 = r(sum)
display "mwh_isne_10 = " %20.6f f44
* f45 = tbtu_isne_11; expected 0.1564629999999969
quietly summarize value if role == "tbtu_isne_11"
scalar f45 = r(sum)
display "tbtu_isne_11 = " %20.6f f45
* f46 = mwh_isne_11; expected 15594.696
quietly summarize value if role == "mwh_isne_11"
scalar f46 = r(sum)
display "mwh_isne_11 = " %20.6f f46
* f47 = tbtu_isne_12; expected 3.5787589999999976
quietly summarize value if role == "tbtu_isne_12"
scalar f47 = r(sum)
display "tbtu_isne_12 = " %20.6f f47
* f48 = mwh_isne_12; expected 352976.987
quietly summarize value if role == "mwh_isne_12"
scalar f48 = r(sum)
display "mwh_isne_12 = " %20.6f f48
