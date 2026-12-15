* Reprint the figures of question q04 of chain 920 from q04.csv (Stata; not run here).
* Is electricity cheaper on Christmas Day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q04.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_usd_mwh; expected 14.9707
quietly summarize value if role == "xmas"
assert r(N) == 1
scalar f1 = r(mean)
display "xmas_usd_mwh = " %20.6f f1
* f2 = thu_mean_usd_mwh; expected 35.0221
quietly summarize value if role == "thu"
scalar f2 = r(mean)
display "thu_mean_usd_mwh = " %20.6f f2
* f3 = xmas_vs_thu_pct; expected -57.25356275037762
scalar f3 = (f1/f2-1)*100
display "xmas_vs_thu_pct = " %20.6f f3
* f4 = xmas_cents_kwh; expected 1.4970700000000001
scalar f4 = f1*0.1
display "xmas_cents_kwh = " %20.6f f4
* f5 = thu_cents_kwh; expected 3.5022100000000003
scalar f5 = f2*0.1
display "thu_cents_kwh = " %20.6f f5
