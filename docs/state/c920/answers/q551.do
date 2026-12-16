* Reprint the figures of question q551 of chain 920 from q551.csv (Stata; not run here).
* How many hours can America's big batteries run at full power?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q551.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_all; expected 121044.9
quietly summarize value if role == "e_all"
scalar f1 = r(sum)
display "mwh_all = " %20.6f f1
* f2 = mw_all; expected 41634.3
quietly summarize value if role == "p_all"
scalar f2 = r(sum)
display "mw_all = " %20.6f f2
* f3 = hours_all; expected 2.907336018619263
scalar f3 = f1/f2
display "hours_all = " %20.6f f3
* f4 = n_all; expected 1003.0
quietly summarize value if role == "e_all"
scalar f4 = r(N)
display "n_all = " %20.6f f4
* f5 = mwh_2025; expected 46789.2
quietly summarize value if role == "e_2025"
scalar f5 = r(sum)
display "mwh_2025 = " %20.6f f5
* f6 = mw_2025; expected 15549.1
quietly summarize value if role == "p_2025"
scalar f6 = r(sum)
display "mw_2025 = " %20.6f f6
* f7 = hours_2025; expected 3.0091259301181417
scalar f7 = f5/f6
display "hours_2025 = " %20.6f f7
* f8 = n_2025; expected 201.0
quietly summarize value if role == "e_2025"
scalar f8 = r(N)
display "n_2025 = " %20.6f f8
* f9 = mwh_2020; expected 1442.0
quietly summarize value if role == "e_2020"
scalar f9 = r(sum)
display "mwh_2020 = " %20.6f f9
* f10 = mw_2020; expected 570.8
quietly summarize value if role == "p_2020"
scalar f10 = r(sum)
display "mw_2020 = " %20.6f f10
* f11 = hours_2020; expected 2.5262789067974776
scalar f11 = f9/f10
display "hours_2020 = " %20.6f f11
* f12 = n_2020; expected 65.0
quietly summarize value if role == "e_2020"
scalar f12 = r(N)
display "n_2020 = " %20.6f f12
