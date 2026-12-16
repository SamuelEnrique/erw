* Reprint the figures of question q710 of chain 920 from q710.csv (Stata; not run here).
* At what price do Texas's batteries offer their power in real time, against a day ahead, in winter?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q710.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dam_days_feb; expected 28.0
quietly summarize value if role == "da_energy_offer_mwh"
scalar f1 = r(N)
display "dam_days_feb = " %20.6f f1
* f2 = da_all; expected 5329781.5
quietly summarize value if role == "da_energy_offer_mwh"
scalar f2 = r(sum)
display "da_all = " %20.6f f2
* f3 = rt_share_le_0_feb; expected 0.4713
quietly summarize value if role == "rt_offered_sell_le_0_share_pct"
assert r(N) == 1
scalar f3 = r(mean)
display "rt_share_le_0_feb = " %20.6f f3
* f4 = da_le_0; expected 27055.7889
quietly summarize value if role == "da_energy_offer_mwh_le_0"
scalar f4 = r(sum)
display "da_le_0 = " %20.6f f4
* f5 = dam_share_le_0_feb; expected 0.5076341103289131
scalar f5 = f4/f2*100
display "dam_share_le_0_feb = " %20.6f f5
* f6 = rt_share_le_25_feb; expected 8.2823
quietly summarize value if role == "rt_offered_sell_le_25_share_pct"
assert r(N) == 1
scalar f6 = r(mean)
display "rt_share_le_25_feb = " %20.6f f6
* f7 = da_le_25; expected 187480.6977
quietly summarize value if role == "da_energy_offer_mwh_le_25"
scalar f7 = r(sum)
display "da_le_25 = " %20.6f f7
* f8 = dam_share_le_25_feb; expected 3.517605697344253
scalar f8 = f7/f2*100
display "dam_share_le_25_feb = " %20.6f f8
* f9 = rt_share_le_50_feb; expected 27.0733
quietly summarize value if role == "rt_offered_sell_le_50_share_pct"
assert r(N) == 1
scalar f9 = r(mean)
display "rt_share_le_50_feb = " %20.6f f9
* f10 = da_le_50; expected 375319.4224
quietly summarize value if role == "da_energy_offer_mwh_le_50"
scalar f10 = r(sum)
display "da_le_50 = " %20.6f f10
* f11 = dam_share_le_50_feb; expected 7.041928874570186
scalar f11 = f10/f2*100
display "dam_share_le_50_feb = " %20.6f f11
* f12 = rt_share_le_100_feb; expected 40.7167
quietly summarize value if role == "rt_offered_sell_le_100_share_pct"
assert r(N) == 1
scalar f12 = r(mean)
display "rt_share_le_100_feb = " %20.6f f12
* f13 = da_le_100; expected 464268.9465
quietly summarize value if role == "da_energy_offer_mwh_le_100"
scalar f13 = r(sum)
display "da_le_100 = " %20.6f f13
* f14 = dam_share_le_100_feb; expected 8.710843896696328
scalar f14 = f13/f2*100
display "dam_share_le_100_feb = " %20.6f f14
* f15 = rt_share_le_250_feb; expected 48.165
quietly summarize value if role == "rt_offered_sell_le_250_share_pct"
assert r(N) == 1
scalar f15 = r(mean)
display "rt_share_le_250_feb = " %20.6f f15
* f16 = da_le_250; expected 519293.8699
quietly summarize value if role == "da_energy_offer_mwh_le_250"
scalar f16 = r(sum)
display "da_le_250 = " %20.6f f16
* f17 = dam_share_le_250_feb; expected 9.743248759822517
scalar f17 = f16/f2*100
display "dam_share_le_250_feb = " %20.6f f17
* f18 = rt_share_le_1000_feb; expected 52.172
quietly summarize value if role == "rt_offered_sell_le_1000_share_pct"
assert r(N) == 1
scalar f18 = r(mean)
display "rt_share_le_1000_feb = " %20.6f f18
* f19 = da_le_1000; expected 672019.7566
quietly summarize value if role == "da_energy_offer_mwh_le_1000"
scalar f19 = r(sum)
display "da_le_1000 = " %20.6f f19
* f20 = dam_share_le_1000_feb; expected 12.608767481368607
scalar f20 = f19/f2*100
display "dam_share_le_1000_feb = " %20.6f f20
