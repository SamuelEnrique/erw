* Reprint the figures of question q568 of chain 920 from q568.csv (Stata; not run here).
* How fast is public charging for electric cars growing in Europe?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q568.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_points_2025; expected 602591.0
quietly summarize value if role == "total2025"
scalar f1 = r(sum)
display "total_points_2025 = " %20.6f f1
* f2 = total_points_2021; expected 182197.0
quietly summarize value if role == "total2021"
scalar f2 = r(sum)
display "total_points_2021 = " %20.6f f2
* f3 = total_ratio; expected 3.3073596162395646
scalar f3 = f1/f2
display "total_ratio = " %20.6f f3
* f4 = total_members; expected 14.0
quietly summarize value if role == "total2025"
scalar f4 = r(N)
display "total_members = " %20.6f f4
* f5 = dc_points_2025; expected 93772.0
quietly summarize value if role == "dc2025"
scalar f5 = r(sum)
display "dc_points_2025 = " %20.6f f5
* f6 = dc_points_2021; expected 11075.0
quietly summarize value if role == "dc2021"
scalar f6 = r(sum)
display "dc_points_2021 = " %20.6f f6
* f7 = dc_ratio; expected 8.466997742663656
scalar f7 = f5/f6
display "dc_ratio = " %20.6f f7
* f8 = dc_members; expected 11.0
quietly summarize value if role == "dc2025"
scalar f8 = r(N)
display "dc_members = " %20.6f f8
* f9 = top_member_points_2025; expected 209513.0
quietly summarize value if role == "t25all"
scalar f9 = r(max)
display "top_member_points_2025 = " %20.6f f9
* f10 = top_member_2025; expected NL
quietly summarize value if role == "t25all"
levelsof label if role == "t25all" & value == r(max), local(f10) clean
display "top_member_2025 = `f10'"
