* Reprint the figures of question q672 of chain 920 from q672.csv (Stata; not run here).
* Which American grid's prices were pulled apart the most by crowded lines in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q672.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = share_DLAP_PGAE-APND; expected 6.405308333333333
quietly summarize value if role == "share_DLAP_PGAE-APND"
scalar f1 = r(mean)
display "share_DLAP_PGAE-APND = " %20.6f f1
* f2 = share_DLAP_SCE-APND; expected -9.087208333333333
quietly summarize value if role == "share_DLAP_SCE-APND"
scalar f2 = r(mean)
display "share_DLAP_SCE-APND = " %20.6f f2
* f3 = share_DLAP_SDGE-APND; expected 5.178058333333333
quietly summarize value if role == "share_DLAP_SDGE-APND"
scalar f3 = r(mean)
display "share_DLAP_SDGE-APND = " %20.6f f3
* f4 = share_DLAP_VEA-APND; expected -13.289516666666666
quietly summarize value if role == "share_DLAP_VEA-APND"
scalar f4 = r(mean)
display "share_DLAP_VEA-APND = " %20.6f f4
* f5 = share_TH_NP15_GEN-APND; expected 2.5116
quietly summarize value if role == "share_TH_NP15_GEN-APND"
scalar f5 = r(mean)
display "share_TH_NP15_GEN-APND = " %20.6f f5
* f6 = share_TH_SP15_GEN-APND; expected -17.69465
quietly summarize value if role == "share_TH_SP15_GEN-APND"
scalar f6 = r(mean)
display "share_TH_SP15_GEN-APND = " %20.6f f6
* f7 = share_TH_ZP26_GEN-APND; expected -13.905183333333333
quietly summarize value if role == "share_TH_ZP26_GEN-APND"
scalar f7 = r(mean)
display "share_TH_ZP26_GEN-APND = " %20.6f f7
* f8 = share_SPPNORTH_HUB; expected 4.209583333333334
quietly summarize value if role == "share_SPPNORTH_HUB"
scalar f8 = r(mean)
display "share_SPPNORTH_HUB = " %20.6f f8
* f9 = share_SPPSOUTH_HUB; expected -22.059725
quietly summarize value if role == "share_SPPSOUTH_HUB"
scalar f9 = r(mean)
display "share_SPPSOUTH_HUB = " %20.6f f9
