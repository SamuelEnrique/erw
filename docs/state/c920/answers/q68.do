* Reprint the figures of question q68 of chain 920 from q68.csv (Stata; not run here).
* What did a home pay for natural gas this year against last?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q68.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd26; expected 46981284.73
quietly summarize value if role == "usd26"
scalar f1 = r(sum)
display "usd26 = " %20.6f f1
* f2 = mmcf26; expected 2886921.0
quietly summarize value if role == "mmcf26"
scalar f2 = r(sum)
display "mmcf26 = " %20.6f f2
* f3 = usd25; expected 45668397.25
quietly summarize value if role == "usd25"
scalar f3 = r(sum)
display "usd25 = " %20.6f f3
* f4 = mmcf25; expected 3115009.0
quietly summarize value if role == "mmcf25"
scalar f4 = r(sum)
display "mmcf25 = " %20.6f f4
* f5 = price26_usd_mcf; expected 16.27383801981419
scalar f5 = f1/f2
display "price26_usd_mcf = " %20.6f f5
* f6 = price25_usd_mcf; expected 14.660759326859088
scalar f6 = f3/f4
display "price25_usd_mcf = " %20.6f f6
* f7 = price_pct; expected 11.002695406095908
scalar f7 = (f5/f6-1)*100
display "price_pct = " %20.6f f7
