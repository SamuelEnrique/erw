* Reprint the figures of question q40 of chain 920 from q40.csv (Stata; not run here).
* Which source of power grew most this year, measured by electricity made?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q40.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = 2024_coal; expected 497541616.26
quietly summarize value if role == "2024_coal"
scalar f1 = r(sum)
display "2024_coal = " %20.6f f1
* f2 = 2024_hydro; expected 191287279.26
quietly summarize value if role == "2024_hydro"
scalar f2 = r(sum)
display "2024_hydro = " %20.6f f2
* f3 = 2024_natural_gas; expected 1437874848.95
quietly summarize value if role == "2024_natural_gas"
scalar f3 = r(sum)
display "2024_natural_gas = " %20.6f f3
* f4 = 2024_nuclear; expected 589987812.0
quietly summarize value if role == "2024_nuclear"
scalar f4 = r(sum)
display "2024_nuclear = " %20.6f f4
* f5 = 2024_oil_and_other; expected 21493872.57
quietly summarize value if role == "2024_oil_and_other"
scalar f5 = r(sum)
display "2024_oil_and_other = " %20.6f f5
* f6 = 2024_other_renewables; expected 46609607.87
quietly summarize value if role == "2024_other_renewables"
scalar f6 = r(sum)
display "2024_other_renewables = " %20.6f f6
* f7 = 2024_solar; expected 173563914.78
quietly summarize value if role == "2024_solar"
scalar f7 = r(sum)
display "2024_solar = " %20.6f f7
* f8 = 2024_wind; expected 332652304.7
quietly summarize value if role == "2024_wind"
scalar f8 = r(sum)
display "2024_wind = " %20.6f f8
* f9 = 2024_total; expected 3291011256.39
quietly summarize value if role == "2024_total"
scalar f9 = r(sum)
display "2024_total = " %20.6f f9
* f10 = 2025_coal; expected 560330386.3199999
quietly summarize value if role == "2025_coal"
scalar f10 = r(sum)
display "2025_coal = " %20.6f f10
* f11 = 2025_hydro; expected 188615185.4
quietly summarize value if role == "2025_hydro"
scalar f11 = r(sum)
display "2025_hydro = " %20.6f f11
* f12 = 2025_natural_gas; expected 1387447131.5900002
quietly summarize value if role == "2025_natural_gas"
scalar f12 = r(sum)
display "2025_natural_gas = " %20.6f f12
* f13 = 2025_nuclear; expected 589437167.0
quietly summarize value if role == "2025_nuclear"
scalar f13 = r(sum)
display "2025_nuclear = " %20.6f f13
* f14 = 2025_oil_and_other; expected 22701388.439999998
quietly summarize value if role == "2025_oil_and_other"
scalar f14 = r(sum)
display "2025_oil_and_other = " %20.6f f14
* f15 = 2025_other_renewables; expected 45609613.63
quietly summarize value if role == "2025_other_renewables"
scalar f15 = r(sum)
display "2025_other_renewables = " %20.6f f15
* f16 = 2025_solar; expected 241315773.67
quietly summarize value if role == "2025_solar"
scalar f16 = r(sum)
display "2025_solar = " %20.6f f16
* f17 = 2025_wind; expected 335423644.5
quietly summarize value if role == "2025_wind"
scalar f17 = r(sum)
display "2025_wind = " %20.6f f17
* f18 = 2025_total; expected 3370880290.55
quietly summarize value if role == "2025_total"
scalar f18 = r(sum)
display "2025_total = " %20.6f f18
* f19 = 2026_coal; expected 522893728.67
quietly summarize value if role == "2026_coal"
scalar f19 = r(sum)
display "2026_coal = " %20.6f f19
* f20 = 2026_hydro; expected 196414790.6
quietly summarize value if role == "2026_hydro"
scalar f20 = r(sum)
display "2026_hydro = " %20.6f f20
* f21 = 2026_natural_gas; expected 1428130927.08
quietly summarize value if role == "2026_natural_gas"
scalar f21 = r(sum)
display "2026_natural_gas = " %20.6f f21
* f22 = 2026_nuclear; expected 595750466.0
quietly summarize value if role == "2026_nuclear"
scalar f22 = r(sum)
display "2026_nuclear = " %20.6f f22
* f23 = 2026_oil_and_other; expected 23705534.55
quietly summarize value if role == "2026_oil_and_other"
scalar f23 = r(sum)
display "2026_oil_and_other = " %20.6f f23
* f24 = 2026_other_renewables; expected 45735929.64
quietly summarize value if role == "2026_other_renewables"
scalar f24 = r(sum)
display "2026_other_renewables = " %20.6f f24
* f25 = 2026_solar; expected 288377155.65999997
quietly summarize value if role == "2026_solar"
scalar f25 = r(sum)
display "2026_solar = " %20.6f f25
* f26 = 2026_wind; expected 367014437.03
quietly summarize value if role == "2026_wind"
scalar f26 = r(sum)
display "2026_wind = " %20.6f f26
* f27 = 2026_total; expected 3468022969.23
quietly summarize value if role == "2026_total"
scalar f27 = r(sum)
display "2026_total = " %20.6f f27
* f28 = coal_added; expected -37436657.64999992
scalar f28 = f19-f10
display "coal_added = " %20.6f f28
* f29 = hydro_added; expected 7799605.199999988
scalar f29 = f20-f11
display "hydro_added = " %20.6f f29
* f30 = natural_gas_added; expected 40683795.48999977
scalar f30 = f21-f12
display "natural_gas_added = " %20.6f f30
* f31 = nuclear_added; expected 6313299.0
scalar f31 = f22-f13
display "nuclear_added = " %20.6f f31
* f32 = oil_and_other_added; expected 1004146.1100000031
scalar f32 = f23-f14
display "oil_and_other_added = " %20.6f f32
* f33 = other_renewables_added; expected 126316.00999999791
scalar f33 = f24-f15
display "other_renewables_added = " %20.6f f33
* f34 = solar_added; expected 47061381.98999998
scalar f34 = f25-f16
display "solar_added = " %20.6f f34
* f35 = wind_added; expected 31590792.52999997
scalar f35 = f26-f17
display "wind_added = " %20.6f f35
* f36 = coal_pct; expected -6.681175707044407
scalar f36 = (f19/f10-1)*100
display "coal_pct = " %20.6f f36
* f37 = hydro_pct; expected 4.135194726479319
scalar f37 = (f20/f11-1)*100
display "hydro_pct = " %20.6f f37
* f38 = natural_gas_pct; expected 2.9322771703291117
scalar f38 = (f21/f12-1)*100
display "natural_gas_pct = " %20.6f f38
* f39 = nuclear_pct; expected 1.07107243205109
scalar f39 = (f22/f13-1)*100
display "nuclear_pct = " %20.6f f39
* f40 = oil_and_other_pct; expected 4.42328059648851
scalar f40 = (f23/f14-1)*100
display "oil_and_other_pct = " %20.6f f40
* f41 = other_renewables_pct; expected 0.2769504057296146
scalar f41 = (f24/f15-1)*100
display "other_renewables_pct = " %20.6f f41
* f42 = solar_pct; expected 19.501991632903604
scalar f42 = (f25/f16-1)*100
display "solar_pct = " %20.6f f42
* f43 = wind_pct; expected 9.41817699735832
scalar f43 = (f26/f17-1)*100
display "wind_pct = " %20.6f f43
* f44 = 2025_coal_share; expected 16.62267235923039
scalar f44 = f10/f18*100
display "2025_coal_share = " %20.6f f44
* f45 = 2025_hydro_share; expected 5.59542817135239
scalar f45 = f11/f18*100
display "2025_hydro_share = " %20.6f f45
* f46 = 2025_natural_gas_share; expected 41.15978652459418
scalar f46 = f12/f18*100
display "2025_natural_gas_share = " %20.6f f46
* f47 = 2025_nuclear_share; expected 17.486149497875704
scalar f47 = f13/f18*100
display "2025_nuclear_share = " %20.6f f47
* f48 = 2025_oil_and_other_share; expected 0.6734557884966004
scalar f48 = f14/f18*100
display "2025_oil_and_other_share = " %20.6f f48
* f49 = 2025_other_renewables_share; expected 1.353047563209616
scalar f49 = f15/f18*100
display "2025_other_renewables_share = " %20.6f f49
* f50 = 2025_solar_share; expected 7.158835463439919
scalar f50 = f16/f18*100
display "2025_solar_share = " %20.6f f50
* f51 = 2025_wind_share; expected 9.950624631801194
scalar f51 = f17/f18*100
display "2025_wind_share = " %20.6f f51
* f52 = 2026_coal_share; expected 15.077573975413932
scalar f52 = f19/f27*100
display "2026_coal_share = " %20.6f f52
* f53 = 2026_hydro_share; expected 5.663595435863266
scalar f53 = f20/f27*100
display "2026_hydro_share = " %20.6f f53
* f54 = 2026_natural_gas_share; expected 41.17997313602238
scalar f54 = f21/f27*100
display "2026_natural_gas_share = " %20.6f f54
* f55 = 2026_nuclear_share; expected 17.178388704048107
scalar f55 = f22/f27*100
display "2026_nuclear_share = " %20.6f f55
* f56 = 2026_oil_and_other_share; expected 0.683546065303694
scalar f56 = f23/f27*100
display "2026_oil_and_other_share = " %20.6f f56
* f57 = 2026_other_renewables_share; expected 1.3187896979285196
scalar f57 = f24/f27*100
display "2026_other_renewables_share = " %20.6f f57
* f58 = 2026_solar_share; expected 8.315318503326635
scalar f58 = f25/f27*100
display "2026_solar_share = " %20.6f f58
* f59 = 2026_wind_share; expected 10.582814482093458
scalar f59 = f26/f27*100
display "2026_wind_share = " %20.6f f59
* f60 = total_pct; expected 2.881819296648769
scalar f60 = (f27/f18-1)*100
display "total_pct = " %20.6f f60
* f61 = coal_2025_vs_2024_pct; expected 12.619802647260059
scalar f61 = (f10/f1-1)*100
display "coal_2025_vs_2024_pct = " %20.6f f61
