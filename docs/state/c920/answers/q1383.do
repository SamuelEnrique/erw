* Reprint the figures of question q1383 of chain 920 from q1383.csv (Stata; not run here).
* On how many days of the winter of 2025 to 2026 (December to February) did power on ERCOT's hub average cost $100 a megawatt-hour or more, over the day in the real-time market, against each winter from 2015 to 2016?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1383.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
