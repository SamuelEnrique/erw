* Reprint the figures of question q453 of chain 920 from q453.csv (Stata; not run here).
* Are more wind turbines being ordered now than a few years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q453.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = orders; expected 122.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "orders = " %20.6f f1
* f2 = orders_1997; expected 2.0
quietly summarize value if role == "o1997"
scalar f2 = r(N)
display "orders_1997 = " %20.6f f2
* f3 = orders_1998; expected 7.0
quietly summarize value if role == "o1998"
scalar f3 = r(N)
display "orders_1998 = " %20.6f f3
* f4 = orders_2000; expected 2.0
quietly summarize value if role == "o2000"
scalar f4 = r(N)
display "orders_2000 = " %20.6f f4
* f5 = orders_2001; expected 2.0
quietly summarize value if role == "o2001"
scalar f5 = r(N)
display "orders_2001 = " %20.6f f5
* f6 = orders_2002; expected 6.0
quietly summarize value if role == "o2002"
scalar f6 = r(N)
display "orders_2002 = " %20.6f f6
* f7 = orders_2003; expected 3.0
quietly summarize value if role == "o2003"
scalar f7 = r(N)
display "orders_2003 = " %20.6f f7
* f8 = orders_2004; expected 2.0
quietly summarize value if role == "o2004"
scalar f8 = r(N)
display "orders_2004 = " %20.6f f8
* f9 = orders_2005; expected 3.0
quietly summarize value if role == "o2005"
scalar f9 = r(N)
display "orders_2005 = " %20.6f f9
* f10 = orders_2006; expected 7.0
quietly summarize value if role == "o2006"
scalar f10 = r(N)
display "orders_2006 = " %20.6f f10
* f11 = orders_2007; expected 17.0
quietly summarize value if role == "o2007"
scalar f11 = r(N)
display "orders_2007 = " %20.6f f11
* f12 = orders_2008; expected 12.0
quietly summarize value if role == "o2008"
scalar f12 = r(N)
display "orders_2008 = " %20.6f f12
* f13 = orders_2009; expected 11.0
quietly summarize value if role == "o2009"
scalar f13 = r(N)
display "orders_2009 = " %20.6f f13
* f14 = orders_2010; expected 10.0
quietly summarize value if role == "o2010"
scalar f14 = r(N)
display "orders_2010 = " %20.6f f14
* f15 = orders_2011; expected 13.0
quietly summarize value if role == "o2011"
scalar f15 = r(N)
display "orders_2011 = " %20.6f f15
* f16 = orders_2012; expected 5.0
quietly summarize value if role == "o2012"
scalar f16 = r(N)
display "orders_2012 = " %20.6f f16
* f17 = orders_2013; expected 10.0
quietly summarize value if role == "o2013"
scalar f17 = r(N)
display "orders_2013 = " %20.6f f17
* f18 = orders_2014; expected 7.0
quietly summarize value if role == "o2014"
scalar f18 = r(N)
display "orders_2014 = " %20.6f f18
* f19 = orders_2015; expected 2.0
quietly summarize value if role == "o2015"
scalar f19 = r(N)
display "orders_2015 = " %20.6f f19
* f20 = orders_2016; expected 1.0
quietly summarize value if role == "o2016"
scalar f20 = r(N)
display "orders_2016 = " %20.6f f20
