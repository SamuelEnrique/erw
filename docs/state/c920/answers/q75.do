* Reprint the figures of question q75 of chain 920 from q75.csv (Stata; not run here).
* Which state switched on the most new batteries in 2026?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q75.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_mw; expected 13099.0
quietly summarize value if role == "all"
scalar f1 = r(sum)
display "us_mw = " %20.6f f1
* f2 = AZ_mw; expected 1937.0
quietly summarize value if role == "AZ_mw"
scalar f2 = r(sum)
display "AZ_mw = " %20.6f f2
* f3 = AZ_share_pct; expected 14.787388350255744
scalar f3 = f2/f1*100
display "AZ_share_pct = " %20.6f f3
* f4 = AZ_mwh; expected 6118.0
quietly summarize value if role == "AZ_mwh"
scalar f4 = r(sum)
display "AZ_mwh = " %20.6f f4
* f5 = CA_mw; expected 1565.8
quietly summarize value if role == "CA_mw"
scalar f5 = r(sum)
display "CA_mw = " %20.6f f5
* f6 = CA_share_pct; expected 11.953584243071989
scalar f6 = f5/f1*100
display "CA_share_pct = " %20.6f f6
* f7 = CA_mwh; expected 5883.6
quietly summarize value if role == "CA_mwh"
scalar f7 = r(sum)
display "CA_mwh = " %20.6f f7
* f8 = CO_mw; expected 200.0
quietly summarize value if role == "CO_mw"
scalar f8 = r(sum)
display "CO_mw = " %20.6f f8
* f9 = CO_share_pct; expected 1.5268341094740057
scalar f9 = f8/f1*100
display "CO_share_pct = " %20.6f f9
* f10 = CO_mwh; expected 800.0
quietly summarize value if role == "CO_mwh"
scalar f10 = r(sum)
display "CO_mwh = " %20.6f f10
* f11 = FL_mw; expected 20.0
quietly summarize value if role == "FL_mw"
scalar f11 = r(sum)
display "FL_mw = " %20.6f f11
* f12 = FL_share_pct; expected 0.15268341094740057
scalar f12 = f11/f1*100
display "FL_share_pct = " %20.6f f12
* f13 = FL_mwh; expected 40.0
quietly summarize value if role == "FL_mwh"
scalar f13 = r(sum)
display "FL_mwh = " %20.6f f13
* f14 = GA_mw; expected 775.0
quietly summarize value if role == "GA_mw"
scalar f14 = r(sum)
display "GA_mw = " %20.6f f14
* f15 = GA_share_pct; expected 5.916482174211772
scalar f15 = f14/f1*100
display "GA_share_pct = " %20.6f f15
* f16 = GA_mwh; expected 2600.0
quietly summarize value if role == "GA_mwh"
scalar f16 = r(sum)
display "GA_mwh = " %20.6f f16
* f17 = IA_mw; expected 99.0
quietly summarize value if role == "IA_mw"
scalar f17 = r(sum)
display "IA_mw = " %20.6f f17
* f18 = IA_share_pct; expected 0.7557828841896328
scalar f18 = f17/f1*100
display "IA_share_pct = " %20.6f f18
* f19 = IA_mwh; expected 99.0
quietly summarize value if role == "IA_mwh"
scalar f19 = r(sum)
display "IA_mwh = " %20.6f f19
* f20 = ID_mw; expected 200.0
quietly summarize value if role == "ID_mw"
scalar f20 = r(sum)
display "ID_mw = " %20.6f f20
* f21 = ID_share_pct; expected 1.5268341094740057
scalar f21 = f20/f1*100
display "ID_share_pct = " %20.6f f21
* f22 = ID_mwh; expected 800.0
quietly summarize value if role == "ID_mwh"
scalar f22 = r(sum)
display "ID_mwh = " %20.6f f22
* f23 = IL_mw; expected 2.0
quietly summarize value if role == "IL_mw"
scalar f23 = r(sum)
display "IL_mw = " %20.6f f23
* f24 = IL_share_pct; expected 0.015268341094740057
scalar f24 = f23/f1*100
display "IL_share_pct = " %20.6f f24
* f25 = IL_mwh; expected 8.0
quietly summarize value if role == "IL_mwh"
scalar f25 = r(sum)
display "IL_mwh = " %20.6f f25
* f26 = IN_mw; expected 250.0
quietly summarize value if role == "IN_mw"
scalar f26 = r(sum)
display "IN_mw = " %20.6f f26
* f27 = IN_share_pct; expected 1.9085426368425071
scalar f27 = f26/f1*100
display "IN_share_pct = " %20.6f f27
* f28 = IN_mwh; expected 180.0
quietly summarize value if role == "IN_mwh"
scalar f28 = r(sum)
display "IN_mwh = " %20.6f f28
* f29 = MA_mw; expected 250.0
quietly summarize value if role == "MA_mw"
scalar f29 = r(sum)
display "MA_mw = " %20.6f f29
* f30 = MA_share_pct; expected 1.9085426368425071
scalar f30 = f29/f1*100
display "MA_share_pct = " %20.6f f30
* f31 = MA_mwh; expected 500.0
quietly summarize value if role == "MA_mwh"
scalar f31 = r(sum)
display "MA_mwh = " %20.6f f31
* f32 = MS_mw; expected 50.0
quietly summarize value if role == "MS_mw"
scalar f32 = r(sum)
display "MS_mw = " %20.6f f32
* f33 = MS_share_pct; expected 0.3817085273685014
scalar f33 = f32/f1*100
display "MS_share_pct = " %20.6f f33
* f34 = MS_mwh; expected 200.0
quietly summarize value if role == "MS_mwh"
scalar f34 = r(sum)
display "MS_mwh = " %20.6f f34
* f35 = NC_mw; expected 82.3
quietly summarize value if role == "NC_mw"
scalar f35 = r(sum)
display "NC_mw = " %20.6f f35
* f36 = NC_share_pct; expected 0.6282922360485532
scalar f36 = f35/f1*100
display "NC_share_pct = " %20.6f f36
* f37 = NC_mwh; expected 234.5
quietly summarize value if role == "NC_mwh"
scalar f37 = r(sum)
display "NC_mwh = " %20.6f f37
* f38 = NE_mw; expected 3.0
quietly summarize value if role == "NE_mw"
scalar f38 = r(sum)
display "NE_mw = " %20.6f f38
* f39 = NE_share_pct; expected 0.022902511642110084
scalar f39 = f38/f1*100
display "NE_share_pct = " %20.6f f39
* f40 = NE_mwh; expected 12.0
quietly summarize value if role == "NE_mwh"
scalar f40 = r(sum)
display "NE_mwh = " %20.6f f40
* f41 = NJ_mw; expected 23.2
quietly summarize value if role == "NJ_mw"
scalar f41 = r(sum)
display "NJ_mw = " %20.6f f41
* f42 = NJ_share_pct; expected 0.17711275669898466
scalar f42 = f41/f1*100
display "NJ_share_pct = " %20.6f f42
* f43 = NJ_mwh; expected 40.1
quietly summarize value if role == "NJ_mwh"
scalar f43 = r(sum)
display "NJ_mwh = " %20.6f f43
* f44 = NM_mw; expected 476.0
quietly summarize value if role == "NM_mw"
scalar f44 = r(sum)
display "NM_mw = " %20.6f f44
* f45 = NM_share_pct; expected 3.6338651805481335
scalar f45 = f44/f1*100
display "NM_share_pct = " %20.6f f45
* f46 = NM_mwh; expected 1536.0
quietly summarize value if role == "NM_mwh"
scalar f46 = r(sum)
display "NM_mwh = " %20.6f f46
* f47 = NV_mw; expected 400.0
quietly summarize value if role == "NV_mw"
scalar f47 = r(sum)
display "NV_mw = " %20.6f f47
* f48 = NV_share_pct; expected 3.0536682189480113
scalar f48 = f47/f1*100
display "NV_share_pct = " %20.6f f48
* f49 = NV_mwh; expected 1600.0
quietly summarize value if role == "NV_mwh"
scalar f49 = r(sum)
display "NV_mwh = " %20.6f f49
* f50 = NY_mw; expected 13.5
quietly summarize value if role == "NY_mw"
scalar f50 = r(sum)
display "NY_mw = " %20.6f f50
* f51 = NY_share_pct; expected 0.10306130238949539
scalar f51 = f50/f1*100
display "NY_share_pct = " %20.6f f51
* f52 = NY_mwh; expected 58.9
quietly summarize value if role == "NY_mwh"
scalar f52 = r(sum)
display "NY_mwh = " %20.6f f52
* f53 = OH_mw; expected 15.6
quietly summarize value if role == "OH_mw"
scalar f53 = r(sum)
display "OH_mw = " %20.6f f53
* f54 = OH_share_pct; expected 0.11909306053897245
scalar f54 = f53/f1*100
display "OH_share_pct = " %20.6f f54
* f55 = OH_mwh; expected 30.8
quietly summarize value if role == "OH_mwh"
scalar f55 = r(sum)
display "OH_mwh = " %20.6f f55
* f56 = TX_mw; expected 5695.6
quietly summarize value if role == "TX_mw"
scalar f56 = r(sum)
display "TX_mw = " %20.6f f56
* f57 = TX_share_pct; expected 43.48118176960074
scalar f57 = f56/f1*100
display "TX_share_pct = " %20.6f f57
* f58 = TX_mwh; expected 11441.8
quietly summarize value if role == "TX_mwh"
scalar f58 = r(sum)
display "TX_mwh = " %20.6f f58
* f59 = UT_mw; expected 870.0
quietly summarize value if role == "UT_mw"
scalar f59 = r(sum)
display "UT_mw = " %20.6f f59
* f60 = UT_share_pct; expected 6.641728376211925
scalar f60 = f59/f1*100
display "UT_share_pct = " %20.6f f60
* f61 = UT_mwh; expected 2520.0
quietly summarize value if role == "UT_mwh"
scalar f61 = r(sum)
display "UT_mwh = " %20.6f f61
* f62 = VA_mw; expected 150.0
quietly summarize value if role == "VA_mw"
scalar f62 = r(sum)
display "VA_mw = " %20.6f f62
* f63 = VA_share_pct; expected 1.1451255821055042
scalar f63 = f62/f1*100
display "VA_share_pct = " %20.6f f63
* f64 = VA_mwh; expected 734.0
quietly summarize value if role == "VA_mwh"
scalar f64 = r(sum)
display "VA_mwh = " %20.6f f64
* f65 = WI_mw; expected 21.0
quietly summarize value if role == "WI_mw"
scalar f65 = r(sum)
display "WI_mw = " %20.6f f65
* f66 = WI_share_pct; expected 0.1603175814947706
scalar f66 = f65/f1*100
display "WI_share_pct = " %20.6f f66
* f67 = WI_mwh; expected 84.0
quietly summarize value if role == "WI_mwh"
scalar f67 = r(sum)
display "WI_mwh = " %20.6f f67
