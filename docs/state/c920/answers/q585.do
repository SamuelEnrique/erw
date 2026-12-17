* Reprint the figures of question q585 of chain 920 from q585.csv (Stata; not run here).
* How many requests to export liquefied natural gas did the government approve in 2026, against earlier years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q585.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lower48_applications; expected 100.0
quietly summarize value if role == "l48"
scalar f1 = r(N)
display "lower48_applications = " %20.6f f1
* f2 = non_fta_approved; expected 42.0
quietly summarize value if role == "appr"
scalar f2 = r(N)
display "non_fta_approved = " %20.6f f2
* f3 = non_fta_approved_bcfd; expected 52.884
quietly summarize value if role == "appr"
scalar f3 = r(sum)
display "non_fta_approved_bcfd = " %20.6f f3
* f4 = non_fta_under_review; expected 12.0
quietly summarize value if role == "rev"
scalar f4 = r(N)
display "non_fta_under_review = " %20.6f f4
* f5 = non_fta_under_review_bcfd; expected 22.990000000000002
quietly summarize value if role == "rev"
scalar f5 = r(sum)
display "non_fta_under_review_bcfd = " %20.6f f5
