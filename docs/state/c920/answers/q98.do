* Reprint the figures of question q98 of chain 920 from q98.csv (Stata; not run here).
* Which grid area's demand grew most from 2025 to 2026, of the large ones?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q98.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = BPAT_26_mwh; expected 60031349.0
quietly summarize value if role == "BPAT_26"
scalar f1 = r(sum)
display "BPAT_26_mwh = " %20.6f f1
* f2 = BPAT_25_mwh; expected 57213012.0
quietly summarize value if role == "BPAT_25"
scalar f2 = r(sum)
display "BPAT_25_mwh = " %20.6f f2
* f3 = BPAT_pct; expected 4.926041998977437
scalar f3 = (f1/f2-1)*100
display "BPAT_pct = " %20.6f f3
* f4 = CISO_26_mwh; expected 223736080.0
quietly summarize value if role == "CISO_26"
scalar f4 = r(sum)
display "CISO_26_mwh = " %20.6f f4
* f5 = CISO_25_mwh; expected 211656446.0
quietly summarize value if role == "CISO_25"
scalar f5 = r(sum)
display "CISO_25_mwh = " %20.6f f5
* f6 = CISO_pct; expected 5.707189281634251
scalar f6 = (f4/f5-1)*100
display "CISO_pct = " %20.6f f6
* f7 = CPLE_26_mwh; expected 60497138.0
quietly summarize value if role == "CPLE_26"
scalar f7 = r(sum)
display "CPLE_26_mwh = " %20.6f f7
* f8 = CPLE_25_mwh; expected 59590935.0
quietly summarize value if role == "CPLE_25"
scalar f8 = r(sum)
display "CPLE_25_mwh = " %20.6f f8
* f9 = CPLE_pct; expected 1.5207061275343214
scalar f9 = (f7/f8-1)*100
display "CPLE_pct = " %20.6f f9
* f10 = DUK_26_mwh; expected 105844384.0
quietly summarize value if role == "DUK_26"
scalar f10 = r(sum)
display "DUK_26_mwh = " %20.6f f10
* f11 = DUK_25_mwh; expected 103621670.0
quietly summarize value if role == "DUK_25"
scalar f11 = r(sum)
display "DUK_25_mwh = " %20.6f f11
* f12 = DUK_pct; expected 2.145028158685336
scalar f12 = (f10/f11-1)*100
display "DUK_pct = " %20.6f f12
* f13 = ERCO_26_mwh; expected 484624848.0
quietly summarize value if role == "ERCO_26"
scalar f13 = r(sum)
display "ERCO_26_mwh = " %20.6f f13
* f14 = ERCO_25_mwh; expected 463522529.0
quietly summarize value if role == "ERCO_25"
scalar f14 = r(sum)
display "ERCO_25_mwh = " %20.6f f14
* f15 = ERCO_pct; expected 4.55259834846129
scalar f15 = (f13/f14-1)*100
display "ERCO_pct = " %20.6f f15
* f16 = FPC_26_mwh; expected 56714508.0
quietly summarize value if role == "FPC_26"
scalar f16 = r(sum)
display "FPC_26_mwh = " %20.6f f16
* f17 = FPC_25_mwh; expected 55339604.0
quietly summarize value if role == "FPC_25"
scalar f17 = r(sum)
display "FPC_25_mwh = " %20.6f f17
* f18 = FPC_pct; expected 2.4844847100821355
scalar f18 = (f16/f17-1)*100
display "FPC_pct = " %20.6f f18
* f19 = FPL_26_mwh; expected 143191241.0
quietly summarize value if role == "FPL_26"
scalar f19 = r(sum)
display "FPL_26_mwh = " %20.6f f19
* f20 = FPL_25_mwh; expected 139458995.0
quietly summarize value if role == "FPL_25"
scalar f20 = r(sum)
display "FPL_25_mwh = " %20.6f f20
* f21 = FPL_pct; expected 2.6762318199697432
scalar f21 = (f19/f20-1)*100
display "FPL_pct = " %20.6f f21
* f22 = ISNE_26_mwh; expected 109116601.0
quietly summarize value if role == "ISNE_26"
scalar f22 = r(sum)
display "ISNE_26_mwh = " %20.6f f22
* f23 = ISNE_25_mwh; expected 107858816.0
quietly summarize value if role == "ISNE_25"
scalar f23 = r(sum)
display "ISNE_25_mwh = " %20.6f f23
* f24 = ISNE_pct; expected 1.1661401882994804
scalar f24 = (f22/f23-1)*100
display "ISNE_pct = " %20.6f f24
* f25 = MISO_26_mwh; expected 640577804.0
quietly summarize value if role == "MISO_26"
scalar f25 = r(sum)
display "MISO_26_mwh = " %20.6f f25
* f26 = MISO_25_mwh; expected 628227993.0
quietly summarize value if role == "MISO_25"
scalar f26 = r(sum)
display "MISO_25_mwh = " %20.6f f26
* f27 = MISO_pct; expected 1.9658167317609498
scalar f27 = (f25/f26-1)*100
display "MISO_pct = " %20.6f f27
* f28 = NYIS_26_mwh; expected 140757918.0
quietly summarize value if role == "NYIS_26"
scalar f28 = r(sum)
display "NYIS_26_mwh = " %20.6f f28
* f29 = NYIS_25_mwh; expected 142294249.0
quietly summarize value if role == "NYIS_25"
scalar f29 = r(sum)
display "NYIS_25_mwh = " %20.6f f29
* f30 = NYIS_pct; expected -1.0796859400832193
scalar f30 = (f28/f29-1)*100
display "NYIS_pct = " %20.6f f30
* f31 = PACE_26_mwh; expected 50723442.0
quietly summarize value if role == "PACE_26"
scalar f31 = r(sum)
display "PACE_26_mwh = " %20.6f f31
* f32 = PACE_25_mwh; expected 50507201.0
quietly summarize value if role == "PACE_25"
scalar f32 = r(sum)
display "PACE_25_mwh = " %20.6f f32
* f33 = PACE_pct; expected 0.4281389499291466
scalar f33 = (f31/f32-1)*100
display "PACE_pct = " %20.6f f33
* f34 = PJM_26_mwh; expected 813741848.0
quietly summarize value if role == "PJM_26"
scalar f34 = r(sum)
display "PJM_26_mwh = " %20.6f f34
* f35 = PJM_25_mwh; expected 792161042.0
quietly summarize value if role == "PJM_25"
scalar f35 = r(sum)
display "PJM_25_mwh = " %20.6f f35
* f36 = PJM_pct; expected 2.724295295501289
scalar f36 = (f34/f35-1)*100
display "PJM_pct = " %20.6f f36
* f37 = SOCO_26_mwh; expected 231101808.0
quietly summarize value if role == "SOCO_26"
scalar f37 = r(sum)
display "SOCO_26_mwh = " %20.6f f37
* f38 = SOCO_25_mwh; expected 226126434.0
quietly summarize value if role == "SOCO_25"
scalar f38 = r(sum)
display "SOCO_25_mwh = " %20.6f f38
* f39 = SOCO_pct; expected 2.2002620003285456
scalar f39 = (f37/f38-1)*100
display "SOCO_pct = " %20.6f f39
* f40 = SWPP_26_mwh; expected 294025802.0
quietly summarize value if role == "SWPP_26"
scalar f40 = r(sum)
display "SWPP_26_mwh = " %20.6f f40
* f41 = SWPP_25_mwh; expected 283044293.0
quietly summarize value if role == "SWPP_25"
scalar f41 = r(sum)
display "SWPP_25_mwh = " %20.6f f41
* f42 = SWPP_pct; expected 3.8797846385123957
scalar f42 = (f40/f41-1)*100
display "SWPP_pct = " %20.6f f42
* f43 = TVA_26_mwh; expected 163907999.0
quietly summarize value if role == "TVA_26"
scalar f43 = r(sum)
display "TVA_26_mwh = " %20.6f f43
* f44 = TVA_25_mwh; expected 161105199.0
quietly summarize value if role == "TVA_25"
scalar f44 = r(sum)
display "TVA_25_mwh = " %20.6f f44
* f45 = TVA_pct; expected 1.7397328065123396
scalar f45 = (f43/f44-1)*100
display "TVA_pct = " %20.6f f45
* f46 = US48_26_mwh; expected 4161358861.0
quietly summarize value if role == "US48_26"
scalar f46 = r(sum)
display "US48_26_mwh = " %20.6f f46
* f47 = US48_25_mwh; expected 4056845698.0
quietly summarize value if role == "US48_25"
scalar f47 = r(sum)
display "US48_25_mwh = " %20.6f f47
* f48 = US48_pct; expected 2.576217356541921
scalar f48 = (f46/f47-1)*100
display "US48_pct = " %20.6f f48
