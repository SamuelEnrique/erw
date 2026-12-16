* Reprint the figures of question q402 of chain 920 from q402.csv (Stata; not run here).
* How does Alaska make its electricity in the darkest month of the year, against midsummer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q402.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_total_06; expected 432641.122
quietly summarize value if role == "all06"
scalar f1 = r(sum)
display "mwh_total_06 = " %20.6f f1
* f2 = mwh_natural_gas_06; expected 149537.419
quietly summarize value if role == "natural_gas06"
scalar f2 = r(sum)
display "mwh_natural_gas_06 = " %20.6f f2
* f3 = share_natural_gas_06; expected 34.56384781657441
scalar f3 = f2/f1*100
display "share_natural_gas_06 = " %20.6f f3
* f4 = mwh_hydro_06; expected 159996.767
quietly summarize value if role == "hydro06"
scalar f4 = r(sum)
display "mwh_hydro_06 = " %20.6f f4
* f5 = share_hydro_06; expected 36.98140534130734
scalar f5 = f4/f1*100
display "share_hydro_06 = " %20.6f f5
* f6 = mwh_oil_06; expected 56630.783
quietly summarize value if role == "oil06"
scalar f6 = r(sum)
display "mwh_oil_06 = " %20.6f f6
* f7 = share_oil_06; expected 13.089551621493808
scalar f7 = f6/f1*100
display "share_oil_06 = " %20.6f f7
* f8 = mwh_coal_06; expected 53126.123
quietly summarize value if role == "coal06"
scalar f8 = r(sum)
display "mwh_coal_06 = " %20.6f f8
* f9 = share_coal_06; expected 12.279489927913048
scalar f9 = f8/f1*100
display "share_coal_06 = " %20.6f f9
* f10 = mwh_wind_06; expected 10889.381
quietly summarize value if role == "wind06"
scalar f10 = r(sum)
display "mwh_wind_06 = " %20.6f f10
* f11 = share_wind_06; expected 2.51695468744647
scalar f11 = f10/f1*100
display "share_wind_06 = " %20.6f f11
* f12 = mwh_total_12; expected 557744.742
quietly summarize value if role == "all12"
scalar f12 = r(sum)
display "mwh_total_12 = " %20.6f f12
* f13 = mwh_natural_gas_12; expected 224084.185
quietly summarize value if role == "natural_gas12"
scalar f13 = r(sum)
display "mwh_natural_gas_12 = " %20.6f f13
* f14 = share_natural_gas_12; expected 40.17683505118548
scalar f14 = f13/f12*100
display "share_natural_gas_12 = " %20.6f f14
* f15 = mwh_hydro_12; expected 169725.452
quietly summarize value if role == "hydro12"
scalar f15 = r(sum)
display "mwh_hydro_12 = " %20.6f f15
* f16 = share_hydro_12; expected 30.430668228513753
scalar f16 = f15/f12*100
display "share_hydro_12 = " %20.6f f16
* f17 = mwh_oil_12; expected 84235.30099999999
quietly summarize value if role == "oil12"
scalar f17 = r(sum)
display "mwh_oil_12 = " %20.6f f17
* f18 = share_oil_12; expected 15.102840897781157
scalar f18 = f17/f12*100
display "share_oil_12 = " %20.6f f18
* f19 = mwh_coal_12; expected 61916.165
quietly summarize value if role == "coal12"
scalar f19 = r(sum)
display "mwh_coal_12 = " %20.6f f19
* f20 = share_coal_12; expected 11.10116516347186
scalar f20 = f19/f12*100
display "share_coal_12 = " %20.6f f20
* f21 = mwh_wind_12; expected 14880.101999999999
quietly summarize value if role == "wind12"
scalar f21 = r(sum)
display "mwh_wind_12 = " %20.6f f21
* f22 = share_wind_12; expected 2.667905383857478
scalar f22 = f21/f12*100
display "share_wind_12 = " %20.6f f22
* f23 = december_over_june; expected 28.91625729465448
scalar f23 = (f12/f1-1)*100
display "december_over_june = " %20.6f f23
