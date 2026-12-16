* Reprint the figures of question q530 of chain 920 from q530.csv (Stata; not run here).
* How much crude oil does Canada produce now, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q530.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = m3_2025; expected 278012470.0
quietly summarize value if role == "y2025"
scalar f1 = r(sum)
display "m3_2025 = " %20.6f f1
* f2 = m3_2016; expected 209481152.0
quietly summarize value if role == "y2016"
scalar f2 = r(sum)
display "m3_2016 = " %20.6f f2
* f3 = change_25_16; expected 32.71478953867888
scalar f3 = (f1/f2-1)*100
display "change_25_16 = " %20.6f f3
* f4 = m3_jj_2026; expected 163736255.0
quietly summarize value if role == "jj2026"
scalar f4 = r(sum)
display "m3_jj_2026 = " %20.6f f4
* f5 = m3_jj_2016; expected 115707703.0
quietly summarize value if role == "jj2016"
scalar f5 = r(sum)
display "m3_jj_2016 = " %20.6f f5
* f6 = change_jj; expected 41.50851737157033
scalar f6 = (f4/f5-1)*100
display "change_jj = " %20.6f f6
* f7 = bpd_2025; expected 4790802.284399999
scalar f7 = f1*0.017232328767123287
display "bpd_2025 = " %20.6f f7
