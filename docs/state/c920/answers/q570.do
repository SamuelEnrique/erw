* Reprint the figures of question q570 of chain 920 from q570.csv (Stata; not run here).
* Does Peru produce more or less oil than ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q570.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = crude_kbbl_2025; expected 16115.737
quietly summarize value if role == "y2025"
scalar f1 = r(sum)
display "crude_kbbl_2025 = " %20.6f f1
* f2 = crude_kbbl_2015; expected 21172.784
quietly summarize value if role == "y2015"
scalar f2 = r(sum)
display "crude_kbbl_2015 = " %20.6f f2
* f3 = change_25_15_pct; expected -23.8846577757559
scalar f3 = (f1/f2-1)*100
display "change_25_15_pct = " %20.6f f3
* f4 = ja_2026_kbbl; expected 8957.7268
quietly summarize value if role == "ja2026"
scalar f4 = r(sum)
display "ja_2026_kbbl = " %20.6f f4
* f5 = ja_2025_kbbl; expected 11279.14
quietly summarize value if role == "ja2025"
scalar f5 = r(sum)
display "ja_2025_kbbl = " %20.6f f5
* f6 = ja_change_pct; expected -20.581473410206797
scalar f6 = (f4/f5-1)*100
display "ja_change_pct = " %20.6f f6
