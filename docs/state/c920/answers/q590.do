* Reprint the figures of question q590 of chain 920 from q590.csv (Stata; not run here).
* How much of southeast Europe's electricity comes from the sun in December, against June?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q590.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hu_sol_mwh_2025_12; expected 140619.85
quietly summarize value if role == "hu_sol_2025_12"
scalar f1 = r(sum)
display "hu_sol_mwh_2025_12 = " %20.6f f1
* f2 = hu_load_mwh_2025_12; expected 4124744.075
quietly summarize value if role == "hu_load_2025_12"
scalar f2 = r(sum)
display "hu_load_mwh_2025_12 = " %20.6f f2
* f3 = hu_share_pct_2025_12; expected 3.40917757424744
scalar f3 = f1/f2*100
display "hu_share_pct_2025_12 = " %20.6f f3
* f4 = hu_days_2025_12; expected 31.0
quietly summarize value if role == "hu_sol_2025_12"
scalar f4 = r(N)
display "hu_days_2025_12 = " %20.6f f4
* f5 = ro_sol_mwh_2025_12; expected 87080.75
quietly summarize value if role == "ro_sol_2025_12"
scalar f5 = r(sum)
display "ro_sol_mwh_2025_12 = " %20.6f f5
* f6 = ro_load_mwh_2025_12; expected 4983898.5
quietly summarize value if role == "ro_load_2025_12"
scalar f6 = r(sum)
display "ro_load_mwh_2025_12 = " %20.6f f6
* f7 = ro_share_pct_2025_12; expected 1.7472416422605719
scalar f7 = f5/f6*100
display "ro_share_pct_2025_12 = " %20.6f f7
* f8 = ro_days_2025_12; expected 31.0
quietly summarize value if role == "ro_sol_2025_12"
scalar f8 = r(N)
display "ro_days_2025_12 = " %20.6f f8
* f9 = gr_sol_mwh_2025_12; expected 580787.0
quietly summarize value if role == "gr_sol_2025_12"
scalar f9 = r(sum)
display "gr_sol_mwh_2025_12 = " %20.6f f9
* f10 = gr_load_mwh_2025_12; expected 4237755.0
quietly summarize value if role == "gr_load_2025_12"
scalar f10 = r(sum)
display "gr_load_mwh_2025_12 = " %20.6f f10
* f11 = gr_share_pct_2025_12; expected 13.705063176139253
scalar f11 = f9/f10*100
display "gr_share_pct_2025_12 = " %20.6f f11
* f12 = gr_days_2025_12; expected 31.0
quietly summarize value if role == "gr_sol_2025_12"
scalar f12 = r(N)
display "gr_days_2025_12 = " %20.6f f12
* f13 = bg_sol_mwh_2025_12; expected 316175.6
quietly summarize value if role == "bg_sol_2025_12"
scalar f13 = r(sum)
display "bg_sol_mwh_2025_12 = " %20.6f f13
* f14 = bg_load_mwh_2025_12; expected 3896207.9
quietly summarize value if role == "bg_load_2025_12"
scalar f14 = r(sum)
display "bg_load_mwh_2025_12 = " %20.6f f14
* f15 = bg_share_pct_2025_12; expected 8.114957109963255
scalar f15 = f13/f14*100
display "bg_share_pct_2025_12 = " %20.6f f15
* f16 = bg_days_2025_12; expected 31.0
quietly summarize value if role == "bg_sol_2025_12"
scalar f16 = r(N)
display "bg_days_2025_12 = " %20.6f f16
* f17 = four_sol_mwh_2025_12; expected 1124663.2
quietly summarize value if role == "all_sol_2025_12"
scalar f17 = r(sum)
display "four_sol_mwh_2025_12 = " %20.6f f17
* f18 = four_load_mwh_2025_12; expected 17242605.475
quietly summarize value if role == "all_load_2025_12"
scalar f18 = r(sum)
display "four_load_mwh_2025_12 = " %20.6f f18
* f19 = four_share_pct_2025_12; expected 6.522582689899421
scalar f19 = f17/f18*100
display "four_share_pct_2025_12 = " %20.6f f19
* f20 = hu_sol_mwh_2025_06; expected 983926.125
quietly summarize value if role == "hu_sol_2025_06"
scalar f20 = r(sum)
display "hu_sol_mwh_2025_06 = " %20.6f f20
* f21 = hu_load_mwh_2025_06; expected 3188761.825
quietly summarize value if role == "hu_load_2025_06"
scalar f21 = r(sum)
display "hu_load_mwh_2025_06 = " %20.6f f21
* f22 = hu_share_pct_2025_06; expected 30.856055704317143
scalar f22 = f20/f21*100
display "hu_share_pct_2025_06 = " %20.6f f22
* f23 = hu_days_2025_06; expected 30.0
quietly summarize value if role == "hu_sol_2025_06"
scalar f23 = r(N)
display "hu_days_2025_06 = " %20.6f f23
* f24 = ro_sol_mwh_2025_06; expected 394190.75
quietly summarize value if role == "ro_sol_2025_06"
scalar f24 = r(sum)
display "ro_sol_mwh_2025_06 = " %20.6f f24
* f25 = ro_load_mwh_2025_06; expected 4036653.2
quietly summarize value if role == "ro_load_2025_06"
scalar f25 = r(sum)
display "ro_load_mwh_2025_06 = " %20.6f f25
* f26 = ro_share_pct_2025_06; expected 9.765286500212602
scalar f26 = f24/f25*100
display "ro_share_pct_2025_06 = " %20.6f f26
* f27 = ro_days_2025_06; expected 30.0
quietly summarize value if role == "ro_sol_2025_06"
scalar f27 = r(N)
display "ro_days_2025_06 = " %20.6f f27
* f28 = gr_sol_mwh_2025_06; expected 1242219.0
quietly summarize value if role == "gr_sol_2025_06"
scalar f28 = r(sum)
display "gr_sol_mwh_2025_06 = " %20.6f f28
* f29 = gr_load_mwh_2025_06; expected 4469183.0
quietly summarize value if role == "gr_load_2025_06"
scalar f29 = r(sum)
display "gr_load_mwh_2025_06 = " %20.6f f29
* f30 = gr_share_pct_2025_06; expected 27.79521447208584
scalar f30 = f28/f29*100
display "gr_share_pct_2025_06 = " %20.6f f30
* f31 = gr_days_2025_06; expected 30.0
quietly summarize value if role == "gr_sol_2025_06"
scalar f31 = r(N)
display "gr_days_2025_06 = " %20.6f f31
* f32 = bg_sol_mwh_2025_06; expected 799448.4
quietly summarize value if role == "bg_sol_2025_06"
scalar f32 = r(sum)
display "bg_sol_mwh_2025_06 = " %20.6f f32
* f33 = bg_load_mwh_2025_06; expected 2609803.3
quietly summarize value if role == "bg_load_2025_06"
scalar f33 = r(sum)
display "bg_load_mwh_2025_06 = " %20.6f f33
* f34 = bg_share_pct_2025_06; expected 30.632515484979272
scalar f34 = f32/f33*100
display "bg_share_pct_2025_06 = " %20.6f f34
* f35 = bg_days_2025_06; expected 30.0
quietly summarize value if role == "bg_sol_2025_06"
scalar f35 = r(N)
display "bg_days_2025_06 = " %20.6f f35
* f36 = four_sol_mwh_2025_06; expected 3419784.275
quietly summarize value if role == "all_sol_2025_06"
scalar f36 = r(sum)
display "four_sol_mwh_2025_06 = " %20.6f f36
* f37 = four_load_mwh_2025_06; expected 14304401.325
quietly summarize value if role == "all_load_2025_06"
scalar f37 = r(sum)
display "four_load_mwh_2025_06 = " %20.6f f37
* f38 = four_share_pct_2025_06; expected 23.907217067681092
scalar f38 = f36/f37*100
display "four_share_pct_2025_06 = " %20.6f f38
