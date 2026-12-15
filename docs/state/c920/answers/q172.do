* Reprint the figures of question q172 of chain 920 from q172.csv (Stata; not run here).
* What share of the country's power plant capacity is more than 50 years old?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q172.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all; expected 1428056.9
quietly summarize value if role == "all"
scalar f1 = r(sum)
display "all = " %20.6f f1
* f2 = old; expected 289287.7
quietly summarize value if role == "old"
scalar f2 = r(sum)
display "old = " %20.6f f2
* f3 = old_share; expected 20.25743512040732
scalar f3 = f2/f1*100
display "old_share = " %20.6f f3
* f4 = old_Natural Gas Fired Combined Cycle; expected 8442.0
quietly summarize value if role == "old_Natural Gas Fired Combined Cycle"
assert r(N) == 1
scalar f4 = r(mean)
display "old_Natural Gas Fired Combined Cycle = " %20.6f f4
* f5 = all_Natural Gas Fired Combined Cycle; expected 330169.3
quietly summarize value if role == "all_Natural Gas Fired Combined Cycle"
assert r(N) == 1
scalar f5 = r(mean)
display "all_Natural Gas Fired Combined Cycle = " %20.6f f5
* f6 = sh_Natural Gas Fired Combined Cycle; expected 2.556870066356866
scalar f6 = f4/f5*100
display "sh_Natural Gas Fired Combined Cycle = " %20.6f f6
* f7 = old_Conventional Steam Coal; expected 71342.0
quietly summarize value if role == "old_Conventional Steam Coal"
assert r(N) == 1
scalar f7 = r(mean)
display "old_Conventional Steam Coal = " %20.6f f7
* f8 = all_Conventional Steam Coal; expected 181826.5
quietly summarize value if role == "all_Conventional Steam Coal"
assert r(N) == 1
scalar f8 = r(mean)
display "all_Conventional Steam Coal = " %20.6f f8
* f9 = sh_Conventional Steam Coal; expected 39.236304939049035
scalar f9 = f7/f8*100
display "sh_Conventional Steam Coal = " %20.6f f9
* f10 = old_Natural Gas Fired Combustion Turbine; expected 10135.6
quietly summarize value if role == "old_Natural Gas Fired Combustion Turbine"
assert r(N) == 1
scalar f10 = r(mean)
display "old_Natural Gas Fired Combustion Turbine = " %20.6f f10
* f11 = all_Natural Gas Fired Combustion Turbine; expected 161833.90000000002
quietly summarize value if role == "all_Natural Gas Fired Combustion Turbine"
assert r(N) == 1
scalar f11 = r(mean)
display "all_Natural Gas Fired Combustion Turbine = " %20.6f f11
* f12 = sh_Natural Gas Fired Combustion Turbine; expected 6.2629646816890645
scalar f12 = f10/f11*100
display "sh_Natural Gas Fired Combustion Turbine = " %20.6f f12
* f13 = old_Nuclear; expected 32061.6
quietly summarize value if role == "old_Nuclear"
assert r(N) == 1
scalar f13 = r(mean)
display "old_Nuclear = " %20.6f f13
* f14 = all_Nuclear; expected 103698.4
quietly summarize value if role == "all_Nuclear"
assert r(N) == 1
scalar f14 = r(mean)
display "all_Nuclear = " %20.6f f14
* f15 = sh_Nuclear; expected 30.918124098346745
scalar f15 = f13/f14*100
display "sh_Nuclear = " %20.6f f15
* f16 = old_Natural Gas Steam Turbine; expected 68238.8
quietly summarize value if role == "old_Natural Gas Steam Turbine"
assert r(N) == 1
scalar f16 = r(mean)
display "old_Natural Gas Steam Turbine = " %20.6f f16
* f17 = all_Natural Gas Steam Turbine; expected 83397.0
quietly summarize value if role == "all_Natural Gas Steam Turbine"
assert r(N) == 1
scalar f17 = r(mean)
display "all_Natural Gas Steam Turbine = " %20.6f f17
* f18 = sh_Natural Gas Steam Turbine; expected 81.8240464285286
scalar f18 = f16/f17*100
display "sh_Natural Gas Steam Turbine = " %20.6f f18
* f19 = old_Conventional Hydroelectric; expected 63924.0
quietly summarize value if role == "old_Conventional Hydroelectric"
assert r(N) == 1
scalar f19 = r(mean)
display "old_Conventional Hydroelectric = " %20.6f f19
* f20 = all_Conventional Hydroelectric; expected 80158.4
quietly summarize value if role == "all_Conventional Hydroelectric"
assert r(N) == 1
scalar f20 = r(mean)
display "all_Conventional Hydroelectric = " %20.6f f20
* f21 = sh_Conventional Hydroelectric; expected 79.74710074053375
scalar f21 = f19/f20*100
display "sh_Conventional Hydroelectric = " %20.6f f21
* f22 = old_Petroleum Liquids; expected 19750.0
quietly summarize value if role == "old_Petroleum Liquids"
assert r(N) == 1
scalar f22 = r(mean)
display "old_Petroleum Liquids = " %20.6f f22
* f23 = all_Petroleum Liquids; expected 34576.2
quietly summarize value if role == "all_Petroleum Liquids"
assert r(N) == 1
scalar f23 = r(mean)
display "all_Petroleum Liquids = " %20.6f f23
* f24 = sh_Petroleum Liquids; expected 57.120215639659655
scalar f24 = f22/f23*100
display "sh_Petroleum Liquids = " %20.6f f24
* f25 = old_Hydroelectric Pumped Storage; expected 10919.2
quietly summarize value if role == "old_Hydroelectric Pumped Storage"
assert r(N) == 1
scalar f25 = r(mean)
display "old_Hydroelectric Pumped Storage = " %20.6f f25
* f26 = all_Hydroelectric Pumped Storage; expected 22224.1
quietly summarize value if role == "all_Hydroelectric Pumped Storage"
assert r(N) == 1
scalar f26 = r(mean)
display "all_Hydroelectric Pumped Storage = " %20.6f f26
* f27 = sh_Hydroelectric Pumped Storage; expected 49.13224832501654
scalar f27 = f25/f26*100
display "sh_Hydroelectric Pumped Storage = " %20.6f f27
* f28 = old_Wood/Wood Waste Biomass; expected 1930.3
quietly summarize value if role == "old_Wood/Wood Waste Biomass"
assert r(N) == 1
scalar f28 = r(mean)
display "old_Wood/Wood Waste Biomass = " %20.6f f28
* f29 = all_Wood/Wood Waste Biomass; expected 8006.1
quietly summarize value if role == "all_Wood/Wood Waste Biomass"
assert r(N) == 1
scalar f29 = r(mean)
display "all_Wood/Wood Waste Biomass = " %20.6f f29
* f30 = sh_Wood/Wood Waste Biomass; expected 24.11036584604239
scalar f30 = f28/f29*100
display "sh_Wood/Wood Waste Biomass = " %20.6f f30
* f31 = old_Natural Gas Internal Combustion Engine; expected 657.3000000000001
quietly summarize value if role == "old_Natural Gas Internal Combustion Engine"
assert r(N) == 1
scalar f31 = r(mean)
display "old_Natural Gas Internal Combustion Engine = " %20.6f f31
* f32 = all_Natural Gas Internal Combustion Engine; expected 7651.9
quietly summarize value if role == "all_Natural Gas Internal Combustion Engine"
assert r(N) == 1
scalar f32 = r(mean)
display "all_Natural Gas Internal Combustion Engine = " %20.6f f32
* f33 = sh_Natural Gas Internal Combustion Engine; expected 8.590023392882815
scalar f33 = f31/f32*100
display "sh_Natural Gas Internal Combustion Engine = " %20.6f f33
* f34 = old_Geothermal; expected 356.4
quietly summarize value if role == "old_Geothermal"
assert r(N) == 1
scalar f34 = r(mean)
display "old_Geothermal = " %20.6f f34
* f35 = all_Geothermal; expected 4092.2
quietly summarize value if role == "all_Geothermal"
assert r(N) == 1
scalar f35 = r(mean)
display "all_Geothermal = " %20.6f f35
* f36 = sh_Geothermal; expected 8.70925174722643
scalar f36 = f34/f35*100
display "sh_Geothermal = " %20.6f f36
* f37 = old_Municipal Solid Waste; expected 78.4
quietly summarize value if role == "old_Municipal Solid Waste"
assert r(N) == 1
scalar f37 = r(mean)
display "old_Municipal Solid Waste = " %20.6f f37
* f38 = all_Municipal Solid Waste; expected 2264.8
quietly summarize value if role == "all_Municipal Solid Waste"
assert r(N) == 1
scalar f38 = r(mean)
display "all_Municipal Solid Waste = " %20.6f f38
* f39 = sh_Municipal Solid Waste; expected 3.461674320028259
scalar f39 = f37/f38*100
display "sh_Municipal Solid Waste = " %20.6f f39
* f40 = old_Other Gases; expected 715.0999999999999
quietly summarize value if role == "old_Other Gases"
assert r(N) == 1
scalar f40 = r(mean)
display "old_Other Gases = " %20.6f f40
* f41 = all_Other Gases; expected 1946.1000000000001
quietly summarize value if role == "all_Other Gases"
assert r(N) == 1
scalar f41 = r(mean)
display "all_Other Gases = " %20.6f f41
* f42 = sh_Other Gases; expected 36.74528544268023
scalar f42 = f40/f41*100
display "sh_Other Gases = " %20.6f f42
* f43 = old_All Other; expected 306.3
quietly summarize value if role == "old_All Other"
assert r(N) == 1
scalar f43 = r(mean)
display "old_All Other = " %20.6f f43
* f44 = all_All Other; expected 1650.0
quietly summarize value if role == "all_All Other"
assert r(N) == 1
scalar f44 = r(mean)
display "all_All Other = " %20.6f f44
* f45 = sh_All Other; expected 18.563636363636366
scalar f45 = f43/f44*100
display "sh_All Other = " %20.6f f45
* f46 = old_Landfill Gas; expected 10.5
quietly summarize value if role == "old_Landfill Gas"
assert r(N) == 1
scalar f46 = r(mean)
display "old_Landfill Gas = " %20.6f f46
* f47 = all_Landfill Gas; expected 1568.9
quietly summarize value if role == "all_Landfill Gas"
assert r(N) == 1
scalar f47 = r(mean)
display "all_Landfill Gas = " %20.6f f47
* f48 = sh_Landfill Gas; expected 0.6692587162980432
scalar f48 = f46/f47*100
display "sh_Landfill Gas = " %20.6f f48
* f49 = old_Petroleum Coke; expected 420.2
quietly summarize value if role == "old_Petroleum Coke"
assert r(N) == 1
scalar f49 = r(mean)
display "old_Petroleum Coke = " %20.6f f49
* f50 = all_Petroleum Coke; expected 1490.9
quietly summarize value if role == "all_Petroleum Coke"
assert r(N) == 1
scalar f50 = r(mean)
display "all_Petroleum Coke = " %20.6f f50
* f51 = sh_Petroleum Coke; expected 28.184318197062176
scalar f51 = f49/f50*100
display "sh_Petroleum Coke = " %20.6f f51
