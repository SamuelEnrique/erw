* Reprint the figures of question q86 of chain 920 from q86.csv (Stata; not run here).
* Did businesses' electricity get dearer this year, as homes' did?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q86.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_COM_pq25; expected 152108233768.013
quietly summarize value if role == "US_COM_pq25"
scalar f1 = r(sum)
display "US_COM_pq25 = " %20.6f f1
* f2 = US_COM_q25; expected 1138238511.93
quietly summarize value if role == "US_COM_q25"
scalar f2 = r(sum)
display "US_COM_q25 = " %20.6f f2
* f3 = US_COM_p25; expected 133.63476299013806
scalar f3 = f1/f2
display "US_COM_p25 = " %20.6f f3
* f4 = US_COM_pq26; expected 166617815851.732
quietly summarize value if role == "US_COM_pq26"
scalar f4 = r(sum)
display "US_COM_pq26 = " %20.6f f4
* f5 = US_COM_q26; expected 1184249966.17
quietly summarize value if role == "US_COM_q26"
scalar f5 = r(sum)
display "US_COM_q26 = " %20.6f f5
* f6 = US_COM_p26; expected 140.69480313399802
scalar f6 = f4/f5
display "US_COM_p26 = " %20.6f f6
* f7 = US_COM_pct; expected 5.283086515730173
scalar f7 = (f6/f3-1)*100
display "US_COM_pct = " %20.6f f7
* f8 = US_RES_pq25; expected 202180552955.405
quietly summarize value if role == "US_RES_pq25"
scalar f8 = r(sum)
display "US_RES_pq25 = " %20.6f f8
* f9 = US_RES_q25; expected 1179674807.15
quietly summarize value if role == "US_RES_q25"
scalar f9 = r(sum)
display "US_RES_q25 = " %20.6f f9
* f10 = US_RES_p25; expected 171.38668362669966
scalar f10 = f8/f9
display "US_RES_p25 = " %20.6f f10
* f11 = US_RES_pq26; expected 219115898423.23398
quietly summarize value if role == "US_RES_pq26"
scalar f11 = r(sum)
display "US_RES_pq26 = " %20.6f f11
* f12 = US_RES_q26; expected 1204880777.0
quietly summarize value if role == "US_RES_q26"
scalar f12 = r(sum)
display "US_RES_q26 = " %20.6f f12
* f13 = US_RES_p26; expected 181.85691282153635
scalar f13 = f11/f12
display "US_RES_p26 = " %20.6f f13
* f14 = US_RES_pct; expected 6.109126434607992
scalar f14 = (f13/f10-1)*100
display "US_RES_pct = " %20.6f f14
