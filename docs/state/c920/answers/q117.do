* Reprint the figures of question q117 of chain 920 from q117.csv (Stata; not run here).
* What share of the world's oil does the United States produce?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q117.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us; expected 24050.4715
quietly summarize value if role == "us"
scalar f1 = r(mean)
display "us = " %20.6f f1
* f2 = sa; expected 9429.544639656668
quietly summarize value if role == "sa"
scalar f2 = r(mean)
display "sa = " %20.6f f2
* f3 = ru; expected 10502.665882358619
quietly summarize value if role == "ru"
scalar f3 = r(mean)
display "ru = " %20.6f f3
* f4 = world; expected 100159.09591241721
quietly summarize value if role == "world"
scalar f4 = r(mean)
display "world = " %20.6f f4
* f5 = us_share; expected 24.012268961603464
scalar f5 = f1/f4*100
display "us_share = " %20.6f f5
* f6 = sa_share; expected 9.414566449264086
scalar f6 = f2/f4*100
display "sa_share = " %20.6f f6
* f7 = ru_share; expected 10.485983111850905
scalar f7 = f3/f4*100
display "ru_share = " %20.6f f7
* f8 = us_over_sa; expected 2.5505443177875113
scalar f8 = f1/f2
display "us_over_sa = " %20.6f f8
* f9 = months; expected 6.0
quietly summarize value if role == "us"
scalar f9 = r(N)
display "months = " %20.6f f9
