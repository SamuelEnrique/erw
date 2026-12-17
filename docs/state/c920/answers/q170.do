* Reprint the figures of question q170 of chain 920 from q170.csv (Stata; not run here).
* On a December evening, how much more of the country's power comes from gas and coal than at noon?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q170.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = F00; expected 6999579.0
quietly summarize value if role == "f00"
scalar f1 = r(sum)
display "F00 = " %20.6f f1
* f2 = A00; expected 12413074.0
quietly summarize value if role == "a00"
scalar f2 = r(sum)
display "A00 = " %20.6f f2
* f3 = s00; expected 56.388763975788756
scalar f3 = f1/f2*100
display "s00 = " %20.6f f3
* f4 = F01; expected 7477070.0
quietly summarize value if role == "f01"
scalar f4 = r(sum)
display "F01 = " %20.6f f4
* f5 = A01; expected 13157871.0
quietly summarize value if role == "a01"
scalar f5 = r(sum)
display "A01 = " %20.6f f5
* f6 = s01; expected 56.82583451380546
scalar f6 = f4/f5*100
display "s01 = " %20.6f f6
* f7 = F02; expected 7409905.0
quietly summarize value if role == "f02"
scalar f7 = r(sum)
display "F02 = " %20.6f f7
* f8 = A02; expected 13043111.0
quietly summarize value if role == "a02"
scalar f8 = r(sum)
display "A02 = " %20.6f f8
* f9 = s02; expected 56.81087127143209
scalar f9 = f7/f8*100
display "s02 = " %20.6f f9
* f10 = F03; expected 7446174.0
quietly summarize value if role == "f03"
scalar f10 = r(sum)
display "F03 = " %20.6f f10
* f11 = A03; expected 13066316.0
quietly summarize value if role == "a03"
scalar f11 = r(sum)
display "A03 = " %20.6f f11
* f12 = s03; expected 56.98755487009498
scalar f12 = f10/f11*100
display "s03 = " %20.6f f12
* f13 = F04; expected 7622933.0
quietly summarize value if role == "f04"
scalar f13 = r(sum)
display "F04 = " %20.6f f13
* f14 = A04; expected 13306378.0
quietly summarize value if role == "a04"
scalar f14 = r(sum)
display "A04 = " %20.6f f14
* f15 = s04; expected 57.28781340797624
scalar f15 = f13/f14*100
display "s04 = " %20.6f f15
* f16 = F05; expected 7968150.0
quietly summarize value if role == "f05"
scalar f16 = r(sum)
display "F05 = " %20.6f f16
* f17 = A05; expected 13839100.0
quietly summarize value if role == "a05"
scalar f17 = r(sum)
display "A05 = " %20.6f f17
* f18 = s05; expected 57.577082324717644
scalar f18 = f16/f17*100
display "s05 = " %20.6f f18
* f19 = F06; expected 7334070.0
quietly summarize value if role == "f06"
scalar f19 = r(sum)
display "F06 = " %20.6f f19
* f20 = A06; expected 12802503.0
quietly summarize value if role == "a06"
scalar f20 = r(sum)
display "A06 = " %20.6f f20
* f21 = s06; expected 57.2862197337505
scalar f21 = f19/f20*100
display "s06 = " %20.6f f21
* f22 = F07; expected 6580801.0
quietly summarize value if role == "f07"
scalar f22 = r(sum)
display "F07 = " %20.6f f22
* f23 = A07; expected 11613347.0
quietly summarize value if role == "a07"
scalar f23 = r(sum)
display "A07 = " %20.6f f23
* f24 = s07; expected 56.6658431888757
scalar f24 = f22/f23*100
display "s07 = " %20.6f f24
* f25 = F08; expected 7271821.0
quietly summarize value if role == "f08"
scalar f25 = r(sum)
display "F08 = " %20.6f f25
* f26 = A08; expected 13245507.0
quietly summarize value if role == "a08"
scalar f26 = r(sum)
display "A08 = " %20.6f f26
* f27 = s08; expected 54.90028430017817
scalar f27 = f25/f26*100
display "s08 = " %20.6f f27
* f28 = F09; expected 7624592.0
quietly summarize value if role == "f09"
scalar f28 = r(sum)
display "F09 = " %20.6f f28
* f29 = A09; expected 14315087.0
quietly summarize value if role == "a09"
scalar f29 = r(sum)
display "A09 = " %20.6f f29
* f30 = s09; expected 53.262631236540855
scalar f30 = f28/f29*100
display "s09 = " %20.6f f30
* f31 = F10; expected 7173241.0
quietly summarize value if role == "f10"
scalar f31 = r(sum)
display "F10 = " %20.6f f31
* f32 = A10; expected 13727237.0
quietly summarize value if role == "a10"
scalar f32 = r(sum)
display "A10 = " %20.6f f32
* f33 = s10; expected 52.25553401605873
scalar f33 = f31/f32*100
display "s10 = " %20.6f f33
* f34 = F11; expected 6716205.0
quietly summarize value if role == "f11"
scalar f34 = r(sum)
display "F11 = " %20.6f f34
* f35 = A11; expected 13032659.0
quietly summarize value if role == "a11"
scalar f35 = r(sum)
display "A11 = " %20.6f f35
* f36 = s11; expected 51.53365096102031
scalar f36 = f34/f35*100
display "s11 = " %20.6f f36
* f37 = F12; expected 7007777.0
quietly summarize value if role == "f12"
scalar f37 = r(sum)
display "F12 = " %20.6f f37
* f38 = A12; expected 13495394.0
quietly summarize value if role == "a12"
scalar f38 = r(sum)
display "A12 = " %20.6f f38
* f39 = s12; expected 51.927176042433445
scalar f39 = f37/f38*100
display "s12 = " %20.6f f39
* f40 = F13; expected 6932881.0
quietly summarize value if role == "f13"
scalar f40 = r(sum)
display "F13 = " %20.6f f40
* f41 = A13; expected 13377418.0
quietly summarize value if role == "a13"
scalar f41 = r(sum)
display "A13 = " %20.6f f41
* f42 = s13; expected 51.82525506790623
scalar f42 = f40/f41*100
display "s13 = " %20.6f f42
* f43 = F14; expected 6488452.0
quietly summarize value if role == "f14"
scalar f43 = r(sum)
display "F14 = " %20.6f f43
* f44 = A14; expected 12358840.0
quietly summarize value if role == "a14"
scalar f44 = r(sum)
display "A14 = " %20.6f f44
* f45 = s14; expected 52.50049357383055
scalar f45 = f43/f44*100
display "s14 = " %20.6f f45
* f46 = F15; expected 7108714.0
quietly summarize value if role == "f15"
scalar f46 = r(sum)
display "F15 = " %20.6f f46
* f47 = A15; expected 13051792.0
quietly summarize value if role == "a15"
scalar f47 = r(sum)
display "A15 = " %20.6f f47
* f48 = s15; expected 54.465425130893905
scalar f48 = f46/f47*100
display "s15 = " %20.6f f48
* f49 = F16; expected 8514618.0
quietly summarize value if role == "f16"
scalar f49 = r(sum)
display "F16 = " %20.6f f49
* f50 = A16; expected 14990916.0
quietly summarize value if role == "a16"
scalar f50 = r(sum)
display "A16 = " %20.6f f50
* f51 = s16; expected 56.798517182005426
scalar f51 = f49/f50*100
display "s16 = " %20.6f f51
* f52 = F17; expected 6272643.0
quietly summarize value if role == "f17"
scalar f52 = r(sum)
display "F17 = " %20.6f f52
* f53 = A17; expected 10918975.0
quietly summarize value if role == "a17"
scalar f53 = r(sum)
display "A17 = " %20.6f f53
* f54 = s17; expected 57.44717796313299
scalar f54 = f52/f53*100
display "s17 = " %20.6f f54
* f55 = F18; expected 6960779.0
quietly summarize value if role == "f18"
scalar f55 = r(sum)
display "F18 = " %20.6f f55
* f56 = A18; expected 12086996.0
quietly summarize value if role == "a18"
scalar f56 = r(sum)
display "A18 = " %20.6f f56
* f57 = s18; expected 57.588990680562816
scalar f57 = f55/f56*100
display "s18 = " %20.6f f57
* f58 = F19; expected 8465018.0
quietly summarize value if role == "f19"
scalar f58 = r(sum)
display "F19 = " %20.6f f58
* f59 = A19; expected 14716533.0
quietly summarize value if role == "a19"
scalar f59 = r(sum)
display "A19 = " %20.6f f59
* f60 = s19; expected 57.52046354939713
scalar f60 = f58/f59*100
display "s19 = " %20.6f f60
* f61 = F20; expected 8656543.0
quietly summarize value if role == "f20"
scalar f61 = r(sum)
display "F20 = " %20.6f f61
* f62 = A20; expected 15061083.0
quietly summarize value if role == "a20"
scalar f62 = r(sum)
display "A20 = " %20.6f f62
* f63 = s20; expected 57.47623195489992
scalar f63 = f61/f62*100
display "s20 = " %20.6f f63
* f64 = F21; expected 8415314.0
quietly summarize value if role == "f21"
scalar f64 = r(sum)
display "F21 = " %20.6f f64
* f65 = A21; expected 14679506.0
quietly summarize value if role == "a21"
scalar f65 = r(sum)
display "A21 = " %20.6f f65
* f66 = s21; expected 57.32695637033017
scalar f66 = f64/f65*100
display "s21 = " %20.6f f66
* f67 = F22; expected 8100364.0
quietly summarize value if role == "f22"
scalar f67 = r(sum)
display "F22 = " %20.6f f67
* f68 = A22; expected 14224265.0
quietly summarize value if role == "a22"
scalar f68 = r(sum)
display "A22 = " %20.6f f68
* f69 = s22; expected 56.94750484471429
scalar f69 = f67/f68*100
display "s22 = " %20.6f f69
* f70 = F23; expected 7486222.0
quietly summarize value if role == "f23"
scalar f70 = r(sum)
display "F23 = " %20.6f f70
* f71 = A23; expected 13286993.0
quietly summarize value if role == "a23"
scalar f71 = r(sum)
display "A23 = " %20.6f f71
* f72 = s23; expected 56.34248471418627
scalar f72 = f70/f71*100
display "s23 = " %20.6f f72
* f73 = gap_19_12; expected 5.593287506963684
scalar f73 = f60-f39
display "gap_19_12 = " %20.6f f73
* f74 = days12; expected 27.0
quietly summarize value if role == "f12"
scalar f74 = r(N)
display "days12 = " %20.6f f74
