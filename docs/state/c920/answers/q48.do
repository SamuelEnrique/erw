* Reprint the figures of question q48 of chain 920 from q48.csv (Stata; not run here).
* What does a household's electricity bill come to in a month, in dollars, against a year ago?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q48.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd26; expected 219115898423.23398
quietly summarize value if role == "usd26"
scalar f1 = r(sum)
display "usd26 = " %20.6f f1
* f2 = cust26; expected 1307286852.0
quietly summarize value if role == "cust26"
scalar f2 = r(sum)
display "cust26 = " %20.6f f2
* f3 = mwh26; expected 1204880777.0
quietly summarize value if role == "mwh26"
scalar f3 = r(sum)
display "mwh26 = " %20.6f f3
* f4 = usd25; expected 202180552955.405
quietly summarize value if role == "usd25"
scalar f4 = r(sum)
display "usd25 = " %20.6f f4
* f5 = cust25; expected 1300429086.0
quietly summarize value if role == "cust25"
scalar f5 = r(sum)
display "cust25 = " %20.6f f5
* f6 = mwh25; expected 1179674807.15
quietly summarize value if role == "mwh25"
scalar f6 = r(sum)
display "mwh25 = " %20.6f f6
* f7 = bill26_usd_month; expected 167.61118501881327
scalar f7 = f1/f2
display "bill26_usd_month = " %20.6f f7
* f8 = bill25_usd_month; expected 155.4721861668703
scalar f8 = f4/f5
display "bill25_usd_month = " %20.6f f8
* f9 = bill_pct; expected 7.807826693138553
scalar f9 = (f7/f8-1)*100
display "bill_pct = " %20.6f f9
* f10 = mwh_per_home26; expected 0.9216651840081385
scalar f10 = f3/f2
display "mwh_per_home26 = " %20.6f f10
* f11 = mwh_per_home25; expected 0.9071427422302365
scalar f11 = f6/f5
display "mwh_per_home25 = " %20.6f f11
* f12 = use_pct; expected 1.600899296421443
scalar f12 = (f10/f11-1)*100
display "use_pct = " %20.6f f12
* f13 = bill_usd_more; expected 12.138998851942972
scalar f13 = f7-f8
display "bill_usd_more = " %20.6f f13
* f14 = price26_usd_mwh; expected 181.85691282153635
scalar f14 = f1/f3
display "price26_usd_mwh = " %20.6f f14
* f15 = price25_usd_mwh; expected 171.38668362669966
scalar f15 = f4/f6
display "price25_usd_mwh = " %20.6f f15
* f16 = price_pct; expected 6.109126434607992
scalar f16 = (f14/f15-1)*100
display "price_pct = " %20.6f f16
* f17 = oh_usd26; expected 7829786096.889
quietly summarize value if role == "oh_usd26"
scalar f17 = r(sum)
display "oh_usd26 = " %20.6f f17
* f18 = oh_cust26; expected 46138657.0
quietly summarize value if role == "oh_cust26"
scalar f18 = r(sum)
display "oh_cust26 = " %20.6f f18
* f19 = oh_usd25; expected 6958307082.916
quietly summarize value if role == "oh_usd25"
scalar f19 = r(sum)
display "oh_usd25 = " %20.6f f19
* f20 = oh_cust25; expected 46313592.0
quietly summarize value if role == "oh_cust25"
scalar f20 = r(sum)
display "oh_cust25 = " %20.6f f20
* f21 = oh_bill26_usd_month; expected 169.70121381922755
scalar f21 = f17/f18
display "oh_bill26_usd_month = " %20.6f f21
* f22 = oh_bill25_usd_month; expected 150.24330401571962
scalar f22 = f19/f20
display "oh_bill25_usd_month = " %20.6f f22
* f23 = oh_bill_pct; expected 12.950933108787389
scalar f23 = (f21/f22-1)*100
display "oh_bill_pct = " %20.6f f23
