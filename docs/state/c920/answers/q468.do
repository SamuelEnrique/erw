* Reprint the figures of question q468 of chain 920 from q468.csv (Stata; not run here).
* What did a megawatt of battery earn in Texas's real-time market this year, against two years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q468.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = days_held_02; expected 28.0
quietly summarize value if role == "days_held_02"
assert r(N) == 1
scalar f1 = r(mean)
display "days_held_02 = " %20.6f f1
* f2 = days_held_03; expected 31.0
quietly summarize value if role == "days_held_03"
assert r(N) == 1
scalar f2 = r(mean)
display "days_held_03 = " %20.6f f2
* f3 = days_held_04; expected 30.0
quietly summarize value if role == "days_held_04"
assert r(N) == 1
scalar f3 = r(mean)
display "days_held_04 = " %20.6f f3
* f4 = days_held_05; expected 31.0
quietly summarize value if role == "days_held_05"
assert r(N) == 1
scalar f4 = r(mean)
display "days_held_05 = " %20.6f f4
* f5 = days_held_06; expected 30.0
quietly summarize value if role == "days_held_06"
assert r(N) == 1
scalar f5 = r(mean)
display "days_held_06 = " %20.6f f5
* f6 = days_held_07; expected 31.0
quietly summarize value if role == "days_held_07"
assert r(N) == 1
scalar f6 = r(mean)
display "days_held_07 = " %20.6f f6
* f7 = days_held_08; expected 27.0
quietly summarize value if role == "days_held_08"
assert r(N) == 1
scalar f7 = r(mean)
display "days_held_08 = " %20.6f f7
* f8 = mw_02; expected 17722.1
quietly summarize value if role == "mw_02"
assert r(N) == 1
scalar f8 = r(mean)
display "mw_02 = " %20.6f f8
* f9 = mw_03; expected 18970.2
quietly summarize value if role == "mw_03"
assert r(N) == 1
scalar f9 = r(mean)
display "mw_03 = " %20.6f f9
* f10 = mw_04; expected 19954.5
quietly summarize value if role == "mw_04"
assert r(N) == 1
scalar f10 = r(mean)
display "mw_04 = " %20.6f f10
* f11 = mw_05; expected 19708.6
quietly summarize value if role == "mw_05"
assert r(N) == 1
scalar f11 = r(mean)
display "mw_05 = " %20.6f f11
* f12 = mw_06; expected 20556.9
quietly summarize value if role == "mw_06"
assert r(N) == 1
scalar f12 = r(mean)
display "mw_06 = " %20.6f f12
* f13 = mw_07; expected 21365.1
quietly summarize value if role == "mw_07"
assert r(N) == 1
scalar f13 = r(mean)
display "mw_07 = " %20.6f f13
* f14 = mw_08; expected 21416.5
quietly summarize value if role == "mw_08"
assert r(N) == 1
scalar f14 = r(mean)
display "mw_08 = " %20.6f f14
* f15 = revenue_da_usd_per_mw_02; expected 446.3753
quietly summarize value if role == "revenue_da_usd_per_mw_02"
assert r(N) == 1
scalar f15 = r(mean)
display "revenue_da_usd_per_mw_02 = " %20.6f f15
* f16 = revenue_da_usd_per_mw_03; expected 704.218
quietly summarize value if role == "revenue_da_usd_per_mw_03"
assert r(N) == 1
scalar f16 = r(mean)
display "revenue_da_usd_per_mw_03 = " %20.6f f16
* f17 = revenue_da_usd_per_mw_04; expected 1130.9943
quietly summarize value if role == "revenue_da_usd_per_mw_04"
assert r(N) == 1
scalar f17 = r(mean)
display "revenue_da_usd_per_mw_04 = " %20.6f f17
* f18 = revenue_da_usd_per_mw_05; expected 724.4702
quietly summarize value if role == "revenue_da_usd_per_mw_05"
assert r(N) == 1
scalar f18 = r(mean)
display "revenue_da_usd_per_mw_05 = " %20.6f f18
* f19 = revenue_da_usd_per_mw_06; expected 483.7236
quietly summarize value if role == "revenue_da_usd_per_mw_06"
assert r(N) == 1
scalar f19 = r(mean)
display "revenue_da_usd_per_mw_06 = " %20.6f f19
* f20 = revenue_da_usd_per_mw_07; expected 681.5317
quietly summarize value if role == "revenue_da_usd_per_mw_07"
assert r(N) == 1
scalar f20 = r(mean)
display "revenue_da_usd_per_mw_07 = " %20.6f f20
* f21 = revenue_da_usd_per_mw_08; expected 900.7974
quietly summarize value if role == "revenue_da_usd_per_mw_08"
assert r(N) == 1
scalar f21 = r(mean)
display "revenue_da_usd_per_mw_08 = " %20.6f f21
* f22 = revenue_market_hub_usd_per_mw_02; expected 857.3676
quietly summarize value if role == "revenue_market_hub_usd_per_mw_02"
assert r(N) == 1
scalar f22 = r(mean)
display "revenue_market_hub_usd_per_mw_02 = " %20.6f f22
* f23 = revenue_market_hub_usd_per_mw_03; expected 1326.8501
quietly summarize value if role == "revenue_market_hub_usd_per_mw_03"
assert r(N) == 1
scalar f23 = r(mean)
display "revenue_market_hub_usd_per_mw_03 = " %20.6f f23
* f24 = revenue_market_hub_usd_per_mw_04; expected 2124.6116
quietly summarize value if role == "revenue_market_hub_usd_per_mw_04"
assert r(N) == 1
scalar f24 = r(mean)
display "revenue_market_hub_usd_per_mw_04 = " %20.6f f24
* f25 = revenue_market_hub_usd_per_mw_05; expected 1069.7042
quietly summarize value if role == "revenue_market_hub_usd_per_mw_05"
assert r(N) == 1
scalar f25 = r(mean)
display "revenue_market_hub_usd_per_mw_05 = " %20.6f f25
* f26 = revenue_market_hub_usd_per_mw_06; expected 666.5357
quietly summarize value if role == "revenue_market_hub_usd_per_mw_06"
assert r(N) == 1
scalar f26 = r(mean)
display "revenue_market_hub_usd_per_mw_06 = " %20.6f f26
* f27 = revenue_market_hub_usd_per_mw_07; expected 1123.6897
quietly summarize value if role == "revenue_market_hub_usd_per_mw_07"
assert r(N) == 1
scalar f27 = r(mean)
display "revenue_market_hub_usd_per_mw_07 = " %20.6f f27
* f28 = revenue_market_hub_usd_per_mw_08; expected 1893.8501
quietly summarize value if role == "revenue_market_hub_usd_per_mw_08"
assert r(N) == 1
scalar f28 = r(mean)
display "revenue_market_hub_usd_per_mw_08 = " %20.6f f28
* f29 = market_hub_per_mw_sum; expected 9062.609
quietly summarize value if role == "all_revenue_market_hub_usd_per_mw"
scalar f29 = r(sum)
display "market_hub_per_mw_sum = " %20.6f f29
* f30 = da_per_mw_sum; expected 5072.1105
quietly summarize value if role == "all_revenue_da_usd_per_mw"
scalar f30 = r(sum)
display "da_per_mw_sum = " %20.6f f30
* f31 = months; expected 7.0
quietly summarize value if role == "all_mw"
scalar f31 = r(N)
display "months = " %20.6f f31
* f32 = market_hub_month_max; expected 2124.6116
quietly summarize value if role == "all_revenue_market_hub_usd_per_mw"
scalar f32 = r(max)
display "market_hub_month_max = " %20.6f f32
* f33 = market_hub_month_max_label; expected 2026-04
quietly summarize value if role == "all_revenue_market_hub_usd_per_mw"
levelsof label if role == "all_revenue_market_hub_usd_per_mw" & value == r(max), local(f33) clean
display "market_hub_month_max_label = `f33'"
