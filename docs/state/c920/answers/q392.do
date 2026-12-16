* Reprint the figures of question q392 of chain 920 from q392.csv (Stata; not run here).
* How many people work in data centres and hosting in each state, and where are the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q392.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jobs_states_2023; expected 629527.0
quietly summarize value if role == "all2023"
scalar f1 = r(sum)
display "jobs_states_2023 = " %20.6f f1
* f2 = jobs_states_2012; expected 433438.0
quietly summarize value if role == "all2012"
scalar f2 = r(sum)
display "jobs_states_2012 = " %20.6f f2
* f3 = top_state; expected CA
quietly summarize value if role == "all2023"
levelsof label if role == "all2023" & value == r(max), local(f3) clean
display "top_state = `f3'"
* f4 = jobs_AK_newest; expected 1074.0
quietly summarize value if role == "s_AK"
assert r(N) == 1
scalar f4 = r(mean)
display "jobs_AK_newest = " %20.6f f4
* f5 = jobs_AL_newest; expected 3588.0
quietly summarize value if role == "s_AL"
assert r(N) == 1
scalar f5 = r(mean)
display "jobs_AL_newest = " %20.6f f5
* f6 = jobs_AR_newest; expected 6131.0
quietly summarize value if role == "s_AR"
assert r(N) == 1
scalar f6 = r(mean)
display "jobs_AR_newest = " %20.6f f6
* f7 = jobs_AZ_newest; expected 14607.0
quietly summarize value if role == "s_AZ"
assert r(N) == 1
scalar f7 = r(mean)
display "jobs_AZ_newest = " %20.6f f7
* f8 = jobs_CA_newest; expected 123859.0
quietly summarize value if role == "s_CA"
assert r(N) == 1
scalar f8 = r(mean)
display "jobs_CA_newest = " %20.6f f8
* f9 = jobs_CO_newest; expected 17689.0
quietly summarize value if role == "s_CO"
assert r(N) == 1
scalar f9 = r(mean)
display "jobs_CO_newest = " %20.6f f9
* f10 = jobs_CT_newest; expected 4962.0
quietly summarize value if role == "s_CT"
assert r(N) == 1
scalar f10 = r(mean)
display "jobs_CT_newest = " %20.6f f10
* f11 = jobs_DC_newest; expected 3494.0
quietly summarize value if role == "s_DC"
assert r(N) == 1
scalar f11 = r(mean)
display "jobs_DC_newest = " %20.6f f11
* f12 = jobs_DE_newest; expected 1743.0
quietly summarize value if role == "s_DE"
assert r(N) == 1
scalar f12 = r(mean)
display "jobs_DE_newest = " %20.6f f12
* f13 = jobs_FL_newest; expected 30385.0
quietly summarize value if role == "s_FL"
assert r(N) == 1
scalar f13 = r(mean)
display "jobs_FL_newest = " %20.6f f13
* f14 = jobs_GA_newest; expected 26230.0
quietly summarize value if role == "s_GA"
assert r(N) == 1
scalar f14 = r(mean)
display "jobs_GA_newest = " %20.6f f14
* f15 = jobs_HI_newest; expected 528.0
quietly summarize value if role == "s_HI"
assert r(N) == 1
scalar f15 = r(mean)
display "jobs_HI_newest = " %20.6f f15
* f16 = jobs_IA_newest; expected 3900.0
quietly summarize value if role == "s_IA"
assert r(N) == 1
scalar f16 = r(mean)
display "jobs_IA_newest = " %20.6f f16
* f17 = jobs_ID_newest; expected 2002.0
quietly summarize value if role == "s_ID"
assert r(N) == 1
scalar f17 = r(mean)
display "jobs_ID_newest = " %20.6f f17
* f18 = jobs_IL_newest; expected 21934.0
quietly summarize value if role == "s_IL"
assert r(N) == 1
scalar f18 = r(mean)
display "jobs_IL_newest = " %20.6f f18
* f19 = jobs_IN_newest; expected 4977.0
quietly summarize value if role == "s_IN"
assert r(N) == 1
scalar f19 = r(mean)
display "jobs_IN_newest = " %20.6f f19
* f20 = jobs_KS_newest; expected 3679.0
quietly summarize value if role == "s_KS"
assert r(N) == 1
scalar f20 = r(mean)
display "jobs_KS_newest = " %20.6f f20
* f21 = jobs_KY_newest; expected 6971.0
quietly summarize value if role == "s_KY"
assert r(N) == 1
scalar f21 = r(mean)
display "jobs_KY_newest = " %20.6f f21
* f22 = jobs_LA_newest; expected 2884.0
quietly summarize value if role == "s_LA"
assert r(N) == 1
scalar f22 = r(mean)
display "jobs_LA_newest = " %20.6f f22
* f23 = jobs_MA_newest; expected 27905.0
quietly summarize value if role == "s_MA"
assert r(N) == 1
scalar f23 = r(mean)
display "jobs_MA_newest = " %20.6f f23
* f24 = jobs_MD_newest; expected 13631.0
quietly summarize value if role == "s_MD"
assert r(N) == 1
scalar f24 = r(mean)
display "jobs_MD_newest = " %20.6f f24
* f25 = jobs_ME_newest; expected 1840.0
quietly summarize value if role == "s_ME"
assert r(N) == 1
scalar f25 = r(mean)
display "jobs_ME_newest = " %20.6f f25
* f26 = jobs_MI_newest; expected 10198.0
quietly summarize value if role == "s_MI"
assert r(N) == 1
scalar f26 = r(mean)
display "jobs_MI_newest = " %20.6f f26
* f27 = jobs_MN_newest; expected 15633.0
quietly summarize value if role == "s_MN"
assert r(N) == 1
scalar f27 = r(mean)
display "jobs_MN_newest = " %20.6f f27
* f28 = jobs_MO_newest; expected 7389.0
quietly summarize value if role == "s_MO"
assert r(N) == 1
scalar f28 = r(mean)
display "jobs_MO_newest = " %20.6f f28
* f29 = jobs_MS_newest; expected 1621.0
quietly summarize value if role == "s_MS"
assert r(N) == 1
scalar f29 = r(mean)
display "jobs_MS_newest = " %20.6f f29
* f30 = jobs_MT_newest; expected 701.0
quietly summarize value if role == "s_MT"
assert r(N) == 1
scalar f30 = r(mean)
display "jobs_MT_newest = " %20.6f f30
* f31 = jobs_NC_newest; expected 17241.0
quietly summarize value if role == "s_NC"
assert r(N) == 1
scalar f31 = r(mean)
display "jobs_NC_newest = " %20.6f f31
* f32 = jobs_ND_newest; expected 234.0
quietly summarize value if role == "s_ND"
assert r(N) == 1
scalar f32 = r(mean)
display "jobs_ND_newest = " %20.6f f32
* f33 = jobs_NE_newest; expected 6313.0
quietly summarize value if role == "s_NE"
assert r(N) == 1
scalar f33 = r(mean)
display "jobs_NE_newest = " %20.6f f33
* f34 = jobs_NH_newest; expected 3418.0
quietly summarize value if role == "s_NH"
assert r(N) == 1
scalar f34 = r(mean)
display "jobs_NH_newest = " %20.6f f34
* f35 = jobs_NJ_newest; expected 18632.0
quietly summarize value if role == "s_NJ"
assert r(N) == 1
scalar f35 = r(mean)
display "jobs_NJ_newest = " %20.6f f35
* f36 = jobs_NM_newest; expected 943.0
quietly summarize value if role == "s_NM"
assert r(N) == 1
scalar f36 = r(mean)
display "jobs_NM_newest = " %20.6f f36
* f37 = jobs_NV_newest; expected 3419.0
quietly summarize value if role == "s_NV"
assert r(N) == 1
scalar f37 = r(mean)
display "jobs_NV_newest = " %20.6f f37
* f38 = jobs_NY_newest; expected 39730.0
quietly summarize value if role == "s_NY"
assert r(N) == 1
scalar f38 = r(mean)
display "jobs_NY_newest = " %20.6f f38
* f39 = jobs_OH_newest; expected 14692.0
quietly summarize value if role == "s_OH"
assert r(N) == 1
scalar f39 = r(mean)
display "jobs_OH_newest = " %20.6f f39
* f40 = jobs_OK_newest; expected 3296.0
quietly summarize value if role == "s_OK"
assert r(N) == 1
scalar f40 = r(mean)
display "jobs_OK_newest = " %20.6f f40
* f41 = jobs_OR_newest; expected 6706.0
quietly summarize value if role == "s_OR"
assert r(N) == 1
scalar f41 = r(mean)
display "jobs_OR_newest = " %20.6f f41
* f42 = jobs_PA_newest; expected 19443.0
quietly summarize value if role == "s_PA"
assert r(N) == 1
scalar f42 = r(mean)
display "jobs_PA_newest = " %20.6f f42
* f43 = jobs_RI_newest; expected 488.0
quietly summarize value if role == "s_RI"
assert r(N) == 1
scalar f43 = r(mean)
display "jobs_RI_newest = " %20.6f f43
* f44 = jobs_SC_newest; expected 3727.0
quietly summarize value if role == "s_SC"
assert r(N) == 1
scalar f44 = r(mean)
display "jobs_SC_newest = " %20.6f f44
* f45 = jobs_SD_newest; expected 425.0
quietly summarize value if role == "s_SD"
assert r(N) == 1
scalar f45 = r(mean)
display "jobs_SD_newest = " %20.6f f45
* f46 = jobs_TN_newest; expected 8802.0
quietly summarize value if role == "s_TN"
assert r(N) == 1
scalar f46 = r(mean)
display "jobs_TN_newest = " %20.6f f46
* f47 = jobs_TX_newest; expected 56290.0
quietly summarize value if role == "s_TX"
assert r(N) == 1
scalar f47 = r(mean)
display "jobs_TX_newest = " %20.6f f47
* f48 = jobs_UT_newest; expected 9239.0
quietly summarize value if role == "s_UT"
assert r(N) == 1
scalar f48 = r(mean)
display "jobs_UT_newest = " %20.6f f48
* f49 = jobs_VA_newest; expected 33404.0
quietly summarize value if role == "s_VA"
assert r(N) == 1
scalar f49 = r(mean)
display "jobs_VA_newest = " %20.6f f49
* f50 = jobs_VT_newest; expected 2294.0
quietly summarize value if role == "s_VT"
assert r(N) == 1
scalar f50 = r(mean)
display "jobs_VT_newest = " %20.6f f50
* f51 = jobs_WA_newest; expected 14485.0
quietly summarize value if role == "s_WA"
assert r(N) == 1
scalar f51 = r(mean)
display "jobs_WA_newest = " %20.6f f51
* f52 = jobs_WI_newest; expected 5998.0
quietly summarize value if role == "s_WI"
assert r(N) == 1
scalar f52 = r(mean)
display "jobs_WI_newest = " %20.6f f52
* f53 = jobs_WV_newest; expected 461.0
quietly summarize value if role == "s_WV"
assert r(N) == 1
scalar f53 = r(mean)
display "jobs_WV_newest = " %20.6f f53
* f54 = jobs_WY_newest; expected 292.0
quietly summarize value if role == "s_WY"
assert r(N) == 1
scalar f54 = r(mean)
display "jobs_WY_newest = " %20.6f f54
