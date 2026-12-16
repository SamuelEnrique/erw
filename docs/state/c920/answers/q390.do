* Reprint the figures of question q390 of chain 920 from q390.csv (Stata; not run here).
* Does a shop use more electricity for each square foot than an office does?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q390.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tbtu_mall; expected 373.0
quietly summarize value if role == "e_mall"
assert r(N) == 1
scalar f1 = r(mean)
display "tbtu_mall = " %20.6f f1
* f2 = buildings_mall; expected 167000.0
quietly summarize value if role == "b_mall"
assert r(N) == 1
scalar f2 = r(mean)
display "buildings_mall = " %20.6f f2
* f3 = tbtu_per_building_mall; expected 0.0022335329341317367
scalar f3 = f1/f2
display "tbtu_per_building_mall = " %20.6f f3
* f4 = mwh_per_building_mall; expected 654.5842005696534
scalar f4 = f3*293071.2104427134
display "mwh_per_building_mall = " %20.6f f4
* f5 = tbtu_office; expected 775.0
quietly summarize value if role == "e_office"
assert r(N) == 1
scalar f5 = r(mean)
display "tbtu_office = " %20.6f f5
* f6 = buildings_office; expected 970000.0
quietly summarize value if role == "b_office"
assert r(N) == 1
scalar f6 = r(mean)
display "buildings_office = " %20.6f f6
* f7 = tbtu_per_building_office; expected 0.0007989690721649485
scalar f7 = f5/f6
display "tbtu_per_building_office = " %20.6f f7
* f8 = mwh_per_building_office; expected 234.1548330856731
scalar f8 = f7*293071.2104427134
display "mwh_per_building_office = " %20.6f f8
* f9 = tbtu_retail; expected 242.0
quietly summarize value if role == "e_retail"
assert r(N) == 1
scalar f9 = r(mean)
display "tbtu_retail = " %20.6f f9
* f10 = buildings_retail; expected 350000.0
quietly summarize value if role == "b_retail"
assert r(N) == 1
scalar f10 = r(mean)
display "buildings_retail = " %20.6f f10
* f11 = tbtu_per_building_retail; expected 0.0006914285714285715
scalar f11 = f9/f10
display "tbtu_per_building_retail = " %20.6f f11
* f12 = mwh_per_building_retail; expected 202.63780836324756
scalar f12 = f11*293071.2104427134
display "mwh_per_building_retail = " %20.6f f12
* f13 = tbtu_all; expected 4081.0
quietly summarize value if role == "e_all"
assert r(N) == 1
scalar f13 = r(mean)
display "tbtu_all = " %20.6f f13
* f14 = buildings_all; expected 5918000.0
quietly summarize value if role == "b_all"
assert r(N) == 1
scalar f14 = r(mean)
display "buildings_all = " %20.6f f14
* f15 = tbtu_per_building_all; expected 0.0006895910780669145
scalar f15 = f13/f14
display "tbtu_per_building_all = " %20.6f f15
* f16 = mwh_per_building_all; expected 202.0992919595663
scalar f16 = f15*293071.2104427134
display "mwh_per_building_all = " %20.6f f16
* f17 = tbtu_food_sales; expected 183.0
quietly summarize value if role == "e_food_sales"
assert r(N) == 1
scalar f17 = r(mean)
display "tbtu_food_sales = " %20.6f f17
* f18 = buildings_food_sales; expected 163000.0
quietly summarize value if role == "b_food_sales"
assert r(N) == 1
scalar f18 = r(mean)
display "buildings_food_sales = " %20.6f f18
* f19 = tbtu_per_building_food_sales; expected 0.0011226993865030674
scalar f19 = f17/f18
display "tbtu_per_building_food_sales = " %20.6f f19
* f20 = mwh_per_building_food_sales; expected 329.0308681657457
scalar f20 = f19*293071.2104427134
display "mwh_per_building_food_sales = " %20.6f f20
* f21 = tbtu_inpatient; expected 222.0
quietly summarize value if role == "e_inpatient"
assert r(N) == 1
scalar f21 = r(mean)
display "tbtu_inpatient = " %20.6f f21
* f22 = buildings_inpatient; expected 9000.0
quietly summarize value if role == "b_inpatient"
assert r(N) == 1
scalar f22 = r(mean)
display "buildings_inpatient = " %20.6f f22
* f23 = tbtu_per_building_inpatient; expected 0.024666666666666667
scalar f23 = f21/f22
display "tbtu_per_building_inpatient = " %20.6f f23
* f24 = mwh_per_building_inpatient; expected 7229.0898575869305
scalar f24 = f23*293071.2104427134
display "mwh_per_building_inpatient = " %20.6f f24
* f25 = tbtu_warehouse; expected 325.0
quietly summarize value if role == "e_warehouse"
assert r(N) == 1
scalar f25 = r(mean)
display "tbtu_warehouse = " %20.6f f25
* f26 = buildings_warehouse; expected 1004000.0
quietly summarize value if role == "b_warehouse"
assert r(N) == 1
scalar f26 = r(mean)
display "buildings_warehouse = " %20.6f f26
* f27 = tbtu_per_building_warehouse; expected 0.00032370517928286853
scalar f27 = f25/f26
display "tbtu_per_building_warehouse = " %20.6f f27
* f28 = mwh_per_building_warehouse; expected 94.86866871900584
scalar f28 = f27*293071.2104427134
display "mwh_per_building_warehouse = " %20.6f f28
* f29 = tbtu_education; expected 437.0
quietly summarize value if role == "e_education"
assert r(N) == 1
scalar f29 = r(mean)
display "tbtu_education = " %20.6f f29
* f30 = buildings_education; expected 437000.0
quietly summarize value if role == "b_education"
assert r(N) == 1
scalar f30 = r(mean)
display "buildings_education = " %20.6f f30
* f31 = tbtu_per_building_education; expected 0.001
scalar f31 = f29/f30
display "tbtu_per_building_education = " %20.6f f31
* f32 = mwh_per_building_education; expected 293.07121044271344
scalar f32 = f31*293071.2104427134
display "mwh_per_building_education = " %20.6f f32
* f33 = home_mwh_2018; expected 1469093058.95
quietly summarize value if role == "hs"
scalar f33 = r(sum)
display "home_mwh_2018 = " %20.6f f33
* f34 = homes_2018; expected 133893219.5
quietly summarize value if role == "hc"
scalar f34 = r(mean)
display "homes_2018 = " %20.6f f34
* f35 = mwh_per_home_2018; expected 10.972124387150165
scalar f35 = f33/f34
display "mwh_per_home_2018 = " %20.6f f35
* f36 = mall_over_office; expected 2.795518640139077
scalar f36 = f4/f8
display "mall_over_office = " %20.6f f36
* f37 = mall_over_home; expected 59.658838842208134
scalar f37 = f4/f35
display "mall_over_home = " %20.6f f37
* f38 = office_over_home; expected 21.340883936742454
scalar f38 = f8/f35
display "office_over_home = " %20.6f f38
