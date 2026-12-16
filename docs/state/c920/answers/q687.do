* Reprint the figures of question q687 of chain 920 from q687.csv (Stata; not run here).
* At what price do Texas's batteries offer their power a day ahead in winter, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q687.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = offer_mwh_winter; expected 16964818.3
quietly summarize value if role == "winter_energy_offer_mwh"
scalar f1 = r(sum)
display "offer_mwh_winter = " %20.6f f1
* f2 = sold_mwh_winter; expected 499989.19999999995
quietly summarize value if role == "winter_energy_sold_mwh"
scalar f2 = r(sum)
display "sold_mwh_winter = " %20.6f f2
* f3 = days_winter; expected 85.0
quietly summarize value if role == "winter_days_held"
scalar f3 = r(sum)
display "days_winter = " %20.6f f3
* f4 = o_le_0_winter; expected 56316.801
quietly summarize value if role == "winter_energy_offer_mwh_le_0"
scalar f4 = r(sum)
display "o_le_0_winter = " %20.6f f4
* f5 = share_le_0_winter; expected 0.003319622998850509
scalar f5 = f4/f1
display "share_le_0_winter = " %20.6f f5
* f6 = o_le_25_winter; expected 394108.0012
quietly summarize value if role == "winter_energy_offer_mwh_le_25"
scalar f6 = r(sum)
display "o_le_25_winter = " %20.6f f6
* f7 = share_le_25_winter; expected 0.023230900221312713
scalar f7 = f6/f1
display "share_le_25_winter = " %20.6f f7
* f8 = o_le_50_winter; expected 848889.5658
quietly summarize value if role == "winter_energy_offer_mwh_le_50"
scalar f8 = r(sum)
display "o_le_50_winter = " %20.6f f8
* f9 = share_le_50_winter; expected 0.0500382350573127
scalar f9 = f8/f1
display "share_le_50_winter = " %20.6f f9
* f10 = o_le_100_winter; expected 1225936.821
quietly summarize value if role == "winter_energy_offer_mwh_le_100"
scalar f10 = r(sum)
display "o_le_100_winter = " %20.6f f10
* f11 = share_le_100_winter; expected 0.07226348077067232
scalar f11 = f10/f1
display "share_le_100_winter = " %20.6f f11
* f12 = o_le_250_winter; expected 1430731.2149
quietly summarize value if role == "winter_energy_offer_mwh_le_250"
scalar f12 = r(sum)
display "o_le_250_winter = " %20.6f f12
* f13 = share_le_250_winter; expected 0.08433519237279423
scalar f13 = f12/f1
display "share_le_250_winter = " %20.6f f13
* f14 = o_le_1000_winter; expected 1885811.514
quietly summarize value if role == "winter_energy_offer_mwh_le_1000"
scalar f14 = r(sum)
display "o_le_1000_winter = " %20.6f f14
* f15 = share_le_1000_winter; expected 0.11116013626859769
scalar f15 = f14/f1
display "share_le_1000_winter = " %20.6f f15
* f16 = offer_mwh_summer; expected 21546280.0
quietly summarize value if role == "summer_energy_offer_mwh"
scalar f16 = r(sum)
display "offer_mwh_summer = " %20.6f f16
* f17 = sold_mwh_summer; expected 849005.7
quietly summarize value if role == "summer_energy_sold_mwh"
scalar f17 = r(sum)
display "sold_mwh_summer = " %20.6f f17
* f18 = days_summer; expected 92.0
quietly summarize value if role == "summer_days_held"
scalar f18 = r(sum)
display "days_summer = " %20.6f f18
* f19 = o_le_0_summer; expected 64557.0117
quietly summarize value if role == "summer_energy_offer_mwh_le_0"
scalar f19 = r(sum)
display "o_le_0_summer = " %20.6f f19
* f20 = share_le_0_summer; expected 0.002996202207527239
scalar f20 = f19/f16
display "share_le_0_summer = " %20.6f f20
* f21 = o_le_25_summer; expected 497720.56889999995
quietly summarize value if role == "summer_energy_offer_mwh_le_25"
scalar f21 = r(sum)
display "o_le_25_summer = " %20.6f f21
* f22 = share_le_25_summer; expected 0.023100069659356508
scalar f22 = f21/f16
display "share_le_25_summer = " %20.6f f22
* f23 = o_le_50_summer; expected 1178694.137
quietly summarize value if role == "summer_energy_offer_mwh_le_50"
scalar f23 = r(sum)
display "o_le_50_summer = " %20.6f f23
* f24 = share_le_50_summer; expected 0.054705226934765545
scalar f24 = f23/f16
display "share_le_50_summer = " %20.6f f24
* f25 = o_le_100_summer; expected 1771502.6289
quietly summarize value if role == "summer_energy_offer_mwh_le_100"
scalar f25 = r(sum)
display "o_le_100_summer = " %20.6f f25
* f26 = share_le_100_summer; expected 0.08221849102954198
scalar f26 = f25/f16
display "share_le_100_summer = " %20.6f f26
* f27 = o_le_250_summer; expected 2078454.8212000001
quietly summarize value if role == "summer_energy_offer_mwh_le_250"
scalar f27 = r(sum)
display "o_le_250_summer = " %20.6f f27
* f28 = share_le_250_summer; expected 0.096464671451406
scalar f28 = f27/f16
display "share_le_250_summer = " %20.6f f28
* f29 = o_le_1000_summer; expected 2516707.3215
quietly summarize value if role == "summer_energy_offer_mwh_le_1000"
scalar f29 = r(sum)
display "o_le_1000_summer = " %20.6f f29
* f30 = share_le_1000_summer; expected 0.1168047255257056
scalar f30 = f29/f16
display "share_le_1000_summer = " %20.6f f30
