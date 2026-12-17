* Reprint the figures of question q246 of chain 920 from q246.csv (Stata; not run here).
* Which electricity company's homes paid the most for a kilowatt-hour, and which the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q246.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = eia861:10000:KS:A:SWPP_usd; expected 383015600.0
quietly summarize value if role == "eia861:10000:KS:A:SWPP_usd"
assert r(N) == 1
scalar f1 = r(mean)
display "eia861:10000:KS:A:SWPP_usd = " %20.6f f1
* f2 = eia861:10000:KS:A:SWPP_mwh; expected 2900103.0
quietly summarize value if role == "eia861:10000:KS:A:SWPP_mwh"
assert r(N) == 1
scalar f2 = r(mean)
display "eia861:10000:KS:A:SWPP_mwh = " %20.6f f2
* f3 = eia861:10000:KS:A:SWPP_usd_mwh; expected 132.06965407780345
scalar f3 = f1/f2
display "eia861:10000:KS:A:SWPP_usd_mwh = " %20.6f f3
* f4 = eia861:10000:MO:A:SWPP_usd; expected 369300600.0
quietly summarize value if role == "eia861:10000:MO:A:SWPP_usd"
assert r(N) == 1
scalar f4 = r(mean)
display "eia861:10000:MO:A:SWPP_usd = " %20.6f f4
* f5 = eia861:10000:MO:A:SWPP_mwh; expected 2710138.0
quietly summarize value if role == "eia861:10000:MO:A:SWPP_mwh"
assert r(N) == 1
scalar f5 = r(mean)
display "eia861:10000:MO:A:SWPP_mwh = " %20.6f f5
* f6 = eia861:10000:MO:A:SWPP_usd_mwh; expected 136.26634510862547
scalar f6 = f4/f5
display "eia861:10000:MO:A:SWPP_usd_mwh = " %20.6f f6
* f7 = eia861:10005:KS:A:SWPP_usd; expected 457733000.0
quietly summarize value if role == "eia861:10005:KS:A:SWPP_usd"
assert r(N) == 1
scalar f7 = r(mean)
display "eia861:10005:KS:A:SWPP_usd = " %20.6f f7
* f8 = eia861:10005:KS:A:SWPP_mwh; expected 3148617.0
quietly summarize value if role == "eia861:10005:KS:A:SWPP_mwh"
assert r(N) == 1
scalar f8 = r(mean)
display "eia861:10005:KS:A:SWPP_mwh = " %20.6f f8
* f9 = eia861:10005:KS:A:SWPP_usd_mwh; expected 145.375890430624
scalar f9 = f7/f8
display "eia861:10005:KS:A:SWPP_usd_mwh = " %20.6f f9
* f10 = eia861:1015:TX:A:ERCO_usd; expected 687956400.0
quietly summarize value if role == "eia861:1015:TX:A:ERCO_usd"
assert r(N) == 1
scalar f10 = r(mean)
display "eia861:1015:TX:A:ERCO_usd = " %20.6f f10
* f11 = eia861:1015:TX:A:ERCO_mwh; expected 5234369.0
quietly summarize value if role == "eia861:1015:TX:A:ERCO_mwh"
assert r(N) == 1
scalar f11 = r(mean)
display "eia861:1015:TX:A:ERCO_mwh = " %20.6f f11
* f12 = eia861:1015:TX:A:ERCO_usd_mwh; expected 131.4306270727188
scalar f12 = f10/f11
display "eia861:1015:TX:A:ERCO_usd_mwh = " %20.6f f12
* f13 = eia861:10171:KY:A:LGEE_usd; expected 754415100.0
quietly summarize value if role == "eia861:10171:KY:A:LGEE_usd"
assert r(N) == 1
scalar f13 = r(mean)
display "eia861:10171:KY:A:LGEE_usd = " %20.6f f13
* f14 = eia861:10171:KY:A:LGEE_mwh; expected 6341933.0
quietly summarize value if role == "eia861:10171:KY:A:LGEE_mwh"
assert r(N) == 1
scalar f14 = r(mean)
display "eia861:10171:KY:A:LGEE_mwh = " %20.6f f14
* f15 = eia861:10171:KY:A:LGEE_usd_mwh; expected 118.95664933703966
scalar f15 = f13/f14
display "eia861:10171:KY:A:LGEE_usd_mwh = " %20.6f f15
* f16 = eia861:10421:TN:A:TVA_usd; expected 361994000.0
quietly summarize value if role == "eia861:10421:TN:A:TVA_usd"
assert r(N) == 1
scalar f16 = r(mean)
display "eia861:10421:TN:A:TVA_usd = " %20.6f f16
* f17 = eia861:10421:TN:A:TVA_mwh; expected 2617103.0
quietly summarize value if role == "eia861:10421:TN:A:TVA_mwh"
assert r(N) == 1
scalar f17 = r(mean)
display "eia861:10421:TN:A:TVA_mwh = " %20.6f f17
* f18 = eia861:10421:TN:A:TVA_usd_mwh; expected 138.31859120561936
scalar f18 = f16/f17
display "eia861:10421:TN:A:TVA_usd_mwh = " %20.6f f18
* f19 = eia861:10623:FL:A:FMPP_usd; expected 200068000.0
quietly summarize value if role == "eia861:10623:FL:A:FMPP_usd"
assert r(N) == 1
scalar f19 = r(mean)
display "eia861:10623:FL:A:FMPP_usd = " %20.6f f19
* f20 = eia861:10623:FL:A:FMPP_mwh; expected 1705280.0
quietly summarize value if role == "eia861:10623:FL:A:FMPP_mwh"
assert r(N) == 1
scalar f20 = r(mean)
display "eia861:10623:FL:A:FMPP_mwh = " %20.6f f20
* f21 = eia861:10623:FL:A:FMPP_usd_mwh; expected 117.32266841808969
scalar f21 = f19/f20
display "eia861:10623:FL:A:FMPP_usd_mwh = " %20.6f f21
* f22 = eia861:10857:FL:A:FPL_usd; expected 474053800.0
quietly summarize value if role == "eia861:10857:FL:A:FPL_usd"
assert r(N) == 1
scalar f22 = r(mean)
display "eia861:10857:FL:A:FPL_usd = " %20.6f f22
* f23 = eia861:10857:FL:A:FPL_mwh; expected 3337642.0
quietly summarize value if role == "eia861:10857:FL:A:FPL_mwh"
assert r(N) == 1
scalar f23 = r(mean)
display "eia861:10857:FL:A:FPL_mwh = " %20.6f f23
* f24 = eia861:10857:FL:A:FPL_usd_mwh; expected 142.0325487275148
scalar f24 = f22/f23
display "eia861:10857:FL:A:FPL_usd_mwh = " %20.6f f24
* f25 = eia861:11018:NE:A:SWPP_usd; expected 153700500.0
quietly summarize value if role == "eia861:11018:NE:A:SWPP_usd"
assert r(N) == 1
scalar f25 = r(mean)
display "eia861:11018:NE:A:SWPP_usd = " %20.6f f25
* f26 = eia861:11018:NE:A:SWPP_mwh; expected 1378273.0
quietly summarize value if role == "eia861:11018:NE:A:SWPP_mwh"
assert r(N) == 1
scalar f26 = r(mean)
display "eia861:11018:NE:A:SWPP_mwh = " %20.6f f26
* f27 = eia861:11018:NE:A:SWPP_usd_mwh; expected 111.51673144580211
scalar f27 = f25/f26
display "eia861:11018:NE:A:SWPP_usd_mwh = " %20.6f f27
* f28 = eia861:11171:NY:A:NYIS_usd; expected 2412919400.0
quietly summarize value if role == "eia861:11171:NY:A:NYIS_usd"
assert r(N) == 1
scalar f28 = r(mean)
display "eia861:11171:NY:A:NYIS_usd = " %20.6f f28
* f29 = eia861:11171:NY:A:NYIS_mwh; expected 9218734.0
quietly summarize value if role == "eia861:11171:NY:A:NYIS_mwh"
assert r(N) == 1
scalar f29 = r(mean)
display "eia861:11171:NY:A:NYIS_mwh = " %20.6f f29
* f30 = eia861:11171:NY:A:NYIS_usd_mwh; expected 261.74086376719407
scalar f30 = f28/f29
display "eia861:11171:NY:A:NYIS_usd_mwh = " %20.6f f30
* f31 = eia861:11208:CA:A:LDWP_usd; expected 2109852400.0
quietly summarize value if role == "eia861:11208:CA:A:LDWP_usd"
assert r(N) == 1
scalar f31 = r(mean)
display "eia861:11208:CA:A:LDWP_usd = " %20.6f f31
* f32 = eia861:11208:CA:A:LDWP_mwh; expected 7966454.0
quietly summarize value if role == "eia861:11208:CA:A:LDWP_mwh"
assert r(N) == 1
scalar f32 = r(mean)
display "eia861:11208:CA:A:LDWP_mwh = " %20.6f f32
* f33 = eia861:11208:CA:A:LDWP_usd_mwh; expected 264.84209913218604
scalar f33 = f31/f32
display "eia861:11208:CA:A:LDWP_usd_mwh = " %20.6f f33
* f34 = eia861:11241:LA:A:MISO_usd; expected 1694005000.0
quietly summarize value if role == "eia861:11241:LA:A:MISO_usd"
assert r(N) == 1
scalar f34 = r(mean)
display "eia861:11241:LA:A:MISO_usd = " %20.6f f34
* f35 = eia861:11241:LA:A:MISO_mwh; expected 14235276.0
quietly summarize value if role == "eia861:11241:LA:A:MISO_mwh"
assert r(N) == 1
scalar f35 = r(mean)
display "eia861:11241:LA:A:MISO_mwh = " %20.6f f35
* f36 = eia861:11241:LA:A:MISO_usd_mwh; expected 119.00050269485467
scalar f36 = f34/f35
display "eia861:11241:LA:A:MISO_usd_mwh = " %20.6f f36
* f37 = eia861:11249:KY:A:LGEE_usd; expected 542032000.0
quietly summarize value if role == "eia861:11249:KY:A:LGEE_usd"
assert r(N) == 1
scalar f37 = r(mean)
display "eia861:11249:KY:A:LGEE_usd = " %20.6f f37
* f38 = eia861:11249:KY:A:LGEE_mwh; expected 4362948.0
quietly summarize value if role == "eia861:11249:KY:A:LGEE_mwh"
assert r(N) == 1
scalar f38 = r(mean)
display "eia861:11249:KY:A:LGEE_mwh = " %20.6f f38
* f39 = eia861:11249:KY:A:LGEE_usd_mwh; expected 124.23526477968566
scalar f39 = f37/f38
display "eia861:11249:KY:A:LGEE_usd_mwh = " %20.6f f39
* f40 = eia861:11479:WI:A:MISO_usd; expected 189900000.0
quietly summarize value if role == "eia861:11479:WI:A:MISO_usd"
assert r(N) == 1
scalar f40 = r(mean)
display "eia861:11479:WI:A:MISO_usd = " %20.6f f40
* f41 = eia861:11479:WI:A:MISO_mwh; expected 899781.0
quietly summarize value if role == "eia861:11479:WI:A:MISO_mwh"
assert r(N) == 1
scalar f41 = r(mean)
display "eia861:11479:WI:A:MISO_mwh = " %20.6f f41
* f42 = eia861:11479:WI:A:MISO_usd_mwh; expected 211.0513558299186
scalar f42 = f40/f41
display "eia861:11479:WI:A:MISO_usd_mwh = " %20.6f f42
* f43 = eia861:11501:TX:A:ERCO_usd; expected 218443300.0
quietly summarize value if role == "eia861:11501:TX:A:ERCO_usd"
assert r(N) == 1
scalar f43 = r(mean)
display "eia861:11501:TX:A:ERCO_usd = " %20.6f f43
* f44 = eia861:11501:TX:A:ERCO_mwh; expected 2078229.0
quietly summarize value if role == "eia861:11501:TX:A:ERCO_mwh"
assert r(N) == 1
scalar f44 = r(mean)
display "eia861:11501:TX:A:ERCO_mwh = " %20.6f f44
* f45 = eia861:11501:TX:A:ERCO_usd_mwh; expected 105.11031267487847
scalar f45 = f43/f44
display "eia861:11501:TX:A:ERCO_usd_mwh = " %20.6f f45
* f46 = eia861:1167:MD:A:PJM_usd; expected 2431819100.0
quietly summarize value if role == "eia861:1167:MD:A:PJM_usd"
assert r(N) == 1
scalar f46 = r(mean)
display "eia861:1167:MD:A:PJM_usd = " %20.6f f46
* f47 = eia861:1167:MD:A:PJM_mwh; expected 12045943.0
quietly summarize value if role == "eia861:1167:MD:A:PJM_mwh"
assert r(N) == 1
scalar f47 = r(mean)
display "eia861:1167:MD:A:PJM_mwh = " %20.6f f47
* f48 = eia861:1167:MD:A:PJM_usd_mwh; expected 201.8786823082261
scalar f48 = f46/f47
display "eia861:1167:MD:A:PJM_usd_mwh = " %20.6f f48
* f49 = eia861:1179:ME:A:ISNE_usd; expected 186550500.0
quietly summarize value if role == "eia861:1179:ME:A:ISNE_usd"
assert r(N) == 1
scalar f49 = r(mean)
display "eia861:1179:ME:A:ISNE_usd = " %20.6f f49
* f50 = eia861:1179:ME:A:ISNE_mwh; expected 603128.0
quietly summarize value if role == "eia861:1179:ME:A:ISNE_mwh"
assert r(N) == 1
scalar f50 = r(mean)
display "eia861:1179:ME:A:ISNE_mwh = " %20.6f f50
* f51 = eia861:1179:ME:A:ISNE_usd_mwh; expected 309.304989985542
scalar f51 = f49/f50
display "eia861:1179:ME:A:ISNE_usd_mwh = " %20.6f f51
* f52 = eia861:11804:MA:A:ISNE_usd; expected 861163200.0
quietly summarize value if role == "eia861:11804:MA:A:ISNE_usd"
assert r(N) == 1
scalar f52 = r(mean)
display "eia861:11804:MA:A:ISNE_usd = " %20.6f f52
* f53 = eia861:11804:MA:A:ISNE_mwh; expected 2558041.0
quietly summarize value if role == "eia861:11804:MA:A:ISNE_mwh"
assert r(N) == 1
scalar f53 = r(mean)
display "eia861:11804:MA:A:ISNE_mwh = " %20.6f f53
* f54 = eia861:11804:MA:A:ISNE_usd_mwh; expected 336.6494907626578
scalar f54 = f52/f53
display "eia861:11804:MA:A:ISNE_usd_mwh = " %20.6f f54
* f55 = eia861:12293:TN:A:TVA_usd; expected 698521000.0
quietly summarize value if role == "eia861:12293:TN:A:TVA_usd"
assert r(N) == 1
scalar f55 = r(mean)
display "eia861:12293:TN:A:TVA_usd = " %20.6f f55
* f56 = eia861:12293:TN:A:TVA_mwh; expected 5274304.0
quietly summarize value if role == "eia861:12293:TN:A:TVA_mwh"
assert r(N) == 1
scalar f56 = r(mean)
display "eia861:12293:TN:A:TVA_mwh = " %20.6f f56
* f57 = eia861:12293:TN:A:TVA_usd_mwh; expected 132.43851700622488
scalar f57 = f55/f56
display "eia861:12293:TN:A:TVA_usd_mwh = " %20.6f f57
* f58 = eia861:12341:IA:A:MISO_usd; expected 712565600.0
quietly summarize value if role == "eia861:12341:IA:A:MISO_usd"
assert r(N) == 1
scalar f58 = r(mean)
display "eia861:12341:IA:A:MISO_usd = " %20.6f f58
* f59 = eia861:12341:IA:A:MISO_mwh; expected 6354998.0
quietly summarize value if role == "eia861:12341:IA:A:MISO_mwh"
assert r(N) == 1
scalar f59 = r(mean)
display "eia861:12341:IA:A:MISO_mwh = " %20.6f f59
* f60 = eia861:12341:IA:A:MISO_usd_mwh; expected 112.12680161347022
scalar f60 = f58/f59
display "eia861:12341:IA:A:MISO_usd_mwh = " %20.6f f60
* f61 = eia861:12470:TN:A:TVA_usd; expected 603982000.0
quietly summarize value if role == "eia861:12470:TN:A:TVA_usd"
assert r(N) == 1
scalar f61 = r(mean)
display "eia861:12470:TN:A:TVA_usd = " %20.6f f61
* f62 = eia861:12470:TN:A:TVA_mwh; expected 4841728.0
quietly summarize value if role == "eia861:12470:TN:A:TVA_mwh"
assert r(N) == 1
scalar f62 = r(mean)
display "eia861:12470:TN:A:TVA_mwh = " %20.6f f62
* f63 = eia861:12470:TN:A:TVA_usd_mwh; expected 124.74513231639612
scalar f63 = f61/f62
display "eia861:12470:TN:A:TVA_usd_mwh = " %20.6f f63
* f64 = eia861:12647:MN:A:MISO_usd; expected 162153800.0
quietly summarize value if role == "eia861:12647:MN:A:MISO_usd"
assert r(N) == 1
scalar f64 = r(mean)
display "eia861:12647:MN:A:MISO_usd = " %20.6f f64
* f65 = eia861:12647:MN:A:MISO_mwh; expected 1022157.0
quietly summarize value if role == "eia861:12647:MN:A:MISO_mwh"
assert r(N) == 1
scalar f65 = r(mean)
display "eia861:12647:MN:A:MISO_mwh = " %20.6f f65
* f66 = eia861:12647:MN:A:MISO_usd_mwh; expected 158.6388392389819
scalar f66 = f64/f65
display "eia861:12647:MN:A:MISO_usd_mwh = " %20.6f f66
* f67 = eia861:12685:MS:A:MISO_usd; expected 774235100.0
quietly summarize value if role == "eia861:12685:MS:A:MISO_usd"
assert r(N) == 1
scalar f67 = r(mean)
display "eia861:12685:MS:A:MISO_usd = " %20.6f f67
* f68 = eia861:12685:MS:A:MISO_mwh; expected 5584207.0
quietly summarize value if role == "eia861:12685:MS:A:MISO_mwh"
assert r(N) == 1
scalar f68 = r(mean)
display "eia861:12685:MS:A:MISO_mwh = " %20.6f f68
* f69 = eia861:12685:MS:A:MISO_usd_mwh; expected 138.6472779393744
scalar f69 = f67/f68
display "eia861:12685:MS:A:MISO_usd_mwh = " %20.6f f69
* f70 = eia861:12686:MS:A:SOCO_usd; expected 339152900.0
quietly summarize value if role == "eia861:12686:MS:A:SOCO_usd"
assert r(N) == 1
scalar f70 = r(mean)
display "eia861:12686:MS:A:SOCO_usd = " %20.6f f70
* f71 = eia861:12686:MS:A:SOCO_mwh; expected 2161581.0
quietly summarize value if role == "eia861:12686:MS:A:SOCO_mwh"
assert r(N) == 1
scalar f71 = r(mean)
display "eia861:12686:MS:A:SOCO_mwh = " %20.6f f71
* f72 = eia861:12686:MS:A:SOCO_usd_mwh; expected 156.9003891133388
scalar f72 = f70/f71
display "eia861:12686:MS:A:SOCO_usd_mwh = " %20.6f f72
* f73 = eia861:12698:MO:A:SWPP_usd; expected 446223100.0
quietly summarize value if role == "eia861:12698:MO:A:SWPP_usd"
assert r(N) == 1
scalar f73 = r(mean)
display "eia861:12698:MO:A:SWPP_usd = " %20.6f f73
* f74 = eia861:12698:MO:A:SWPP_mwh; expected 3688333.0
quietly summarize value if role == "eia861:12698:MO:A:SWPP_mwh"
assert r(N) == 1
scalar f74 = r(mean)
display "eia861:12698:MO:A:SWPP_mwh = " %20.6f f74
* f75 = eia861:12698:MO:A:SWPP_usd_mwh; expected 120.98232453523042
scalar f75 = f73/f74
display "eia861:12698:MO:A:SWPP_usd_mwh = " %20.6f f75
* f76 = eia861:12745:CA:A:BANC_usd; expected 217386500.0
quietly summarize value if role == "eia861:12745:CA:A:BANC_usd"
assert r(N) == 1
scalar f76 = r(mean)
display "eia861:12745:CA:A:BANC_usd = " %20.6f f76
* f77 = eia861:12745:CA:A:BANC_mwh; expected 943780.0
quietly summarize value if role == "eia861:12745:CA:A:BANC_mwh"
assert r(N) == 1
scalar f77 = r(mean)
display "eia861:12745:CA:A:BANC_mwh = " %20.6f f77
* f78 = eia861:12745:CA:A:BANC_usd_mwh; expected 230.3359893195448
scalar f78 = f76/f77
display "eia861:12745:CA:A:BANC_usd_mwh = " %20.6f f78
* f79 = eia861:12796:WV:A:PJM_usd; expected 534866600.0
quietly summarize value if role == "eia861:12796:WV:A:PJM_usd"
assert r(N) == 1
scalar f79 = r(mean)
display "eia861:12796:WV:A:PJM_usd = " %20.6f f79
* f80 = eia861:12796:WV:A:PJM_mwh; expected 3738727.0
quietly summarize value if role == "eia861:12796:WV:A:PJM_mwh"
assert r(N) == 1
scalar f80 = r(mean)
display "eia861:12796:WV:A:PJM_mwh = " %20.6f f80
* f81 = eia861:12796:WV:A:PJM_usd_mwh; expected 143.0611542377927
scalar f81 = f79/f80
display "eia861:12796:WV:A:PJM_usd_mwh = " %20.6f f81
* f82 = eia861:12825:MT:A:NWMT_usd; expected 408352000.0
quietly summarize value if role == "eia861:12825:MT:A:NWMT_usd"
assert r(N) == 1
scalar f82 = r(mean)
display "eia861:12825:MT:A:NWMT_usd = " %20.6f f82
* f83 = eia861:12825:MT:A:NWMT_mwh; expected 2831009.0
quietly summarize value if role == "eia861:12825:MT:A:NWMT_mwh"
assert r(N) == 1
scalar f83 = r(mean)
display "eia861:12825:MT:A:NWMT_mwh = " %20.6f f83
* f84 = eia861:12825:MT:A:NWMT_usd_mwh; expected 144.2425651066457
scalar f84 = f82/f83
display "eia861:12825:MT:A:NWMT_usd_mwh = " %20.6f f84
* f85 = eia861:13214:RI:A:ISNE_usd; expected 674079500.0
quietly summarize value if role == "eia861:13214:RI:A:ISNE_usd"
assert r(N) == 1
scalar f85 = r(mean)
display "eia861:13214:RI:A:ISNE_usd = " %20.6f f85
* f86 = eia861:13214:RI:A:ISNE_mwh; expected 2288894.0
quietly summarize value if role == "eia861:13214:RI:A:ISNE_mwh"
assert r(N) == 1
scalar f86 = r(mean)
display "eia861:13214:RI:A:ISNE_mwh = " %20.6f f86
* f87 = eia861:13214:RI:A:ISNE_usd_mwh; expected 294.5000948056135
scalar f87 = f85/f86
display "eia861:13214:RI:A:ISNE_usd_mwh = " %20.6f f87
* f88 = eia861:13216:TN:A:TVA_usd; expected 744281000.0
quietly summarize value if role == "eia861:13216:TN:A:TVA_usd"
assert r(N) == 1
scalar f88 = r(mean)
display "eia861:13216:TN:A:TVA_usd = " %20.6f f88
* f89 = eia861:13216:TN:A:TVA_mwh; expected 5300875.0
quietly summarize value if role == "eia861:13216:TN:A:TVA_mwh"
assert r(N) == 1
scalar f89 = r(mean)
display "eia861:13216:TN:A:TVA_mwh = " %20.6f f89
* f90 = eia861:13216:TN:A:TVA_usd_mwh; expected 140.40719692503595
scalar f90 = f88/f89
display "eia861:13216:TN:A:TVA_usd_mwh = " %20.6f f90
* f91 = eia861:13407:NV:A:NEVP_usd; expected 1287134300.0
quietly summarize value if role == "eia861:13407:NV:A:NEVP_usd"
assert r(N) == 1
scalar f91 = r(mean)
display "eia861:13407:NV:A:NEVP_usd = " %20.6f f91
* f92 = eia861:13407:NV:A:NEVP_mwh; expected 9838651.0
quietly summarize value if role == "eia861:13407:NV:A:NEVP_mwh"
assert r(N) == 1
scalar f92 = r(mean)
display "eia861:13407:NV:A:NEVP_mwh = " %20.6f f92
* f93 = eia861:13407:NV:A:NEVP_usd_mwh; expected 130.8242664568547
scalar f93 = f91/f92
display "eia861:13407:NV:A:NEVP_usd_mwh = " %20.6f f93
* f94 = eia861:13478:LA:A:MISO_usd; expected 312496100.0
quietly summarize value if role == "eia861:13478:LA:A:MISO_usd"
assert r(N) == 1
scalar f94 = r(mean)
display "eia861:13478:LA:A:MISO_usd = " %20.6f f94
* f95 = eia861:13478:LA:A:MISO_mwh; expected 2367498.0
quietly summarize value if role == "eia861:13478:LA:A:MISO_mwh"
assert r(N) == 1
scalar f95 = r(mean)
display "eia861:13478:LA:A:MISO_mwh = " %20.6f f95
* f96 = eia861:13478:LA:A:MISO_usd_mwh; expected 131.99424033304356
scalar f96 = f94/f95
display "eia861:13478:LA:A:MISO_usd_mwh = " %20.6f f96
* f97 = eia861:13511:NY:A:NYIS_usd; expected 1507871500.0
quietly summarize value if role == "eia861:13511:NY:A:NYIS_usd"
assert r(N) == 1
scalar f97 = r(mean)
display "eia861:13511:NY:A:NYIS_usd = " %20.6f f97
* f98 = eia861:13511:NY:A:NYIS_mwh; expected 6676128.0
quietly summarize value if role == "eia861:13511:NY:A:NYIS_mwh"
assert r(N) == 1
scalar f98 = r(mean)
display "eia861:13511:NY:A:NYIS_mwh = " %20.6f f98
* f99 = eia861:13511:NY:A:NYIS_usd_mwh; expected 225.8601842265457
scalar f99 = f97/f98
display "eia861:13511:NY:A:NYIS_usd_mwh = " %20.6f f99
* f100 = eia861:13573:NY:A:NYIS_usd; expected 2256339300.0
quietly summarize value if role == "eia861:13573:NY:A:NYIS_usd"
assert r(N) == 1
scalar f100 = r(mean)
display "eia861:13573:NY:A:NYIS_usd = " %20.6f f100
* f101 = eia861:13573:NY:A:NYIS_mwh; expected 11345908.0
quietly summarize value if role == "eia861:13573:NY:A:NYIS_mwh"
assert r(N) == 1
scalar f101 = r(mean)
display "eia861:13573:NY:A:NYIS_mwh = " %20.6f f101
* f102 = eia861:13573:NY:A:NYIS_usd_mwh; expected 198.86811174566196
scalar f102 = f100/f101
display "eia861:13573:NY:A:NYIS_usd_mwh = " %20.6f f102
* f103 = eia861:13640:VA:A:PJM_usd; expected 291871000.0
quietly summarize value if role == "eia861:13640:VA:A:PJM_usd"
assert r(N) == 1
scalar f103 = r(mean)
display "eia861:13640:VA:A:PJM_usd = " %20.6f f103
* f104 = eia861:13640:VA:A:PJM_mwh; expected 2315771.0
quietly summarize value if role == "eia861:13640:VA:A:PJM_mwh"
assert r(N) == 1
scalar f104 = r(mean)
display "eia861:13640:VA:A:PJM_mwh = " %20.6f f104
* f105 = eia861:13640:VA:A:PJM_usd_mwh; expected 126.03620997067499
scalar f105 = f103/f104
display "eia861:13640:VA:A:PJM_usd_mwh = " %20.6f f105
* f106 = eia861:13756:IN:A:MISO_usd; expected 771372000.0
quietly summarize value if role == "eia861:13756:IN:A:MISO_usd"
assert r(N) == 1
scalar f106 = r(mean)
display "eia861:13756:IN:A:MISO_usd = " %20.6f f106
* f107 = eia861:13756:IN:A:MISO_mwh; expected 3498927.0
quietly summarize value if role == "eia861:13756:IN:A:MISO_mwh"
assert r(N) == 1
scalar f107 = r(mean)
display "eia861:13756:IN:A:MISO_mwh = " %20.6f f107
* f108 = eia861:13756:IN:A:MISO_usd_mwh; expected 220.45958661040942
scalar f108 = f106/f107
display "eia861:13756:IN:A:MISO_usd_mwh = " %20.6f f108
* f109 = eia861:13780:WI:A:MISO_usd; expected 301662500.0
quietly summarize value if role == "eia861:13780:WI:A:MISO_usd"
assert r(N) == 1
scalar f109 = r(mean)
display "eia861:13780:WI:A:MISO_usd = " %20.6f f109
* f110 = eia861:13780:WI:A:MISO_mwh; expected 1939313.0
quietly summarize value if role == "eia861:13780:WI:A:MISO_mwh"
assert r(N) == 1
scalar f110 = r(mean)
display "eia861:13780:WI:A:MISO_mwh = " %20.6f f110
* f111 = eia861:13780:WI:A:MISO_usd_mwh; expected 155.55121839538023
scalar f111 = f109/f110
display "eia861:13780:WI:A:MISO_usd_mwh = " %20.6f f111
* f112 = eia861:13781:MN:A:MISO_usd; expected 1566312100.0
quietly summarize value if role == "eia861:13781:MN:A:MISO_usd"
assert r(N) == 1
scalar f112 = r(mean)
display "eia861:13781:MN:A:MISO_usd = " %20.6f f112
* f113 = eia861:13781:MN:A:MISO_mwh; expected 9174510.0
quietly summarize value if role == "eia861:13781:MN:A:MISO_mwh"
assert r(N) == 1
scalar f113 = r(mean)
display "eia861:13781:MN:A:MISO_mwh = " %20.6f f113
* f114 = eia861:13781:MN:A:MISO_usd_mwh; expected 170.72433296165136
scalar f114 = f112/f113
display "eia861:13781:MN:A:MISO_usd_mwh = " %20.6f f114
* f115 = eia861:13998:OH:A:PJM_usd; expected 418629100.0
quietly summarize value if role == "eia861:13998:OH:A:PJM_usd"
assert r(N) == 1
scalar f115 = r(mean)
display "eia861:13998:OH:A:PJM_usd = " %20.6f f115
* f116 = eia861:13998:OH:A:PJM_mwh; expected 2615464.0
quietly summarize value if role == "eia861:13998:OH:A:PJM_mwh"
assert r(N) == 1
scalar f116 = r(mean)
display "eia861:13998:OH:A:PJM_mwh = " %20.6f f116
* f117 = eia861:13998:OH:A:PJM_usd_mwh; expected 160.0592093792918
scalar f117 = f115/f116
display "eia861:13998:OH:A:PJM_usd_mwh = " %20.6f f117
* f118 = eia861:14006:OH:A:PJM_usd; expected 1155662000.0
quietly summarize value if role == "eia861:14006:OH:A:PJM_usd"
assert r(N) == 1
scalar f118 = r(mean)
display "eia861:14006:OH:A:PJM_usd = " %20.6f f118
* f119 = eia861:14006:OH:A:PJM_mwh; expected 6091278.0
quietly summarize value if role == "eia861:14006:OH:A:PJM_mwh"
assert r(N) == 1
scalar f119 = r(mean)
display "eia861:14006:OH:A:PJM_mwh = " %20.6f f119
* f120 = eia861:14006:OH:A:PJM_usd_mwh; expected 189.7240611904431
scalar f120 = f118/f119
display "eia861:14006:OH:A:PJM_usd_mwh = " %20.6f f120
* f121 = eia861:14063:OK:A:SWPP_usd; expected 1123549200.0
quietly summarize value if role == "eia861:14063:OK:A:SWPP_usd"
assert r(N) == 1
scalar f121 = r(mean)
display "eia861:14063:OK:A:SWPP_usd = " %20.6f f121
* f122 = eia861:14063:OK:A:SWPP_mwh; expected 8993701.0
quietly summarize value if role == "eia861:14063:OK:A:SWPP_mwh"
assert r(N) == 1
scalar f122 = r(mean)
display "eia861:14063:OK:A:SWPP_mwh = " %20.6f f122
* f123 = eia861:14063:OK:A:SWPP_usd_mwh; expected 124.9262344834457
scalar f123 = f121/f122
display "eia861:14063:OK:A:SWPP_usd_mwh = " %20.6f f123
* f124 = eia861:14127:NE:A:SWPP_usd; expected 534435000.0
quietly summarize value if role == "eia861:14127:NE:A:SWPP_usd"
assert r(N) == 1
scalar f124 = r(mean)
display "eia861:14127:NE:A:SWPP_usd = " %20.6f f124
* f125 = eia861:14127:NE:A:SWPP_mwh; expected 4022579.0
quietly summarize value if role == "eia861:14127:NE:A:SWPP_mwh"
assert r(N) == 1
scalar f125 = r(mean)
display "eia861:14127:NE:A:SWPP_mwh = " %20.6f f125
* f126 = eia861:14127:NE:A:SWPP_usd_mwh; expected 132.85879531514485
scalar f126 = f124/f125
display "eia861:14127:NE:A:SWPP_usd_mwh = " %20.6f f126
* f127 = eia861:14154:NY:A:NYIS_usd; expected 422731700.0
quietly summarize value if role == "eia861:14154:NY:A:NYIS_usd"
assert r(N) == 1
scalar f127 = r(mean)
display "eia861:14154:NY:A:NYIS_usd = " %20.6f f127
* f128 = eia861:14154:NY:A:NYIS_mwh; expected 1612969.0
quietly summarize value if role == "eia861:14154:NY:A:NYIS_mwh"
assert r(N) == 1
scalar f128 = r(mean)
display "eia861:14154:NY:A:NYIS_mwh = " %20.6f f128
* f129 = eia861:14154:NY:A:NYIS_usd_mwh; expected 262.08296625663604
scalar f129 = f127/f128
display "eia861:14154:NY:A:NYIS_usd_mwh = " %20.6f f129
* f130 = eia861:14328:CA:A:CISO_usd; expected 3628763000.0
quietly summarize value if role == "eia861:14328:CA:A:CISO_usd"
assert r(N) == 1
scalar f130 = r(mean)
display "eia861:14328:CA:A:CISO_usd = " %20.6f f130
* f131 = eia861:14328:CA:A:CISO_mwh; expected 9672473.0
quietly summarize value if role == "eia861:14328:CA:A:CISO_mwh"
assert r(N) == 1
scalar f131 = r(mean)
display "eia861:14328:CA:A:CISO_mwh = " %20.6f f131
* f132 = eia861:14328:CA:A:CISO_usd_mwh; expected 375.16393170598667
scalar f132 = f130/f131
display "eia861:14328:CA:A:CISO_usd_mwh = " %20.6f f132
* f133 = eia861:14354:OR:A:PACW_usd; expected 882456400.0
quietly summarize value if role == "eia861:14354:OR:A:PACW_usd"
assert r(N) == 1
scalar f133 = r(mean)
display "eia861:14354:OR:A:PACW_usd = " %20.6f f133
* f134 = eia861:14354:OR:A:PACW_mwh; expected 5814535.0
quietly summarize value if role == "eia861:14354:OR:A:PACW_mwh"
assert r(N) == 1
scalar f134 = r(mean)
display "eia861:14354:OR:A:PACW_mwh = " %20.6f f134
* f135 = eia861:14354:OR:A:PACW_usd_mwh; expected 151.7673210325503
scalar f135 = f133/f134
display "eia861:14354:OR:A:PACW_usd_mwh = " %20.6f f135
* f136 = eia861:14354:UT:A:PACE_usd; expected 1172554700.0
quietly summarize value if role == "eia861:14354:UT:A:PACE_usd"
assert r(N) == 1
scalar f136 = r(mean)
display "eia861:14354:UT:A:PACE_usd = " %20.6f f136
* f137 = eia861:14354:UT:A:PACE_mwh; expected 8669972.0
quietly summarize value if role == "eia861:14354:UT:A:PACE_mwh"
assert r(N) == 1
scalar f137 = r(mean)
display "eia861:14354:UT:A:PACE_mwh = " %20.6f f137
* f138 = eia861:14354:UT:A:PACE_usd_mwh; expected 135.24319340362345
scalar f138 = f136/f137
display "eia861:14354:UT:A:PACE_usd_mwh = " %20.6f f138
* f139 = eia861:14354:WA:A:PACW_usd; expected 230235000.0
quietly summarize value if role == "eia861:14354:WA:A:PACW_usd"
assert r(N) == 1
scalar f139 = r(mean)
display "eia861:14354:WA:A:PACW_usd = " %20.6f f139
* f140 = eia861:14354:WA:A:PACW_mwh; expected 1606388.0
quietly summarize value if role == "eia861:14354:WA:A:PACW_mwh"
assert r(N) == 1
scalar f140 = r(mean)
display "eia861:14354:WA:A:PACW_mwh = " %20.6f f140
* f141 = eia861:14354:WA:A:PACW_usd_mwh; expected 143.3246513295667
scalar f141 = f139/f140
display "eia861:14354:WA:A:PACW_usd_mwh = " %20.6f f141
* f142 = eia861:14354:WY:A:PACE_usd; expected 152839800.0
quietly summarize value if role == "eia861:14354:WY:A:PACE_usd"
assert r(N) == 1
scalar f142 = r(mean)
display "eia861:14354:WY:A:PACE_usd = " %20.6f f142
* f143 = eia861:14354:WY:A:PACE_mwh; expected 1010338.0
quietly summarize value if role == "eia861:14354:WY:A:PACE_mwh"
assert r(N) == 1
scalar f143 = r(mean)
display "eia861:14354:WY:A:PACE_mwh = " %20.6f f143
* f144 = eia861:14354:WY:A:PACE_usd_mwh; expected 151.27590964607884
scalar f144 = f142/f143
display "eia861:14354:WY:A:PACE_usd_mwh = " %20.6f f144
* f145 = eia861:14610:FL:A:FMPP_usd; expected 393106000.0
quietly summarize value if role == "eia861:14610:FL:A:FMPP_usd"
assert r(N) == 1
scalar f145 = r(mean)
display "eia861:14610:FL:A:FMPP_usd = " %20.6f f145
* f146 = eia861:14610:FL:A:FMPP_mwh; expected 2974559.0
quietly summarize value if role == "eia861:14610:FL:A:FMPP_mwh"
assert r(N) == 1
scalar f146 = r(mean)
display "eia861:14610:FL:A:FMPP_mwh = " %20.6f f146
* f147 = eia861:14610:FL:A:FMPP_usd_mwh; expected 132.15606078077457
scalar f147 = f145/f146
display "eia861:14610:FL:A:FMPP_usd_mwh = " %20.6f f147
* f148 = eia861:14626:TX:A:ERCO_usd; expected 773716900.0
quietly summarize value if role == "eia861:14626:TX:A:ERCO_usd"
assert r(N) == 1
scalar f148 = r(mean)
display "eia861:14626:TX:A:ERCO_usd = " %20.6f f148
* f149 = eia861:14626:TX:A:ERCO_mwh; expected 6067482.0
quietly summarize value if role == "eia861:14626:TX:A:ERCO_mwh"
assert r(N) == 1
scalar f149 = r(mean)
display "eia861:14626:TX:A:ERCO_mwh = " %20.6f f149
* f150 = eia861:14626:TX:A:ERCO_usd_mwh; expected 127.51861480594421
scalar f150 = f148/f149
display "eia861:14626:TX:A:ERCO_usd_mwh = " %20.6f f150
* f151 = eia861:14715:PA:A:PJM_usd; expected 1643070300.0
quietly summarize value if role == "eia861:14715:PA:A:PJM_usd"
assert r(N) == 1
scalar f151 = r(mean)
display "eia861:14715:PA:A:PJM_usd = " %20.6f f151
* f152 = eia861:14715:PA:A:PJM_mwh; expected 8834260.0
quietly summarize value if role == "eia861:14715:PA:A:PJM_mwh"
assert r(N) == 1
scalar f152 = r(mean)
display "eia861:14715:PA:A:PJM_mwh = " %20.6f f152
* f153 = eia861:14715:PA:A:PJM_usd_mwh; expected 185.98844724968475
scalar f153 = f151/f152
display "eia861:14715:PA:A:PJM_usd_mwh = " %20.6f f153
* f154 = eia861:14940:PA:A:PJM_usd; expected 2000825000.0
quietly summarize value if role == "eia861:14940:PA:A:PJM_usd"
assert r(N) == 1
scalar f154 = r(mean)
display "eia861:14940:PA:A:PJM_usd = " %20.6f f154
* f155 = eia861:14940:PA:A:PJM_mwh; expected 11105844.0
quietly summarize value if role == "eia861:14940:PA:A:PJM_mwh"
assert r(N) == 1
scalar f155 = r(mean)
display "eia861:14940:PA:A:PJM_mwh = " %20.6f f155
* f156 = eia861:14940:PA:A:PJM_usd_mwh; expected 180.1596528818521
scalar f156 = f154/f155
display "eia861:14940:PA:A:PJM_usd_mwh = " %20.6f f156
* f157 = eia861:15248:OR:A:PGE_usd; expected 1427685000.0
quietly summarize value if role == "eia861:15248:OR:A:PGE_usd"
assert r(N) == 1
scalar f157 = r(mean)
display "eia861:15248:OR:A:PGE_usd = " %20.6f f157
* f158 = eia861:15248:OR:A:PGE_mwh; expected 7596298.0
quietly summarize value if role == "eia861:15248:OR:A:PGE_mwh"
assert r(N) == 1
scalar f158 = r(mean)
display "eia861:15248:OR:A:PGE_mwh = " %20.6f f158
* f159 = eia861:15248:OR:A:PGE_usd_mwh; expected 187.94483839364912
scalar f159 = f157/f158
display "eia861:15248:OR:A:PGE_usd_mwh = " %20.6f f159
* f160 = eia861:15263:MD:A:PJM_usd; expected 521446400.0
quietly summarize value if role == "eia861:15263:MD:A:PJM_usd"
assert r(N) == 1
scalar f160 = r(mean)
display "eia861:15263:MD:A:PJM_usd = " %20.6f f160
* f161 = eia861:15263:MD:A:PJM_mwh; expected 3377875.0
quietly summarize value if role == "eia861:15263:MD:A:PJM_mwh"
assert r(N) == 1
scalar f161 = r(mean)
display "eia861:15263:MD:A:PJM_mwh = " %20.6f f161
* f162 = eia861:15263:MD:A:PJM_usd_mwh; expected 154.3711356992192
scalar f162 = f160/f161
display "eia861:15263:MD:A:PJM_usd_mwh = " %20.6f f162
* f163 = eia861:15263:WV:A:PJM_usd; expected 272670500.0
quietly summarize value if role == "eia861:15263:WV:A:PJM_usd"
assert r(N) == 1
scalar f163 = r(mean)
display "eia861:15263:WV:A:PJM_usd = " %20.6f f163
* f164 = eia861:15263:WV:A:PJM_mwh; expected 2081754.0
quietly summarize value if role == "eia861:15263:WV:A:PJM_mwh"
assert r(N) == 1
scalar f164 = r(mean)
display "eia861:15263:WV:A:PJM_mwh = " %20.6f f164
* f165 = eia861:15263:WV:A:PJM_usd_mwh; expected 130.9811341781978
scalar f165 = f163/f164
display "eia861:15263:WV:A:PJM_usd_mwh = " %20.6f f165
* f166 = eia861:15270:DC:A:PJM_usd; expected 430671500.0
quietly summarize value if role == "eia861:15270:DC:A:PJM_usd"
assert r(N) == 1
scalar f166 = r(mean)
display "eia861:15270:DC:A:PJM_usd = " %20.6f f166
* f167 = eia861:15270:DC:A:PJM_mwh; expected 2073701.0
quietly summarize value if role == "eia861:15270:DC:A:PJM_mwh"
assert r(N) == 1
scalar f167 = r(mean)
display "eia861:15270:DC:A:PJM_mwh = " %20.6f f167
* f168 = eia861:15270:DC:A:PJM_usd_mwh; expected 207.68254439767352
scalar f168 = f166/f167
display "eia861:15270:DC:A:PJM_usd_mwh = " %20.6f f168
* f169 = eia861:15270:MD:A:PJM_usd; expected 1157217800.0
quietly summarize value if role == "eia861:15270:MD:A:PJM_usd"
assert r(N) == 1
scalar f169 = r(mean)
display "eia861:15270:MD:A:PJM_usd = " %20.6f f169
* f170 = eia861:15270:MD:A:PJM_mwh; expected 5322637.0
quietly summarize value if role == "eia861:15270:MD:A:PJM_mwh"
assert r(N) == 1
scalar f170 = r(mean)
display "eia861:15270:MD:A:PJM_mwh = " %20.6f f170
* f171 = eia861:15270:MD:A:PJM_usd_mwh; expected 217.41437561870177
scalar f171 = f169/f170
display "eia861:15270:MD:A:PJM_usd_mwh = " %20.6f f171
* f172 = eia861:15466:CO:A:PSCO_usd; expected 1538483800.0
quietly summarize value if role == "eia861:15466:CO:A:PSCO_usd"
assert r(N) == 1
scalar f172 = r(mean)
display "eia861:15466:CO:A:PSCO_usd = " %20.6f f172
* f173 = eia861:15466:CO:A:PSCO_mwh; expected 9674324.0
quietly summarize value if role == "eia861:15466:CO:A:PSCO_mwh"
assert r(N) == 1
scalar f173 = r(mean)
display "eia861:15466:CO:A:PSCO_mwh = " %20.6f f173
* f174 = eia861:15466:CO:A:PSCO_usd_mwh; expected 159.0275248172379
scalar f174 = f172/f173
display "eia861:15466:CO:A:PSCO_usd_mwh = " %20.6f f174
* f175 = eia861:15470:IN:A:MISO_usd; expected 1441596000.0
quietly summarize value if role == "eia861:15470:IN:A:MISO_usd"
assert r(N) == 1
scalar f175 = r(mean)
display "eia861:15470:IN:A:MISO_usd = " %20.6f f175
* f176 = eia861:15470:IN:A:MISO_mwh; expected 9625405.0
quietly summarize value if role == "eia861:15470:IN:A:MISO_mwh"
assert r(N) == 1
scalar f176 = r(mean)
display "eia861:15470:IN:A:MISO_mwh = " %20.6f f176
* f177 = eia861:15470:IN:A:MISO_usd_mwh; expected 149.76990578578253
scalar f177 = f175/f176
display "eia861:15470:IN:A:MISO_usd_mwh = " %20.6f f177
* f178 = eia861:15472:NH:A:ISNE_usd; expected 473663200.0
quietly summarize value if role == "eia861:15472:NH:A:ISNE_usd"
assert r(N) == 1
scalar f178 = r(mean)
display "eia861:15472:NH:A:ISNE_usd = " %20.6f f178
* f179 = eia861:15472:NH:A:ISNE_mwh; expected 1959775.0
quietly summarize value if role == "eia861:15472:NH:A:ISNE_mwh"
assert r(N) == 1
scalar f179 = r(mean)
display "eia861:15472:NH:A:ISNE_mwh = " %20.6f f179
* f180 = eia861:15472:NH:A:ISNE_usd_mwh; expected 241.69264328813256
scalar f180 = f178/f179
display "eia861:15472:NH:A:ISNE_usd_mwh = " %20.6f f180
* f181 = eia861:15473:NM:A:PNM_usd; expected 541563600.0
quietly summarize value if role == "eia861:15473:NM:A:PNM_usd"
assert r(N) == 1
scalar f181 = r(mean)
display "eia861:15473:NM:A:PNM_usd = " %20.6f f181
* f182 = eia861:15473:NM:A:PNM_mwh; expected 3311808.0
quietly summarize value if role == "eia861:15473:NM:A:PNM_mwh"
assert r(N) == 1
scalar f182 = r(mean)
display "eia861:15473:NM:A:PNM_mwh = " %20.6f f182
* f183 = eia861:15473:NM:A:PNM_usd_mwh; expected 163.52505942373472
scalar f183 = f181/f182
display "eia861:15473:NM:A:PNM_usd_mwh = " %20.6f f183
* f184 = eia861:15474:OK:A:SWPP_usd; expected 882058900.0
quietly summarize value if role == "eia861:15474:OK:A:SWPP_usd"
assert r(N) == 1
scalar f184 = r(mean)
display "eia861:15474:OK:A:SWPP_usd = " %20.6f f184
* f185 = eia861:15474:OK:A:SWPP_mwh; expected 6196971.0
quietly summarize value if role == "eia861:15474:OK:A:SWPP_mwh"
assert r(N) == 1
scalar f185 = r(mean)
display "eia861:15474:OK:A:SWPP_mwh = " %20.6f f185
* f186 = eia861:15474:OK:A:SWPP_usd_mwh; expected 142.33710307826195
scalar f186 = f184/f185
display "eia861:15474:OK:A:SWPP_usd_mwh = " %20.6f f186
* f187 = eia861:15477:NJ:A:PJM_usd; expected 3334125500.0
quietly summarize value if role == "eia861:15477:NJ:A:PJM_usd"
assert r(N) == 1
scalar f187 = r(mean)
display "eia861:15477:NJ:A:PJM_usd = " %20.6f f187
* f188 = eia861:15477:NJ:A:PJM_mwh; expected 13322601.0
quietly summarize value if role == "eia861:15477:NJ:A:PJM_mwh"
assert r(N) == 1
scalar f188 = r(mean)
display "eia861:15477:NJ:A:PJM_mwh = " %20.6f f188
* f189 = eia861:15477:NJ:A:PJM_usd_mwh; expected 250.2608537176787
scalar f189 = f187/f188
display "eia861:15477:NJ:A:PJM_usd_mwh = " %20.6f f189
* f190 = eia861:15500:WA:A:PSEI_usd; expected 1944566100.0
quietly summarize value if role == "eia861:15500:WA:A:PSEI_usd"
assert r(N) == 1
scalar f190 = r(mean)
display "eia861:15500:WA:A:PSEI_usd = " %20.6f f190
* f191 = eia861:15500:WA:A:PSEI_mwh; expected 11434185.0
quietly summarize value if role == "eia861:15500:WA:A:PSEI_mwh"
assert r(N) == 1
scalar f191 = r(mean)
display "eia861:15500:WA:A:PSEI_mwh = " %20.6f f191
* f192 = eia861:15500:WA:A:PSEI_usd_mwh; expected 170.06599945689177
scalar f192 = f190/f191
display "eia861:15500:WA:A:PSEI_usd_mwh = " %20.6f f192
* f193 = eia861:16088:CA:A:CISO_usd; expected 163995000.0
quietly summarize value if role == "eia861:16088:CA:A:CISO_usd"
assert r(N) == 1
scalar f193 = r(mean)
display "eia861:16088:CA:A:CISO_usd = " %20.6f f193
* f194 = eia861:16088:CA:A:CISO_mwh; expected 747335.0
quietly summarize value if role == "eia861:16088:CA:A:CISO_mwh"
assert r(N) == 1
scalar f194 = r(mean)
display "eia861:16088:CA:A:CISO_mwh = " %20.6f f194
* f195 = eia861:16088:CA:A:CISO_usd_mwh; expected 219.43974255186762
scalar f195 = f193/f194
display "eia861:16088:CA:A:CISO_usd_mwh = " %20.6f f195
* f196 = eia861:1613:SC:A:SC_usd; expected 268951000.0
quietly summarize value if role == "eia861:1613:SC:A:SC_usd"
assert r(N) == 1
scalar f196 = r(mean)
display "eia861:1613:SC:A:SC_usd = " %20.6f f196
* f197 = eia861:1613:SC:A:SC_mwh; expected 1647887.0
quietly summarize value if role == "eia861:1613:SC:A:SC_mwh"
assert r(N) == 1
scalar f197 = r(mean)
display "eia861:1613:SC:A:SC_mwh = " %20.6f f197
* f198 = eia861:1613:SC:A:SC_usd_mwh; expected 163.20961328052226
scalar f198 = f196/f197
display "eia861:1613:SC:A:SC_usd_mwh = " %20.6f f198
* f199 = eia861:16183:NY:A:NYIS_usd; expected 558502900.0
quietly summarize value if role == "eia861:16183:NY:A:NYIS_usd"
assert r(N) == 1
scalar f199 = r(mean)
display "eia861:16183:NY:A:NYIS_usd = " %20.6f f199
* f200 = eia861:16183:NY:A:NYIS_mwh; expected 2537866.0
quietly summarize value if role == "eia861:16183:NY:A:NYIS_mwh"
assert r(N) == 1
scalar f200 = r(mean)
display "eia861:16183:NY:A:NYIS_mwh = " %20.6f f200
* f201 = eia861:16183:NY:A:NYIS_usd_mwh; expected 220.0679232079235
scalar f201 = f199/f200
display "eia861:16183:NY:A:NYIS_usd_mwh = " %20.6f f201
* f202 = eia861:16534:CA:A:BANC_usd; expected 904939800.0
quietly summarize value if role == "eia861:16534:CA:A:BANC_usd"
assert r(N) == 1
scalar f202 = r(mean)
display "eia861:16534:CA:A:BANC_usd = " %20.6f f202
* f203 = eia861:16534:CA:A:BANC_mwh; expected 4781689.0
quietly summarize value if role == "eia861:16534:CA:A:BANC_mwh"
assert r(N) == 1
scalar f203 = r(mean)
display "eia861:16534:CA:A:BANC_mwh = " %20.6f f203
* f204 = eia861:16534:CA:A:BANC_usd_mwh; expected 189.25107843692888
scalar f204 = f202/f203
display "eia861:16534:CA:A:BANC_usd_mwh = " %20.6f f204
* f205 = eia861:16572:AZ:A:SRP_usd; expected 2058553000.0
quietly summarize value if role == "eia861:16572:AZ:A:SRP_usd"
assert r(N) == 1
scalar f205 = r(mean)
display "eia861:16572:AZ:A:SRP_usd = " %20.6f f205
* f206 = eia861:16572:AZ:A:SRP_mwh; expected 14729479.0
quietly summarize value if role == "eia861:16572:AZ:A:SRP_mwh"
assert r(N) == 1
scalar f206 = r(mean)
display "eia861:16572:AZ:A:SRP_mwh = " %20.6f f206
* f207 = eia861:16572:AZ:A:SRP_usd_mwh; expected 139.7573532641582
scalar f207 = f205/f206
display "eia861:16572:AZ:A:SRP_usd_mwh = " %20.6f f207
* f208 = eia861:16604:TX:A:ERCO_usd; expected 1422390100.0
quietly summarize value if role == "eia861:16604:TX:A:ERCO_usd"
assert r(N) == 1
scalar f208 = r(mean)
display "eia861:16604:TX:A:ERCO_usd = " %20.6f f208
* f209 = eia861:16604:TX:A:ERCO_mwh; expected 11467604.0
quietly summarize value if role == "eia861:16604:TX:A:ERCO_mwh"
assert r(N) == 1
scalar f209 = r(mean)
display "eia861:16604:TX:A:ERCO_mwh = " %20.6f f209
* f210 = eia861:16604:TX:A:ERCO_usd_mwh; expected 124.03550907408383
scalar f210 = f208/f209
display "eia861:16604:TX:A:ERCO_usd_mwh = " %20.6f f210
* f211 = eia861:16609:CA:A:CISO_usd; expected 572945600.0
quietly summarize value if role == "eia861:16609:CA:A:CISO_usd"
assert r(N) == 1
scalar f211 = r(mean)
display "eia861:16609:CA:A:CISO_usd = " %20.6f f211
* f212 = eia861:16609:CA:A:CISO_mwh; expected 1251806.0
quietly summarize value if role == "eia861:16609:CA:A:CISO_mwh"
assert r(N) == 1
scalar f212 = r(mean)
display "eia861:16609:CA:A:CISO_mwh = " %20.6f f212
* f213 = eia861:16609:CA:A:CISO_usd_mwh; expected 457.6952019721906
scalar f213 = f211/f212
display "eia861:16609:CA:A:CISO_usd_mwh = " %20.6f f213
* f214 = eia861:16865:GA:A:SOCO_usd; expected 335125200.0
quietly summarize value if role == "eia861:16865:GA:A:SOCO_usd"
assert r(N) == 1
scalar f214 = r(mean)
display "eia861:16865:GA:A:SOCO_usd = " %20.6f f214
* f215 = eia861:16865:GA:A:SOCO_mwh; expected 2613834.0
quietly summarize value if role == "eia861:16865:GA:A:SOCO_mwh"
assert r(N) == 1
scalar f215 = r(mean)
display "eia861:16865:GA:A:SOCO_mwh = " %20.6f f215
* f216 = eia861:16865:GA:A:SOCO_usd_mwh; expected 128.2121205860816
scalar f216 = f214/f215
display "eia861:16865:GA:A:SOCO_usd_mwh = " %20.6f f216
* f217 = eia861:16868:WA:A:SCL_usd; expected 495811000.0
quietly summarize value if role == "eia861:16868:WA:A:SCL_usd"
assert r(N) == 1
scalar f217 = r(mean)
display "eia861:16868:WA:A:SCL_usd = " %20.6f f217
* f218 = eia861:16868:WA:A:SCL_mwh; expected 3364383.0
quietly summarize value if role == "eia861:16868:WA:A:SCL_mwh"
assert r(N) == 1
scalar f218 = r(mean)
display "eia861:16868:WA:A:SCL_mwh = " %20.6f f218
* f219 = eia861:16868:WA:A:SCL_usd_mwh; expected 147.37055798938468
scalar f219 = f217/f218
display "eia861:16868:WA:A:SCL_usd_mwh = " %20.6f f219
* f220 = eia861:17166:NV:A:NEVP_usd; expected 363977500.0
quietly summarize value if role == "eia861:17166:NV:A:NEVP_usd"
assert r(N) == 1
scalar f220 = r(mean)
display "eia861:17166:NV:A:NEVP_usd = " %20.6f f220
* f221 = eia861:17166:NV:A:NEVP_mwh; expected 2666452.0
quietly summarize value if role == "eia861:17166:NV:A:NEVP_mwh"
assert r(N) == 1
scalar f221 = r(mean)
display "eia861:17166:NV:A:NEVP_mwh = " %20.6f f221
* f222 = eia861:17166:NV:A:NEVP_usd_mwh; expected 136.5025509553519
scalar f222 = f220/f221
display "eia861:17166:NV:A:NEVP_usd_mwh = " %20.6f f222
* f223 = eia861:17470:WA:A:BPAT_usd; expected 475669000.0
quietly summarize value if role == "eia861:17470:WA:A:BPAT_usd"
assert r(N) == 1
scalar f223 = r(mean)
display "eia861:17470:WA:A:BPAT_usd = " %20.6f f223
* f224 = eia861:17470:WA:A:BPAT_mwh; expected 3936248.0
quietly summarize value if role == "eia861:17470:WA:A:BPAT_mwh"
assert r(N) == 1
scalar f224 = r(mean)
display "eia861:17470:WA:A:BPAT_mwh = " %20.6f f224
* f225 = eia861:17470:WA:A:BPAT_usd_mwh; expected 120.84324971394079
scalar f225 = f223/f224
display "eia861:17470:WA:A:BPAT_usd_mwh = " %20.6f f225
* f226 = eia861:17539:SC:A:SCEG_usd; expected 1448334400.0
quietly summarize value if role == "eia861:17539:SC:A:SCEG_usd"
assert r(N) == 1
scalar f226 = r(mean)
display "eia861:17539:SC:A:SCEG_usd = " %20.6f f226
* f227 = eia861:17539:SC:A:SCEG_mwh; expected 8826931.0
quietly summarize value if role == "eia861:17539:SC:A:SCEG_mwh"
assert r(N) == 1
scalar f227 = r(mean)
display "eia861:17539:SC:A:SCEG_mwh = " %20.6f f227
* f228 = eia861:17539:SC:A:SCEG_usd_mwh; expected 164.0813098006544
scalar f228 = f226/f227
display "eia861:17539:SC:A:SCEG_usd_mwh = " %20.6f f228
* f229 = eia861:17543:SC:A:SC_usd; expected 280829700.0
quietly summarize value if role == "eia861:17543:SC:A:SC_usd"
assert r(N) == 1
scalar f229 = r(mean)
display "eia861:17543:SC:A:SC_usd = " %20.6f f229
* f230 = eia861:17543:SC:A:SC_mwh; expected 2174887.0
quietly summarize value if role == "eia861:17543:SC:A:SC_mwh"
assert r(N) == 1
scalar f230 = r(mean)
display "eia861:17543:SC:A:SC_mwh = " %20.6f f230
* f231 = eia861:17543:SC:A:SC_usd_mwh; expected 129.12381194977027
scalar f231 = f229/f230
display "eia861:17543:SC:A:SC_usd_mwh = " %20.6f f231
* f232 = eia861:17609:CA:A:CISO_usd; expected 5835680000.0
quietly summarize value if role == "eia861:17609:CA:A:CISO_usd"
assert r(N) == 1
scalar f232 = r(mean)
display "eia861:17609:CA:A:CISO_usd = " %20.6f f232
* f233 = eia861:17609:CA:A:CISO_mwh; expected 18538826.0
quietly summarize value if role == "eia861:17609:CA:A:CISO_mwh"
assert r(N) == 1
scalar f233 = r(mean)
display "eia861:17609:CA:A:CISO_mwh = " %20.6f f233
* f234 = eia861:17609:CA:A:CISO_usd_mwh; expected 314.78152931582616
scalar f234 = f232/f233
display "eia861:17609:CA:A:CISO_usd_mwh = " %20.6f f234
* f235 = eia861:17633:IN:A:MISO_usd; expected 286079300.0
quietly summarize value if role == "eia861:17633:IN:A:MISO_usd"
assert r(N) == 1
scalar f235 = r(mean)
display "eia861:17633:IN:A:MISO_usd = " %20.6f f235
* f236 = eia861:17633:IN:A:MISO_mwh; expected 1446133.0
quietly summarize value if role == "eia861:17633:IN:A:MISO_mwh"
assert r(N) == 1
scalar f236 = r(mean)
display "eia861:17633:IN:A:MISO_mwh = " %20.6f f236
* f237 = eia861:17633:IN:A:MISO_usd_mwh; expected 197.823644159977
scalar f237 = f235/f236
display "eia861:17633:IN:A:MISO_usd_mwh = " %20.6f f237
* f238 = eia861:17637:MD:A:PJM_usd; expected 375894800.0
quietly summarize value if role == "eia861:17637:MD:A:PJM_usd"
assert r(N) == 1
scalar f238 = r(mean)
display "eia861:17637:MD:A:PJM_usd = " %20.6f f238
* f239 = eia861:17637:MD:A:PJM_mwh; expected 2288425.0
quietly summarize value if role == "eia861:17637:MD:A:PJM_mwh"
assert r(N) == 1
scalar f239 = r(mean)
display "eia861:17637:MD:A:PJM_mwh = " %20.6f f239
* f240 = eia861:17637:MD:A:PJM_usd_mwh; expected 164.2591738859696
scalar f240 = f238/f239
display "eia861:17637:MD:A:PJM_usd_mwh = " %20.6f f240
* f241 = eia861:17684:LA:A:MISO_usd; expected 213642000.0
quietly summarize value if role == "eia861:17684:LA:A:MISO_usd"
assert r(N) == 1
scalar f241 = r(mean)
display "eia861:17684:LA:A:MISO_usd = " %20.6f f241
* f242 = eia861:17684:LA:A:MISO_mwh; expected 1846420.0
quietly summarize value if role == "eia861:17684:LA:A:MISO_mwh"
assert r(N) == 1
scalar f242 = r(mean)
display "eia861:17684:LA:A:MISO_mwh = " %20.6f f242
* f243 = eia861:17684:LA:A:MISO_usd_mwh; expected 115.70606904171315
scalar f243 = f241/f242
display "eia861:17684:LA:A:MISO_usd_mwh = " %20.6f f243
* f244 = eia861:17698:AR:A:SWPP_usd; expected 142401500.0
quietly summarize value if role == "eia861:17698:AR:A:SWPP_usd"
assert r(N) == 1
scalar f244 = r(mean)
display "eia861:17698:AR:A:SWPP_usd = " %20.6f f244
* f245 = eia861:17698:AR:A:SWPP_mwh; expected 1172646.0
quietly summarize value if role == "eia861:17698:AR:A:SWPP_mwh"
assert r(N) == 1
scalar f245 = r(mean)
display "eia861:17698:AR:A:SWPP_mwh = " %20.6f f245
* f246 = eia861:17698:AR:A:SWPP_usd_mwh; expected 121.4360514596903
scalar f246 = f244/f245
display "eia861:17698:AR:A:SWPP_usd_mwh = " %20.6f f246
* f247 = eia861:17698:LA:A:SWPP_usd; expected 404281200.0
quietly summarize value if role == "eia861:17698:LA:A:SWPP_usd"
assert r(N) == 1
scalar f247 = r(mean)
display "eia861:17698:LA:A:SWPP_usd = " %20.6f f247
* f248 = eia861:17698:LA:A:SWPP_mwh; expected 2918228.0
quietly summarize value if role == "eia861:17698:LA:A:SWPP_mwh"
assert r(N) == 1
scalar f248 = r(mean)
display "eia861:17698:LA:A:SWPP_mwh = " %20.6f f248
* f249 = eia861:17698:LA:A:SWPP_usd_mwh; expected 138.53653655574547
scalar f249 = f247/f248
display "eia861:17698:LA:A:SWPP_usd_mwh = " %20.6f f249
* f250 = eia861:17698:TX:A:SWPP_usd; expected 275433600.0
quietly summarize value if role == "eia861:17698:TX:A:SWPP_usd"
assert r(N) == 1
scalar f250 = r(mean)
display "eia861:17698:TX:A:SWPP_usd = " %20.6f f250
* f251 = eia861:17698:TX:A:SWPP_mwh; expected 2185374.0
quietly summarize value if role == "eia861:17698:TX:A:SWPP_mwh"
assert r(N) == 1
scalar f251 = r(mean)
display "eia861:17698:TX:A:SWPP_mwh = " %20.6f f251
* f252 = eia861:17698:TX:A:SWPP_usd_mwh; expected 126.03499446776615
scalar f252 = f250/f251
display "eia861:17698:TX:A:SWPP_usd_mwh = " %20.6f f252
* f253 = eia861:17718:NM:A:SWPP_usd; expected 151934900.0
quietly summarize value if role == "eia861:17718:NM:A:SWPP_usd"
assert r(N) == 1
scalar f253 = r(mean)
display "eia861:17718:NM:A:SWPP_usd = " %20.6f f253
* f254 = eia861:17718:NM:A:SWPP_mwh; expected 1181900.0
quietly summarize value if role == "eia861:17718:NM:A:SWPP_mwh"
assert r(N) == 1
scalar f254 = r(mean)
display "eia861:17718:NM:A:SWPP_mwh = " %20.6f f254
* f255 = eia861:17718:NM:A:SWPP_usd_mwh; expected 128.55140028767238
scalar f255 = f253/f254
display "eia861:17718:NM:A:SWPP_usd_mwh = " %20.6f f255
* f256 = eia861:17718:TX:A:SWPP_usd; expected 350399000.0
quietly summarize value if role == "eia861:17718:TX:A:SWPP_usd"
assert r(N) == 1
scalar f256 = r(mean)
display "eia861:17718:TX:A:SWPP_usd = " %20.6f f256
* f257 = eia861:17718:TX:A:SWPP_mwh; expected 2514014.0
quietly summarize value if role == "eia861:17718:TX:A:SWPP_mwh"
assert r(N) == 1
scalar f257 = r(mean)
display "eia861:17718:TX:A:SWPP_mwh = " %20.6f f257
* f258 = eia861:17718:TX:A:SWPP_usd_mwh; expected 139.37830099593717
scalar f258 = f256/f257
display "eia861:17718:TX:A:SWPP_usd_mwh = " %20.6f f258
* f259 = eia861:17832:GA:A:SOCO_usd; expected 213334700.0
quietly summarize value if role == "eia861:17832:GA:A:SOCO_usd"
assert r(N) == 1
scalar f259 = r(mean)
display "eia861:17832:GA:A:SOCO_usd = " %20.6f f259
* f260 = eia861:17832:GA:A:SOCO_mwh; expected 1642222.0
quietly summarize value if role == "eia861:17832:GA:A:SOCO_mwh"
assert r(N) == 1
scalar f260 = r(mean)
display "eia861:17832:GA:A:SOCO_mwh = " %20.6f f260
* f261 = eia861:17832:GA:A:SOCO_usd_mwh; expected 129.90612718621477
scalar f261 = f259/f260
display "eia861:17832:GA:A:SOCO_usd_mwh = " %20.6f f261
* f262 = eia861:17833:MO:A:SWPP_usd; expected 128052200.0
quietly summarize value if role == "eia861:17833:MO:A:SWPP_usd"
assert r(N) == 1
scalar f262 = r(mean)
display "eia861:17833:MO:A:SWPP_usd = " %20.6f f262
* f263 = eia861:17833:MO:A:SWPP_mwh; expected 1099452.0
quietly summarize value if role == "eia861:17833:MO:A:SWPP_mwh"
assert r(N) == 1
scalar f263 = r(mean)
display "eia861:17833:MO:A:SWPP_mwh = " %20.6f f263
* f264 = eia861:17833:MO:A:SWPP_usd_mwh; expected 116.46911370391796
scalar f264 = f262/f263
display "eia861:17833:MO:A:SWPP_usd_mwh = " %20.6f f264
* f265 = eia861:18085:OH:A:PJM_usd; expected 245606900.0
quietly summarize value if role == "eia861:18085:OH:A:PJM_usd"
assert r(N) == 1
scalar f265 = r(mean)
display "eia861:18085:OH:A:PJM_usd = " %20.6f f265
* f266 = eia861:18085:OH:A:PJM_mwh; expected 1596009.0
quietly summarize value if role == "eia861:18085:OH:A:PJM_mwh"
assert r(N) == 1
scalar f266 = r(mean)
display "eia861:18085:OH:A:PJM_mwh = " %20.6f f266
* f267 = eia861:18085:OH:A:PJM_usd_mwh; expected 153.8881672973022
scalar f267 = f265/f266
display "eia861:18085:OH:A:PJM_usd_mwh = " %20.6f f267
* f268 = eia861:18304:FL:A:SEC_usd; expected 436213800.0
quietly summarize value if role == "eia861:18304:FL:A:SEC_usd"
assert r(N) == 1
scalar f268 = r(mean)
display "eia861:18304:FL:A:SEC_usd = " %20.6f f268
* f269 = eia861:18304:FL:A:SEC_mwh; expected 2912374.0
quietly summarize value if role == "eia861:18304:FL:A:SEC_mwh"
assert r(N) == 1
scalar f269 = r(mean)
display "eia861:18304:FL:A:SEC_mwh = " %20.6f f269
* f270 = eia861:18304:FL:A:SEC_usd_mwh; expected 149.779458270126
scalar f270 = f268/f269
display "eia861:18304:FL:A:SEC_usd_mwh = " %20.6f f270
* f271 = eia861:18429:WA:A:TPWR_usd; expected 224011200.0
quietly summarize value if role == "eia861:18429:WA:A:TPWR_usd"
assert r(N) == 1
scalar f271 = r(mean)
display "eia861:18429:WA:A:TPWR_usd = " %20.6f f271
* f272 = eia861:18429:WA:A:TPWR_mwh; expected 1957075.0
quietly summarize value if role == "eia861:18429:WA:A:TPWR_mwh"
assert r(N) == 1
scalar f272 = r(mean)
display "eia861:18429:WA:A:TPWR_mwh = " %20.6f f272
* f273 = eia861:18429:WA:A:TPWR_usd_mwh; expected 114.46224595378307
scalar f273 = f271/f272
display "eia861:18429:WA:A:TPWR_usd_mwh = " %20.6f f273
* f274 = eia861:18445:FL:A:TAL_usd; expected 165914000.0
quietly summarize value if role == "eia861:18445:FL:A:TAL_usd"
assert r(N) == 1
scalar f274 = r(mean)
display "eia861:18445:FL:A:TAL_usd = " %20.6f f274
* f275 = eia861:18445:FL:A:TAL_mwh; expected 1187891.0
quietly summarize value if role == "eia861:18445:FL:A:TAL_mwh"
assert r(N) == 1
scalar f275 = r(mean)
display "eia861:18445:FL:A:TAL_mwh = " %20.6f f275
* f276 = eia861:18445:FL:A:TAL_usd_mwh; expected 139.6710640959482
scalar f276 = f274/f275
display "eia861:18445:FL:A:TAL_usd_mwh = " %20.6f f276
* f277 = eia861:18454:FL:A:TEC_usd; expected 1785631900.0
quietly summarize value if role == "eia861:18454:FL:A:TEC_usd"
assert r(N) == 1
scalar f277 = r(mean)
display "eia861:18454:FL:A:TEC_usd = " %20.6f f277
* f278 = eia861:18454:FL:A:TEC_mwh; expected 10308608.0
quietly summarize value if role == "eia861:18454:FL:A:TEC_mwh"
assert r(N) == 1
scalar f278 = r(mean)
display "eia861:18454:FL:A:TEC_mwh = " %20.6f f278
* f279 = eia861:18454:FL:A:TEC_usd_mwh; expected 173.21755759846528
scalar f279 = f277/f278
display "eia861:18454:FL:A:TEC_usd_mwh = " %20.6f f279
* f280 = eia861:1892:TX:A:ERCO_usd; expected 205894000.0
quietly summarize value if role == "eia861:1892:TX:A:ERCO_usd"
assert r(N) == 1
scalar f280 = r(mean)
display "eia861:1892:TX:A:ERCO_usd = " %20.6f f280
* f281 = eia861:1892:TX:A:ERCO_mwh; expected 1777035.0
quietly summarize value if role == "eia861:1892:TX:A:ERCO_mwh"
assert r(N) == 1
scalar f281 = r(mean)
display "eia861:1892:TX:A:ERCO_mwh = " %20.6f f281
* f282 = eia861:1892:TX:A:ERCO_usd_mwh; expected 115.86378433739347
scalar f282 = f280/f281
display "eia861:1892:TX:A:ERCO_usd_mwh = " %20.6f f282
* f283 = eia861:19159:TX:A:ERCO_usd; expected 322139100.0
quietly summarize value if role == "eia861:19159:TX:A:ERCO_usd"
assert r(N) == 1
scalar f283 = r(mean)
display "eia861:19159:TX:A:ERCO_usd = " %20.6f f283
* f284 = eia861:19159:TX:A:ERCO_mwh; expected 2137727.0
quietly summarize value if role == "eia861:19159:TX:A:ERCO_mwh"
assert r(N) == 1
scalar f284 = r(mean)
display "eia861:19159:TX:A:ERCO_mwh = " %20.6f f284
* f285 = eia861:19159:TX:A:ERCO_usd_mwh; expected 150.69234752613406
scalar f285 = f283/f284
display "eia861:19159:TX:A:ERCO_usd_mwh = " %20.6f f285
* f286 = eia861:19436:MO:A:MISO_usd; expected 1808473000.0
quietly summarize value if role == "eia861:19436:MO:A:MISO_usd"
assert r(N) == 1
scalar f286 = r(mean)
display "eia861:19436:MO:A:MISO_usd = " %20.6f f286
* f287 = eia861:19436:MO:A:MISO_mwh; expected 13633524.0
quietly summarize value if role == "eia861:19436:MO:A:MISO_mwh"
assert r(N) == 1
scalar f287 = r(mean)
display "eia861:19436:MO:A:MISO_mwh = " %20.6f f287
* f288 = eia861:19436:MO:A:MISO_usd_mwh; expected 132.64897615612807
scalar f288 = f286/f287
display "eia861:19436:MO:A:MISO_usd_mwh = " %20.6f f288
* f289 = eia861:19446:KY:A:PJM_usd; expected 217088500.0
quietly summarize value if role == "eia861:19446:KY:A:PJM_usd"
assert r(N) == 1
scalar f289 = r(mean)
display "eia861:19446:KY:A:PJM_usd = " %20.6f f289
* f290 = eia861:19446:KY:A:PJM_mwh; expected 1566371.0
quietly summarize value if role == "eia861:19446:KY:A:PJM_mwh"
assert r(N) == 1
scalar f290 = r(mean)
display "eia861:19446:KY:A:PJM_mwh = " %20.6f f290
* f291 = eia861:19446:KY:A:PJM_usd_mwh; expected 138.59328345583518
scalar f291 = f289/f290
display "eia861:19446:KY:A:PJM_usd_mwh = " %20.6f f291
* f292 = eia861:19497:CT:A:ISNE_usd; expected 572784100.0
quietly summarize value if role == "eia861:19497:CT:A:ISNE_usd"
assert r(N) == 1
scalar f292 = r(mean)
display "eia861:19497:CT:A:ISNE_usd = " %20.6f f292
* f293 = eia861:19497:CT:A:ISNE_mwh; expected 1617881.0
quietly summarize value if role == "eia861:19497:CT:A:ISNE_mwh"
assert r(N) == 1
scalar f293 = r(mean)
display "eia861:19497:CT:A:ISNE_mwh = " %20.6f f293
* f294 = eia861:19497:CT:A:ISNE_usd_mwh; expected 354.03351668015137
scalar f294 = f292/f293
display "eia861:19497:CT:A:ISNE_usd_mwh = " %20.6f f294
* f295 = eia861:19499:CO:A:WACM_usd; expected 162636700.0
quietly summarize value if role == "eia861:19499:CO:A:WACM_usd"
assert r(N) == 1
scalar f295 = r(mean)
display "eia861:19499:CO:A:WACM_usd = " %20.6f f295
* f296 = eia861:19499:CO:A:WACM_mwh; expected 985819.0
quietly summarize value if role == "eia861:19499:CO:A:WACM_mwh"
assert r(N) == 1
scalar f296 = r(mean)
display "eia861:19499:CO:A:WACM_mwh = " %20.6f f296
* f297 = eia861:19499:CO:A:WACM_usd_mwh; expected 164.97622788767512
scalar f297 = f295/f296
display "eia861:19499:CO:A:WACM_usd_mwh = " %20.6f f297
* f298 = eia861:19547:HI:A:HECO_usd; expected 630896500.0
quietly summarize value if role == "eia861:19547:HI:A:HECO_usd"
assert r(N) == 1
scalar f298 = r(mean)
display "eia861:19547:HI:A:HECO_usd = " %20.6f f298
* f299 = eia861:19547:HI:A:HECO_mwh; expected 1556303.0
quietly summarize value if role == "eia861:19547:HI:A:HECO_mwh"
assert r(N) == 1
scalar f299 = r(mean)
display "eia861:19547:HI:A:HECO_mwh = " %20.6f f299
* f300 = eia861:19547:HI:A:HECO_usd_mwh; expected 405.38153560071527
scalar f300 = f298/f299
display "eia861:19547:HI:A:HECO_usd_mwh = " %20.6f f300
* f301 = eia861:195:AL:A:SOCO_usd; expected 3257038000.0
quietly summarize value if role == "eia861:195:AL:A:SOCO_usd"
assert r(N) == 1
scalar f301 = r(mean)
display "eia861:195:AL:A:SOCO_usd = " %20.6f f301
* f302 = eia861:195:AL:A:SOCO_mwh; expected 18189758.0
quietly summarize value if role == "eia861:195:AL:A:SOCO_mwh"
assert r(N) == 1
scalar f302 = r(mean)
display "eia861:195:AL:A:SOCO_mwh = " %20.6f f302
* f303 = eia861:195:AL:A:SOCO_usd_mwh; expected 179.05889677036936
scalar f303 = f301/f302
display "eia861:195:AL:A:SOCO_usd_mwh = " %20.6f f303
* f304 = eia861:19876:NC:A:PJM_usd; expected 214192400.0
quietly summarize value if role == "eia861:19876:NC:A:PJM_usd"
assert r(N) == 1
scalar f304 = r(mean)
display "eia861:19876:NC:A:PJM_usd = " %20.6f f304
* f305 = eia861:19876:NC:A:PJM_mwh; expected 1681169.0
quietly summarize value if role == "eia861:19876:NC:A:PJM_mwh"
assert r(N) == 1
scalar f305 = r(mean)
display "eia861:19876:NC:A:PJM_mwh = " %20.6f f305
* f306 = eia861:19876:NC:A:PJM_usd_mwh; expected 127.40682227664203
scalar f306 = f304/f305
display "eia861:19876:NC:A:PJM_usd_mwh = " %20.6f f306
* f307 = eia861:19876:VA:A:PJM_usd; expected 4559910400.0
quietly summarize value if role == "eia861:19876:VA:A:PJM_usd"
assert r(N) == 1
scalar f307 = r(mean)
display "eia861:19876:VA:A:PJM_usd = " %20.6f f307
* f308 = eia861:19876:VA:A:PJM_mwh; expected 30005834.0
quietly summarize value if role == "eia861:19876:VA:A:PJM_mwh"
assert r(N) == 1
scalar f308 = r(mean)
display "eia861:19876:VA:A:PJM_mwh = " %20.6f f308
* f309 = eia861:19876:VA:A:PJM_usd_mwh; expected 151.9674607278038
scalar f309 = f307/f308
display "eia861:19876:VA:A:PJM_usd_mwh = " %20.6f f309
* f310 = eia861:19898:TN:A:TVA_usd; expected 199951000.0
quietly summarize value if role == "eia861:19898:TN:A:TVA_usd"
assert r(N) == 1
scalar f310 = r(mean)
display "eia861:19898:TN:A:TVA_usd = " %20.6f f310
* f311 = eia861:19898:TN:A:TVA_mwh; expected 1528437.0
quietly summarize value if role == "eia861:19898:TN:A:TVA_mwh"
assert r(N) == 1
scalar f311 = r(mean)
display "eia861:19898:TN:A:TVA_mwh = " %20.6f f311
* f312 = eia861:19898:TN:A:TVA_usd_mwh; expected 130.8205702950138
scalar f312 = f310/f311
display "eia861:19898:TN:A:TVA_usd_mwh = " %20.6f f312
* f313 = eia861:20065:GA:A:SOCO_usd; expected 280166300.0
quietly summarize value if role == "eia861:20065:GA:A:SOCO_usd"
assert r(N) == 1
scalar f313 = r(mean)
display "eia861:20065:GA:A:SOCO_usd = " %20.6f f313
* f314 = eia861:20065:GA:A:SOCO_mwh; expected 1986922.0
quietly summarize value if role == "eia861:20065:GA:A:SOCO_mwh"
assert r(N) == 1
scalar f314 = r(mean)
display "eia861:20065:GA:A:SOCO_mwh = " %20.6f f314
* f315 = eia861:20065:GA:A:SOCO_usd_mwh; expected 141.00518289092375
scalar f315 = f313/f314
display "eia861:20065:GA:A:SOCO_usd_mwh = " %20.6f f315
* f316 = eia861:20169:ID:A:AVA_usd; expected 165292100.0
quietly summarize value if role == "eia861:20169:ID:A:AVA_usd"
assert r(N) == 1
scalar f316 = r(mean)
display "eia861:20169:ID:A:AVA_usd = " %20.6f f316
* f317 = eia861:20169:ID:A:AVA_mwh; expected 1395545.0
quietly summarize value if role == "eia861:20169:ID:A:AVA_mwh"
assert r(N) == 1
scalar f317 = r(mean)
display "eia861:20169:ID:A:AVA_mwh = " %20.6f f317
* f318 = eia861:20169:ID:A:AVA_usd_mwh; expected 118.44268726554859
scalar f318 = f316/f317
display "eia861:20169:ID:A:AVA_usd_mwh = " %20.6f f318
* f319 = eia861:20169:WA:A:AVA_usd; expected 384862100.0
quietly summarize value if role == "eia861:20169:WA:A:AVA_usd"
assert r(N) == 1
scalar f319 = r(mean)
display "eia861:20169:WA:A:AVA_usd = " %20.6f f319
* f320 = eia861:20169:WA:A:AVA_mwh; expected 2718096.0
quietly summarize value if role == "eia861:20169:WA:A:AVA_mwh"
assert r(N) == 1
scalar f320 = r(mean)
display "eia861:20169:WA:A:AVA_mwh = " %20.6f f320
* f321 = eia861:20169:WA:A:AVA_usd_mwh; expected 141.592533891371
scalar f321 = f319/f320
display "eia861:20169:WA:A:AVA_usd_mwh = " %20.6f f321
* f322 = eia861:20847:WI:A:MISO_usd; expected 1664841000.0
quietly summarize value if role == "eia861:20847:WI:A:MISO_usd"
assert r(N) == 1
scalar f322 = r(mean)
display "eia861:20847:WI:A:MISO_usd = " %20.6f f322
* f323 = eia861:20847:WI:A:MISO_mwh; expected 8107839.0
quietly summarize value if role == "eia861:20847:WI:A:MISO_mwh"
assert r(N) == 1
scalar f323 = r(mean)
display "eia861:20847:WI:A:MISO_mwh = " %20.6f f323
* f324 = eia861:20847:WI:A:MISO_usd_mwh; expected 205.33720514183867
scalar f324 = f322/f323
display "eia861:20847:WI:A:MISO_usd_mwh = " %20.6f f324
* f325 = eia861:20856:WI:A:MISO_usd; expected 678136000.0
quietly summarize value if role == "eia861:20856:WI:A:MISO_usd"
assert r(N) == 1
scalar f325 = r(mean)
display "eia861:20856:WI:A:MISO_usd = " %20.6f f325
* f326 = eia861:20856:WI:A:MISO_mwh; expected 3671311.0
quietly summarize value if role == "eia861:20856:WI:A:MISO_mwh"
assert r(N) == 1
scalar f326 = r(mean)
display "eia861:20856:WI:A:MISO_mwh = " %20.6f f326
* f327 = eia861:20856:WI:A:MISO_usd_mwh; expected 184.7122186052884
scalar f327 = f325/f326
display "eia861:20856:WI:A:MISO_usd_mwh = " %20.6f f327
* f328 = eia861:20860:WI:A:MISO_usd; expected 528357500.0
quietly summarize value if role == "eia861:20860:WI:A:MISO_usd"
assert r(N) == 1
scalar f328 = r(mean)
display "eia861:20860:WI:A:MISO_usd = " %20.6f f328
* f329 = eia861:20860:WI:A:MISO_mwh; expected 3071747.0
quietly summarize value if role == "eia861:20860:WI:A:MISO_mwh"
assert r(N) == 1
scalar f329 = r(mean)
display "eia861:20860:WI:A:MISO_mwh = " %20.6f f329
* f330 = eia861:20860:WI:A:MISO_usd_mwh; expected 172.0055395187169
scalar f330 = f328/f329
display "eia861:20860:WI:A:MISO_usd_mwh = " %20.6f f330
* f331 = eia861:20885:FL:A:SEC_usd; expected 475109000.0
quietly summarize value if role == "eia861:20885:FL:A:SEC_usd"
assert r(N) == 1
scalar f331 = r(mean)
display "eia861:20885:FL:A:SEC_usd = " %20.6f f331
* f332 = eia861:20885:FL:A:SEC_mwh; expected 3469086.0
quietly summarize value if role == "eia861:20885:FL:A:SEC_mwh"
assert r(N) == 1
scalar f332 = r(mean)
display "eia861:20885:FL:A:SEC_mwh = " %20.6f f332
* f333 = eia861:20885:FL:A:SEC_usd_mwh; expected 136.95509422366584
scalar f333 = f331/f332
display "eia861:20885:FL:A:SEC_usd_mwh = " %20.6f f333
* f334 = eia861:21632:NC:A:DUK_usd; expected 210776000.0
quietly summarize value if role == "eia861:21632:NC:A:DUK_usd"
assert r(N) == 1
scalar f334 = r(mean)
display "eia861:21632:NC:A:DUK_usd = " %20.6f f334
* f335 = eia861:21632:NC:A:DUK_mwh; expected 1815081.0
quietly summarize value if role == "eia861:21632:NC:A:DUK_mwh"
assert r(N) == 1
scalar f335 = r(mean)
display "eia861:21632:NC:A:DUK_mwh = " %20.6f f335
* f336 = eia861:21632:NC:A:DUK_usd_mwh; expected 116.12484511710497
scalar f336 = f334/f335
display "eia861:21632:NC:A:DUK_usd_mwh = " %20.6f f336
* f337 = eia861:22053:KY:A:PJM_usd; expected 308068000.0
quietly summarize value if role == "eia861:22053:KY:A:PJM_usd"
assert r(N) == 1
scalar f337 = r(mean)
display "eia861:22053:KY:A:PJM_usd = " %20.6f f337
* f338 = eia861:22053:KY:A:PJM_mwh; expected 1931253.0
quietly summarize value if role == "eia861:22053:KY:A:PJM_mwh"
assert r(N) == 1
scalar f338 = r(mean)
display "eia861:22053:KY:A:PJM_mwh = " %20.6f f338
* f339 = eia861:22053:KY:A:PJM_usd_mwh; expected 159.51716320958465
scalar f339 = f337/f338
display "eia861:22053:KY:A:PJM_usd_mwh = " %20.6f f339
* f340 = eia861:22500:KS:A:SWPP_usd; expected 510538500.0
quietly summarize value if role == "eia861:22500:KS:A:SWPP_usd"
assert r(N) == 1
scalar f340 = r(mean)
display "eia861:22500:KS:A:SWPP_usd = " %20.6f f340
* f341 = eia861:22500:KS:A:SWPP_mwh; expected 3507622.0
quietly summarize value if role == "eia861:22500:KS:A:SWPP_mwh"
assert r(N) == 1
scalar f341 = r(mean)
display "eia861:22500:KS:A:SWPP_mwh = " %20.6f f341
* f342 = eia861:22500:KS:A:SWPP_usd_mwh; expected 145.55117398625052
scalar f342 = f340/f341
display "eia861:22500:KS:A:SWPP_usd_mwh = " %20.6f f342
* f343 = eia861:24211:AZ:A:TEPC_usd; expected 582541800.0
quietly summarize value if role == "eia861:24211:AZ:A:TEPC_usd"
assert r(N) == 1
scalar f343 = r(mean)
display "eia861:24211:AZ:A:TEPC_usd = " %20.6f f343
* f344 = eia861:24211:AZ:A:TEPC_mwh; expected 3915228.0
quietly summarize value if role == "eia861:24211:AZ:A:TEPC_mwh"
assert r(N) == 1
scalar f344 = r(mean)
display "eia861:24211:AZ:A:TEPC_mwh = " %20.6f f344
* f345 = eia861:24211:AZ:A:TEPC_usd_mwh; expected 148.78872954525255
scalar f345 = f343/f344
display "eia861:24211:AZ:A:TEPC_usd_mwh = " %20.6f f345
* f346 = eia861:24889:NC:A:CPLE_usd; expected 186948000.0
quietly summarize value if role == "eia861:24889:NC:A:CPLE_usd"
assert r(N) == 1
scalar f346 = r(mean)
display "eia861:24889:NC:A:CPLE_usd = " %20.6f f346
* f347 = eia861:24889:NC:A:CPLE_mwh; expected 1401714.0
quietly summarize value if role == "eia861:24889:NC:A:CPLE_mwh"
assert r(N) == 1
scalar f347 = r(mean)
display "eia861:24889:NC:A:CPLE_mwh = " %20.6f f347
* f348 = eia861:24889:NC:A:CPLE_usd_mwh; expected 133.3710015024463
scalar f348 = f346/f347
display "eia861:24889:NC:A:CPLE_usd_mwh = " %20.6f f348
* f349 = eia861:25177:MN:A:MISO_usd; expected 152469000.0
quietly summarize value if role == "eia861:25177:MN:A:MISO_usd"
assert r(N) == 1
scalar f349 = r(mean)
display "eia861:25177:MN:A:MISO_usd = " %20.6f f349
* f350 = eia861:25177:MN:A:MISO_mwh; expected 975589.0
quietly summarize value if role == "eia861:25177:MN:A:MISO_mwh"
assert r(N) == 1
scalar f350 = r(mean)
display "eia861:25177:MN:A:MISO_mwh = " %20.6f f350
* f351 = eia861:25177:MN:A:MISO_usd_mwh; expected 156.28404994316253
scalar f351 = f349/f350
display "eia861:25177:MN:A:MISO_usd_mwh = " %20.6f f351
* f352 = eia861:3046:NC:A:CPLE_usd; expected 2638931000.0
quietly summarize value if role == "eia861:3046:NC:A:CPLE_usd"
assert r(N) == 1
scalar f352 = r(mean)
display "eia861:3046:NC:A:CPLE_usd = " %20.6f f352
* f353 = eia861:3046:NC:A:CPLE_mwh; expected 17372516.0
quietly summarize value if role == "eia861:3046:NC:A:CPLE_mwh"
assert r(N) == 1
scalar f353 = r(mean)
display "eia861:3046:NC:A:CPLE_mwh = " %20.6f f353
* f354 = eia861:3046:NC:A:CPLE_usd_mwh; expected 151.9026374763448
scalar f354 = f352/f353
display "eia861:3046:NC:A:CPLE_usd_mwh = " %20.6f f354
* f355 = eia861:3046:SC:A:CPLE_usd; expected 293375100.0
quietly summarize value if role == "eia861:3046:SC:A:CPLE_usd"
assert r(N) == 1
scalar f355 = r(mean)
display "eia861:3046:SC:A:CPLE_usd = " %20.6f f355
* f356 = eia861:3046:SC:A:CPLE_mwh; expected 2081753.0
quietly summarize value if role == "eia861:3046:SC:A:CPLE_mwh"
assert r(N) == 1
scalar f356 = r(mean)
display "eia861:3046:SC:A:CPLE_mwh = " %20.6f f356
* f357 = eia861:3046:SC:A:CPLE_usd_mwh; expected 140.92694954684825
scalar f357 = f355/f356
display "eia861:3046:SC:A:CPLE_usd_mwh = " %20.6f f357
* f358 = eia861:3093:AR:A:SWPP_usd; expected 182371000.0
quietly summarize value if role == "eia861:3093:AR:A:SWPP_usd"
assert r(N) == 1
scalar f358 = r(mean)
display "eia861:3093:AR:A:SWPP_usd = " %20.6f f358
* f359 = eia861:3093:AR:A:SWPP_mwh; expected 1361461.0
quietly summarize value if role == "eia861:3093:AR:A:SWPP_mwh"
assert r(N) == 1
scalar f359 = r(mean)
display "eia861:3093:AR:A:SWPP_mwh = " %20.6f f359
* f360 = eia861:3093:AR:A:SWPP_usd_mwh; expected 133.95242316893396
scalar f360 = f358/f359
display "eia861:3093:AR:A:SWPP_usd_mwh = " %20.6f f360
* f361 = eia861:3249:NY:A:NYIS_usd; expected 569097000.0
quietly summarize value if role == "eia861:3249:NY:A:NYIS_usd"
assert r(N) == 1
scalar f361 = r(mean)
display "eia861:3249:NY:A:NYIS_usd = " %20.6f f361
* f362 = eia861:3249:NY:A:NYIS_mwh; expected 2056458.0
quietly summarize value if role == "eia861:3249:NY:A:NYIS_mwh"
assert r(N) == 1
scalar f362 = r(mean)
display "eia861:3249:NY:A:NYIS_mwh = " %20.6f f362
* f363 = eia861:3249:NY:A:NYIS_usd_mwh; expected 276.73650519485443
scalar f363 = f361/f362
display "eia861:3249:NY:A:NYIS_usd_mwh = " %20.6f f363
* f364 = eia861:3265:LA:A:MISO_usd; expected 538703000.0
quietly summarize value if role == "eia861:3265:LA:A:MISO_usd"
assert r(N) == 1
scalar f364 = r(mean)
display "eia861:3265:LA:A:MISO_usd = " %20.6f f364
* f365 = eia861:3265:LA:A:MISO_mwh; expected 3776569.0
quietly summarize value if role == "eia861:3265:LA:A:MISO_mwh"
assert r(N) == 1
scalar f365 = r(mean)
display "eia861:3265:LA:A:MISO_mwh = " %20.6f f365
* f366 = eia861:3265:LA:A:MISO_usd_mwh; expected 142.64349466407208
scalar f366 = f364/f365
display "eia861:3265:LA:A:MISO_usd_mwh = " %20.6f f366
* f367 = eia861:3266:ME:A:ISNE_usd; expected 950478000.0
quietly summarize value if role == "eia861:3266:ME:A:ISNE_usd"
assert r(N) == 1
scalar f367 = r(mean)
display "eia861:3266:ME:A:ISNE_usd = " %20.6f f367
* f368 = eia861:3266:ME:A:ISNE_mwh; expected 3468170.0
quietly summarize value if role == "eia861:3266:ME:A:ISNE_mwh"
assert r(N) == 1
scalar f368 = r(mean)
display "eia861:3266:ME:A:ISNE_mwh = " %20.6f f368
* f369 = eia861:3266:ME:A:ISNE_usd_mwh; expected 274.05750006487574
scalar f369 = f367/f368
display "eia861:3266:ME:A:ISNE_usd_mwh = " %20.6f f369
* f370 = eia861:3408:TN:A:TVA_usd; expected 285901000.0
quietly summarize value if role == "eia861:3408:TN:A:TVA_usd"
assert r(N) == 1
scalar f370 = r(mean)
display "eia861:3408:TN:A:TVA_usd = " %20.6f f370
* f371 = eia861:3408:TN:A:TVA_mwh; expected 2218814.0
quietly summarize value if role == "eia861:3408:TN:A:TVA_mwh"
assert r(N) == 1
scalar f371 = r(mean)
display "eia861:3408:TN:A:TVA_mwh = " %20.6f f371
* f372 = eia861:3408:TN:A:TVA_usd_mwh; expected 128.85307195645962
scalar f372 = f370/f371
display "eia861:3408:TN:A:TVA_usd_mwh = " %20.6f f372
* f373 = eia861:3542:OH:A:PJM_usd; expected 513708500.0
quietly summarize value if role == "eia861:3542:OH:A:PJM_usd"
assert r(N) == 1
scalar f373 = r(mean)
display "eia861:3542:OH:A:PJM_usd = " %20.6f f373
* f374 = eia861:3542:OH:A:PJM_mwh; expected 3052928.0
quietly summarize value if role == "eia861:3542:OH:A:PJM_mwh"
assert r(N) == 1
scalar f374 = r(mean)
display "eia861:3542:OH:A:PJM_mwh = " %20.6f f374
* f375 = eia861:3542:OH:A:PJM_usd_mwh; expected 168.26747961301413
scalar f375 = f373/f374
display "eia861:3542:OH:A:PJM_usd_mwh = " %20.6f f375
* f376 = eia861:3660:WA:A:BPAT_usd; expected 279780000.0
quietly summarize value if role == "eia861:3660:WA:A:BPAT_usd"
assert r(N) == 1
scalar f376 = r(mean)
display "eia861:3660:WA:A:BPAT_usd = " %20.6f f376
* f377 = eia861:3660:WA:A:BPAT_mwh; expected 2632483.0
quietly summarize value if role == "eia861:3660:WA:A:BPAT_mwh"
assert r(N) == 1
scalar f377 = r(mean)
display "eia861:3660:WA:A:BPAT_mwh = " %20.6f f377
* f378 = eia861:3660:WA:A:BPAT_usd_mwh; expected 106.27988860706793
scalar f378 = f376/f377
display "eia861:3660:WA:A:BPAT_usd_mwh = " %20.6f f378
* f379 = eia861:3755:OH:A:PJM_usd; expected 169992000.0
quietly summarize value if role == "eia861:3755:OH:A:PJM_usd"
assert r(N) == 1
scalar f379 = r(mean)
display "eia861:3755:OH:A:PJM_usd = " %20.6f f379
* f380 = eia861:3755:OH:A:PJM_mwh; expected 1048189.0
quietly summarize value if role == "eia861:3755:OH:A:PJM_mwh"
assert r(N) == 1
scalar f380 = r(mean)
display "eia861:3755:OH:A:PJM_mwh = " %20.6f f380
* f381 = eia861:3755:OH:A:PJM_usd_mwh; expected 162.17685932594216
scalar f381 = f379/f380
display "eia861:3755:OH:A:PJM_usd_mwh = " %20.6f f381
* f382 = eia861:3757:FL:A:SEC_usd; expected 357000800.0
quietly summarize value if role == "eia861:3757:FL:A:SEC_usd"
assert r(N) == 1
scalar f382 = r(mean)
display "eia861:3757:FL:A:SEC_usd = " %20.6f f382
* f383 = eia861:3757:FL:A:SEC_mwh; expected 2546832.0
quietly summarize value if role == "eia861:3757:FL:A:SEC_mwh"
assert r(N) == 1
scalar f383 = r(mean)
display "eia861:3757:FL:A:SEC_mwh = " %20.6f f383
* f384 = eia861:3757:FL:A:SEC_usd_mwh; expected 140.17445987799744
scalar f384 = f382/f383
display "eia861:3757:FL:A:SEC_usd_mwh = " %20.6f f384
* f385 = eia861:38084:MI:A:MISO_usd; expected 189919000.0
quietly summarize value if role == "eia861:38084:MI:A:MISO_usd"
assert r(N) == 1
scalar f385 = r(mean)
display "eia861:38084:MI:A:MISO_usd = " %20.6f f385
* f386 = eia861:38084:MI:A:MISO_mwh; expected 934502.0
quietly summarize value if role == "eia861:38084:MI:A:MISO_mwh"
assert r(N) == 1
scalar f386 = r(mean)
display "eia861:38084:MI:A:MISO_mwh = " %20.6f f386
* f387 = eia861:38084:MI:A:MISO_usd_mwh; expected 203.23016965185735
scalar f387 = f385/f386
display "eia861:38084:MI:A:MISO_usd_mwh = " %20.6f f387
* f388 = eia861:3916:GA:A:SOCO_usd; expected 313965000.0
quietly summarize value if role == "eia861:3916:GA:A:SOCO_usd"
assert r(N) == 1
scalar f388 = r(mean)
display "eia861:3916:GA:A:SOCO_usd = " %20.6f f388
* f389 = eia861:3916:GA:A:SOCO_mwh; expected 2719053.0
quietly summarize value if role == "eia861:3916:GA:A:SOCO_mwh"
assert r(N) == 1
scalar f389 = r(mean)
display "eia861:3916:GA:A:SOCO_mwh = " %20.6f f389
* f390 = eia861:3916:GA:A:SOCO_usd_mwh; expected 115.46851054392835
scalar f390 = f388/f389
display "eia861:3916:GA:A:SOCO_usd_mwh = " %20.6f f390
* f391 = eia861:3989:CO:A:WACM_usd; expected 245338000.0
quietly summarize value if role == "eia861:3989:CO:A:WACM_usd"
assert r(N) == 1
scalar f391 = r(mean)
display "eia861:3989:CO:A:WACM_usd = " %20.6f f391
* f392 = eia861:3989:CO:A:WACM_mwh; expected 1589679.0
quietly summarize value if role == "eia861:3989:CO:A:WACM_mwh"
assert r(N) == 1
scalar f392 = r(mean)
display "eia861:3989:CO:A:WACM_mwh = " %20.6f f392
* f393 = eia861:3989:CO:A:WACM_usd_mwh; expected 154.3317864801636
scalar f393 = f391/f392
display "eia861:3989:CO:A:WACM_usd_mwh = " %20.6f f393
* f394 = eia861:40228:VA:A:PJM_usd; expected 384203000.0
quietly summarize value if role == "eia861:40228:VA:A:PJM_usd"
assert r(N) == 1
scalar f394 = r(mean)
display "eia861:40228:VA:A:PJM_usd = " %20.6f f394
* f395 = eia861:40228:VA:A:PJM_mwh; expected 2479560.0
quietly summarize value if role == "eia861:40228:VA:A:PJM_mwh"
assert r(N) == 1
scalar f395 = r(mean)
display "eia861:40228:VA:A:PJM_mwh = " %20.6f f395
* f396 = eia861:40228:VA:A:PJM_usd_mwh; expected 154.9480553001339
scalar f396 = f394/f395
display "eia861:40228:VA:A:PJM_usd_mwh = " %20.6f f396
* f397 = eia861:4110:IL:A:PJM_usd; expected 3889282000.0
quietly summarize value if role == "eia861:4110:IL:A:PJM_usd"
assert r(N) == 1
scalar f397 = r(mean)
display "eia861:4110:IL:A:PJM_usd = " %20.6f f397
* f398 = eia861:4110:IL:A:PJM_mwh; expected 21959442.0
quietly summarize value if role == "eia861:4110:IL:A:PJM_mwh"
assert r(N) == 1
scalar f398 = r(mean)
display "eia861:4110:IL:A:PJM_mwh = " %20.6f f398
* f399 = eia861:4110:IL:A:PJM_usd_mwh; expected 177.11205958694214
scalar f399 = f397/f398
display "eia861:4110:IL:A:PJM_usd_mwh = " %20.6f f399
* f400 = eia861:4176:CT:A:ISNE_usd; expected 2332781500.0
quietly summarize value if role == "eia861:4176:CT:A:ISNE_usd"
assert r(N) == 1
scalar f400 = r(mean)
display "eia861:4176:CT:A:ISNE_usd = " %20.6f f400
* f401 = eia861:4176:CT:A:ISNE_mwh; expected 8078623.0
quietly summarize value if role == "eia861:4176:CT:A:ISNE_mwh"
assert r(N) == 1
scalar f401 = r(mean)
display "eia861:4176:CT:A:ISNE_mwh = " %20.6f f401
* f402 = eia861:4176:CT:A:ISNE_usd_mwh; expected 288.7597923557022
scalar f402 = f400/f401
display "eia861:4176:CT:A:ISNE_usd_mwh = " %20.6f f402
* f403 = eia861:4226:NY:A:NYIS_usd; expected 4568717000.0
quietly summarize value if role == "eia861:4226:NY:A:NYIS_usd"
assert r(N) == 1
scalar f403 = r(mean)
display "eia861:4226:NY:A:NYIS_usd = " %20.6f f403
* f404 = eia861:4226:NY:A:NYIS_mwh; expected 12436871.0
quietly summarize value if role == "eia861:4226:NY:A:NYIS_mwh"
assert r(N) == 1
scalar f404 = r(mean)
display "eia861:4226:NY:A:NYIS_mwh = " %20.6f f404
* f405 = eia861:4226:NY:A:NYIS_usd_mwh; expected 367.3526082243677
scalar f405 = f403/f404
display "eia861:4226:NY:A:NYIS_usd_mwh = " %20.6f f405
* f406 = eia861:4254:MI:A:MISO_usd; expected 2673800800.0
quietly summarize value if role == "eia861:4254:MI:A:MISO_usd"
assert r(N) == 1
scalar f406 = r(mean)
display "eia861:4254:MI:A:MISO_usd = " %20.6f f406
* f407 = eia861:4254:MI:A:MISO_mwh; expected 12941281.0
quietly summarize value if role == "eia861:4254:MI:A:MISO_mwh"
assert r(N) == 1
scalar f407 = r(mean)
display "eia861:4254:MI:A:MISO_mwh = " %20.6f f407
* f408 = eia861:4254:MI:A:MISO_usd_mwh; expected 206.6102111529763
scalar f408 = f406/f407
display "eia861:4254:MI:A:MISO_usd_mwh = " %20.6f f408
* f409 = eia861:4624:TN:A:TVA_usd; expected 241371000.0
quietly summarize value if role == "eia861:4624:TN:A:TVA_usd"
assert r(N) == 1
scalar f409 = r(mean)
display "eia861:4624:TN:A:TVA_usd = " %20.6f f409
* f410 = eia861:4624:TN:A:TVA_mwh; expected 1754466.0
quietly summarize value if role == "eia861:4624:TN:A:TVA_mwh"
assert r(N) == 1
scalar f410 = r(mean)
display "eia861:4624:TN:A:TVA_mwh = " %20.6f f410
* f411 = eia861:4624:TN:A:TVA_usd_mwh; expected 137.57519381965795
scalar f411 = f409/f410
display "eia861:4624:TN:A:TVA_usd_mwh = " %20.6f f411
* f412 = eia861:4922:OH:A:PJM_usd; expected 270599000.0
quietly summarize value if role == "eia861:4922:OH:A:PJM_usd"
assert r(N) == 1
scalar f412 = r(mean)
display "eia861:4922:OH:A:PJM_usd = " %20.6f f412
* f413 = eia861:4922:OH:A:PJM_mwh; expected 1678373.0
quietly summarize value if role == "eia861:4922:OH:A:PJM_mwh"
assert r(N) == 1
scalar f413 = r(mean)
display "eia861:4922:OH:A:PJM_mwh = " %20.6f f413
* f414 = eia861:4922:OH:A:PJM_usd_mwh; expected 161.22697398015816
scalar f414 = f412/f413
display "eia861:4922:OH:A:PJM_usd_mwh = " %20.6f f414
* f415 = eia861:5027:DE:A:PJM_usd; expected 541027900.0
quietly summarize value if role == "eia861:5027:DE:A:PJM_usd"
assert r(N) == 1
scalar f415 = r(mean)
display "eia861:5027:DE:A:PJM_usd = " %20.6f f415
* f416 = eia861:5027:DE:A:PJM_mwh; expected 2979085.0
quietly summarize value if role == "eia861:5027:DE:A:PJM_mwh"
assert r(N) == 1
scalar f416 = r(mean)
display "eia861:5027:DE:A:PJM_mwh = " %20.6f f416
* f417 = eia861:5027:DE:A:PJM_usd_mwh; expected 181.60874899507735
scalar f417 = f415/f416
display "eia861:5027:DE:A:PJM_usd_mwh = " %20.6f f417
* f418 = eia861:5027:MD:A:PJM_usd; expected 467072600.0
quietly summarize value if role == "eia861:5027:MD:A:PJM_usd"
assert r(N) == 1
scalar f418 = r(mean)
display "eia861:5027:MD:A:PJM_usd = " %20.6f f418
* f419 = eia861:5027:MD:A:PJM_mwh; expected 2141688.0
quietly summarize value if role == "eia861:5027:MD:A:PJM_mwh"
assert r(N) == 1
scalar f419 = r(mean)
display "eia861:5027:MD:A:PJM_mwh = " %20.6f f419
* f420 = eia861:5027:MD:A:PJM_usd_mwh; expected 218.0862011646888
scalar f420 = f418/f419
display "eia861:5027:MD:A:PJM_usd_mwh = " %20.6f f420
* f421 = eia861:5070:DE:A:PJM_usd; expected 191105000.0
quietly summarize value if role == "eia861:5070:DE:A:PJM_usd"
assert r(N) == 1
scalar f421 = r(mean)
display "eia861:5070:DE:A:PJM_usd = " %20.6f f421
* f422 = eia861:5070:DE:A:PJM_mwh; expected 1376315.0
quietly summarize value if role == "eia861:5070:DE:A:PJM_mwh"
assert r(N) == 1
scalar f422 = r(mean)
display "eia861:5070:DE:A:PJM_mwh = " %20.6f f422
* f423 = eia861:5070:DE:A:PJM_usd_mwh; expected 138.85266090974812
scalar f423 = f421/f422
display "eia861:5070:DE:A:PJM_usd_mwh = " %20.6f f423
* f424 = eia861:5078:TX:A:ERCO_usd; expected 585802500.0
quietly summarize value if role == "eia861:5078:TX:A:ERCO_usd"
assert r(N) == 1
scalar f424 = r(mean)
display "eia861:5078:TX:A:ERCO_usd = " %20.6f f424
* f425 = eia861:5078:TX:A:ERCO_mwh; expected 4445321.0
quietly summarize value if role == "eia861:5078:TX:A:ERCO_mwh"
assert r(N) == 1
scalar f425 = r(mean)
display "eia861:5078:TX:A:ERCO_mwh = " %20.6f f425
* f426 = eia861:5078:TX:A:ERCO_usd_mwh; expected 131.7795722738583
scalar f426 = f424/f425
display "eia861:5078:TX:A:ERCO_usd_mwh = " %20.6f f426
* f427 = eia861:5109:MI:A:MISO_usd; expected 3143791700.0
quietly summarize value if role == "eia861:5109:MI:A:MISO_usd"
assert r(N) == 1
scalar f427 = r(mean)
display "eia861:5109:MI:A:MISO_usd = " %20.6f f427
* f428 = eia861:5109:MI:A:MISO_mwh; expected 15527443.0
quietly summarize value if role == "eia861:5109:MI:A:MISO_mwh"
assert r(N) == 1
scalar f428 = r(mean)
display "eia861:5109:MI:A:MISO_mwh = " %20.6f f428
* f429 = eia861:5109:MI:A:MISO_usd_mwh; expected 202.46680023233702
scalar f429 = f427/f428
display "eia861:5109:MI:A:MISO_usd_mwh = " %20.6f f429
* f430 = eia861:5202:LA:A:MISO_usd; expected 240564000.0
quietly summarize value if role == "eia861:5202:LA:A:MISO_usd"
assert r(N) == 1
scalar f430 = r(mean)
display "eia861:5202:LA:A:MISO_usd = " %20.6f f430
* f431 = eia861:5202:LA:A:MISO_mwh; expected 1777919.0
quietly summarize value if role == "eia861:5202:LA:A:MISO_mwh"
assert r(N) == 1
scalar f431 = r(mean)
display "eia861:5202:LA:A:MISO_mwh = " %20.6f f431
* f432 = eia861:5202:LA:A:MISO_usd_mwh; expected 135.30650158977997
scalar f432 = f430/f431
display "eia861:5202:LA:A:MISO_usd_mwh = " %20.6f f432
* f433 = eia861:5416:NC:A:DUK_usd; expected 3144752000.0
quietly summarize value if role == "eia861:5416:NC:A:DUK_usd"
assert r(N) == 1
scalar f433 = r(mean)
display "eia861:5416:NC:A:DUK_usd = " %20.6f f433
* f434 = eia861:5416:NC:A:DUK_mwh; expected 23445019.0
quietly summarize value if role == "eia861:5416:NC:A:DUK_mwh"
assert r(N) == 1
scalar f434 = r(mean)
display "eia861:5416:NC:A:DUK_mwh = " %20.6f f434
* f435 = eia861:5416:NC:A:DUK_usd_mwh; expected 134.1330540188515
scalar f435 = f433/f434
display "eia861:5416:NC:A:DUK_usd_mwh = " %20.6f f435
* f436 = eia861:5416:SC:A:DUK_usd; expected 988710300.0
quietly summarize value if role == "eia861:5416:SC:A:DUK_usd"
assert r(N) == 1
scalar f436 = r(mean)
display "eia861:5416:SC:A:DUK_usd = " %20.6f f436
* f437 = eia861:5416:SC:A:DUK_mwh; expected 7340837.0
quietly summarize value if role == "eia861:5416:SC:A:DUK_mwh"
assert r(N) == 1
scalar f437 = r(mean)
display "eia861:5416:SC:A:DUK_mwh = " %20.6f f437
* f438 = eia861:5416:SC:A:DUK_usd_mwh; expected 134.68631710525653
scalar f438 = f436/f437
display "eia861:5416:SC:A:DUK_usd_mwh = " %20.6f f438
* f439 = eia861:5487:PA:A:PJM_usd; expected 752563900.0
quietly summarize value if role == "eia861:5487:PA:A:PJM_usd"
assert r(N) == 1
scalar f439 = r(mean)
display "eia861:5487:PA:A:PJM_usd = " %20.6f f439
* f440 = eia861:5487:PA:A:PJM_mwh; expected 3206431.0
quietly summarize value if role == "eia861:5487:PA:A:PJM_mwh"
assert r(N) == 1
scalar f440 = r(mean)
display "eia861:5487:PA:A:PJM_mwh = " %20.6f f440
* f441 = eia861:5487:PA:A:PJM_usd_mwh; expected 234.704535977852
scalar f441 = f439/f440
display "eia861:5487:PA:A:PJM_usd_mwh = " %20.6f f441
* f442 = eia861:54913:MA:A:ISNE_usd; expected 374987000.0
quietly summarize value if role == "eia861:54913:MA:A:ISNE_usd"
assert r(N) == 1
scalar f442 = r(mean)
display "eia861:54913:MA:A:ISNE_usd = " %20.6f f442
* f443 = eia861:54913:MA:A:ISNE_mwh; expected 1744885.0
quietly summarize value if role == "eia861:54913:MA:A:ISNE_mwh"
assert r(N) == 1
scalar f443 = r(mean)
display "eia861:54913:MA:A:ISNE_mwh = " %20.6f f443
* f444 = eia861:54913:MA:A:ISNE_usd_mwh; expected 214.90642649802135
scalar f444 = f442/f443
display "eia861:54913:MA:A:ISNE_usd_mwh = " %20.6f f444
* f445 = eia861:55937:TX:A:MISO_usd; expected 967273600.0
quietly summarize value if role == "eia861:55937:TX:A:MISO_usd"
assert r(N) == 1
scalar f445 = r(mean)
display "eia861:55937:TX:A:MISO_usd = " %20.6f f445
* f446 = eia861:55937:TX:A:MISO_mwh; expected 6961576.0
quietly summarize value if role == "eia861:55937:TX:A:MISO_mwh"
assert r(N) == 1
scalar f446 = r(mean)
display "eia861:55937:TX:A:MISO_mwh = " %20.6f f446
* f447 = eia861:55937:TX:A:MISO_usd_mwh; expected 138.9446297792339
scalar f447 = f445/f446
display "eia861:55937:TX:A:MISO_usd_mwh = " %20.6f f447
* f448 = eia861:56697:IL:A:MISO_usd; expected 1045940700.0
quietly summarize value if role == "eia861:56697:IL:A:MISO_usd"
assert r(N) == 1
scalar f448 = r(mean)
display "eia861:56697:IL:A:MISO_usd = " %20.6f f448
* f449 = eia861:56697:IL:A:MISO_mwh; expected 6261586.0
quietly summarize value if role == "eia861:56697:IL:A:MISO_mwh"
assert r(N) == 1
scalar f449 = r(mean)
display "eia861:56697:IL:A:MISO_mwh = " %20.6f f449
* f450 = eia861:56697:IL:A:MISO_usd_mwh; expected 167.04085833844653
scalar f450 = f448/f449
display "eia861:56697:IL:A:MISO_usd_mwh = " %20.6f f450
* f451 = eia861:5701:TX:A:EPE_usd; expected 365164000.0
quietly summarize value if role == "eia861:5701:TX:A:EPE_usd"
assert r(N) == 1
scalar f451 = r(mean)
display "eia861:5701:TX:A:EPE_usd = " %20.6f f451
* f452 = eia861:5701:TX:A:EPE_mwh; expected 2634070.0
quietly summarize value if role == "eia861:5701:TX:A:EPE_mwh"
assert r(N) == 1
scalar f452 = r(mean)
display "eia861:5701:TX:A:EPE_mwh = " %20.6f f452
* f453 = eia861:5701:TX:A:EPE_usd_mwh; expected 138.6310918084941
scalar f453 = f451/f452
display "eia861:5701:TX:A:EPE_usd_mwh = " %20.6f f453
* f454 = eia861:5860:MO:A:SWPP_usd; expected 266588400.00000003
quietly summarize value if role == "eia861:5860:MO:A:SWPP_usd"
assert r(N) == 1
scalar f454 = r(mean)
display "eia861:5860:MO:A:SWPP_usd = " %20.6f f454
* f455 = eia861:5860:MO:A:SWPP_mwh; expected 1804922.0
quietly summarize value if role == "eia861:5860:MO:A:SWPP_mwh"
assert r(N) == 1
scalar f455 = r(mean)
display "eia861:5860:MO:A:SWPP_mwh = " %20.6f f455
* f456 = eia861:5860:MO:A:SWPP_usd_mwh; expected 147.70078707002298
scalar f456 = f454/f455
display "eia861:5860:MO:A:SWPP_usd_mwh = " %20.6f f456
* f457 = eia861:590:CA:A:CISO_usd; expected 118403000.0
quietly summarize value if role == "eia861:590:CA:A:CISO_usd"
assert r(N) == 1
scalar f457 = r(mean)
display "eia861:590:CA:A:CISO_usd = " %20.6f f457
* f458 = eia861:590:CA:A:CISO_mwh; expected 611413.0
quietly summarize value if role == "eia861:590:CA:A:CISO_mwh"
assert r(N) == 1
scalar f458 = r(mean)
display "eia861:590:CA:A:CISO_mwh = " %20.6f f458
* f459 = eia861:590:CA:A:CISO_usd_mwh; expected 193.6546982154452
scalar f459 = f457/f458
display "eia861:590:CA:A:CISO_usd_mwh = " %20.6f f459
* f460 = eia861:6452:FL:A:FPL_usd; expected 10399719000.0
quietly summarize value if role == "eia861:6452:FL:A:FPL_usd"
assert r(N) == 1
scalar f460 = r(mean)
display "eia861:6452:FL:A:FPL_usd = " %20.6f f460
* f461 = eia861:6452:FL:A:FPL_mwh; expected 71155041.0
quietly summarize value if role == "eia861:6452:FL:A:FPL_mwh"
assert r(N) == 1
scalar f461 = r(mean)
display "eia861:6452:FL:A:FPL_mwh = " %20.6f f461
* f462 = eia861:6452:FL:A:FPL_usd_mwh; expected 146.155758662271
scalar f462 = f460/f461
display "eia861:6452:FL:A:FPL_usd_mwh = " %20.6f f462
* f463 = eia861:6455:FL:A:FPC_usd; expected 4046010000.0
quietly summarize value if role == "eia861:6455:FL:A:FPC_usd"
assert r(N) == 1
scalar f463 = r(mean)
display "eia861:6455:FL:A:FPC_usd = " %20.6f f463
* f464 = eia861:6455:FL:A:FPC_mwh; expected 22032433.0
quietly summarize value if role == "eia861:6455:FL:A:FPC_mwh"
assert r(N) == 1
scalar f464 = r(mean)
display "eia861:6455:FL:A:FPC_mwh = " %20.6f f464
* f465 = eia861:6455:FL:A:FPC_usd_mwh; expected 183.63882009762608
scalar f465 = f463/f464
display "eia861:6455:FL:A:FPC_usd_mwh = " %20.6f f465
* f466 = eia861:66101:PA:A:PJM_usd; expected 2930981900.0
quietly summarize value if role == "eia861:66101:PA:A:PJM_usd"
assert r(N) == 1
scalar f466 = r(mean)
display "eia861:66101:PA:A:PJM_usd = " %20.6f f466
* f467 = eia861:66101:PA:A:PJM_mwh; expected 15613670.0
quietly summarize value if role == "eia861:66101:PA:A:PJM_mwh"
assert r(N) == 1
scalar f467 = r(mean)
display "eia861:66101:PA:A:PJM_mwh = " %20.6f f467
* f468 = eia861:66101:PA:A:PJM_usd_mwh; expected 187.71896037254535
scalar f468 = f466/f467
display "eia861:66101:PA:A:PJM_usd_mwh = " %20.6f f468
* f469 = eia861:689:MN:A:MISO_usd; expected 184711500.0
quietly summarize value if role == "eia861:689:MN:A:MISO_usd"
assert r(N) == 1
scalar f469 = r(mean)
display "eia861:689:MN:A:MISO_usd = " %20.6f f469
* f470 = eia861:689:MN:A:MISO_mwh; expected 1309448.0
quietly summarize value if role == "eia861:689:MN:A:MISO_mwh"
assert r(N) == 1
scalar f470 = r(mean)
display "eia861:689:MN:A:MISO_mwh = " %20.6f f470
* f471 = eia861:689:MN:A:MISO_usd_mwh; expected 141.06058430728064
scalar f471 = f469/f470
display "eia861:689:MN:A:MISO_usd_mwh = " %20.6f f471
* f472 = eia861:7090:GA:A:SOCO_usd; expected 255839400.0
quietly summarize value if role == "eia861:7090:GA:A:SOCO_usd"
assert r(N) == 1
scalar f472 = r(mean)
display "eia861:7090:GA:A:SOCO_usd = " %20.6f f472
* f473 = eia861:7090:GA:A:SOCO_mwh; expected 2038091.0
quietly summarize value if role == "eia861:7090:GA:A:SOCO_mwh"
assert r(N) == 1
scalar f473 = r(mean)
display "eia861:7090:GA:A:SOCO_mwh = " %20.6f f473
* f474 = eia861:7090:GA:A:SOCO_usd_mwh; expected 125.52893859989568
scalar f474 = f472/f473
display "eia861:7090:GA:A:SOCO_usd_mwh = " %20.6f f474
* f475 = eia861:7140:GA:A:SOCO_usd; expected 4796297400.0
quietly summarize value if role == "eia861:7140:GA:A:SOCO_usd"
assert r(N) == 1
scalar f475 = r(mean)
display "eia861:7140:GA:A:SOCO_usd = " %20.6f f475
* f476 = eia861:7140:GA:A:SOCO_mwh; expected 29462359.0
quietly summarize value if role == "eia861:7140:GA:A:SOCO_mwh"
assert r(N) == 1
scalar f476 = r(mean)
display "eia861:7140:GA:A:SOCO_mwh = " %20.6f f476
* f477 = eia861:7140:GA:A:SOCO_usd_mwh; expected 162.79407226013367
scalar f477 = f475/f476
display "eia861:7140:GA:A:SOCO_usd_mwh = " %20.6f f477
* f478 = eia861:733:VA:A:PJM_usd; expected 1043643000.0
quietly summarize value if role == "eia861:733:VA:A:PJM_usd"
assert r(N) == 1
scalar f478 = r(mean)
display "eia861:733:VA:A:PJM_usd = " %20.6f f478
* f479 = eia861:733:VA:A:PJM_mwh; expected 6080422.0
quietly summarize value if role == "eia861:733:VA:A:PJM_mwh"
assert r(N) == 1
scalar f479 = r(mean)
display "eia861:733:VA:A:PJM_mwh = " %20.6f f479
* f480 = eia861:733:VA:A:PJM_usd_mwh; expected 171.63989604668888
scalar f480 = f478/f479
display "eia861:733:VA:A:PJM_usd_mwh = " %20.6f f480
* f481 = eia861:733:WV:A:PJM_usd; expected 819337000.0
quietly summarize value if role == "eia861:733:WV:A:PJM_usd"
assert r(N) == 1
scalar f481 = r(mean)
display "eia861:733:WV:A:PJM_usd = " %20.6f f481
* f482 = eia861:733:WV:A:PJM_mwh; expected 4828303.0
quietly summarize value if role == "eia861:733:WV:A:PJM_mwh"
assert r(N) == 1
scalar f482 = r(mean)
display "eia861:733:WV:A:PJM_mwh = " %20.6f f482
* f483 = eia861:733:WV:A:PJM_usd_mwh; expected 169.69461112941752
scalar f483 = f481/f482
display "eia861:733:WV:A:PJM_usd_mwh = " %20.6f f483
* f484 = eia861:7601:VT:A:ISNE_usd; expected 382311000.0
quietly summarize value if role == "eia861:7601:VT:A:ISNE_usd"
assert r(N) == 1
scalar f484 = r(mean)
display "eia861:7601:VT:A:ISNE_usd = " %20.6f f484
* f485 = eia861:7601:VT:A:ISNE_mwh; expected 1641614.0
quietly summarize value if role == "eia861:7601:VT:A:ISNE_mwh"
assert r(N) == 1
scalar f485 = r(mean)
display "eia861:7601:VT:A:ISNE_mwh = " %20.6f f485
* f486 = eia861:7601:VT:A:ISNE_usd_mwh; expected 232.8872682616011
scalar f486 = f484/f485
display "eia861:7601:VT:A:ISNE_usd_mwh = " %20.6f f486
* f487 = eia861:803:AZ:A:AZPS_usd; expected 2541319900.0
quietly summarize value if role == "eia861:803:AZ:A:AZPS_usd"
assert r(N) == 1
scalar f487 = r(mean)
display "eia861:803:AZ:A:AZPS_usd = " %20.6f f487
* f488 = eia861:803:AZ:A:AZPS_mwh; expected 14921985.0
quietly summarize value if role == "eia861:803:AZ:A:AZPS_mwh"
assert r(N) == 1
scalar f488 = r(mean)
display "eia861:803:AZ:A:AZPS_mwh = " %20.6f f488
* f489 = eia861:803:AZ:A:AZPS_usd_mwh; expected 170.3070938618421
scalar f489 = f487/f488
display "eia861:803:AZ:A:AZPS_usd_mwh = " %20.6f f489
* f490 = eia861:814:AR:A:MISO_usd; expected 1064743800.0
quietly summarize value if role == "eia861:814:AR:A:MISO_usd"
assert r(N) == 1
scalar f490 = r(mean)
display "eia861:814:AR:A:MISO_usd = " %20.6f f490
* f491 = eia861:814:AR:A:MISO_mwh; expected 7970238.0
quietly summarize value if role == "eia861:814:AR:A:MISO_mwh"
assert r(N) == 1
scalar f491 = r(mean)
display "eia861:814:AR:A:MISO_mwh = " %20.6f f491
* f492 = eia861:814:AR:A:MISO_usd_mwh; expected 133.58996306007424
scalar f492 = f490/f491
display "eia861:814:AR:A:MISO_usd_mwh = " %20.6f f492
* f493 = eia861:9094:AL:A:TVA_usd; expected 347968000.0
quietly summarize value if role == "eia861:9094:AL:A:TVA_usd"
assert r(N) == 1
scalar f493 = r(mean)
display "eia861:9094:AL:A:TVA_usd = " %20.6f f493
* f494 = eia861:9094:AL:A:TVA_mwh; expected 2781067.0
quietly summarize value if role == "eia861:9094:AL:A:TVA_mwh"
assert r(N) == 1
scalar f494 = r(mean)
display "eia861:9094:AL:A:TVA_mwh = " %20.6f f494
* f495 = eia861:9094:AL:A:TVA_usd_mwh; expected 125.12032252369325
scalar f495 = f493/f494
display "eia861:9094:AL:A:TVA_usd_mwh = " %20.6f f495
* f496 = eia861:9191:ID:A:IPCO_usd; expected 686214400.0
quietly summarize value if role == "eia861:9191:ID:A:IPCO_usd"
assert r(N) == 1
scalar f496 = r(mean)
display "eia861:9191:ID:A:IPCO_usd = " %20.6f f496
* f497 = eia861:9191:ID:A:IPCO_mwh; expected 5826205.0
quietly summarize value if role == "eia861:9191:ID:A:IPCO_mwh"
assert r(N) == 1
scalar f497 = r(mean)
display "eia861:9191:ID:A:IPCO_mwh = " %20.6f f497
* f498 = eia861:9191:ID:A:IPCO_usd_mwh; expected 117.78068227945978
scalar f498 = f496/f497
display "eia861:9191:ID:A:IPCO_usd_mwh = " %20.6f f498
* f499 = eia861:9216:CA:A:IID_usd; expected 346938000.0
quietly summarize value if role == "eia861:9216:CA:A:IID_usd"
assert r(N) == 1
scalar f499 = r(mean)
display "eia861:9216:CA:A:IID_usd = " %20.6f f499
* f500 = eia861:9216:CA:A:IID_mwh; expected 1856744.0
quietly summarize value if role == "eia861:9216:CA:A:IID_mwh"
assert r(N) == 1
scalar f500 = r(mean)
display "eia861:9216:CA:A:IID_mwh = " %20.6f f500
* f501 = eia861:9216:CA:A:IID_usd_mwh; expected 186.85289948425847
scalar f501 = f499/f500
display "eia861:9216:CA:A:IID_usd_mwh = " %20.6f f501
* f502 = eia861:9273:IN:A:MISO_usd; expected 779340800.0
quietly summarize value if role == "eia861:9273:IN:A:MISO_usd"
assert r(N) == 1
scalar f502 = r(mean)
display "eia861:9273:IN:A:MISO_usd = " %20.6f f502
* f503 = eia861:9273:IN:A:MISO_mwh; expected 5304187.0
quietly summarize value if role == "eia861:9273:IN:A:MISO_mwh"
assert r(N) == 1
scalar f503 = r(mean)
display "eia861:9273:IN:A:MISO_mwh = " %20.6f f503
* f504 = eia861:9273:IN:A:MISO_usd_mwh; expected 146.9293597680474
scalar f504 = f502/f503
display "eia861:9273:IN:A:MISO_usd_mwh = " %20.6f f504
* f505 = eia861:9324:IN:A:PJM_usd; expected 746282700.0
quietly summarize value if role == "eia861:9324:IN:A:PJM_usd"
assert r(N) == 1
scalar f505 = r(mean)
display "eia861:9324:IN:A:PJM_usd = " %20.6f f505
* f506 = eia861:9324:IN:A:PJM_mwh; expected 4348366.0
quietly summarize value if role == "eia861:9324:IN:A:PJM_mwh"
assert r(N) == 1
scalar f506 = r(mean)
display "eia861:9324:IN:A:PJM_mwh = " %20.6f f506
* f507 = eia861:9324:IN:A:PJM_usd_mwh; expected 171.62370876784522
scalar f507 = f505/f506
display "eia861:9324:IN:A:PJM_usd_mwh = " %20.6f f507
* f508 = eia861:9324:MI:A:PJM_usd; expected 193411300.0
quietly summarize value if role == "eia861:9324:MI:A:PJM_usd"
assert r(N) == 1
scalar f508 = r(mean)
display "eia861:9324:MI:A:PJM_usd = " %20.6f f508
* f509 = eia861:9324:MI:A:PJM_mwh; expected 1124815.0
quietly summarize value if role == "eia861:9324:MI:A:PJM_mwh"
assert r(N) == 1
scalar f509 = r(mean)
display "eia861:9324:MI:A:PJM_mwh = " %20.6f f509
* f510 = eia861:9324:MI:A:PJM_usd_mwh; expected 171.9494316843214
scalar f510 = f508/f509
display "eia861:9324:MI:A:PJM_usd_mwh = " %20.6f f510
* f511 = eia861:9336:CO:A:PSCO_usd; expected 266472300.0
quietly summarize value if role == "eia861:9336:CO:A:PSCO_usd"
assert r(N) == 1
scalar f511 = r(mean)
display "eia861:9336:CO:A:PSCO_usd = " %20.6f f511
* f512 = eia861:9336:CO:A:PSCO_mwh; expected 1706292.0
quietly summarize value if role == "eia861:9336:CO:A:PSCO_mwh"
assert r(N) == 1
scalar f512 = r(mean)
display "eia861:9336:CO:A:PSCO_mwh = " %20.6f f512
* f513 = eia861:9336:CO:A:PSCO_usd_mwh; expected 156.1703975638402
scalar f513 = f511/f512
display "eia861:9336:CO:A:PSCO_usd_mwh = " %20.6f f513
* f514 = eia861:9417:IA:A:MISO_usd; expected 661272000.0
quietly summarize value if role == "eia861:9417:IA:A:MISO_usd"
assert r(N) == 1
scalar f514 = r(mean)
display "eia861:9417:IA:A:MISO_usd = " %20.6f f514
* f515 = eia861:9417:IA:A:MISO_mwh; expected 3721680.0
quietly summarize value if role == "eia861:9417:IA:A:MISO_mwh"
assert r(N) == 1
scalar f515 = r(mean)
display "eia861:9417:IA:A:MISO_mwh = " %20.6f f515
* f516 = eia861:9417:IA:A:MISO_usd_mwh; expected 177.6810472689753
scalar f516 = f514/f515
display "eia861:9417:IA:A:MISO_usd_mwh = " %20.6f f516
* f517 = eia861:9601:GA:A:SOCO_usd; expected 424155100.0
quietly summarize value if role == "eia861:9601:GA:A:SOCO_usd"
assert r(N) == 1
scalar f517 = r(mean)
display "eia861:9601:GA:A:SOCO_usd = " %20.6f f517
* f518 = eia861:9601:GA:A:SOCO_mwh; expected 3573331.0
quietly summarize value if role == "eia861:9601:GA:A:SOCO_mwh"
assert r(N) == 1
scalar f518 = r(mean)
display "eia861:9601:GA:A:SOCO_mwh = " %20.6f f518
* f519 = eia861:9601:GA:A:SOCO_usd_mwh; expected 118.70019877811487
scalar f519 = f517/f518
display "eia861:9601:GA:A:SOCO_usd_mwh = " %20.6f f519
* f520 = eia861:9617:FL:A:JEA_usd; expected 841905000.0
quietly summarize value if role == "eia861:9617:FL:A:JEA_usd"
assert r(N) == 1
scalar f520 = r(mean)
display "eia861:9617:FL:A:JEA_usd = " %20.6f f520
* f521 = eia861:9617:FL:A:JEA_mwh; expected 6081248.0
quietly summarize value if role == "eia861:9617:FL:A:JEA_mwh"
assert r(N) == 1
scalar f521 = r(mean)
display "eia861:9617:FL:A:JEA_mwh = " %20.6f f521
* f522 = eia861:9617:FL:A:JEA_usd_mwh; expected 138.4427998989681
scalar f522 = f520/f521
display "eia861:9617:FL:A:JEA_usd_mwh = " %20.6f f522
* f523 = eia861:963:NJ:A:PJM_usd; expected 932774100.0
quietly summarize value if role == "eia861:963:NJ:A:PJM_usd"
assert r(N) == 1
scalar f523 = r(mean)
display "eia861:963:NJ:A:PJM_usd = " %20.6f f523
* f524 = eia861:963:NJ:A:PJM_mwh; expected 3610381.0
quietly summarize value if role == "eia861:963:NJ:A:PJM_mwh"
assert r(N) == 1
scalar f524 = r(mean)
display "eia861:963:NJ:A:PJM_mwh = " %20.6f f524
* f525 = eia861:963:NJ:A:PJM_usd_mwh; expected 258.3589100430121
scalar f525 = f523/f524
display "eia861:963:NJ:A:PJM_usd_mwh = " %20.6f f525
* f526 = eia861:9726:NJ:A:PJM_usd; expected 1661049400.0
quietly summarize value if role == "eia861:9726:NJ:A:PJM_usd"
assert r(N) == 1
scalar f526 = r(mean)
display "eia861:9726:NJ:A:PJM_usd = " %20.6f f526
* f527 = eia861:9726:NJ:A:PJM_mwh; expected 9034595.0
quietly summarize value if role == "eia861:9726:NJ:A:PJM_mwh"
assert r(N) == 1
scalar f527 = r(mean)
display "eia861:9726:NJ:A:PJM_mwh = " %20.6f f527
* f528 = eia861:9726:NJ:A:PJM_usd_mwh; expected 183.8543288326704
scalar f528 = f526/f527
display "eia861:9726:NJ:A:PJM_usd_mwh = " %20.6f f528
