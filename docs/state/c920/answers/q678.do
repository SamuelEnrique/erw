* Reprint the figures of question q678 of chain 920 from q678.csv (Stata; not run here).
* On a December day, at what hour does solar make the most of America's power, and how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q678.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = isone_top_label; expected 12
quietly summarize value if role == "isone_h"
levelsof label if role == "isone_h" & value == r(max), local(f1) clean
display "isone_top_label = `f1'"
* f2 = isone_top_mw; expected 339.5
quietly summarize value if role == "isone_h"
scalar f2 = r(max)
display "isone_top_mw = " %20.6f f2
* f3 = isone_share_pct; expected 0.6
quietly summarize value if role == "isone_sh"
assert r(N) == 1
scalar f3 = r(mean)
display "isone_share_pct = " %20.6f f3
* f4 = miso_top_label; expected 12
quietly summarize value if role == "miso_h"
levelsof label if role == "miso_h" & value == r(max), local(f4) clean
display "miso_top_label = `f4'"
* f5 = miso_top_mw; expected 6558.6
quietly summarize value if role == "miso_h"
scalar f5 = r(max)
display "miso_top_mw = " %20.6f f5
* f6 = miso_share_pct; expected 2.25
quietly summarize value if role == "miso_sh"
assert r(N) == 1
scalar f6 = r(mean)
display "miso_share_pct = " %20.6f f6
* f7 = nyiso_top_label; expected 00
quietly summarize value if role == "nyiso_h"
levelsof label if role == "nyiso_h" & value == r(max), local(f7) clean
display "nyiso_top_label = `f7'"
* f8 = nyiso_top_mw; expected 0.0
quietly summarize value if role == "nyiso_h"
scalar f8 = r(max)
display "nyiso_top_mw = " %20.6f f8
* f9 = nyiso_share_pct; expected 0.0
quietly summarize value if role == "nyiso_sh"
assert r(N) == 1
scalar f9 = r(mean)
display "nyiso_share_pct = " %20.6f f9
* f10 = pjm_top_label; expected 12
quietly summarize value if role == "pjm_h"
levelsof label if role == "pjm_h" & value == r(max), local(f10) clean
display "pjm_top_label = `f10'"
* f11 = pjm_top_mw; expected 4881.4
quietly summarize value if role == "pjm_h"
scalar f11 = r(max)
display "pjm_top_mw = " %20.6f f11
* f12 = pjm_share_pct; expected 1.24
quietly summarize value if role == "pjm_sh"
assert r(N) == 1
scalar f12 = r(mean)
display "pjm_share_pct = " %20.6f f12
* f13 = spp_top_label; expected 14
quietly summarize value if role == "spp_h"
levelsof label if role == "spp_h" & value == r(max), local(f13) clean
display "spp_top_label = `f13'"
* f14 = spp_top_mw; expected 661.3
quietly summarize value if role == "spp_h"
scalar f14 = r(max)
display "spp_top_mw = " %20.6f f14
* f15 = spp_share_pct; expected 0.86
quietly summarize value if role == "spp_sh"
assert r(N) == 1
scalar f15 = r(mean)
display "spp_share_pct = " %20.6f f15
