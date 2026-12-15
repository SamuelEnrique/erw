* Reprint the figures of question q72 of chain 920 from q72.csv (Stata; not run here).
* Which month of 2026 had the most coal in the mix, and which the least?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q72.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_202501; expected 402013089.79
quietly summarize value if role == "all_202501"
scalar f1 = r(sum)
display "all_202501 = " %20.6f f1
* f2 = coal_202501; expected 82936717.3
quietly summarize value if role == "coal_202501"
scalar f2 = r(sum)
display "coal_202501 = " %20.6f f2
* f3 = coal_share_202501; expected 20.630352445320558
scalar f3 = f2/f1*100
display "coal_share_202501 = " %20.6f f3
* f4 = all_202502; expected 338691755.59
quietly summarize value if role == "all_202502"
scalar f4 = r(sum)
display "all_202502 = " %20.6f f4
* f5 = coal_202502; expected 62127879.07
quietly summarize value if role == "coal_202502"
scalar f5 = r(sum)
display "coal_202502 = " %20.6f f5
* f6 = coal_share_202502; expected 18.343487269648307
scalar f6 = f5/f4*100
display "coal_share_202502 = " %20.6f f6
* f7 = all_202503; expected 333396778.12
quietly summarize value if role == "all_202503"
scalar f7 = r(sum)
display "all_202503 = " %20.6f f7
* f8 = coal_202503; expected 49120641.81
quietly summarize value if role == "coal_202503"
scalar f8 = r(sum)
display "coal_202503 = " %20.6f f8
* f9 = coal_share_202503; expected 14.733388272972434
scalar f9 = f8/f7*100
display "coal_share_202503 = " %20.6f f9
* f10 = all_202504; expected 320773333.47
quietly summarize value if role == "all_202504"
scalar f10 = r(sum)
display "all_202504 = " %20.6f f10
* f11 = coal_202504; expected 45545415.92
quietly summarize value if role == "coal_202504"
scalar f11 = r(sum)
display "coal_202504 = " %20.6f f11
* f12 = coal_share_202504; expected 14.198629115240834
scalar f12 = f11/f10*100
display "coal_share_202504 = " %20.6f f12
* f13 = all_202505; expected 345569321.15999997
quietly summarize value if role == "all_202505"
scalar f13 = r(sum)
display "all_202505 = " %20.6f f13
* f14 = coal_202505; expected 48565732.76
quietly summarize value if role == "coal_202505"
scalar f14 = r(sum)
display "coal_202505 = " %20.6f f14
* f15 = coal_share_202505; expected 14.053832266410557
scalar f15 = f14/f13*100
display "coal_share_202505 = " %20.6f f15
* f16 = all_202506; expected 395109008.76
quietly summarize value if role == "all_202506"
scalar f16 = r(sum)
display "all_202506 = " %20.6f f16
* f17 = coal_202506; expected 64293908.36
quietly summarize value if role == "coal_202506"
scalar f17 = r(sum)
display "coal_202506 = " %20.6f f17
* f18 = coal_share_202506; expected 16.272448092686716
scalar f18 = f17/f16*100
display "coal_share_202506 = " %20.6f f18
* f19 = all_202507; expected 446243573.3
quietly summarize value if role == "all_202507"
scalar f19 = r(sum)
display "all_202507 = " %20.6f f19
* f20 = coal_202507; expected 80015195.21
quietly summarize value if role == "coal_202507"
scalar f20 = r(sum)
display "coal_202507 = " %20.6f f20
* f21 = coal_share_202507; expected 17.930834189562095
scalar f21 = f20/f19*100
display "coal_share_202507 = " %20.6f f21
* f22 = all_202508; expected 420651374.77
quietly summarize value if role == "all_202508"
scalar f22 = r(sum)
display "all_202508 = " %20.6f f22
* f23 = coal_202508; expected 69563493.71
quietly summarize value if role == "coal_202508"
scalar f23 = r(sum)
display "coal_202508 = " %20.6f f23
* f24 = coal_share_202508; expected 16.537089352919697
scalar f24 = f23/f22*100
display "coal_share_202508 = " %20.6f f24
* f25 = all_202509; expected 368432055.59000003
quietly summarize value if role == "all_202509"
scalar f25 = r(sum)
display "all_202509 = " %20.6f f25
* f26 = coal_202509; expected 58161402.18
quietly summarize value if role == "coal_202509"
scalar f26 = r(sum)
display "coal_202509 = " %20.6f f26
* f27 = coal_share_202509; expected 15.78619484856209
scalar f27 = f26/f25*100
display "coal_share_202509 = " %20.6f f27
* f28 = all_202601; expected 399301757.93
quietly summarize value if role == "all_202601"
scalar f28 = r(sum)
display "all_202601 = " %20.6f f28
* f29 = coal_202601; expected 72396076.47
quietly summarize value if role == "coal_202601"
scalar f29 = r(sum)
display "coal_202601 = " %20.6f f29
* f30 = coal_share_202601; expected 18.130668105571292
scalar f30 = f29/f28*100
display "coal_share_202601 = " %20.6f f30
* f31 = all_202602; expected 342712913.24
quietly summarize value if role == "all_202602"
scalar f31 = r(sum)
display "all_202602 = " %20.6f f31
* f32 = coal_202602; expected 55695753.63
quietly summarize value if role == "coal_202602"
scalar f32 = r(sum)
display "coal_202602 = " %20.6f f32
* f33 = coal_share_202602; expected 16.25143129374777
scalar f33 = f32/f31*100
display "coal_share_202602 = " %20.6f f33
* f34 = all_202603; expected 349451482.38
quietly summarize value if role == "all_202603"
scalar f34 = r(sum)
display "all_202603 = " %20.6f f34
* f35 = coal_202603; expected 43696277.72
quietly summarize value if role == "coal_202603"
scalar f35 = r(sum)
display "coal_202603 = " %20.6f f35
* f36 = coal_share_202603; expected 12.504247348558636
scalar f36 = f35/f34*100
display "coal_share_202603 = " %20.6f f36
* f37 = all_202604; expected 328855215.44
quietly summarize value if role == "all_202604"
scalar f37 = r(sum)
display "all_202604 = " %20.6f f37
* f38 = coal_202604; expected 39660558.15
quietly summarize value if role == "coal_202604"
scalar f38 = r(sum)
display "coal_202604 = " %20.6f f38
* f39 = coal_share_202604; expected 12.060188279798199
scalar f39 = f38/f37*100
display "coal_share_202604 = " %20.6f f39
* f40 = all_202605; expected 353845022.39
quietly summarize value if role == "all_202605"
scalar f40 = r(sum)
display "all_202605 = " %20.6f f40
* f41 = coal_202605; expected 45048751.59
quietly summarize value if role == "coal_202605"
scalar f41 = r(sum)
display "coal_202605 = " %20.6f f41
* f42 = coal_share_202605; expected 12.731209636841603
scalar f42 = f41/f40*100
display "coal_share_202605 = " %20.6f f42
* f43 = all_202606; expected 397565958.56
quietly summarize value if role == "all_202606"
scalar f43 = r(sum)
display "all_202606 = " %20.6f f43
* f44 = coal_202606; expected 55534434.6
quietly summarize value if role == "coal_202606"
scalar f44 = r(sum)
display "coal_202606 = " %20.6f f44
* f45 = coal_share_202606; expected 13.968609083420516
scalar f45 = f44/f43*100
display "coal_share_202606 = " %20.6f f45
* f46 = all_202607; expected 451966701.13
quietly summarize value if role == "all_202607"
scalar f46 = r(sum)
display "all_202607 = " %20.6f f46
* f47 = coal_202607; expected 75639316.79
quietly summarize value if role == "coal_202607"
scalar f47 = r(sum)
display "coal_202607 = " %20.6f f47
* f48 = coal_share_202607; expected 16.735595034078347
scalar f48 = f47/f46*100
display "coal_share_202607 = " %20.6f f48
* f49 = all_202608; expected 449405554.71
quietly summarize value if role == "all_202608"
scalar f49 = r(sum)
display "all_202608 = " %20.6f f49
* f50 = coal_202608; expected 70937356.58
quietly summarize value if role == "coal_202608"
scalar f50 = r(sum)
display "coal_202608 = " %20.6f f50
* f51 = coal_share_202608; expected 15.784708452430158
scalar f51 = f50/f49*100
display "coal_share_202608 = " %20.6f f51
* f52 = all_202609; expected 394918363.45
quietly summarize value if role == "all_202609"
scalar f52 = r(sum)
display "all_202609 = " %20.6f f52
* f53 = coal_202609; expected 64285203.14
quietly summarize value if role == "coal_202609"
scalar f53 = r(sum)
display "coal_202609 = " %20.6f f53
* f54 = coal_share_202609; expected 16.278099245222627
scalar f54 = f53/f52*100
display "coal_share_202609 = " %20.6f f54
