* Reprint the figures of question q533 of chain 920 from q533.csv (Stata; not run here).
* How many new high-voltage power line projects is Texas building, and what will they cost?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q533.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = phases_cancelled; expected 99.0
quietly summarize value if role == "ph_cancelled"
scalar f1 = r(N)
display "phases_cancelled = " %20.6f f1
* f2 = phases_completed; expected 319.0
quietly summarize value if role == "ph_completed"
scalar f2 = r(N)
display "phases_completed = " %20.6f f2
* f3 = phases_future; expected 1508.0
quietly summarize value if role == "ph_future"
scalar f3 = r(N)
display "phases_future = " %20.6f f3
* f4 = phases_planned; expected 277.0
quietly summarize value if role == "ph_planned"
scalar f4 = r(N)
display "phases_planned = " %20.6f f4
* f5 = new_miles_not_in_service; expected 7198.699
quietly summarize value if role == "miles"
scalar f5 = r(sum)
display "new_miles_not_in_service = " %20.6f f5
* f6 = new_miles_345kv; expected 6107.74
quietly summarize value if role == "miles345"
scalar f6 = r(sum)
display "new_miles_345kv = " %20.6f f6
* f7 = phases_345kv; expected 576.0
quietly summarize value if role == "miles345"
scalar f7 = r(N)
display "phases_345kv = " %20.6f f7
* f8 = phases_live; expected 1785.0
quietly summarize value if role == "miles"
scalar f8 = r(N)
display "phases_live = " %20.6f f8
* f9 = miles_345_share_pct; expected 84.84505325198344
scalar f9 = f6/f5*100
display "miles_345_share_pct = " %20.6f f9
