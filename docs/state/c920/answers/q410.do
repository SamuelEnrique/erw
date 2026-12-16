* Reprint the figures of question q410 of chain 920 from q410.csv (Stata; not run here).
* Which single place in America puts out the most greenhouse gas, and how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q410.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = t_first_2023; expected 16558380.818
quietly summarize value if role == "top1"
assert r(N) == 1
scalar f1 = r(mean)
display "t_first_2023 = " %20.6f f1
* f2 = t_second_2023; expected 15388715.198
quietly summarize value if role == "top2"
assert r(N) == 1
scalar f2 = r(mean)
display "t_second_2023 = " %20.6f f2
* f3 = n_direct_2023; expected 6470.0
quietly summarize value if role == "all"
scalar f3 = r(N)
display "n_direct_2023 = " %20.6f f3
* f4 = t_all_direct_2023; expected 2382840418.283886
quietly summarize value if role == "all"
scalar f4 = r(sum)
display "t_all_direct_2023 = " %20.6f f4
* f5 = first_share; expected 0.694900954799369
scalar f5 = f1/f4*100
display "first_share = " %20.6f f5
