* Reprint the figures of question q456 of chain 920 from q456.csv (Stata; not run here).
* How much uranium did America's mines produce this year, against last year and the most held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q456.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lb_2025-04; expected 477501.0
quietly summarize value if role == "lb_2025-04"
assert r(N) == 1
scalar f1 = r(mean)
display "lb_2025-04 = " %20.6f f1
* f2 = lb_2025-07; expected 329623.0
quietly summarize value if role == "lb_2025-07"
assert r(N) == 1
scalar f2 = r(mean)
display "lb_2025-07 = " %20.6f f2
* f3 = lb_2025-10; expected 1043474.0
quietly summarize value if role == "lb_2025-10"
assert r(N) == 1
scalar f3 = r(mean)
display "lb_2025-10 = " %20.6f f3
* f4 = lb_2026-01; expected 1039075.0
quietly summarize value if role == "lb_2026-01"
assert r(N) == 1
scalar f4 = r(mean)
display "lb_2026-01 = " %20.6f f4
* f5 = lb_2026-04; expected 1087504.0
quietly summarize value if role == "lb_2026-04"
assert r(N) == 1
scalar f5 = r(mean)
display "lb_2026-04 = " %20.6f f5
* f6 = facilities_2000-01; expected 6.0
quietly summarize value if role == "facilities_2000-01"
assert r(N) == 1
scalar f6 = r(mean)
display "facilities_2000-01 = " %20.6f f6
* f7 = facilities_2001-01; expected 4.0
quietly summarize value if role == "facilities_2001-01"
assert r(N) == 1
scalar f7 = r(mean)
display "facilities_2001-01 = " %20.6f f7
* f8 = facilities_2002-01; expected 3.0
quietly summarize value if role == "facilities_2002-01"
assert r(N) == 1
scalar f8 = r(mean)
display "facilities_2002-01 = " %20.6f f8
* f9 = facilities_2003-01; expected 2.0
quietly summarize value if role == "facilities_2003-01"
assert r(N) == 1
scalar f9 = r(mean)
display "facilities_2003-01 = " %20.6f f9
* f10 = facilities_2004-01; expected 3.0
quietly summarize value if role == "facilities_2004-01"
assert r(N) == 1
scalar f10 = r(mean)
display "facilities_2004-01 = " %20.6f f10
* f11 = facilities_2005-01; expected 4.0
quietly summarize value if role == "facilities_2005-01"
assert r(N) == 1
scalar f11 = r(mean)
display "facilities_2005-01 = " %20.6f f11
* f12 = facilities_2006-01; expected 6.0
quietly summarize value if role == "facilities_2006-01"
assert r(N) == 1
scalar f12 = r(mean)
display "facilities_2006-01 = " %20.6f f12
* f13 = facilities_2007-01; expected 6.0
quietly summarize value if role == "facilities_2007-01"
assert r(N) == 1
scalar f13 = r(mean)
display "facilities_2007-01 = " %20.6f f13
* f14 = facilities_2008-01; expected 7.0
quietly summarize value if role == "facilities_2008-01"
assert r(N) == 1
scalar f14 = r(mean)
display "facilities_2008-01 = " %20.6f f14
* f15 = facilities_2009-01; expected 4.0
quietly summarize value if role == "facilities_2009-01"
assert r(N) == 1
scalar f15 = r(mean)
display "facilities_2009-01 = " %20.6f f15
* f16 = facilities_2010-01; expected 5.0
quietly summarize value if role == "facilities_2010-01"
assert r(N) == 1
scalar f16 = r(mean)
display "facilities_2010-01 = " %20.6f f16
* f17 = facilities_2011-01; expected 6.0
quietly summarize value if role == "facilities_2011-01"
assert r(N) == 1
scalar f17 = r(mean)
display "facilities_2011-01 = " %20.6f f17
* f18 = facilities_2012-01; expected 6.0
quietly summarize value if role == "facilities_2012-01"
assert r(N) == 1
scalar f18 = r(mean)
display "facilities_2012-01 = " %20.6f f18
* f19 = facilities_2013-01; expected 7.0
quietly summarize value if role == "facilities_2013-01"
assert r(N) == 1
scalar f19 = r(mean)
display "facilities_2013-01 = " %20.6f f19
* f20 = facilities_2014-01; expected 7.0
quietly summarize value if role == "facilities_2014-01"
assert r(N) == 1
scalar f20 = r(mean)
display "facilities_2014-01 = " %20.6f f20
* f21 = facilities_2015-01; expected 4.0
quietly summarize value if role == "facilities_2015-01"
assert r(N) == 1
scalar f21 = r(mean)
display "facilities_2015-01 = " %20.6f f21
* f22 = facilities_2016-01; expected 7.0
quietly summarize value if role == "facilities_2016-01"
assert r(N) == 1
scalar f22 = r(mean)
display "facilities_2016-01 = " %20.6f f22
* f23 = facilities_2017-01; expected 7.0
quietly summarize value if role == "facilities_2017-01"
assert r(N) == 1
scalar f23 = r(mean)
display "facilities_2017-01 = " %20.6f f23
* f24 = facilities_2018-01; expected 6.0
quietly summarize value if role == "facilities_2018-01"
assert r(N) == 1
scalar f24 = r(mean)
display "facilities_2018-01 = " %20.6f f24
* f25 = facilities_2019-01; expected 5.0
quietly summarize value if role == "facilities_2019-01"
assert r(N) == 1
scalar f25 = r(mean)
display "facilities_2019-01 = " %20.6f f25
* f26 = facilities_2020-01; expected 6.0
quietly summarize value if role == "facilities_2020-01"
assert r(N) == 1
scalar f26 = r(mean)
display "facilities_2020-01 = " %20.6f f26
* f27 = facilities_2021-01; expected 3.0
quietly summarize value if role == "facilities_2021-01"
assert r(N) == 1
scalar f27 = r(mean)
display "facilities_2021-01 = " %20.6f f27
* f28 = facilities_2022-01; expected 5.0
quietly summarize value if role == "facilities_2022-01"
assert r(N) == 1
scalar f28 = r(mean)
display "facilities_2022-01 = " %20.6f f28
* f29 = facilities_2023-01; expected 5.0
quietly summarize value if role == "facilities_2023-01"
assert r(N) == 1
scalar f29 = r(mean)
display "facilities_2023-01 = " %20.6f f29
* f30 = facilities_2024-01; expected 7.0
quietly summarize value if role == "facilities_2024-01"
assert r(N) == 1
scalar f30 = r(mean)
display "facilities_2024-01 = " %20.6f f30
* f31 = facilities_2025-01; expected 7.0
quietly summarize value if role == "facilities_2025-01"
assert r(N) == 1
scalar f31 = r(mean)
display "facilities_2025-01 = " %20.6f f31
* f32 = facilities_2026-04; expected 6.0
quietly summarize value if role == "facilities_2026-04"
assert r(N) == 1
scalar f32 = r(mean)
display "facilities_2026-04 = " %20.6f f32
* f33 = change_q2; expected 127.7490518344464
scalar f33 = (f5/f1-1)*100
display "change_q2 = " %20.6f f33
