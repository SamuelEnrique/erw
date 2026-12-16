* Reprint the figures of question q1016 of chain 920 from q1016.csv (Stata; not run here).
* How many gigawatts of large new users, such as data centres, had Texas's grid connected and switched on by June 2026, the newest month held, against the first month held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1016.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
