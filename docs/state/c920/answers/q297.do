* Reprint the figures of question q297 of chain 920 from q297.csv (Stata; not run here).
* In how many states does a business pay more for a kilowatt-hour than a home?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q297.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_RES_US; expected 1519150969.1
quietly summarize value if role == "s_RES_US"
scalar f1 = r(sum)
display "mwh_RES_US = " %20.6f f1
* f2 = accts_RES_US; expected 144800862.0
quietly summarize value if role == "c_RES_US"
scalar f2 = r(mean)
display "accts_RES_US = " %20.6f f2
* f3 = mwh_acct_RES_US; expected 10.491311640810535
scalar f3 = f1/f2
display "mwh_acct_RES_US = " %20.6f f3
* f4 = mwh_COM_US; expected 1503309990.85
quietly summarize value if role == "s_COM_US"
scalar f4 = r(sum)
display "mwh_COM_US = " %20.6f f4
* f5 = accts_COM_US; expected 19555109.833333332
quietly summarize value if role == "c_COM_US"
scalar f5 = r(mean)
display "accts_COM_US = " %20.6f f5
* f6 = mwh_acct_COM_US; expected 76.87555854518808
scalar f6 = f4/f5
display "mwh_acct_COM_US = " %20.6f f6
* f7 = use_com_over_res; expected 7.327545036994903
scalar f7 = f6/f3
display "use_com_over_res = " %20.6f f7
