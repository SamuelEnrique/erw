* Reprint the figures of question q1181 of chain 920 from q1181.csv (Stata; not run here).
* In which grid's area was December 2025 colder than the Decembers of 2019 to 2024, by the month's mean temperature, and by how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1181.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
