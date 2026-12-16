* Reprint the figures of question q478 of chain 920 from q478.csv (Stata; not run here).
* How much of the country's new solar follows the sun across the sky, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q478.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw_all_2015; expected 3548.8
quietly summarize value if role == "all_2015"
scalar f1 = r(sum)
display "mw_all_2015 = " %20.6f f1
* f2 = mw_track_2015; expected 2116.7
quietly summarize value if role == "track_2015"
scalar f2 = r(sum)
display "mw_track_2015 = " %20.6f f2
* f3 = track_share_2015; expected 59.64551397655544
scalar f3 = f2/f1*100
display "track_share_2015 = " %20.6f f3
* f4 = mw_all_2020; expected 10650.7
quietly summarize value if role == "all_2020"
scalar f4 = r(sum)
display "mw_all_2020 = " %20.6f f4
* f5 = mw_track_2020; expected 8936.6
quietly summarize value if role == "track_2020"
scalar f5 = r(sum)
display "mw_track_2020 = " %20.6f f5
* f6 = track_share_2020; expected 83.90622212624523
scalar f6 = f5/f4*100
display "track_share_2020 = " %20.6f f6
* f7 = mw_all_2025; expected 29644.6
quietly summarize value if role == "all_2025"
scalar f7 = r(sum)
display "mw_all_2025 = " %20.6f f7
* f8 = mw_track_2025; expected 26981.7
quietly summarize value if role == "track_2025"
scalar f8 = r(sum)
display "mw_track_2025 = " %20.6f f8
* f9 = track_share_2025; expected 91.01725103391513
scalar f9 = f8/f7*100
display "track_share_2025 = " %20.6f f9
