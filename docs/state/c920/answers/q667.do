* Reprint the figures of question q667 of chain 920 from q667.csv (Stata; not run here).
* Which part of Texas paid the most for its power in 2026, and by how much more than Houston?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q667.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = spp_dam_LZ_AEN_2025; expected 37.3900746628131
quietly summarize value if role == "spp_dam_LZ_AEN_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "spp_dam_LZ_AEN_2025 = " %20.6f f1
* f2 = spp_dam_LZ_CPS_2025; expected 37.428388728323704
quietly summarize value if role == "spp_dam_LZ_CPS_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "spp_dam_LZ_CPS_2025 = " %20.6f f2
* f3 = spp_dam_LZ_HOUSTON_2025; expected 35.061448699421966
quietly summarize value if role == "spp_dam_LZ_HOUSTON_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "spp_dam_LZ_HOUSTON_2025 = " %20.6f f3
* f4 = spp_rtm_LZ_HOUSTON_2025; expected 33.65715528660886
quietly summarize value if role == "spp_rtm_LZ_HOUSTON_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "spp_rtm_LZ_HOUSTON_2025 = " %20.6f f4
* f5 = spp_dam_LZ_LCRA_2025; expected 38.6850228805395
quietly summarize value if role == "spp_dam_LZ_LCRA_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "spp_dam_LZ_LCRA_2025 = " %20.6f f5
* f6 = spp_dam_LZ_NORTH_2025; expected 33.73376083815029
quietly summarize value if role == "spp_dam_LZ_NORTH_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "spp_dam_LZ_NORTH_2025 = " %20.6f f6
* f7 = spp_rtm_LZ_NORTH_2025; expected 32.885282092967245
quietly summarize value if role == "spp_rtm_LZ_NORTH_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "spp_rtm_LZ_NORTH_2025 = " %20.6f f7
* f8 = spp_dam_LZ_RAYBN_2025; expected 33.9639619460501
quietly summarize value if role == "spp_dam_LZ_RAYBN_2025"
assert r(N) == 1
scalar f8 = r(mean)
display "spp_dam_LZ_RAYBN_2025 = " %20.6f f8
* f9 = spp_dam_LZ_SOUTH_2025; expected 33.66911247591522
quietly summarize value if role == "spp_dam_LZ_SOUTH_2025"
assert r(N) == 1
scalar f9 = r(mean)
display "spp_dam_LZ_SOUTH_2025 = " %20.6f f9
* f10 = spp_rtm_LZ_SOUTH_2025; expected 33.774356635356455
quietly summarize value if role == "spp_rtm_LZ_SOUTH_2025"
assert r(N) == 1
scalar f10 = r(mean)
display "spp_rtm_LZ_SOUTH_2025 = " %20.6f f10
* f11 = spp_dam_LZ_WEST_2025; expected 43.126150048169556
quietly summarize value if role == "spp_dam_LZ_WEST_2025"
assert r(N) == 1
scalar f11 = r(mean)
display "spp_dam_LZ_WEST_2025 = " %20.6f f11
* f12 = spp_rtm_LZ_WEST_2025; expected 42.15647850433526
quietly summarize value if role == "spp_rtm_LZ_WEST_2025"
assert r(N) == 1
scalar f12 = r(mean)
display "spp_rtm_LZ_WEST_2025 = " %20.6f f12
* f13 = spp_dam_LZ_AEN_2026; expected 38.27481334296724
quietly summarize value if role == "spp_dam_LZ_AEN_2026"
assert r(N) == 1
scalar f13 = r(mean)
display "spp_dam_LZ_AEN_2026 = " %20.6f f13
* f14 = spp_dam_LZ_CPS_2026; expected 37.918464595375724
quietly summarize value if role == "spp_dam_LZ_CPS_2026"
assert r(N) == 1
scalar f14 = r(mean)
display "spp_dam_LZ_CPS_2026 = " %20.6f f14
* f15 = spp_dam_LZ_HOUSTON_2026; expected 36.03931117533719
quietly summarize value if role == "spp_dam_LZ_HOUSTON_2026"
assert r(N) == 1
scalar f15 = r(mean)
display "spp_dam_LZ_HOUSTON_2026 = " %20.6f f15
* f16 = spp_rtm_LZ_HOUSTON_2026; expected 34.15286277697495
quietly summarize value if role == "spp_rtm_LZ_HOUSTON_2026"
assert r(N) == 1
scalar f16 = r(mean)
display "spp_rtm_LZ_HOUSTON_2026 = " %20.6f f16
* f17 = spp_dam_LZ_LCRA_2026; expected 37.92198458574181
quietly summarize value if role == "spp_dam_LZ_LCRA_2026"
assert r(N) == 1
scalar f17 = r(mean)
display "spp_dam_LZ_LCRA_2026 = " %20.6f f17
* f18 = spp_dam_LZ_NORTH_2026; expected 35.295651493256265
quietly summarize value if role == "spp_dam_LZ_NORTH_2026"
assert r(N) == 1
scalar f18 = r(mean)
display "spp_dam_LZ_NORTH_2026 = " %20.6f f18
* f19 = spp_rtm_LZ_NORTH_2026; expected 33.43581737716763
quietly summarize value if role == "spp_rtm_LZ_NORTH_2026"
assert r(N) == 1
scalar f19 = r(mean)
display "spp_rtm_LZ_NORTH_2026 = " %20.6f f19
* f20 = spp_dam_LZ_RAYBN_2026; expected 35.50173289980732
quietly summarize value if role == "spp_dam_LZ_RAYBN_2026"
assert r(N) == 1
scalar f20 = r(mean)
display "spp_dam_LZ_RAYBN_2026 = " %20.6f f20
* f21 = spp_dam_LZ_SOUTH_2026; expected 34.55437981695569
quietly summarize value if role == "spp_dam_LZ_SOUTH_2026"
assert r(N) == 1
scalar f21 = r(mean)
display "spp_dam_LZ_SOUTH_2026 = " %20.6f f21
* f22 = spp_rtm_LZ_SOUTH_2026; expected 33.64924042630057
quietly summarize value if role == "spp_rtm_LZ_SOUTH_2026"
assert r(N) == 1
scalar f22 = r(mean)
display "spp_rtm_LZ_SOUTH_2026 = " %20.6f f22
* f23 = spp_dam_LZ_WEST_2026; expected 36.43564065510597
quietly summarize value if role == "spp_dam_LZ_WEST_2026"
assert r(N) == 1
scalar f23 = r(mean)
display "spp_dam_LZ_WEST_2026 = " %20.6f f23
* f24 = spp_rtm_LZ_WEST_2026; expected 34.141297567437384
quietly summarize value if role == "spp_rtm_LZ_WEST_2026"
assert r(N) == 1
scalar f24 = r(mean)
display "spp_rtm_LZ_WEST_2026 = " %20.6f f24
