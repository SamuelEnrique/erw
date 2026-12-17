* Reprint the figures of question q294 of chain 920 from q294.csv (Stata; not run here).
* Which state pumped the most natural gas in 2026, and how much of the country's?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q294.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mmcf_R3FM; expected 434618.0
quietly summarize value if role == "q_R3FM"
scalar f1 = r(sum)
display "mmcf_R3FM = " %20.6f f1
* f2 = mmcf_R98; expected 196822.0
quietly summarize value if role == "q_R98"
scalar f2 = r(sum)
display "mmcf_R98 = " %20.6f f2
* f3 = mmcf_SAK; expected 221785.0
quietly summarize value if role == "q_SAK"
scalar f3 = r(sum)
display "mmcf_SAK = " %20.6f f3
* f4 = mmcf_SAR; expected 182119.0
quietly summarize value if role == "q_SAR"
scalar f4 = r(sum)
display "mmcf_SAR = " %20.6f f4
* f5 = mmcf_SCA; expected 61199.0
quietly summarize value if role == "q_SCA"
scalar f5 = r(sum)
display "mmcf_SCA = " %20.6f f5
* f6 = mmcf_SCO; expected 1093844.0
quietly summarize value if role == "q_SCO"
scalar f6 = r(sum)
display "mmcf_SCO = " %20.6f f6
* f7 = mmcf_SKS; expected 68662.0
quietly summarize value if role == "q_SKS"
scalar f7 = r(sum)
display "mmcf_SKS = " %20.6f f7
* f8 = mmcf_SLA; expected 2416090.0
quietly summarize value if role == "q_SLA"
scalar f8 = r(sum)
display "mmcf_SLA = " %20.6f f8
* f9 = mmcf_SMT; expected 26307.0
quietly summarize value if role == "q_SMT"
scalar f9 = r(sum)
display "mmcf_SMT = " %20.6f f9
* f10 = mmcf_SND; expected 706764.0
quietly summarize value if role == "q_SND"
scalar f10 = r(sum)
display "mmcf_SND = " %20.6f f10
* f11 = mmcf_SNM; expected 2578158.0
quietly summarize value if role == "q_SNM"
scalar f11 = r(sum)
display "mmcf_SNM = " %20.6f f11
* f12 = mmcf_SOH; expected 1241771.0
quietly summarize value if role == "q_SOH"
scalar f12 = r(sum)
display "mmcf_SOH = " %20.6f f12
* f13 = mmcf_SOK; expected 1715161.0
quietly summarize value if role == "q_SOK"
scalar f13 = r(sum)
display "mmcf_SOK = " %20.6f f13
* f14 = mmcf_SPA; expected 4488743.0
quietly summarize value if role == "q_SPA"
scalar f14 = r(sum)
display "mmcf_SPA = " %20.6f f14
* f15 = mmcf_STX; expected 7640279.0
quietly summarize value if role == "q_STX"
scalar f15 = r(sum)
display "mmcf_STX = " %20.6f f15
* f16 = mmcf_SUT; expected 199768.0
quietly summarize value if role == "q_SUT"
scalar f16 = r(sum)
display "mmcf_SUT = " %20.6f f16
* f17 = mmcf_SWV; expected 2123920.0
quietly summarize value if role == "q_SWV"
scalar f17 = r(sum)
display "mmcf_SWV = " %20.6f f17
* f18 = mmcf_SWY; expected 531023.0
quietly summarize value if role == "q_SWY"
scalar f18 = r(sum)
display "mmcf_SWY = " %20.6f f18
* f19 = mmcf_NUS; expected 25927037.0
quietly summarize value if role == "q_NUS"
scalar f19 = r(sum)
display "mmcf_NUS = " %20.6f f19
* f20 = sh_R3FM; expected 0.016763118747429567
scalar f20 = f1/f19
display "sh_R3FM = " %20.6f f20
* f21 = sh_R98; expected 0.007591380380257104
scalar f21 = f2/f19
display "sh_R98 = " %20.6f f21
* f22 = sh_SAK; expected 0.008554197689462162
scalar f22 = f3/f19
display "sh_SAK = " %20.6f f22
* f23 = sh_SAR; expected 0.007024288969078881
scalar f23 = f4/f19
display "sh_SAR = " %20.6f f23
* f24 = sh_SCA; expected 0.002360431699156367
scalar f24 = f5/f19
display "sh_SCA = " %20.6f f24
* f25 = sh_SCO; expected 0.042189317660942124
scalar f25 = f6/f19
display "sh_SCO = " %20.6f f25
* f26 = sh_SKS; expected 0.0026482779347289085
scalar f26 = f7/f19
display "sh_SKS = " %20.6f f26
* f27 = sh_SLA; expected 0.09318804921673078
scalar f27 = f8/f19
display "sh_SLA = " %20.6f f27
* f28 = sh_SMT; expected 0.001014655087660036
scalar f28 = f9/f19
display "sh_SMT = " %20.6f f28
* f29 = sh_SND; expected 0.02725972890770357
scalar f29 = f10/f19
display "sh_SND = " %20.6f f29
* f30 = sh_SNM; expected 0.09943897561452934
scalar f30 = f11/f19
display "sh_SNM = " %20.6f f30
* f31 = sh_SOH; expected 0.04789482886146998
scalar f31 = f12/f19
display "sh_SOH = " %20.6f f31
* f32 = sh_SOK; expected 0.06615337494986412
scalar f32 = f13/f19
display "sh_SOK = " %20.6f f32
* f33 = sh_SPA; expected 0.17312981039831124
scalar f33 = f14/f19
display "sh_SPA = " %20.6f f33
* f34 = sh_STX; expected 0.29468384682754145
scalar f34 = f15/f19
display "sh_STX = " %20.6f f34
* f35 = sh_SUT; expected 0.007705006939281184
scalar f35 = f16/f19
display "sh_SUT = " %20.6f f35
* f36 = sh_SWV; expected 0.08191911786911864
scalar f36 = f17/f19
display "sh_SWV = " %20.6f f36
* f37 = sh_SWY; expected 0.020481437967632014
scalar f37 = f18/f19
display "sh_SWY = " %20.6f f37
