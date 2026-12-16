* Reprint the figures of question q579 of chain 920 from q579.csv (Stata; not run here).
* Which country of the European Union leans most on a single supplier for its energy?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q579.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_index_2024; expected 0.3944
quietly summarize value if role == "m2024"
scalar f1 = r(max)
display "top_index_2024 = " %20.6f f1
* f2 = top_geo_2024; expected IE
quietly summarize value if role == "m2024"
levelsof label if role == "m2024" & value == r(max), local(f2) clean
display "top_geo_2024 = `f2'"
* f3 = low_index_2024; expected 0.0658
quietly summarize value if role == "m2024"
scalar f3 = r(min)
display "low_index_2024 = " %20.6f f3
* f4 = low_geo_2024; expected ES
quietly summarize value if role == "m2024"
levelsof label if role == "m2024" & value == r(min), local(f4) clean
display "low_geo_2024 = `f4'"
* f5 = members_2024; expected 27.0
quietly summarize value if role == "m2024"
scalar f5 = r(N)
display "members_2024 = " %20.6f f5
* f6 = top_index_2021; expected 0.423
quietly summarize value if role == "m2021"
scalar f6 = r(max)
display "top_index_2021 = " %20.6f f6
* f7 = top_geo_2021; expected LT
quietly summarize value if role == "m2021"
levelsof label if role == "m2021" & value == r(max), local(f7) clean
display "top_geo_2021 = `f7'"
* f8 = low_index_2021; expected 0.0692
quietly summarize value if role == "m2021"
scalar f8 = r(min)
display "low_index_2021 = " %20.6f f8
* f9 = low_geo_2021; expected ES
quietly summarize value if role == "m2021"
levelsof label if role == "m2021" & value == r(min), local(f9) clean
display "low_geo_2021 = `f9'"
* f10 = members_2021; expected 27.0
quietly summarize value if role == "m2021"
scalar f10 = r(N)
display "members_2021 = " %20.6f f10
