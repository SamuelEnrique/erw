* Reprint the figures of question q287 of chain 920 from q287.csv (Stata; not run here).
* Which electricity company sends bills to the most American homes?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q287.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = homes_6452; expected 5337118.0
quietly summarize value if role == "u_6452"
scalar f1 = r(sum)
display "homes_6452 = " %20.6f f1
* f2 = homes_14328; expected 5055556.0
quietly summarize value if role == "u_14328"
scalar f2 = r(sum)
display "homes_14328 = " %20.6f f2
* f3 = homes_17609; expected 4627247.0
quietly summarize value if role == "u_17609"
scalar f3 = r(sum)
display "homes_17609 = " %20.6f f3
* f4 = homes_4110; expected 3753924.0
quietly summarize value if role == "u_4110"
scalar f4 = r(sum)
display "homes_4110 = " %20.6f f4
* f5 = homes_4226; expected 3088999.0
quietly summarize value if role == "u_4226"
scalar f5 = r(sum)
display "homes_4226 = " %20.6f f5
* f6 = homes_5416; expected 2543170.0
quietly summarize value if role == "u_5416"
scalar f6 = r(sum)
display "homes_5416 = " %20.6f f6
* f7 = homes_19876; expected 2517958.0
quietly summarize value if role == "u_19876"
scalar f7 = r(sum)
display "homes_19876 = " %20.6f f7
* f8 = homes_7140; expected 2480484.0
quietly summarize value if role == "u_7140"
scalar f8 = r(sum)
display "homes_7140 = " %20.6f f8
* f9 = homes_5109; expected 2078328.0
quietly summarize value if role == "u_5109"
scalar f9 = r(sum)
display "homes_5109 = " %20.6f f9
* f10 = homes_15477; expected 2072339.0
quietly summarize value if role == "u_15477"
scalar f10 = r(sum)
display "homes_15477 = " %20.6f f10
* f11 = us_homes; expected 144800862.0
quietly summarize value if role == "us"
scalar f11 = r(mean)
display "us_homes = " %20.6f f11
* f12 = share_6452; expected 0.03685833030469114
scalar f12 = f1/f11
display "share_6452 = " %20.6f f12
* f13 = share_14328; expected 0.034913852929963914
scalar f13 = f2/f11
display "share_14328 = " %20.6f f13
* f14 = share_17609; expected 0.0319559354556881
scalar f14 = f3/f11
display "share_17609 = " %20.6f f14
* f15 = share_4110; expected 0.02592473517181134
scalar f15 = f4/f11
display "share_4110 = " %20.6f f15
* f16 = share_4226; expected 0.021332739027478995
scalar f16 = f5/f11
display "share_4226 = " %20.6f f16
* f17 = share_5416; expected 0.017563224174729015
scalar f17 = f6/f11
display "share_5416 = " %20.6f f17
* f18 = share_19876; expected 0.01738910918914281
scalar f18 = f7/f11
display "share_19876 = " %20.6f f18
* f19 = share_7140; expected 0.017130312387228744
scalar f19 = f8/f11
display "share_7140 = " %20.6f f19
* f20 = share_5109; expected 0.014353008478637371
scalar f20 = f9/f11
display "share_5109 = " %20.6f f20
* f21 = share_15477; expected 0.014311648227618977
scalar f21 = f10/f11
display "share_15477 = " %20.6f f21
