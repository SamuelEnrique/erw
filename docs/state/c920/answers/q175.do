* Reprint the figures of question q175 of chain 920 from q175.csv (Stata; not run here).
* Did nuclear power make more electricity than coal this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q175.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = NUC25; expected 589437167.0
quietly summarize value if role == "NUC25"
scalar f1 = r(sum)
display "NUC25 = " %20.6f f1
* f2 = COW25; expected 560330386.3199999
quietly summarize value if role == "COW25"
scalar f2 = r(sum)
display "COW25 = " %20.6f f2
* f3 = WND25; expected 335423644.5
quietly summarize value if role == "WND25"
scalar f3 = r(sum)
display "WND25 = " %20.6f f3
* f4 = SUN25; expected 241315773.67
quietly summarize value if role == "SUN25"
scalar f4 = r(sum)
display "SUN25 = " %20.6f f4
* f5 = DPV25; expected 74002943.62
quietly summarize value if role == "DPV25"
scalar f5 = r(sum)
display "DPV25 = " %20.6f f5
* f6 = ALL25; expected 3370880290.5299997
quietly summarize value if role == "ALL25"
scalar f6 = r(sum)
display "ALL25 = " %20.6f f6
* f7 = nuc_over_coal25; expected 5.19457473494529
scalar f7 = (f1/f2-1)*100
display "nuc_over_coal25 = " %20.6f f7
* f8 = NUC26; expected 595750466.0
quietly summarize value if role == "NUC26"
scalar f8 = r(sum)
display "NUC26 = " %20.6f f8
* f9 = COW26; expected 522893728.67
quietly summarize value if role == "COW26"
scalar f9 = r(sum)
display "COW26 = " %20.6f f9
* f10 = WND26; expected 367014437.03
quietly summarize value if role == "WND26"
scalar f10 = r(sum)
display "WND26 = " %20.6f f10
* f11 = SUN26; expected 288377155.65999997
quietly summarize value if role == "SUN26"
scalar f11 = r(sum)
display "SUN26 = " %20.6f f11
* f12 = DPV26; expected 83051073.52
quietly summarize value if role == "DPV26"
scalar f12 = r(sum)
display "DPV26 = " %20.6f f12
* f13 = ALL26; expected 3468022969.23
quietly summarize value if role == "ALL26"
scalar f13 = r(sum)
display "ALL26 = " %20.6f f13
* f14 = nuc_over_coal26; expected 13.933373711578811
scalar f14 = (f8/f9-1)*100
display "nuc_over_coal26 = " %20.6f f14
* f15 = NUC_2026-01; expected 73356381.0
quietly summarize value if role == "NUC_2026-01"
assert r(N) == 1
scalar f15 = r(mean)
display "NUC_2026-01 = " %20.6f f15
* f16 = COW_2026-01; expected 72396076.47
quietly summarize value if role == "COW_2026-01"
assert r(N) == 1
scalar f16 = r(mean)
display "COW_2026-01 = " %20.6f f16
* f17 = NUC_2026-02; expected 62422722.0
quietly summarize value if role == "NUC_2026-02"
assert r(N) == 1
scalar f17 = r(mean)
display "NUC_2026-02 = " %20.6f f17
* f18 = COW_2026-02; expected 55695753.63
quietly summarize value if role == "COW_2026-02"
assert r(N) == 1
scalar f18 = r(mean)
display "COW_2026-02 = " %20.6f f18
* f19 = NUC_2026-03; expected 62124180.0
quietly summarize value if role == "NUC_2026-03"
assert r(N) == 1
scalar f19 = r(mean)
display "NUC_2026-03 = " %20.6f f19
* f20 = COW_2026-03; expected 43696277.72
quietly summarize value if role == "COW_2026-03"
assert r(N) == 1
scalar f20 = r(mean)
display "COW_2026-03 = " %20.6f f20
* f21 = NUC_2026-04; expected 57373010.0
quietly summarize value if role == "NUC_2026-04"
assert r(N) == 1
scalar f21 = r(mean)
display "NUC_2026-04 = " %20.6f f21
* f22 = COW_2026-04; expected 39660558.15
quietly summarize value if role == "COW_2026-04"
assert r(N) == 1
scalar f22 = r(mean)
display "COW_2026-04 = " %20.6f f22
* f23 = NUC_2026-05; expected 65135591.0
quietly summarize value if role == "NUC_2026-05"
assert r(N) == 1
scalar f23 = r(mean)
display "NUC_2026-05 = " %20.6f f23
* f24 = COW_2026-05; expected 45048751.59
quietly summarize value if role == "COW_2026-05"
assert r(N) == 1
scalar f24 = r(mean)
display "COW_2026-05 = " %20.6f f24
* f25 = NUC_2026-06; expected 68786110.0
quietly summarize value if role == "NUC_2026-06"
assert r(N) == 1
scalar f25 = r(mean)
display "NUC_2026-06 = " %20.6f f25
* f26 = COW_2026-06; expected 55534434.6
quietly summarize value if role == "COW_2026-06"
assert r(N) == 1
scalar f26 = r(mean)
display "COW_2026-06 = " %20.6f f26
* f27 = NUC_2026-07; expected 71171673.0
quietly summarize value if role == "NUC_2026-07"
assert r(N) == 1
scalar f27 = r(mean)
display "NUC_2026-07 = " %20.6f f27
* f28 = COW_2026-07; expected 75639316.79
quietly summarize value if role == "COW_2026-07"
assert r(N) == 1
scalar f28 = r(mean)
display "COW_2026-07 = " %20.6f f28
* f29 = NUC_2026-08; expected 70661112.0
quietly summarize value if role == "NUC_2026-08"
assert r(N) == 1
scalar f29 = r(mean)
display "NUC_2026-08 = " %20.6f f29
* f30 = COW_2026-08; expected 70937356.58
quietly summarize value if role == "COW_2026-08"
assert r(N) == 1
scalar f30 = r(mean)
display "COW_2026-08 = " %20.6f f30
* f31 = NUC_2026-09; expected 64719687.0
quietly summarize value if role == "NUC_2026-09"
assert r(N) == 1
scalar f31 = r(mean)
display "NUC_2026-09 = " %20.6f f31
* f32 = COW_2026-09; expected 64285203.14
quietly summarize value if role == "COW_2026-09"
assert r(N) == 1
scalar f32 = r(mean)
display "COW_2026-09 = " %20.6f f32
