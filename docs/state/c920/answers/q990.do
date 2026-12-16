* Reprint the figures of question q990 of chain 920 from q990.csv (Stata; not run here).
* Which of Canada's oil pipelines carried the most more from January to June 2026 than in the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q990.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
