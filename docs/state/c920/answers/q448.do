* Reprint the figures of question q448 of chain 920 from q448.csv (Stata; not run here).
* How much spare power does the Texas grid expect to have in the summers ahead, in its newest report against the one before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q448.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rm_summer_2026_peak_load; expected 18.28869653827623
quietly summarize value if role == "rm_summer_2026_peak_load"
assert r(N) == 1
scalar f1 = r(mean)
display "rm_summer_2026_peak_load = " %20.6f f1
* f2 = rm_summer_2026_peak_net_load; expected 20.932982562076024
quietly summarize value if role == "rm_summer_2026_peak_net_load"
assert r(N) == 1
scalar f2 = r(mean)
display "rm_summer_2026_peak_net_load = " %20.6f f2
* f3 = rm_summer_2027_peak_load; expected 11.428383413467309
quietly summarize value if role == "rm_summer_2027_peak_load"
assert r(N) == 1
scalar f3 = r(mean)
display "rm_summer_2027_peak_load = " %20.6f f3
* f4 = rm_summer_2027_peak_net_load; expected 10.514758022458572
quietly summarize value if role == "rm_summer_2027_peak_net_load"
assert r(N) == 1
scalar f4 = r(mean)
display "rm_summer_2027_peak_net_load = " %20.6f f4
* f5 = rm_summer_2028_peak_load; expected -1.3295260590007842
quietly summarize value if role == "rm_summer_2028_peak_load"
assert r(N) == 1
scalar f5 = r(mean)
display "rm_summer_2028_peak_load = " %20.6f f5
* f6 = rm_summer_2028_peak_net_load; expected -6.225586862941015
quietly summarize value if role == "rm_summer_2028_peak_net_load"
assert r(N) == 1
scalar f6 = r(mean)
display "rm_summer_2028_peak_net_load = " %20.6f f6
* f7 = rm_summer_2029_peak_load; expected -5.823226713455495
quietly summarize value if role == "rm_summer_2029_peak_load"
assert r(N) == 1
scalar f7 = r(mean)
display "rm_summer_2029_peak_load = " %20.6f f7
* f8 = rm_summer_2029_peak_net_load; expected -11.705036443778445
quietly summarize value if role == "rm_summer_2029_peak_net_load"
assert r(N) == 1
scalar f8 = r(mean)
display "rm_summer_2029_peak_net_load = " %20.6f f8
* f9 = rm_summer_2030_peak_load; expected -12.658104301401892
quietly summarize value if role == "rm_summer_2030_peak_load"
assert r(N) == 1
scalar f9 = r(mean)
display "rm_summer_2030_peak_load = " %20.6f f9
* f10 = rm_summer_2030_peak_net_load; expected -19.15174499732177
quietly summarize value if role == "rm_summer_2030_peak_net_load"
assert r(N) == 1
scalar f10 = r(mean)
display "rm_summer_2030_peak_net_load = " %20.6f f10
* f11 = rm_winter_2026_peak_load; expected 22.0994339366493
quietly summarize value if role == "rm_winter_2026_peak_load"
assert r(N) == 1
scalar f11 = r(mean)
display "rm_winter_2026_peak_load = " %20.6f f11
* f12 = rm_winter_2026_peak_net_load; expected 28.69580091868
quietly summarize value if role == "rm_winter_2026_peak_net_load"
assert r(N) == 1
scalar f12 = r(mean)
display "rm_winter_2026_peak_net_load = " %20.6f f12
* f13 = rm_winter_2027_peak_load; expected 4.3134377183519
quietly summarize value if role == "rm_winter_2027_peak_load"
assert r(N) == 1
scalar f13 = r(mean)
display "rm_winter_2027_peak_load = " %20.6f f13
* f14 = rm_winter_2027_peak_net_load; expected 8.712767937969684
quietly summarize value if role == "rm_winter_2027_peak_net_load"
assert r(N) == 1
scalar f14 = r(mean)
display "rm_winter_2027_peak_net_load = " %20.6f f14
* f15 = rm_winter_2028_peak_load; expected -8.254790235412997
quietly summarize value if role == "rm_winter_2028_peak_load"
assert r(N) == 1
scalar f15 = r(mean)
display "rm_winter_2028_peak_load = " %20.6f f15
* f16 = rm_winter_2028_peak_net_load; expected -4.836627391798331
quietly summarize value if role == "rm_winter_2028_peak_net_load"
assert r(N) == 1
scalar f16 = r(mean)
display "rm_winter_2028_peak_net_load = " %20.6f f16
* f17 = rm_winter_2029_peak_load; expected -17.27336735978266
quietly summarize value if role == "rm_winter_2029_peak_load"
assert r(N) == 1
scalar f17 = r(mean)
display "rm_winter_2029_peak_load = " %20.6f f17
* f18 = rm_winter_2029_peak_net_load; expected -14.36106480399796
quietly summarize value if role == "rm_winter_2029_peak_net_load"
assert r(N) == 1
scalar f18 = r(mean)
display "rm_winter_2029_peak_net_load = " %20.6f f18
* f19 = rm_winter_2030_peak_load; expected -21.390549012668902
quietly summarize value if role == "rm_winter_2030_peak_load"
assert r(N) == 1
scalar f19 = r(mean)
display "rm_winter_2030_peak_load = " %20.6f f19
* f20 = rm_winter_2030_peak_net_load; expected -18.63184869139708
quietly summarize value if role == "rm_winter_2030_peak_net_load"
assert r(N) == 1
scalar f20 = r(mean)
display "rm_winter_2030_peak_net_load = " %20.6f f20
* f21 = rm_spring_2026_peak_load; expected 17.933313859868612
quietly summarize value if role == "rm_spring_2026_peak_load"
assert r(N) == 1
scalar f21 = r(mean)
display "rm_spring_2026_peak_load = " %20.6f f21
* f22 = rm_spring_2026_peak_net_load; expected 46.92728184739655
quietly summarize value if role == "rm_spring_2026_peak_net_load"
assert r(N) == 1
scalar f22 = r(mean)
display "rm_spring_2026_peak_net_load = " %20.6f f22
* f23 = rm_spring_2027_peak_load; expected 7.1216481538000185
quietly summarize value if role == "rm_spring_2027_peak_load"
assert r(N) == 1
scalar f23 = r(mean)
display "rm_spring_2027_peak_load = " %20.6f f23
* f24 = rm_spring_2027_peak_net_load; expected 29.425559956632
quietly summarize value if role == "rm_spring_2027_peak_net_load"
assert r(N) == 1
scalar f24 = r(mean)
display "rm_spring_2027_peak_net_load = " %20.6f f24
* f25 = rm_spring_2028_peak_load; expected -4.941338038987773
quietly summarize value if role == "rm_spring_2028_peak_load"
assert r(N) == 1
scalar f25 = r(mean)
display "rm_spring_2028_peak_load = " %20.6f f25
* f26 = rm_spring_2028_peak_net_load; expected 10.92402352277992
quietly summarize value if role == "rm_spring_2028_peak_net_load"
assert r(N) == 1
scalar f26 = r(mean)
display "rm_spring_2028_peak_net_load = " %20.6f f26
* f27 = rm_spring_2029_peak_load; expected -15.78924424401374
quietly summarize value if role == "rm_spring_2029_peak_load"
assert r(N) == 1
scalar f27 = r(mean)
display "rm_spring_2029_peak_load = " %20.6f f27
* f28 = rm_spring_2029_peak_net_load; expected -4.244052028487611
quietly summarize value if role == "rm_spring_2029_peak_net_load"
assert r(N) == 1
scalar f28 = r(mean)
display "rm_spring_2029_peak_net_load = " %20.6f f28
* f29 = rm_spring_2030_peak_load; expected -22.801277667633
quietly summarize value if role == "rm_spring_2030_peak_load"
assert r(N) == 1
scalar f29 = r(mean)
display "rm_spring_2030_peak_load = " %20.6f f29
* f30 = rm_spring_2030_peak_net_load; expected -13.593192264951025
quietly summarize value if role == "rm_spring_2030_peak_net_load"
assert r(N) == 1
scalar f30 = r(mean)
display "rm_spring_2030_peak_net_load = " %20.6f f30
* f31 = rm_fall_2026_peak_load; expected 43.58462263385245
quietly summarize value if role == "rm_fall_2026_peak_load"
assert r(N) == 1
scalar f31 = r(mean)
display "rm_fall_2026_peak_load = " %20.6f f31
* f32 = rm_fall_2026_peak_net_load; expected 53.66539917825139
quietly summarize value if role == "rm_fall_2026_peak_net_load"
assert r(N) == 1
scalar f32 = r(mean)
display "rm_fall_2026_peak_net_load = " %20.6f f32
* f33 = rm_fall_2027_peak_load; expected 32.65158145734481
quietly summarize value if role == "rm_fall_2027_peak_load"
assert r(N) == 1
scalar f33 = r(mean)
display "rm_fall_2027_peak_load = " %20.6f f33
* f34 = rm_fall_2027_peak_net_load; expected 40.251996919037865
quietly summarize value if role == "rm_fall_2027_peak_net_load"
assert r(N) == 1
scalar f34 = r(mean)
display "rm_fall_2027_peak_net_load = " %20.6f f34
* f35 = rm_fall_2028_peak_load; expected 12.803251192894738
quietly summarize value if role == "rm_fall_2028_peak_load"
assert r(N) == 1
scalar f35 = r(mean)
display "rm_fall_2028_peak_load = " %20.6f f35
* f36 = rm_fall_2028_peak_net_load; expected 17.831619164757637
quietly summarize value if role == "rm_fall_2028_peak_net_load"
assert r(N) == 1
scalar f36 = r(mean)
display "rm_fall_2028_peak_net_load = " %20.6f f36
* f37 = rm_fall_2029_peak_load; expected 5.748835317952139
quietly summarize value if role == "rm_fall_2029_peak_load"
assert r(N) == 1
scalar f37 = r(mean)
display "rm_fall_2029_peak_load = " %20.6f f37
* f38 = rm_fall_2029_peak_net_load; expected 9.538764293395085
quietly summarize value if role == "rm_fall_2029_peak_net_load"
assert r(N) == 1
scalar f38 = r(mean)
display "rm_fall_2029_peak_net_load = " %20.6f f38
* f39 = rm_fall_2030_peak_load; expected -3.4376006489411157
quietly summarize value if role == "rm_fall_2030_peak_load"
assert r(N) == 1
scalar f39 = r(mean)
display "rm_fall_2030_peak_load = " %20.6f f39
* f40 = rm_fall_2030_peak_net_load; expected -0.8661682543090651
quietly summarize value if role == "rm_fall_2030_peak_net_load"
assert r(N) == 1
scalar f40 = r(mean)
display "rm_fall_2030_peak_net_load = " %20.6f f40
* f41 = firm_peak_load_summer_2026; expected 88639.05715657717
quietly summarize value if role == "firm_peak_load_summer_2026"
assert r(N) == 1
scalar f41 = r(mean)
display "firm_peak_load_summer_2026 = " %20.6f f41
* f42 = operational_storage_summer_2026; expected 9262.486033820642
quietly summarize value if role == "operational_storage_summer_2026"
assert r(N) == 1
scalar f42 = r(mean)
display "operational_storage_summer_2026 = " %20.6f f42
* f43 = planned_storage_summer_2026; expected 3045.344848319396
quietly summarize value if role == "planned_storage_summer_2026"
assert r(N) == 1
scalar f43 = r(mean)
display "planned_storage_summer_2026 = " %20.6f f43
* f44 = firm_peak_load_summer_2027; expected 98134.644984216
quietly summarize value if role == "firm_peak_load_summer_2027"
assert r(N) == 1
scalar f44 = r(mean)
display "firm_peak_load_summer_2027 = " %20.6f f44
* f45 = operational_storage_summer_2027; expected 8312.490739573968
quietly summarize value if role == "operational_storage_summer_2027"
assert r(N) == 1
scalar f45 = r(mean)
display "operational_storage_summer_2027 = " %20.6f f45
* f46 = planned_storage_summer_2027; expected 7129.457234185639
quietly summarize value if role == "planned_storage_summer_2027"
assert r(N) == 1
scalar f46 = r(mean)
display "planned_storage_summer_2027 = " %20.6f f46
* f47 = firm_peak_load_summer_2028; expected 115225.1452527718
quietly summarize value if role == "firm_peak_load_summer_2028"
assert r(N) == 1
scalar f47 = r(mean)
display "firm_peak_load_summer_2028 = " %20.6f f47
* f48 = operational_storage_summer_2028; expected 7589.992909413324
quietly summarize value if role == "operational_storage_summer_2028"
assert r(N) == 1
scalar f48 = r(mean)
display "operational_storage_summer_2028 = " %20.6f f48
* f49 = planned_storage_summer_2028; expected 9793.603490027655
quietly summarize value if role == "planned_storage_summer_2028"
assert r(N) == 1
scalar f49 = r(mean)
display "planned_storage_summer_2028 = " %20.6f f49
* f50 = firm_peak_load_summer_2029; expected 122195.3032797216
quietly summarize value if role == "firm_peak_load_summer_2029"
assert r(N) == 1
scalar f50 = r(mean)
display "firm_peak_load_summer_2029 = " %20.6f f50
* f51 = operational_storage_summer_2029; expected 7076.467107188715
quietly summarize value if role == "operational_storage_summer_2029"
assert r(N) == 1
scalar f51 = r(mean)
display "operational_storage_summer_2029 = " %20.6f f51
* f52 = planned_storage_summer_2029; expected 10506.097531472478
quietly summarize value if role == "planned_storage_summer_2029"
assert r(N) == 1
scalar f52 = r(mean)
display "planned_storage_summer_2029 = " %20.6f f52
* f53 = firm_peak_load_summer_2030; expected 132240.4599315101
quietly summarize value if role == "firm_peak_load_summer_2030"
assert r(N) == 1
scalar f53 = r(mean)
display "firm_peak_load_summer_2030 = " %20.6f f53
* f54 = operational_storage_summer_2030; expected 7076.467107188715
quietly summarize value if role == "operational_storage_summer_2030"
assert r(N) == 1
scalar f54 = r(mean)
display "operational_storage_summer_2030 = " %20.6f f54
* f55 = planned_storage_summer_2030; expected 10506.097531472478
quietly summarize value if role == "planned_storage_summer_2030"
assert r(N) == 1
scalar f55 = r(mean)
display "planned_storage_summer_2030 = " %20.6f f55
