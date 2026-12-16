* Reprint the figures of question q697 of chain 920 from q697.csv (Stata; not run here).
* Which Canadian province sells the most electricity to the US?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q697.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_AB; expected 982949.016
quietly summarize value if role == "p_AB"
scalar f1 = r(sum)
display "mwh_AB = " %20.6f f1
* f2 = mwh_BC; expected 6616770.0435
quietly summarize value if role == "p_BC"
scalar f2 = r(sum)
display "mwh_BC = " %20.6f f2
* f3 = mwh_MB; expected 3456569.238
quietly summarize value if role == "p_MB"
scalar f3 = r(sum)
display "mwh_MB = " %20.6f f3
* f4 = mwh_NB; expected 2130206.38
quietly summarize value if role == "p_NB"
scalar f4 = r(sum)
display "mwh_NB = " %20.6f f4
* f5 = mwh_NL; expected 919815.5599999999
quietly summarize value if role == "p_NL"
scalar f5 = r(sum)
display "mwh_NL = " %20.6f f5
* f6 = mwh_NU; expected 2100.0
quietly summarize value if role == "p_NU"
scalar f6 = r(sum)
display "mwh_NU = " %20.6f f6
* f7 = mwh_ON; expected 12477948.2435
quietly summarize value if role == "p_ON"
scalar f7 = r(sum)
display "mwh_ON = " %20.6f f7
* f8 = mwh_QC; expected 4192156.136
quietly summarize value if role == "p_QC"
scalar f8 = r(sum)
display "mwh_QC = " %20.6f f8
* f9 = mwh_SK; expected 861246.5
quietly summarize value if role == "p_SK"
scalar f9 = r(sum)
display "mwh_SK = " %20.6f f9
* f10 = provinces_sum_mwh; expected 31639761.117
quietly summarize value if role == "pall"
scalar f10 = r(sum)
display "provinces_sum_mwh = " %20.6f f10
* f11 = canada_monthly_2025_mwh; expected 31639761.117
quietly summarize value if role == "ca"
scalar f11 = r(sum)
display "canada_monthly_2025_mwh = " %20.6f f11
* f12 = canada_months_2025; expected 12.0
quietly summarize value if role == "ca"
scalar f12 = r(N)
display "canada_months_2025 = " %20.6f f12
