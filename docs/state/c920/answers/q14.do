* Reprint the figures of question q14 of chain 920 from q14.csv (Stata; not run here).
* How much more does a household pay for a kilowatt-hour than a year ago, nationally?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q14.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_pq25; expected 202180552955.405
quietly summarize value if role == "US_pq25"
scalar f1 = r(sum)
display "US_pq25 = " %20.6f f1
* f2 = US_q25; expected 1179674807.15
quietly summarize value if role == "US_q25"
scalar f2 = r(sum)
display "US_q25 = " %20.6f f2
* f3 = US_pq26; expected 219115898423.23398
quietly summarize value if role == "US_pq26"
scalar f3 = r(sum)
display "US_pq26 = " %20.6f f3
* f4 = US_q26; expected 1204880777.0
quietly summarize value if role == "US_q26"
scalar f4 = r(sum)
display "US_q26 = " %20.6f f4
* f5 = US_p25; expected 171.38668362669966
scalar f5 = f1/f2
display "US_p25 = " %20.6f f5
* f6 = US_p26; expected 181.85691282153635
scalar f6 = f3/f4
display "US_p26 = " %20.6f f6
* f7 = US_pct; expected 6.109126434607992
scalar f7 = (f6/f5-1)*100
display "US_pct = " %20.6f f7
* f8 = US_c25; expected 17.138668362669968
scalar f8 = f5*0.1
display "US_c25 = " %20.6f f8
* f9 = US_c26; expected 18.185691282153638
scalar f9 = f6*0.1
display "US_c26 = " %20.6f f9
* f10 = US_cents_more; expected 1.0470229194836698
scalar f10 = f9-f8
display "US_cents_more = " %20.6f f10
