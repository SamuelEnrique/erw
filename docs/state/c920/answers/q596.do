* Reprint the figures of question q596 of chain 920 from q596.csv (Stata; not run here).
* How far off is the Southwest Power Pool's forecast of the next day's demand in winter, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q596.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours_winter_2025_26; expected 2160.0
quietly summarize value if role == "fc_winter_2025_26"
scalar f1 = r(N)
display "hours_winter_2025_26 = " %20.6f f1
* f2 = fc_mean_mw_winter_2025_26; expected 34406.0375
quietly summarize value if role == "fc_winter_2025_26"
scalar f2 = r(mean)
display "fc_mean_mw_winter_2025_26 = " %20.6f f2
* f3 = ac_mean_mw_winter_2025_26; expected 34383.61759259259
quietly summarize value if role == "ac_winter_2025_26"
scalar f3 = r(mean)
display "ac_mean_mw_winter_2025_26 = " %20.6f f3
* f4 = hours_summer_2025; expected 2208.0
quietly summarize value if role == "fc_summer_2025"
scalar f4 = r(N)
display "hours_summer_2025 = " %20.6f f4
* f5 = fc_mean_mw_summer_2025; expected 38495.41168478261
quietly summarize value if role == "fc_summer_2025"
scalar f5 = r(mean)
display "fc_mean_mw_summer_2025 = " %20.6f f5
* f6 = ac_mean_mw_summer_2025; expected 38795.44565217391
quietly summarize value if role == "ac_summer_2025"
scalar f6 = r(mean)
display "ac_mean_mw_summer_2025 = " %20.6f f6
* f7 = hours_summer_2026; expected 2208.0
quietly summarize value if role == "fc_summer_2026"
scalar f7 = r(N)
display "hours_summer_2026 = " %20.6f f7
* f8 = fc_mean_mw_summer_2026; expected 41734.80117753623
quietly summarize value if role == "fc_summer_2026"
scalar f8 = r(mean)
display "fc_mean_mw_summer_2026 = " %20.6f f8
* f9 = ac_mean_mw_summer_2026; expected 41460.08831521739
quietly summarize value if role == "ac_summer_2026"
scalar f9 = r(mean)
display "ac_mean_mw_summer_2026 = " %20.6f f9
