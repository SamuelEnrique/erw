* Reprint the figures of question q151 of chain 920 from q151.csv (Stata; not run here).
* Did Virginia's businesses (data centers among them) buy more electricity this year than last, against the country's?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q151.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = va26; expected 67870712.75999999
quietly summarize value if role == "va2026"
scalar f1 = r(sum)
display "va26 = " %20.6f f1
* f2 = va25; expected 65441740.03
quietly summarize value if role == "va2025"
scalar f2 = r(sum)
display "va25 = " %20.6f f2
* f3 = va_pct; expected 3.7116567024142233
scalar f3 = (f1/f2-1)*100
display "va_pct = " %20.6f f3
* f4 = us26; expected 1184249966.17
quietly summarize value if role == "us2026"
scalar f4 = r(sum)
display "us26 = " %20.6f f4
* f5 = us25; expected 1138238511.93
quietly summarize value if role == "us2025"
scalar f5 = r(sum)
display "us25 = " %20.6f f5
* f6 = us_pct; expected 4.0423385571432435
scalar f6 = (f4/f5-1)*100
display "us_pct = " %20.6f f6
* f7 = vr26; expected 36987917.48
quietly summarize value if role == "vr2026"
scalar f7 = r(sum)
display "vr26 = " %20.6f f7
* f8 = vr25; expected 36057042.410000004
quietly summarize value if role == "vr2025"
scalar f8 = r(sum)
display "vr25 = " %20.6f f8
* f9 = vr_pct; expected 2.5816733924405977
scalar f9 = (f7/f8-1)*100
display "vr_pct = " %20.6f f9
* f10 = vall26; expected 115115315.53999999
quietly summarize value if role == "vall2026"
scalar f10 = r(sum)
display "vall26 = " %20.6f f10
* f11 = vall25; expected 111943551.5
quietly summarize value if role == "vall2025"
scalar f11 = r(sum)
display "vall25 = " %20.6f f11
* f12 = vall_pct; expected 2.8333602047635464
scalar f12 = (f10/f11-1)*100
display "vall_pct = " %20.6f f12
* f13 = va_share_us; expected 5.731113759665254
scalar f13 = f1/f4*100
display "va_share_us = " %20.6f f13
* f14 = com_share_va; expected 58.95889043227827
scalar f14 = f1/f10*100
display "com_share_va = " %20.6f f14
* f15 = va_add; expected 2428972.7299999893
scalar f15 = f1-f2
display "va_add = " %20.6f f15
* f16 = us_add; expected 46011454.24000001
scalar f16 = f4-f5
display "us_add = " %20.6f f16
* f17 = va_of_us_add; expected 5.2790609862714675
scalar f17 = f15/f16*100
display "va_of_us_add = " %20.6f f17
