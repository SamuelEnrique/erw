* Reprint the figures of question q225 of chain 920 from q225.csv (Stata; not run here).
* Of what a Texan household pays for a kilowatt-hour, how much is the wholesale power itself?
* The csv's first 15 lines are its provenance comment; its header is line 16.
import delimited using "q225.csv", clear varnames(16) rowrange(17) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = whole_plain_2024; expected 26.466721532846716
quietly summarize value if role == "w2024"
scalar f1 = r(mean)
display "whole_plain_2024 = " %20.6f f1
* f2 = home_plain_2024; expected 147.77777777777777
quietly summarize value if role == "p2024"
scalar f2 = r(mean)
display "home_plain_2024 = " %20.6f f2
* f3 = share_plain_2024; expected 17.909811563580487
scalar f3 = f1/f2*100
display "share_plain_2024 = " %20.6f f3
* f4 = whole_plain_2025; expected 31.791118315018316
quietly summarize value if role == "w2025"
scalar f4 = r(mean)
display "whole_plain_2025 = " %20.6f f4
* f5 = home_plain_2025; expected 152.42222222222222
quietly summarize value if role == "p2025"
scalar f5 = r(mean)
display "home_plain_2025 = " %20.6f f5
* f6 = share_plain_2025; expected 20.857272549581925
scalar f6 = f4/f5*100
display "share_plain_2025 = " %20.6f f6
* f7 = whole_plain_2026; expected 31.937443589743587
quietly summarize value if role == "w2026"
scalar f7 = r(mean)
display "whole_plain_2026 = " %20.6f f7
* f8 = home_plain_2026; expected 160.6222222222222
quietly summarize value if role == "p2026"
scalar f8 = r(mean)
display "home_plain_2026 = " %20.6f f8
* f9 = share_plain_2026; expected 19.883577221063387
scalar f9 = f7/f8*100
display "share_plain_2026 = " %20.6f f9
