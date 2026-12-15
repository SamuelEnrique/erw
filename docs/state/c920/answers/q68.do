* Reprint the figures of question q68 of chain 920 from q68.csv (Stata; not run here).
* What did a home pay for natural gas this year against last?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q68.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd26; expected 46981284.73
quietly summarize value if role == "usd26"
scalar f1 = r(sum)
display "usd26 = " %20.6f f1
* f2 = mmcf26; expected 2886921.0
quietly summarize value if role == "mmcf26"
scalar f2 = r(sum)
display "mmcf26 = " %20.6f f2
* f3 = usd25; expected 45668397.25
quietly summarize value if role == "usd25"
scalar f3 = r(sum)
display "usd25 = " %20.6f f3
* f4 = mmcf25; expected 3115009.0
quietly summarize value if role == "mmcf25"
scalar f4 = r(sum)
display "mmcf25 = " %20.6f f4
* f5 = price26_usd_mcf; expected 16.27383801981419
scalar f5 = f1/f2
display "price26_usd_mcf = " %20.6f f5
* f6 = price25_usd_mcf; expected 14.660759326859088
scalar f6 = f3/f4
display "price25_usd_mcf = " %20.6f f6
* f7 = price_pct; expected 11.002695406095908
scalar f7 = (f5/f6-1)*100
display "price_pct = " %20.6f f7
* f8 = usd01; expected 34100723.62
quietly summarize value if role == "usd01"
scalar f8 = r(sum)
display "usd01 = " %20.6f f8
* f9 = mmcf01; expected 3319712.0
quietly summarize value if role == "mmcf01"
scalar f9 = r(sum)
display "mmcf01 = " %20.6f f9
* f10 = price01_usd_mcf; expected 10.272193377015837
scalar f10 = f8/f9
display "price01_usd_mcf = " %20.6f f10
* f11 = usd02; expected 24040199.42
quietly summarize value if role == "usd02"
scalar f11 = r(sum)
display "usd02 = " %20.6f f11
* f12 = mmcf02; expected 3143837.0
quietly summarize value if role == "mmcf02"
scalar f12 = r(sum)
display "mmcf02 = " %20.6f f12
* f13 = price02_usd_mcf; expected 7.646770306475814
scalar f13 = f11/f12
display "price02_usd_mcf = " %20.6f f13
* f14 = usd03; expected 32324170.57
quietly summarize value if role == "usd03"
scalar f14 = r(sum)
display "usd03 = " %20.6f f14
* f15 = mmcf03; expected 3451061.0
quietly summarize value if role == "mmcf03"
scalar f15 = r(sum)
display "mmcf03 = " %20.6f f15
* f16 = price03_usd_mcf; expected 9.366444281917937
scalar f16 = f14/f15
display "price03_usd_mcf = " %20.6f f16
* f17 = usd04; expected 33799877.550000004
quietly summarize value if role == "usd04"
scalar f17 = r(sum)
display "usd04 = " %20.6f f17
* f18 = mmcf04; expected 3274842.0
quietly summarize value if role == "mmcf04"
scalar f18 = r(sum)
display "mmcf04 = " %20.6f f18
* f19 = price04_usd_mcf; expected 10.321071230306686
scalar f19 = f17/f18
display "price04_usd_mcf = " %20.6f f19
* f20 = usd05; expected 36958777.339999996
quietly summarize value if role == "usd05"
scalar f20 = r(sum)
display "usd05 = " %20.6f f20
* f21 = mmcf05; expected 3235480.0
quietly summarize value if role == "mmcf05"
scalar f21 = r(sum)
display "mmcf05 = " %20.6f f21
* f22 = price05_usd_mcf; expected 11.422965785602136
scalar f22 = f20/f21
display "price05_usd_mcf = " %20.6f f22
* f23 = usd06; expected 40303968.56
quietly summarize value if role == "usd06"
scalar f23 = r(sum)
display "usd06 = " %20.6f f23
* f24 = mmcf06; expected 2857654.0
quietly summarize value if role == "mmcf06"
scalar f24 = r(sum)
display "mmcf06 = " %20.6f f24
* f25 = price06_usd_mcf; expected 14.103865814405804
scalar f25 = f23/f24
display "price06_usd_mcf = " %20.6f f25
* f26 = usd07; expected 41375700.510000005
quietly summarize value if role == "usd07"
scalar f26 = r(sum)
display "usd07 = " %20.6f f26
* f27 = mmcf07; expected 3197284.0
quietly summarize value if role == "mmcf07"
scalar f27 = r(sum)
display "mmcf07 = " %20.6f f27
* f28 = price07_usd_mcf; expected 12.940889989753805
scalar f28 = f26/f27
display "price07_usd_mcf = " %20.6f f28
* f29 = usd08; expected 44303241.77
quietly summarize value if role == "usd08"
scalar f29 = r(sum)
display "usd08 = " %20.6f f29
* f30 = mmcf08; expected 3239594.0
quietly summarize value if role == "mmcf08"
scalar f30 = r(sum)
display "mmcf08 = " %20.6f f30
* f31 = price08_usd_mcf; expected 13.675553717533742
scalar f31 = f29/f30
display "price08_usd_mcf = " %20.6f f31
* f32 = usd09; expected 39275542.98
quietly summarize value if role == "usd09"
scalar f32 = r(sum)
display "usd09 = " %20.6f f32
* f33 = mmcf09; expected 3155945.0
quietly summarize value if role == "mmcf09"
scalar f33 = r(sum)
display "mmcf09 = " %20.6f f33
* f34 = price09_usd_mcf; expected 12.44493898974792
scalar f34 = f32/f33
display "price09_usd_mcf = " %20.6f f34
* f35 = usd10; expected 34846495.46
quietly summarize value if role == "usd10"
scalar f35 = r(sum)
display "usd10 = " %20.6f f35
* f36 = mmcf10; expected 3062656.0
quietly summarize value if role == "mmcf10"
scalar f36 = r(sum)
display "mmcf10 = " %20.6f f36
* f37 = price10_usd_mcf; expected 11.37786792248297
scalar f37 = f35/f36
display "price10_usd_mcf = " %20.6f f37
* f38 = usd11; expected 33792106.25
quietly summarize value if role == "usd11"
scalar f38 = r(sum)
display "usd11 = " %20.6f f38
* f39 = mmcf11; expected 3125508.0
quietly summarize value if role == "mmcf11"
scalar f39 = r(sum)
display "mmcf11 = " %20.6f f39
* f40 = price11_usd_mcf; expected 10.811716447374314
scalar f40 = f38/f39
display "price11_usd_mcf = " %20.6f f40
* f41 = usd12; expected 26594963.64
quietly summarize value if role == "usd12"
scalar f41 = r(sum)
display "usd12 = " %20.6f f41
* f42 = mmcf12; expected 2532721.0
quietly summarize value if role == "mmcf12"
scalar f42 = r(sum)
display "mmcf12 = " %20.6f f42
* f43 = price12_usd_mcf; expected 10.50055005663869
scalar f43 = f41/f42
display "price12_usd_mcf = " %20.6f f43
* f44 = usd13; expected 31090194.11
quietly summarize value if role == "usd13"
scalar f44 = r(sum)
display "usd13 = " %20.6f f44
* f45 = mmcf13; expected 3083445.0
quietly summarize value if role == "mmcf13"
scalar f45 = r(sum)
display "mmcf13 = " %20.6f f45
* f46 = price13_usd_mcf; expected 10.082941031865332
scalar f46 = f44/f45
display "price13_usd_mcf = " %20.6f f46
* f47 = usd14; expected 36351076.26
quietly summarize value if role == "usd14"
scalar f47 = r(sum)
display "usd14 = " %20.6f f47
* f48 = mmcf14; expected 3388024.0
quietly summarize value if role == "mmcf14"
scalar f48 = r(sum)
display "mmcf14 = " %20.6f f48
* f49 = price14_usd_mcf; expected 10.72928534744736
scalar f49 = f47/f48
display "price14_usd_mcf = " %20.6f f49
* f50 = usd15; expected 32200147.87
quietly summarize value if role == "usd15"
scalar f50 = r(sum)
display "usd15 = " %20.6f f50
* f51 = mmcf15; expected 3202480.0
quietly summarize value if role == "mmcf15"
scalar f51 = r(sum)
display "mmcf15 = " %20.6f f51
* f52 = price15_usd_mcf; expected 10.05475377519922
scalar f52 = f50/f51
display "price15_usd_mcf = " %20.6f f52
* f53 = usd16; expected 26179246.38
quietly summarize value if role == "usd16"
scalar f53 = r(sum)
display "usd16 = " %20.6f f53
* f54 = mmcf16; expected 2775055.0
quietly summarize value if role == "mmcf16"
scalar f54 = r(sum)
display "mmcf16 = " %20.6f f54
* f55 = price16_usd_mcf; expected 9.433775683725187
scalar f55 = f53/f54
display "price16_usd_mcf = " %20.6f f55
* f56 = usd17; expected 28980758.66
quietly summarize value if role == "usd17"
scalar f56 = r(sum)
display "usd17 = " %20.6f f56
* f57 = mmcf17; expected 2700274.0
quietly summarize value if role == "mmcf17"
scalar f57 = r(sum)
display "mmcf17 = " %20.6f f57
* f58 = price17_usd_mcf; expected 10.732525165964638
scalar f58 = f56/f57
display "price17_usd_mcf = " %20.6f f58
* f59 = usd18; expected 32382849.11
quietly summarize value if role == "usd18"
scalar f59 = r(sum)
display "usd18 = " %20.6f f59
* f60 = mmcf18; expected 3165581.0
quietly summarize value if role == "mmcf18"
scalar f60 = r(sum)
display "mmcf18 = " %20.6f f60
* f61 = price18_usd_mcf; expected 10.229670038454236
scalar f61 = f59/f60
display "price18_usd_mcf = " %20.6f f61
* f62 = usd19; expected 33292925.73
quietly summarize value if role == "usd19"
scalar f62 = r(sum)
display "usd19 = " %20.6f f62
* f63 = mmcf19; expected 3233400.0
quietly summarize value if role == "mmcf19"
scalar f63 = r(sum)
display "mmcf19 = " %20.6f f63
* f64 = price19_usd_mcf; expected 10.29656885321952
scalar f64 = f62/f63
display "price19_usd_mcf = " %20.6f f64
* f65 = usd20; expected 30598115.1
quietly summarize value if role == "usd20"
scalar f65 = r(sum)
display "usd20 = " %20.6f f65
* f66 = mmcf20; expected 2957804.0
quietly summarize value if role == "mmcf20"
scalar f66 = r(sum)
display "mmcf20 = " %20.6f f66
* f67 = price20_usd_mcf; expected 10.344875826795827
scalar f67 = f65/f66
display "price20_usd_mcf = " %20.6f f67
* f68 = usd21; expected 34550214.089999996
quietly summarize value if role == "usd21"
scalar f68 = r(sum)
display "usd21 = " %20.6f f68
* f69 = mmcf21; expected 3147747.0
quietly summarize value if role == "mmcf21"
scalar f69 = r(sum)
display "mmcf21 = " %20.6f f69
* f70 = price21_usd_mcf; expected 10.976172510052427
scalar f70 = f68/f69
display "price21_usd_mcf = " %20.6f f70
* f71 = usd22; expected 43174567.99
quietly summarize value if role == "usd22"
scalar f71 = r(sum)
display "usd22 = " %20.6f f71
* f72 = mmcf22; expected 3157305.0
quietly summarize value if role == "mmcf22"
scalar f72 = r(sum)
display "mmcf22 = " %20.6f f72
* f73 = price22_usd_mcf; expected 13.674500243087063
scalar f73 = f71/f72
display "price22_usd_mcf = " %20.6f f73
* f74 = usd23; expected 45316475.4
quietly summarize value if role == "usd23"
scalar f74 = r(sum)
display "usd23 = " %20.6f f74
* f75 = mmcf23; expected 2917569.0
quietly summarize value if role == "mmcf23"
scalar f75 = r(sum)
display "mmcf23 = " %20.6f f75
* f76 = price23_usd_mcf; expected 15.532272038810392
scalar f76 = f74/f75
display "price23_usd_mcf = " %20.6f f76
* f77 = usd24; expected 39122123.980000004
quietly summarize value if role == "usd24"
scalar f77 = r(sum)
display "usd24 = " %20.6f f77
* f78 = mmcf24; expected 2807868.0
quietly summarize value if role == "mmcf24"
scalar f78 = r(sum)
display "mmcf24 = " %20.6f f78
* f79 = price24_usd_mcf; expected 13.933035306503013
scalar f79 = f77/f78
display "price24_usd_mcf = " %20.6f f79
