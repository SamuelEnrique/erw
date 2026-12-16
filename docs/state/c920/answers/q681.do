* Reprint the figures of question q681 of chain 920 from q681.csv (Stata; not run here).
* On the coldest night of last winter, which American city's use of electricity rose the most above its December average?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q681.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = d_eia930_subba:MISO:8910; expected 19628.38172043011
quietly summarize value if role == "dec_eia930_subba:MISO:8910"
assert r(N) == 1
scalar f1 = r(mean)
display "d_eia930_subba:MISO:8910 = " %20.6f f1
* f2 = d_eia930_subba:ERCO:NCEN; expected 14085.211206896553
quietly summarize value if role == "dec_eia930_subba:ERCO:NCEN"
assert r(N) == 1
scalar f2 = r(mean)
display "d_eia930_subba:ERCO:NCEN = " %20.6f f2
* f3 = d_eia930_subba:PJM:DOM; expected 17231.29435483871
quietly summarize value if role == "dec_eia930_subba:PJM:DOM"
assert r(N) == 1
scalar f3 = r(mean)
display "d_eia930_subba:PJM:DOM = " %20.6f f3
* f4 = d_eia930_subba:PJM:AEP; expected 18065.364247311827
quietly summarize value if role == "dec_eia930_subba:PJM:AEP"
assert r(N) == 1
scalar f4 = r(mean)
display "d_eia930_subba:PJM:AEP = " %20.6f f4
* f5 = d_eia930_subba:MISO:0027; expected 18234.00940860215
quietly summarize value if role == "dec_eia930_subba:MISO:0027"
assert r(N) == 1
scalar f5 = r(mean)
display "d_eia930_subba:MISO:0027 = " %20.6f f5
* f6 = d_eia930_subba:ERCO:COAS; expected 12410.066091954022
quietly summarize value if role == "dec_eia930_subba:ERCO:COAS"
assert r(N) == 1
scalar f6 = r(mean)
display "d_eia930_subba:ERCO:COAS = " %20.6f f6
* f7 = d_eia930_subba:CISO:SCE; expected 11310.943548387097
quietly summarize value if role == "dec_eia930_subba:CISO:SCE"
assert r(N) == 1
scalar f7 = r(mean)
display "d_eia930_subba:CISO:SCE = " %20.6f f7
* f8 = d_eia930_subba:PJM:CE; expected 11322.377688172042
quietly summarize value if role == "dec_eia930_subba:PJM:CE"
assert r(N) == 1
scalar f8 = r(mean)
display "d_eia930_subba:PJM:CE = " %20.6f f8
* f9 = d_eia930_subba:MISO:0006; expected 10834.493279569893
quietly summarize value if role == "dec_eia930_subba:MISO:0006"
assert r(N) == 1
scalar f9 = r(mean)
display "d_eia930_subba:MISO:0006 = " %20.6f f9
* f10 = d_eia930_subba:MISO:0035; expected 11101.086021505376
quietly summarize value if role == "dec_eia930_subba:MISO:0035"
assert r(N) == 1
scalar f10 = r(mean)
display "d_eia930_subba:MISO:0035 = " %20.6f f10
* f11 = d_eia930_subba:MISO:0001; expected 12109.319892473119
quietly summarize value if role == "dec_eia930_subba:MISO:0001"
assert r(N) == 1
scalar f11 = r(mean)
display "d_eia930_subba:MISO:0001 = " %20.6f f11
* f12 = d_eia930_subba:ERCO:SCEN; expected 7846.705459770115
quietly summarize value if role == "dec_eia930_subba:ERCO:SCEN"
assert r(N) == 1
scalar f12 = r(mean)
display "d_eia930_subba:ERCO:SCEN = " %20.6f f12
* f13 = d_eia930_subba:CISO:PGAE; expected 11254.970430107527
quietly summarize value if role == "dec_eia930_subba:CISO:PGAE"
assert r(N) == 1
scalar f13 = r(mean)
display "d_eia930_subba:CISO:PGAE = " %20.6f f13
* f14 = d_eia930_subba:PJM:ATSI; expected 8158.872311827957
quietly summarize value if role == "dec_eia930_subba:PJM:ATSI"
assert r(N) == 1
scalar f14 = r(mean)
display "d_eia930_subba:PJM:ATSI = " %20.6f f14
* f15 = d_eia930_subba:PJM:AP; expected 6653.301075268817
quietly summarize value if role == "dec_eia930_subba:PJM:AP"
assert r(N) == 1
scalar f15 = r(mean)
display "d_eia930_subba:PJM:AP = " %20.6f f15
* f16 = d_eia930_subba:ERCO:FWES; expected 7785.1352517985615
quietly summarize value if role == "dec_eia930_subba:ERCO:FWES"
assert r(N) == 1
scalar f16 = r(mean)
display "d_eia930_subba:ERCO:FWES = " %20.6f f16
* f17 = d_eia930_subba:SWPP:CSWS; expected 5715.930107526881
quietly summarize value if role == "dec_eia930_subba:SWPP:CSWS"
assert r(N) == 1
scalar f17 = r(mean)
display "d_eia930_subba:SWPP:CSWS = " %20.6f f17
* f18 = d_eia930_subba:PJM:PL; expected 5502.76747311828
quietly summarize value if role == "dec_eia930_subba:PJM:PL"
assert r(N) == 1
scalar f18 = r(mean)
display "d_eia930_subba:PJM:PL = " %20.6f f18
* f19 = d_eia930_subba:NYIS:ZONJ; expected 5803.614247311828
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONJ"
assert r(N) == 1
scalar f19 = r(mean)
display "d_eia930_subba:NYIS:ZONJ = " %20.6f f19
* f20 = d_eia930_subba:MISO:0004; expected 5190.3279569892475
quietly summarize value if role == "dec_eia930_subba:MISO:0004"
assert r(N) == 1
scalar f20 = r(mean)
display "d_eia930_subba:MISO:0004 = " %20.6f f20
* f21 = d_eia930_subba:PJM:PE; expected 4864.021505376344
quietly summarize value if role == "dec_eia930_subba:PJM:PE"
assert r(N) == 1
scalar f21 = r(mean)
display "d_eia930_subba:PJM:PE = " %20.6f f21
* f22 = d_eia930_subba:PJM:PS; expected 5172.663978494624
quietly summarize value if role == "dec_eia930_subba:PJM:PS"
assert r(N) == 1
scalar f22 = r(mean)
display "d_eia930_subba:PJM:PS = " %20.6f f22
* f23 = d_eia930_subba:ERCO:SOUT; expected 3890.912356321839
quietly summarize value if role == "dec_eia930_subba:ERCO:SOUT"
assert r(N) == 1
scalar f23 = r(mean)
display "d_eia930_subba:ERCO:SOUT = " %20.6f f23
* f24 = d_eia930_subba:SWPP:OKGE; expected 4589.668010752688
quietly summarize value if role == "dec_eia930_subba:SWPP:OKGE"
assert r(N) == 1
scalar f24 = r(mean)
display "d_eia930_subba:SWPP:OKGE = " %20.6f f24
* f25 = d_eia930_subba:PJM:BC; expected 3964.418010752688
quietly summarize value if role == "dec_eia930_subba:PJM:BC"
assert r(N) == 1
scalar f25 = r(mean)
display "d_eia930_subba:PJM:BC = " %20.6f f25
* f26 = d_eia930_subba:PJM:PEP; expected 3626.5954301075267
quietly summarize value if role == "dec_eia930_subba:PJM:PEP"
assert r(N) == 1
scalar f26 = r(mean)
display "d_eia930_subba:PJM:PEP = " %20.6f f26
* f27 = d_eia930_subba:SWPP:WAUE; expected 4541.040322580645
quietly summarize value if role == "dec_eia930_subba:SWPP:WAUE"
assert r(N) == 1
scalar f27 = r(mean)
display "d_eia930_subba:SWPP:WAUE = " %20.6f f27
* f28 = d_eia930_subba:SWPP:WR; expected 3676.7002688172042
quietly summarize value if role == "dec_eia930_subba:SWPP:WR"
assert r(N) == 1
scalar f28 = r(mean)
display "d_eia930_subba:SWPP:WR = " %20.6f f28
* f29 = d_eia930_subba:SWPP:SPS; expected 4173.432795698925
quietly summarize value if role == "dec_eia930_subba:SWPP:SPS"
assert r(N) == 1
scalar f29 = r(mean)
display "d_eia930_subba:SWPP:SPS = " %20.6f f29
* f30 = d_eia930_subba:ISNE:4004; expected 3440.060483870968
quietly summarize value if role == "dec_eia930_subba:ISNE:4004"
assert r(N) == 1
scalar f30 = r(mean)
display "d_eia930_subba:ISNE:4004 = " %20.6f f30
* f31 = d_eia930_subba:PJM:DEOK; expected 3171.9247311827958
quietly summarize value if role == "dec_eia930_subba:PJM:DEOK"
assert r(N) == 1
scalar f31 = r(mean)
display "d_eia930_subba:PJM:DEOK = " %20.6f f31
* f32 = d_eia930_subba:ISNE:4008; expected 2942.6922043010754
quietly summarize value if role == "dec_eia930_subba:ISNE:4008"
assert r(N) == 1
scalar f32 = r(mean)
display "d_eia930_subba:ISNE:4008 = " %20.6f f32
* f33 = d_eia930_subba:PJM:DPL; expected 2467.8010752688174
quietly summarize value if role == "dec_eia930_subba:PJM:DPL"
assert r(N) == 1
scalar f33 = r(mean)
display "d_eia930_subba:PJM:DPL = " %20.6f f33
* f34 = d_eia930_subba:PJM:JC; expected 2707.5779569892475
quietly summarize value if role == "dec_eia930_subba:PJM:JC"
assert r(N) == 1
scalar f34 = r(mean)
display "d_eia930_subba:PJM:JC = " %20.6f f34
* f35 = d_eia930_subba:PJM:EKPC; expected 1990.260752688172
quietly summarize value if role == "dec_eia930_subba:PJM:EKPC"
assert r(N) == 1
scalar f35 = r(mean)
display "d_eia930_subba:PJM:EKPC = " %20.6f f35
* f36 = d_eia930_subba:NYIS:ZONK; expected 2351.6384408602153
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONK"
assert r(N) == 1
scalar f36 = r(mean)
display "d_eia930_subba:NYIS:ZONK = " %20.6f f36
* f37 = d_eia930_subba:ERCO:EAST; expected 1742.4295977011495
quietly summarize value if role == "dec_eia930_subba:ERCO:EAST"
assert r(N) == 1
scalar f37 = r(mean)
display "d_eia930_subba:ERCO:EAST = " %20.6f f37
* f38 = d_eia930_subba:CISO:SDGE; expected 2251.0954301075267
quietly summarize value if role == "dec_eia930_subba:CISO:SDGE"
assert r(N) == 1
scalar f38 = r(mean)
display "d_eia930_subba:CISO:SDGE = " %20.6f f38
* f39 = d_eia930_subba:SWPP:NPPD; expected 2254.576612903226
quietly summarize value if role == "dec_eia930_subba:SWPP:NPPD"
assert r(N) == 1
scalar f39 = r(mean)
display "d_eia930_subba:SWPP:NPPD = " %20.6f f39
* f40 = d_eia930_subba:PJM:DAY; expected 2179.5524193548385
quietly summarize value if role == "dec_eia930_subba:PJM:DAY"
assert r(N) == 1
scalar f40 = r(mean)
display "d_eia930_subba:PJM:DAY = " %20.6f f40
* f41 = d_eia930_subba:SWPP:KCPL; expected 2049.717741935484
quietly summarize value if role == "dec_eia930_subba:SWPP:KCPL"
assert r(N) == 1
scalar f41 = r(mean)
display "d_eia930_subba:SWPP:KCPL = " %20.6f f41
* f42 = d_eia930_subba:PJM:PN; expected 2165.1881720430106
quietly summarize value if role == "dec_eia930_subba:PJM:PN"
assert r(N) == 1
scalar f42 = r(mean)
display "d_eia930_subba:PJM:PN = " %20.6f f42
* f43 = d_eia930_subba:ERCO:NRTH; expected 1926.7112068965516
quietly summarize value if role == "dec_eia930_subba:ERCO:NRTH"
assert r(N) == 1
scalar f43 = r(mean)
display "d_eia930_subba:ERCO:NRTH = " %20.6f f43
* f44 = d_eia930_subba:ISNE:4007; expected 2052.5443548387098
quietly summarize value if role == "dec_eia930_subba:ISNE:4007"
assert r(N) == 1
scalar f44 = r(mean)
display "d_eia930_subba:ISNE:4007 = " %20.6f f44
* f45 = d_eia930_subba:PJM:ME; expected 1991.1666666666667
quietly summarize value if role == "dec_eia930_subba:PJM:ME"
assert r(N) == 1
scalar f45 = r(mean)
display "d_eia930_subba:PJM:ME = " %20.6f f45
* f46 = d_eia930_subba:ERCO:WEST; expected 1125.9669540229886
quietly summarize value if role == "dec_eia930_subba:ERCO:WEST"
assert r(N) == 1
scalar f46 = r(mean)
display "d_eia930_subba:ERCO:WEST = " %20.6f f46
* f47 = d_eia930_subba:SWPP:OPPD; expected 2013.9314516129032
quietly summarize value if role == "dec_eia930_subba:SWPP:OPPD"
assert r(N) == 1
scalar f47 = r(mean)
display "d_eia930_subba:SWPP:OPPD = " %20.6f f47
* f48 = d_eia930_subba:NYIS:ZONC; expected 1966.524193548387
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONC"
assert r(N) == 1
scalar f48 = r(mean)
display "d_eia930_subba:NYIS:ZONC = " %20.6f f48
* f49 = d_eia930_subba:ISNE:4006; expected 1758.494623655914
quietly summarize value if role == "dec_eia930_subba:ISNE:4006"
assert r(N) == 1
scalar f49 = r(mean)
display "d_eia930_subba:ISNE:4006 = " %20.6f f49
* f50 = d_eia930_subba:NYIS:ZONA; expected 1804.3844086021506
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONA"
assert r(N) == 1
scalar f50 = r(mean)
display "d_eia930_subba:NYIS:ZONA = " %20.6f f50
* f51 = d_eia930_subba:PJM:DUQ; expected 1536.7943548387098
quietly summarize value if role == "dec_eia930_subba:PJM:DUQ"
assert r(N) == 1
scalar f51 = r(mean)
display "d_eia930_subba:PJM:DUQ = " %20.6f f51
* f52 = d_eia930_subba:NYIS:ZONF; expected 1526.9435483870968
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONF"
assert r(N) == 1
scalar f52 = r(mean)
display "d_eia930_subba:NYIS:ZONF = " %20.6f f52
* f53 = d_eia930_subba:ISNE:4002; expected 1485.77688172043
quietly summarize value if role == "dec_eia930_subba:ISNE:4002"
assert r(N) == 1
scalar f53 = r(mean)
display "d_eia930_subba:ISNE:4002 = " %20.6f f53
* f54 = d_eia930_subba:ISNE:4001; expected 1467.6182795698924
quietly summarize value if role == "dec_eia930_subba:ISNE:4001"
assert r(N) == 1
scalar f54 = r(mean)
display "d_eia930_subba:ISNE:4001 = " %20.6f f54
* f55 = d_eia930_subba:SWPP:WFEC; expected 1200.3225806451612
quietly summarize value if role == "dec_eia930_subba:SWPP:WFEC"
assert r(N) == 1
scalar f55 = r(mean)
display "d_eia930_subba:SWPP:WFEC = " %20.6f f55
* f56 = d_eia930_subba:NYIS:ZONG; expected 1240.8440860215053
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONG"
assert r(N) == 1
scalar f56 = r(mean)
display "d_eia930_subba:NYIS:ZONG = " %20.6f f56
* f57 = d_eia930_subba:SWPP:MPS; expected 1126.005376344086
quietly summarize value if role == "dec_eia930_subba:SWPP:MPS"
assert r(N) == 1
scalar f57 = r(mean)
display "d_eia930_subba:SWPP:MPS = " %20.6f f57
* f58 = d_eia930_subba:PJM:AE; expected 1146.5766129032259
quietly summarize value if role == "dec_eia930_subba:PJM:AE"
assert r(N) == 1
scalar f58 = r(mean)
display "d_eia930_subba:PJM:AE = " %20.6f f58
* f59 = d_eia930_subba:NYIS:ZONB; expected 1191.0067204301076
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONB"
assert r(N) == 1
scalar f59 = r(mean)
display "d_eia930_subba:NYIS:ZONB = " %20.6f f59
* f60 = d_eia930_subba:PNM:PNM; expected 1157.2043010752689
quietly summarize value if role == "dec_eia930_subba:PNM:PNM"
assert r(N) == 1
scalar f60 = r(mean)
display "d_eia930_subba:PNM:PNM = " %20.6f f60
* f61 = d_eia930_subba:NYIS:ZONE; expected 1026.114247311828
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONE"
assert r(N) == 1
scalar f61 = r(mean)
display "d_eia930_subba:NYIS:ZONE = " %20.6f f61
* f62 = d_eia930_subba:ISNE:4005; expected 928.7069892473119
quietly summarize value if role == "dec_eia930_subba:ISNE:4005"
assert r(N) == 1
scalar f62 = r(mean)
display "d_eia930_subba:ISNE:4005 = " %20.6f f62
* f63 = d_eia930_subba:SWPP:EDE; expected 699.3293010752689
quietly summarize value if role == "dec_eia930_subba:SWPP:EDE"
assert r(N) == 1
scalar f63 = r(mean)
display "d_eia930_subba:SWPP:EDE = " %20.6f f63
* f64 = d_eia930_subba:SWPP:GRDA; expected 1002.9381720430108
quietly summarize value if role == "dec_eia930_subba:SWPP:GRDA"
assert r(N) == 1
scalar f64 = r(mean)
display "d_eia930_subba:SWPP:GRDA = " %20.6f f64
* f65 = d_eia930_subba:NYIS:ZONI; expected 690.0793010752689
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONI"
assert r(N) == 1
scalar f65 = r(mean)
display "d_eia930_subba:NYIS:ZONI = " %20.6f f65
* f66 = d_eia930_subba:ISNE:4003; expected 713.6747311827957
quietly summarize value if role == "dec_eia930_subba:ISNE:4003"
assert r(N) == 1
scalar f66 = r(mean)
display "d_eia930_subba:ISNE:4003 = " %20.6f f66
* f67 = d_eia930_subba:NYIS:ZOND; expected 719.5981182795699
quietly summarize value if role == "dec_eia930_subba:NYIS:ZOND"
assert r(N) == 1
scalar f67 = r(mean)
display "d_eia930_subba:NYIS:ZOND = " %20.6f f67
* f68 = d_eia930_subba:SWPP:SECI; expected 713.5551075268817
quietly summarize value if role == "dec_eia930_subba:SWPP:SECI"
assert r(N) == 1
scalar f68 = r(mean)
display "d_eia930_subba:SWPP:SECI = " %20.6f f68
* f69 = d_eia930_subba:SWPP:LES; expected 449.6639784946237
quietly summarize value if role == "dec_eia930_subba:SWPP:LES"
assert r(N) == 1
scalar f69 = r(mean)
display "d_eia930_subba:SWPP:LES = " %20.6f f69
* f70 = d_eia930_subba:SWPP:SPRM; expected 378.7755376344086
quietly summarize value if role == "dec_eia930_subba:SWPP:SPRM"
assert r(N) == 1
scalar f70 = r(mean)
display "d_eia930_subba:SWPP:SPRM = " %20.6f f70
* f71 = d_eia930_subba:NYIS:ZONH; expected 376.48252688172045
quietly summarize value if role == "dec_eia930_subba:NYIS:ZONH"
assert r(N) == 1
scalar f71 = r(mean)
display "d_eia930_subba:NYIS:ZONH = " %20.6f f71
* f72 = d_eia930_subba:PNM:TSGT; expected 283.9448924731183
quietly summarize value if role == "dec_eia930_subba:PNM:TSGT"
assert r(N) == 1
scalar f72 = r(mean)
display "d_eia930_subba:PNM:TSGT = " %20.6f f72
* f73 = d_eia930_subba:SWPP:KACY; expected 264.2244623655914
quietly summarize value if role == "dec_eia930_subba:SWPP:KACY"
assert r(N) == 1
scalar f73 = r(mean)
display "d_eia930_subba:SWPP:KACY = " %20.6f f73
* f74 = d_eia930_subba:CISO:VEA; expected 93.05510752688173
quietly summarize value if role == "dec_eia930_subba:CISO:VEA"
assert r(N) == 1
scalar f74 = r(mean)
display "d_eia930_subba:CISO:VEA = " %20.6f f74
* f75 = d_eia930_subba:PJM:RECO; expected 168.44623655913978
quietly summarize value if role == "dec_eia930_subba:PJM:RECO"
assert r(N) == 1
scalar f75 = r(mean)
display "d_eia930_subba:PJM:RECO = " %20.6f f75
* f76 = d_eia930_subba:SWPP:INDN; expected 113.1491935483871
quietly summarize value if role == "dec_eia930_subba:SWPP:INDN"
assert r(N) == 1
scalar f76 = r(mean)
display "d_eia930_subba:SWPP:INDN = " %20.6f f76
* f77 = d_eia930_subba:PNM:Frep; expected 39.041666666666664
quietly summarize value if role == "dec_eia930_subba:PNM:Frep"
assert r(N) == 1
scalar f77 = r(mean)
display "d_eia930_subba:PNM:Frep = " %20.6f f77
* f78 = d_eia930_subba:PNM:LAC; expected 63.79838709677419
quietly summarize value if role == "dec_eia930_subba:PNM:LAC"
assert r(N) == 1
scalar f78 = r(mean)
display "d_eia930_subba:PNM:LAC = " %20.6f f78
* f79 = d_eia930_subba:PNM:KCEC; expected 41.431451612903224
quietly summarize value if role == "dec_eia930_subba:PNM:KCEC"
assert r(N) == 1
scalar f79 = r(mean)
display "d_eia930_subba:PNM:KCEC = " %20.6f f79
* f80 = d_eia930_subba:PNM:KAFB; expected 49.413978494623656
quietly summarize value if role == "dec_eia930_subba:PNM:KAFB"
assert r(N) == 1
scalar f80 = r(mean)
display "d_eia930_subba:PNM:KAFB = " %20.6f f80
* f81 = d_eia930_subba:PNM:CYGA; expected 21.711021505376344
quietly summarize value if role == "dec_eia930_subba:PNM:CYGA"
assert r(N) == 1
scalar f81 = r(mean)
display "d_eia930_subba:PNM:CYGA = " %20.6f f81
* f82 = d_eia930_subba:PNM:Jica; expected 2.549731182795699
quietly summarize value if role == "dec_eia930_subba:PNM:Jica"
assert r(N) == 1
scalar f82 = r(mean)
display "d_eia930_subba:PNM:Jica = " %20.6f f82
* f83 = d_eia930_subba:PNM:ACMA; expected 2.1088709677419355
quietly summarize value if role == "dec_eia930_subba:PNM:ACMA"
assert r(N) == 1
scalar f83 = r(mean)
display "d_eia930_subba:PNM:ACMA = " %20.6f f83
* f84 = w_eia930_subba:MISO:8910; expected 29718.0
quietly summarize value if role == "win_eia930_subba:MISO:8910"
assert r(N) == 1
scalar f84 = r(mean)
display "w_eia930_subba:MISO:8910 = " %20.6f f84
* f85 = w_eia930_subba:ERCO:NCEN; expected 25808.0
quietly summarize value if role == "win_eia930_subba:ERCO:NCEN"
assert r(N) == 1
scalar f85 = r(mean)
display "w_eia930_subba:ERCO:NCEN = " %20.6f f85
* f86 = w_eia930_subba:PJM:DOM; expected 25413.0
quietly summarize value if role == "win_eia930_subba:PJM:DOM"
assert r(N) == 1
scalar f86 = r(mean)
display "w_eia930_subba:PJM:DOM = " %20.6f f86
* f87 = w_eia930_subba:PJM:AEP; expected 24205.0
quietly summarize value if role == "win_eia930_subba:PJM:AEP"
assert r(N) == 1
scalar f87 = r(mean)
display "w_eia930_subba:PJM:AEP = " %20.6f f87
* f88 = w_eia930_subba:MISO:0027; expected 22641.0
quietly summarize value if role == "win_eia930_subba:MISO:0027"
assert r(N) == 1
scalar f88 = r(mean)
display "w_eia930_subba:MISO:0027 = " %20.6f f88
* f89 = w_eia930_subba:ERCO:COAS; expected 16943.0
quietly summarize value if role == "win_eia930_subba:ERCO:COAS"
assert r(N) == 1
scalar f89 = r(mean)
display "w_eia930_subba:ERCO:COAS = " %20.6f f89
* f90 = w_eia930_subba:CISO:SCE; expected 16464.0
quietly summarize value if role == "win_eia930_subba:CISO:SCE"
assert r(N) == 1
scalar f90 = r(mean)
display "w_eia930_subba:CISO:SCE = " %20.6f f90
* f91 = w_eia930_subba:PJM:CE; expected 15115.0
quietly summarize value if role == "win_eia930_subba:PJM:CE"
assert r(N) == 1
scalar f91 = r(mean)
display "w_eia930_subba:PJM:CE = " %20.6f f91
* f92 = w_eia930_subba:MISO:0006; expected 14973.0
quietly summarize value if role == "win_eia930_subba:MISO:0006"
assert r(N) == 1
scalar f92 = r(mean)
display "w_eia930_subba:MISO:0006 = " %20.6f f92
* f93 = w_eia930_subba:MISO:0035; expected 14961.0
quietly summarize value if role == "win_eia930_subba:MISO:0035"
assert r(N) == 1
scalar f93 = r(mean)
display "w_eia930_subba:MISO:0035 = " %20.6f f93
* f94 = w_eia930_subba:MISO:0001; expected 14761.0
quietly summarize value if role == "win_eia930_subba:MISO:0001"
assert r(N) == 1
scalar f94 = r(mean)
display "w_eia930_subba:MISO:0001 = " %20.6f f94
* f95 = w_eia930_subba:ERCO:SCEN; expected 14514.0
quietly summarize value if role == "win_eia930_subba:ERCO:SCEN"
assert r(N) == 1
scalar f95 = r(mean)
display "w_eia930_subba:ERCO:SCEN = " %20.6f f95
* f96 = w_eia930_subba:CISO:PGAE; expected 13382.0
quietly summarize value if role == "win_eia930_subba:CISO:PGAE"
assert r(N) == 1
scalar f96 = r(mean)
display "w_eia930_subba:CISO:PGAE = " %20.6f f96
* f97 = w_eia930_subba:PJM:ATSI; expected 10392.0
quietly summarize value if role == "win_eia930_subba:PJM:ATSI"
assert r(N) == 1
scalar f97 = r(mean)
display "w_eia930_subba:PJM:ATSI = " %20.6f f97
* f98 = w_eia930_subba:PJM:AP; expected 9779.0
quietly summarize value if role == "win_eia930_subba:PJM:AP"
assert r(N) == 1
scalar f98 = r(mean)
display "w_eia930_subba:PJM:AP = " %20.6f f98
* f99 = w_eia930_subba:ERCO:FWES; expected 8783.0
quietly summarize value if role == "win_eia930_subba:ERCO:FWES"
assert r(N) == 1
scalar f99 = r(mean)
display "w_eia930_subba:ERCO:FWES = " %20.6f f99
* f100 = w_eia930_subba:SWPP:CSWS; expected 8486.0
quietly summarize value if role == "win_eia930_subba:SWPP:CSWS"
assert r(N) == 1
scalar f100 = r(mean)
display "w_eia930_subba:SWPP:CSWS = " %20.6f f100
* f101 = w_eia930_subba:PJM:PL; expected 7912.0
quietly summarize value if role == "win_eia930_subba:PJM:PL"
assert r(N) == 1
scalar f101 = r(mean)
display "w_eia930_subba:PJM:PL = " %20.6f f101
* f102 = w_eia930_subba:NYIS:ZONJ; expected 7800.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONJ"
assert r(N) == 1
scalar f102 = r(mean)
display "w_eia930_subba:NYIS:ZONJ = " %20.6f f102
* f103 = w_eia930_subba:MISO:0004; expected 7144.0
quietly summarize value if role == "win_eia930_subba:MISO:0004"
assert r(N) == 1
scalar f103 = r(mean)
display "w_eia930_subba:MISO:0004 = " %20.6f f103
* f104 = w_eia930_subba:PJM:PE; expected 6918.0
quietly summarize value if role == "win_eia930_subba:PJM:PE"
assert r(N) == 1
scalar f104 = r(mean)
display "w_eia930_subba:PJM:PE = " %20.6f f104
* f105 = w_eia930_subba:PJM:PS; expected 6823.0
quietly summarize value if role == "win_eia930_subba:PJM:PS"
assert r(N) == 1
scalar f105 = r(mean)
display "w_eia930_subba:PJM:PS = " %20.6f f105
* f106 = w_eia930_subba:ERCO:SOUT; expected 6560.0
quietly summarize value if role == "win_eia930_subba:ERCO:SOUT"
assert r(N) == 1
scalar f106 = r(mean)
display "w_eia930_subba:ERCO:SOUT = " %20.6f f106
* f107 = w_eia930_subba:SWPP:OKGE; expected 6142.0
quietly summarize value if role == "win_eia930_subba:SWPP:OKGE"
assert r(N) == 1
scalar f107 = r(mean)
display "w_eia930_subba:SWPP:OKGE = " %20.6f f107
* f108 = w_eia930_subba:PJM:BC; expected 6086.0
quietly summarize value if role == "win_eia930_subba:PJM:BC"
assert r(N) == 1
scalar f108 = r(mean)
display "w_eia930_subba:PJM:BC = " %20.6f f108
* f109 = w_eia930_subba:PJM:PEP; expected 5596.0
quietly summarize value if role == "win_eia930_subba:PJM:PEP"
assert r(N) == 1
scalar f109 = r(mean)
display "w_eia930_subba:PJM:PEP = " %20.6f f109
* f110 = w_eia930_subba:SWPP:WAUE; expected 5425.0
quietly summarize value if role == "win_eia930_subba:SWPP:WAUE"
assert r(N) == 1
scalar f110 = r(mean)
display "w_eia930_subba:SWPP:WAUE = " %20.6f f110
* f111 = w_eia930_subba:SWPP:WR; expected 5132.0
quietly summarize value if role == "win_eia930_subba:SWPP:WR"
assert r(N) == 1
scalar f111 = r(mean)
display "w_eia930_subba:SWPP:WR = " %20.6f f111
* f112 = w_eia930_subba:SWPP:SPS; expected 4919.0
quietly summarize value if role == "win_eia930_subba:SWPP:SPS"
assert r(N) == 1
scalar f112 = r(mean)
display "w_eia930_subba:SWPP:SPS = " %20.6f f112
* f113 = w_eia930_subba:ISNE:4004; expected 4894.0
quietly summarize value if role == "win_eia930_subba:ISNE:4004"
assert r(N) == 1
scalar f113 = r(mean)
display "w_eia930_subba:ISNE:4004 = " %20.6f f113
* f114 = w_eia930_subba:PJM:DEOK; expected 4683.0
quietly summarize value if role == "win_eia930_subba:PJM:DEOK"
assert r(N) == 1
scalar f114 = r(mean)
display "w_eia930_subba:PJM:DEOK = " %20.6f f114
* f115 = w_eia930_subba:ISNE:4008; expected 4019.0
quietly summarize value if role == "win_eia930_subba:ISNE:4008"
assert r(N) == 1
scalar f115 = r(mean)
display "w_eia930_subba:ISNE:4008 = " %20.6f f115
* f116 = w_eia930_subba:PJM:DPL; expected 3999.0
quietly summarize value if role == "win_eia930_subba:PJM:DPL"
assert r(N) == 1
scalar f116 = r(mean)
display "w_eia930_subba:PJM:DPL = " %20.6f f116
* f117 = w_eia930_subba:PJM:JC; expected 3814.0
quietly summarize value if role == "win_eia930_subba:PJM:JC"
assert r(N) == 1
scalar f117 = r(mean)
display "w_eia930_subba:PJM:JC = " %20.6f f117
* f118 = w_eia930_subba:PJM:EKPC; expected 3551.0
quietly summarize value if role == "win_eia930_subba:PJM:EKPC"
assert r(N) == 1
scalar f118 = r(mean)
display "w_eia930_subba:PJM:EKPC = " %20.6f f118
* f119 = w_eia930_subba:NYIS:ZONK; expected 3399.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONK"
assert r(N) == 1
scalar f119 = r(mean)
display "w_eia930_subba:NYIS:ZONK = " %20.6f f119
* f120 = w_eia930_subba:ERCO:EAST; expected 3294.0
quietly summarize value if role == "win_eia930_subba:ERCO:EAST"
assert r(N) == 1
scalar f120 = r(mean)
display "w_eia930_subba:ERCO:EAST = " %20.6f f120
* f121 = w_eia930_subba:CISO:SDGE; expected 3195.0
quietly summarize value if role == "win_eia930_subba:CISO:SDGE"
assert r(N) == 1
scalar f121 = r(mean)
display "w_eia930_subba:CISO:SDGE = " %20.6f f121
* f122 = w_eia930_subba:SWPP:NPPD; expected 3080.0
quietly summarize value if role == "win_eia930_subba:SWPP:NPPD"
assert r(N) == 1
scalar f122 = r(mean)
display "w_eia930_subba:SWPP:NPPD = " %20.6f f122
* f123 = w_eia930_subba:PJM:DAY; expected 3030.0
quietly summarize value if role == "win_eia930_subba:PJM:DAY"
assert r(N) == 1
scalar f123 = r(mean)
display "w_eia930_subba:PJM:DAY = " %20.6f f123
* f124 = w_eia930_subba:SWPP:KCPL; expected 3020.0
quietly summarize value if role == "win_eia930_subba:SWPP:KCPL"
assert r(N) == 1
scalar f124 = r(mean)
display "w_eia930_subba:SWPP:KCPL = " %20.6f f124
* f125 = w_eia930_subba:PJM:PN; expected 2950.0
quietly summarize value if role == "win_eia930_subba:PJM:PN"
assert r(N) == 1
scalar f125 = r(mean)
display "w_eia930_subba:PJM:PN = " %20.6f f125
* f126 = w_eia930_subba:ERCO:NRTH; expected 2844.0
quietly summarize value if role == "win_eia930_subba:ERCO:NRTH"
assert r(N) == 1
scalar f126 = r(mean)
display "w_eia930_subba:ERCO:NRTH = " %20.6f f126
* f127 = w_eia930_subba:ISNE:4007; expected 2751.0
quietly summarize value if role == "win_eia930_subba:ISNE:4007"
assert r(N) == 1
scalar f127 = r(mean)
display "w_eia930_subba:ISNE:4007 = " %20.6f f127
* f128 = w_eia930_subba:PJM:ME; expected 2664.0
quietly summarize value if role == "win_eia930_subba:PJM:ME"
assert r(N) == 1
scalar f128 = r(mean)
display "w_eia930_subba:PJM:ME = " %20.6f f128
* f129 = w_eia930_subba:ERCO:WEST; expected 2652.0
quietly summarize value if role == "win_eia930_subba:ERCO:WEST"
assert r(N) == 1
scalar f129 = r(mean)
display "w_eia930_subba:ERCO:WEST = " %20.6f f129
* f130 = w_eia930_subba:SWPP:OPPD; expected 2596.0
quietly summarize value if role == "win_eia930_subba:SWPP:OPPD"
assert r(N) == 1
scalar f130 = r(mean)
display "w_eia930_subba:SWPP:OPPD = " %20.6f f130
* f131 = w_eia930_subba:NYIS:ZONC; expected 2512.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONC"
assert r(N) == 1
scalar f131 = r(mean)
display "w_eia930_subba:NYIS:ZONC = " %20.6f f131
* f132 = w_eia930_subba:ISNE:4006; expected 2440.0
quietly summarize value if role == "win_eia930_subba:ISNE:4006"
assert r(N) == 1
scalar f132 = r(mean)
display "w_eia930_subba:ISNE:4006 = " %20.6f f132
* f133 = w_eia930_subba:NYIS:ZONA; expected 2196.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONA"
assert r(N) == 1
scalar f133 = r(mean)
display "w_eia930_subba:NYIS:ZONA = " %20.6f f133
* f134 = w_eia930_subba:PJM:DUQ; expected 1969.0
quietly summarize value if role == "win_eia930_subba:PJM:DUQ"
assert r(N) == 1
scalar f134 = r(mean)
display "w_eia930_subba:PJM:DUQ = " %20.6f f134
* f135 = w_eia930_subba:NYIS:ZONF; expected 1965.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONF"
assert r(N) == 1
scalar f135 = r(mean)
display "w_eia930_subba:NYIS:ZONF = " %20.6f f135
* f136 = w_eia930_subba:ISNE:4002; expected 1955.0
quietly summarize value if role == "win_eia930_subba:ISNE:4002"
assert r(N) == 1
scalar f136 = r(mean)
display "w_eia930_subba:ISNE:4002 = " %20.6f f136
* f137 = w_eia930_subba:ISNE:4001; expected 1945.0
quietly summarize value if role == "win_eia930_subba:ISNE:4001"
assert r(N) == 1
scalar f137 = r(mean)
display "w_eia930_subba:ISNE:4001 = " %20.6f f137
* f138 = w_eia930_subba:SWPP:WFEC; expected 1834.0
quietly summarize value if role == "win_eia930_subba:SWPP:WFEC"
assert r(N) == 1
scalar f138 = r(mean)
display "w_eia930_subba:SWPP:WFEC = " %20.6f f138
* f139 = w_eia930_subba:NYIS:ZONG; expected 1748.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONG"
assert r(N) == 1
scalar f139 = r(mean)
display "w_eia930_subba:NYIS:ZONG = " %20.6f f139
* f140 = w_eia930_subba:SWPP:MPS; expected 1744.0
quietly summarize value if role == "win_eia930_subba:SWPP:MPS"
assert r(N) == 1
scalar f140 = r(mean)
display "w_eia930_subba:SWPP:MPS = " %20.6f f140
* f141 = w_eia930_subba:PJM:AE; expected 1656.0
quietly summarize value if role == "win_eia930_subba:PJM:AE"
assert r(N) == 1
scalar f141 = r(mean)
display "w_eia930_subba:PJM:AE = " %20.6f f141
* f142 = w_eia930_subba:NYIS:ZONB; expected 1523.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONB"
assert r(N) == 1
scalar f142 = r(mean)
display "w_eia930_subba:NYIS:ZONB = " %20.6f f142
* f143 = w_eia930_subba:PNM:PNM; expected 1481.0
quietly summarize value if role == "win_eia930_subba:PNM:PNM"
assert r(N) == 1
scalar f143 = r(mean)
display "w_eia930_subba:PNM:PNM = " %20.6f f143
* f144 = w_eia930_subba:NYIS:ZONE; expected 1356.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONE"
assert r(N) == 1
scalar f144 = r(mean)
display "w_eia930_subba:NYIS:ZONE = " %20.6f f144
* f145 = w_eia930_subba:ISNE:4005; expected 1279.0
quietly summarize value if role == "win_eia930_subba:ISNE:4005"
assert r(N) == 1
scalar f145 = r(mean)
display "w_eia930_subba:ISNE:4005 = " %20.6f f145
* f146 = w_eia930_subba:SWPP:EDE; expected 1250.0
quietly summarize value if role == "win_eia930_subba:SWPP:EDE"
assert r(N) == 1
scalar f146 = r(mean)
display "w_eia930_subba:SWPP:EDE = " %20.6f f146
* f147 = w_eia930_subba:SWPP:GRDA; expected 1195.0
quietly summarize value if role == "win_eia930_subba:SWPP:GRDA"
assert r(N) == 1
scalar f147 = r(mean)
display "w_eia930_subba:SWPP:GRDA = " %20.6f f147
* f148 = w_eia930_subba:NYIS:ZONI; expected 959.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONI"
assert r(N) == 1
scalar f148 = r(mean)
display "w_eia930_subba:NYIS:ZONI = " %20.6f f148
* f149 = w_eia930_subba:ISNE:4003; expected 901.0
quietly summarize value if role == "win_eia930_subba:ISNE:4003"
assert r(N) == 1
scalar f149 = r(mean)
display "w_eia930_subba:ISNE:4003 = " %20.6f f149
* f150 = w_eia930_subba:NYIS:ZOND; expected 864.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZOND"
assert r(N) == 1
scalar f150 = r(mean)
display "w_eia930_subba:NYIS:ZOND = " %20.6f f150
* f151 = w_eia930_subba:SWPP:SECI; expected 863.0
quietly summarize value if role == "win_eia930_subba:SWPP:SECI"
assert r(N) == 1
scalar f151 = r(mean)
display "w_eia930_subba:SWPP:SECI = " %20.6f f151
* f152 = w_eia930_subba:SWPP:LES; expected 699.0
quietly summarize value if role == "win_eia930_subba:SWPP:LES"
assert r(N) == 1
scalar f152 = r(mean)
display "w_eia930_subba:SWPP:LES = " %20.6f f152
* f153 = w_eia930_subba:SWPP:SPRM; expected 543.0
quietly summarize value if role == "win_eia930_subba:SWPP:SPRM"
assert r(N) == 1
scalar f153 = r(mean)
display "w_eia930_subba:SWPP:SPRM = " %20.6f f153
* f154 = w_eia930_subba:NYIS:ZONH; expected 497.0
quietly summarize value if role == "win_eia930_subba:NYIS:ZONH"
assert r(N) == 1
scalar f154 = r(mean)
display "w_eia930_subba:NYIS:ZONH = " %20.6f f154
* f155 = w_eia930_subba:PNM:TSGT; expected 361.0
quietly summarize value if role == "win_eia930_subba:PNM:TSGT"
assert r(N) == 1
scalar f155 = r(mean)
display "w_eia930_subba:PNM:TSGT = " %20.6f f155
* f156 = w_eia930_subba:SWPP:KACY; expected 361.0
quietly summarize value if role == "win_eia930_subba:SWPP:KACY"
assert r(N) == 1
scalar f156 = r(mean)
display "w_eia930_subba:SWPP:KACY = " %20.6f f156
* f157 = w_eia930_subba:CISO:VEA; expected 226.0
quietly summarize value if role == "win_eia930_subba:CISO:VEA"
assert r(N) == 1
scalar f157 = r(mean)
display "w_eia930_subba:CISO:VEA = " %20.6f f157
* f158 = w_eia930_subba:PJM:RECO; expected 212.0
quietly summarize value if role == "win_eia930_subba:PJM:RECO"
assert r(N) == 1
scalar f158 = r(mean)
display "w_eia930_subba:PJM:RECO = " %20.6f f158
* f159 = w_eia930_subba:SWPP:INDN; expected 182.0
quietly summarize value if role == "win_eia930_subba:SWPP:INDN"
assert r(N) == 1
scalar f159 = r(mean)
display "w_eia930_subba:SWPP:INDN = " %20.6f f159
* f160 = w_eia930_subba:PNM:Frep; expected 82.0
quietly summarize value if role == "win_eia930_subba:PNM:Frep"
assert r(N) == 1
scalar f160 = r(mean)
display "w_eia930_subba:PNM:Frep = " %20.6f f160
* f161 = w_eia930_subba:PNM:LAC; expected 65.0
quietly summarize value if role == "win_eia930_subba:PNM:LAC"
assert r(N) == 1
scalar f161 = r(mean)
display "w_eia930_subba:PNM:LAC = " %20.6f f161
* f162 = w_eia930_subba:PNM:KCEC; expected 61.0
quietly summarize value if role == "win_eia930_subba:PNM:KCEC"
assert r(N) == 1
scalar f162 = r(mean)
display "w_eia930_subba:PNM:KCEC = " %20.6f f162
* f163 = w_eia930_subba:PNM:KAFB; expected 58.0
quietly summarize value if role == "win_eia930_subba:PNM:KAFB"
assert r(N) == 1
scalar f163 = r(mean)
display "w_eia930_subba:PNM:KAFB = " %20.6f f163
* f164 = w_eia930_subba:PNM:CYGA; expected 27.0
quietly summarize value if role == "win_eia930_subba:PNM:CYGA"
assert r(N) == 1
scalar f164 = r(mean)
display "w_eia930_subba:PNM:CYGA = " %20.6f f164
* f165 = w_eia930_subba:PNM:Jica; expected 3.0
quietly summarize value if role == "win_eia930_subba:PNM:Jica"
assert r(N) == 1
scalar f165 = r(mean)
display "w_eia930_subba:PNM:Jica = " %20.6f f165
* f166 = w_eia930_subba:PNM:ACMA; expected 3.0
quietly summarize value if role == "win_eia930_subba:PNM:ACMA"
assert r(N) == 1
scalar f166 = r(mean)
display "w_eia930_subba:PNM:ACMA = " %20.6f f166
