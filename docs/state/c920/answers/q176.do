* Reprint the figures of question q176 of chain 920 from q176.csv (Stata; not run here).
* Did wind and sun together make more electricity than nuclear this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q176.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = NUC25; expected 589437167.0
quietly summarize value if role == "NUC25"
scalar f1 = r(sum)
display "NUC25 = " %20.6f f1
* f2 = WND25; expected 335423644.5
quietly summarize value if role == "WND25"
scalar f2 = r(sum)
display "WND25 = " %20.6f f2
* f3 = SUN25; expected 241315773.67
quietly summarize value if role == "SUN25"
scalar f3 = r(sum)
display "SUN25 = " %20.6f f3
* f4 = DPV25; expected 74002943.62
quietly summarize value if role == "DPV25"
scalar f4 = r(sum)
display "DPV25 = " %20.6f f4
* f5 = NUC26; expected 595750466.0
quietly summarize value if role == "NUC26"
scalar f5 = r(sum)
display "NUC26 = " %20.6f f5
* f6 = WND26; expected 367014437.03
quietly summarize value if role == "WND26"
scalar f6 = r(sum)
display "WND26 = " %20.6f f6
* f7 = SUN26; expected 288377155.65999997
quietly summarize value if role == "SUN26"
scalar f7 = r(sum)
display "SUN26 = " %20.6f f7
* f8 = DPV26; expected 83051073.52
quietly summarize value if role == "DPV26"
scalar f8 = r(sum)
display "DPV26 = " %20.6f f8
* f9 = WS25; expected 576739418.17
quietly summarize value if role == "WS25"
scalar f9 = r(sum)
display "WS25 = " %20.6f f9
* f10 = WS26; expected 655391592.69
quietly summarize value if role == "WS26"
scalar f10 = r(sum)
display "WS26 = " %20.6f f10
* f11 = WSD25; expected 650742361.79
quietly summarize value if role == "WSD25"
scalar f11 = r(sum)
display "WSD25 = " %20.6f f11
* f12 = WSD26; expected 738442666.21
quietly summarize value if role == "WSD26"
scalar f12 = r(sum)
display "WSD26 = " %20.6f f12
* f13 = ws_over_nuc25; expected -2.1542158419745605
scalar f13 = (f9/f1-1)*100
display "ws_over_nuc25 = " %20.6f f13
* f14 = wsd_over_nuc25; expected 10.400632708999158
scalar f14 = (f11/f1-1)*100
display "wsd_over_nuc25 = " %20.6f f14
* f15 = ws_over_nuc26; expected 10.011091907396018
scalar f15 = (f10/f5-1)*100
display "ws_over_nuc26 = " %20.6f f15
* f16 = wsd_over_nuc26; expected 23.951672445691386
scalar f16 = (f12/f5-1)*100
display "wsd_over_nuc26 = " %20.6f f16
