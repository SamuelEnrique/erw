* Reprint the figures of question q05 of chain 920 from q05.csv (Stata; not run here).
* On Christmas Day does more of the power come from wind and sun?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q05.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_ws; expected 1519865.0
quietly summarize value if role == "xmas_ws"
scalar f1 = r(sum)
display "xmas_ws = " %20.6f f1
* f2 = xmas_all; expected 8855454.0
quietly summarize value if role == "xmas_all"
scalar f2 = r(sum)
display "xmas_all = " %20.6f f2
* f3 = thu_ws; expected 4495534.0
quietly summarize value if role == "thu_ws"
scalar f3 = r(sum)
display "thu_ws = " %20.6f f3
* f4 = thu_all; expected 32848975.0
quietly summarize value if role == "thu_all"
scalar f4 = r(sum)
display "thu_all = " %20.6f f4
* f5 = xmas_ws_share; expected 17.163038732966147
scalar f5 = f1/f2*100
display "xmas_ws_share = " %20.6f f5
* f6 = thu_ws_share; expected 13.685462027353973
scalar f6 = f3/f4*100
display "thu_ws_share = " %20.6f f6
* f7 = share_diff_pts; expected 3.477576705612174
scalar f7 = f5-f6
display "share_diff_pts = " %20.6f f7
