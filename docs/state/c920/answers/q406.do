* Reprint the figures of question q406 of chain 920 from q406.csv (Stata; not run here).
* How much more liquefied natural gas could America ship abroad once the export plants now being built are finished?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q406.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = bcfd_operating; expected 11.42
quietly summarize value if role == "operating"
scalar f1 = r(sum)
display "bcfd_operating = " %20.6f f1
* f2 = n_operating; expected 20.0
quietly summarize value if role == "operating"
scalar f2 = r(N)
display "n_operating = " %20.6f f2
* f3 = bcfd_commissioning; expected 4.640000000000001
quietly summarize value if role == "commissioning"
scalar f3 = r(sum)
display "bcfd_commissioning = " %20.6f f3
* f4 = n_commissioning; expected 4.0
quietly summarize value if role == "commissioning"
scalar f4 = r(N)
display "n_commissioning = " %20.6f f4
* f5 = bcfd_under_construction; expected 14.96
quietly summarize value if role == "under_construction"
scalar f5 = r(sum)
display "bcfd_under_construction = " %20.6f f5
* f6 = n_under_construction; expected 15.0
quietly summarize value if role == "under_construction"
scalar f6 = r(N)
display "n_under_construction = " %20.6f f6
* f7 = bcfd_planned; expected 5.52
quietly summarize value if role == "planned"
scalar f7 = r(sum)
display "bcfd_planned = " %20.6f f7
* f8 = n_planned; expected 9.0
quietly summarize value if role == "planned"
scalar f8 = r(N)
display "n_planned = " %20.6f f8
* f9 = construction_over_operating; expected 130.9982486865149
scalar f9 = f5/f1*100
display "construction_over_operating = " %20.6f f9
