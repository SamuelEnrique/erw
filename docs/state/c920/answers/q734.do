* Reprint the figures of question q734 of chain 920 from q734.csv (Stata; not run here).
* How much energy does one question to an AI chatbot use, from the lowest published figure to the highest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q734.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lowest_wh; expected 0.1
quietly summarize value if role == "one"
scalar f1 = r(min)
display "lowest_wh = " %20.6f f1
* f2 = highest_wh; expected 0.34
quietly summarize value if role == "one"
scalar f2 = r(max)
display "highest_wh = " %20.6f f2
* f3 = highest_id; expected ai_energy:openai_2025_1
quietly summarize value if role == "one"
levelsof label if role == "one" & value == r(max), local(f3) clean
display "highest_id = `f3'"
* f4 = single_figures; expected 4.0
quietly summarize value if role == "one"
scalar f4 = r(N)
display "single_figures = " %20.6f f4
* f5 = per1000_figures; expected 2.0
quietly summarize value if role == "k"
scalar f5 = r(N)
display "per1000_figures = " %20.6f f5
