* Reprint the figures of question q665 of chain 920 from q665.csv (Stata; not run here).
* Which American grid has the most batteries running at the end of 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q665.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw_CAISO; expected 17265.5
quietly summarize value if role == "mw_CAISO"
scalar f1 = r(sum)
display "mw_CAISO = " %20.6f f1
* f2 = mw_ERCOT; expected 19604.9
quietly summarize value if role == "mw_ERCOT"
scalar f2 = r(sum)
display "mw_ERCOT = " %20.6f f2
* f3 = mw_ISO-NE; expected 1026.6
quietly summarize value if role == "mw_ISO-NE"
scalar f3 = r(sum)
display "mw_ISO-NE = " %20.6f f3
* f4 = mw_MISO; expected 1175.9
quietly summarize value if role == "mw_MISO"
scalar f4 = r(sum)
display "mw_MISO = " %20.6f f4
* f5 = mw_NYISO; expected 268.7
quietly summarize value if role == "mw_NYISO"
scalar f5 = r(sum)
display "mw_NYISO = " %20.6f f5
* f6 = mw_PJM; expected 694.7
quietly summarize value if role == "mw_PJM"
scalar f6 = r(sum)
display "mw_PJM = " %20.6f f6
* f7 = mw_SPP; expected 490.5
quietly summarize value if role == "mw_SPP"
scalar f7 = r(sum)
display "mw_SPP = " %20.6f f7
* f8 = mw_none; expected 16245.4
quietly summarize value if role == "mw_none"
scalar f8 = r(sum)
display "mw_none = " %20.6f f8
* f9 = mwh_CAISO; expected 59726.3
quietly summarize value if role == "mwh_CAISO"
scalar f9 = r(sum)
display "mwh_CAISO = " %20.6f f9
* f10 = mwh_ERCOT; expected 33020.6
quietly summarize value if role == "mwh_ERCOT"
scalar f10 = r(sum)
display "mwh_ERCOT = " %20.6f f10
* f11 = mwh_ISO-NE; expected 2130.8
quietly summarize value if role == "mwh_ISO-NE"
scalar f11 = r(sum)
display "mwh_ISO-NE = " %20.6f f11
* f12 = mwh_MISO; expected 3449.9
quietly summarize value if role == "mwh_MISO"
scalar f12 = r(sum)
display "mwh_MISO = " %20.6f f12
* f13 = mwh_NYISO; expected 760.6
quietly summarize value if role == "mwh_NYISO"
scalar f13 = r(sum)
display "mwh_NYISO = " %20.6f f13
* f14 = mwh_PJM; expected 1564.9
quietly summarize value if role == "mwh_PJM"
scalar f14 = r(sum)
display "mwh_PJM = " %20.6f f14
* f15 = mwh_SPP; expected 1609.5
quietly summarize value if role == "mwh_SPP"
scalar f15 = r(sum)
display "mwh_SPP = " %20.6f f15
* f16 = mwh_none; expected 54231.5
quietly summarize value if role == "mwh_none"
scalar f16 = r(sum)
display "mwh_none = " %20.6f f16
* f17 = hours_ERCOT; expected 1.6843034139424327
scalar f17 = f10/f2
display "hours_ERCOT = " %20.6f f17
* f18 = hours_CAISO; expected 3.459285859083143
scalar f18 = f9/f1
display "hours_CAISO = " %20.6f f18
