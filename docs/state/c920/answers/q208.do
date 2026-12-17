* Reprint the figures of question q208 of chain 920 from q208.csv (Stata; not run here).
* How many dollars did American homes spend on natural gas this year?
* The csv's first 15 lines are its provenance comment; its header is line 16.
import delimited using "q208.csv", clear varnames(16) rowrange(17) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gas_mmcf_2001; expected 3319712.0
quietly summarize value if role == "gv2001"
scalar f1 = r(sum)
display "gas_mmcf_2001 = " %20.6f f1
* f2 = gas_mmcf_2002; expected 3143837.0
quietly summarize value if role == "gv2002"
scalar f2 = r(sum)
display "gas_mmcf_2002 = " %20.6f f2
* f3 = gas_mmcf_2003; expected 3451061.0
quietly summarize value if role == "gv2003"
scalar f3 = r(sum)
display "gas_mmcf_2003 = " %20.6f f3
* f4 = gas_mmcf_2004; expected 3274842.0
quietly summarize value if role == "gv2004"
scalar f4 = r(sum)
display "gas_mmcf_2004 = " %20.6f f4
* f5 = gas_mmcf_2005; expected 3235480.0
quietly summarize value if role == "gv2005"
scalar f5 = r(sum)
display "gas_mmcf_2005 = " %20.6f f5
* f6 = gas_mmcf_2006; expected 2857654.0
quietly summarize value if role == "gv2006"
scalar f6 = r(sum)
display "gas_mmcf_2006 = " %20.6f f6
* f7 = gas_mmcf_2007; expected 3197284.0
quietly summarize value if role == "gv2007"
scalar f7 = r(sum)
display "gas_mmcf_2007 = " %20.6f f7
* f8 = gas_mmcf_2008; expected 3239594.0
quietly summarize value if role == "gv2008"
scalar f8 = r(sum)
display "gas_mmcf_2008 = " %20.6f f8
* f9 = gas_mmcf_2009; expected 3155945.0
quietly summarize value if role == "gv2009"
scalar f9 = r(sum)
display "gas_mmcf_2009 = " %20.6f f9
* f10 = gas_mmcf_2010; expected 3062656.0
quietly summarize value if role == "gv2010"
scalar f10 = r(sum)
display "gas_mmcf_2010 = " %20.6f f10
* f11 = gas_mmcf_2011; expected 3125508.0
quietly summarize value if role == "gv2011"
scalar f11 = r(sum)
display "gas_mmcf_2011 = " %20.6f f11
* f12 = gas_mmcf_2012; expected 2532721.0
quietly summarize value if role == "gv2012"
scalar f12 = r(sum)
display "gas_mmcf_2012 = " %20.6f f12
* f13 = gas_mmcf_2013; expected 3083445.0
quietly summarize value if role == "gv2013"
scalar f13 = r(sum)
display "gas_mmcf_2013 = " %20.6f f13
* f14 = gas_mmcf_2014; expected 3388024.0
quietly summarize value if role == "gv2014"
scalar f14 = r(sum)
display "gas_mmcf_2014 = " %20.6f f14
* f15 = gas_mmcf_2015; expected 3202480.0
quietly summarize value if role == "gv2015"
scalar f15 = r(sum)
display "gas_mmcf_2015 = " %20.6f f15
* f16 = gas_mmcf_2016; expected 2775055.0
quietly summarize value if role == "gv2016"
scalar f16 = r(sum)
display "gas_mmcf_2016 = " %20.6f f16
* f17 = gas_mmcf_2017; expected 2700274.0
quietly summarize value if role == "gv2017"
scalar f17 = r(sum)
display "gas_mmcf_2017 = " %20.6f f17
* f18 = gas_mmcf_2018; expected 3165581.0
quietly summarize value if role == "gv2018"
scalar f18 = r(sum)
display "gas_mmcf_2018 = " %20.6f f18
* f19 = gas_mmcf_2019; expected 3233400.0
quietly summarize value if role == "gv2019"
scalar f19 = r(sum)
display "gas_mmcf_2019 = " %20.6f f19
* f20 = gas_mmcf_2020; expected 2957804.0
quietly summarize value if role == "gv2020"
scalar f20 = r(sum)
display "gas_mmcf_2020 = " %20.6f f20
* f21 = gas_mmcf_2021; expected 3147747.0
quietly summarize value if role == "gv2021"
scalar f21 = r(sum)
display "gas_mmcf_2021 = " %20.6f f21
* f22 = gas_mmcf_2022; expected 3157305.0
quietly summarize value if role == "gv2022"
scalar f22 = r(sum)
display "gas_mmcf_2022 = " %20.6f f22
* f23 = gas_mmcf_2023; expected 2917569.0
quietly summarize value if role == "gv2023"
scalar f23 = r(sum)
display "gas_mmcf_2023 = " %20.6f f23
* f24 = gas_mmcf_2024; expected 2807868.0
quietly summarize value if role == "gv2024"
scalar f24 = r(sum)
display "gas_mmcf_2024 = " %20.6f f24
* f25 = gas_mmcf_2025; expected 3115009.0
quietly summarize value if role == "gv2025"
scalar f25 = r(sum)
display "gas_mmcf_2025 = " %20.6f f25
* f26 = gas_mmcf_2026; expected 2886921.0
quietly summarize value if role == "gv2026"
scalar f26 = r(sum)
display "gas_mmcf_2026 = " %20.6f f26
* f27 = elec_mwh_2001; expected 704047700.38
quietly summarize value if role == "ev2001"
scalar f27 = r(sum)
display "elec_mwh_2001 = " %20.6f f27
* f28 = elec_mwh_2002; expected 722394342.31
quietly summarize value if role == "ev2002"
scalar f28 = r(sum)
display "elec_mwh_2002 = " %20.6f f28
* f29 = elec_mwh_2003; expected 737983734.81
quietly summarize value if role == "ev2003"
scalar f29 = r(sum)
display "elec_mwh_2003 = " %20.6f f29
* f30 = elec_mwh_2004; expected 756148203.03
quietly summarize value if role == "ev2004"
scalar f30 = r(sum)
display "elec_mwh_2004 = " %20.6f f30
* f31 = elec_mwh_2005; expected 771257020.47
quietly summarize value if role == "ev2005"
scalar f31 = r(sum)
display "elec_mwh_2005 = " %20.6f f31
* f32 = elec_mwh_2006; expected 779412783.22
quietly summarize value if role == "ev2006"
scalar f32 = r(sum)
display "elec_mwh_2006 = " %20.6f f32
* f33 = elec_mwh_2007; expected 795560769.9
quietly summarize value if role == "ev2007"
scalar f33 = r(sum)
display "elec_mwh_2007 = " %20.6f f33
* f34 = elec_mwh_2008; expected 808051120.0
quietly summarize value if role == "ev2008"
scalar f34 = r(sum)
display "elec_mwh_2008 = " %20.6f f34
* f35 = elec_mwh_2009; expected 795778860.8
quietly summarize value if role == "ev2009"
scalar f35 = r(sum)
display "elec_mwh_2009 = " %20.6f f35
* f36 = elec_mwh_2010; expected 847204183.62
quietly summarize value if role == "ev2010"
scalar f36 = r(sum)
display "elec_mwh_2010 = " %20.6f f36
* f37 = elec_mwh_2011; expected 842196222.09
quietly summarize value if role == "ev2011"
scalar f37 = r(sum)
display "elec_mwh_2011 = " %20.6f f37
* f38 = elec_mwh_2012; expected 799730055.83
quietly summarize value if role == "ev2012"
scalar f38 = r(sum)
display "elec_mwh_2012 = " %20.6f f38
* f39 = elec_mwh_2013; expected 809564752.07
quietly summarize value if role == "ev2013"
scalar f39 = r(sum)
display "elec_mwh_2013 = " %20.6f f39
* f40 = elec_mwh_2014; expected 832313093.85
quietly summarize value if role == "ev2014"
scalar f40 = r(sum)
display "elec_mwh_2014 = " %20.6f f40
* f41 = elec_mwh_2015; expected 830467454.39
quietly summarize value if role == "ev2015"
scalar f41 = r(sum)
display "elec_mwh_2015 = " %20.6f f41
* f42 = elec_mwh_2016; expected 809220785.19
quietly summarize value if role == "ev2016"
scalar f42 = r(sum)
display "elec_mwh_2016 = " %20.6f f42
* f43 = elec_mwh_2017; expected 794725568.15
quietly summarize value if role == "ev2017"
scalar f43 = r(sum)
display "elec_mwh_2017 = " %20.6f f43
* f44 = elec_mwh_2018; expected 852667659.05
quietly summarize value if role == "ev2018"
scalar f44 = r(sum)
display "elec_mwh_2018 = " %20.6f f44
* f45 = elec_mwh_2019; expected 827110919.6700001
quietly summarize value if role == "ev2019"
scalar f45 = r(sum)
display "elec_mwh_2019 = " %20.6f f45
* f46 = elec_mwh_2020; expected 842906374.19
quietly summarize value if role == "ev2020"
scalar f46 = r(sum)
display "elec_mwh_2020 = " %20.6f f46
* f47 = elec_mwh_2021; expected 859305120.38
quietly summarize value if role == "ev2021"
scalar f47 = r(sum)
display "elec_mwh_2021 = " %20.6f f47
* f48 = elec_mwh_2022; expected 885374405.76
quietly summarize value if role == "ev2022"
scalar f48 = r(sum)
display "elec_mwh_2022 = " %20.6f f48
* f49 = elec_mwh_2023; expected 831620663.7
quietly summarize value if role == "ev2023"
scalar f49 = r(sum)
display "elec_mwh_2023 = " %20.6f f49
* f50 = elec_mwh_2024; expected 866066213.19
quietly summarize value if role == "ev2024"
scalar f50 = r(sum)
display "elec_mwh_2024 = " %20.6f f50
* f51 = elec_mwh_2025; expected 897378698.75
quietly summarize value if role == "ev2025"
scalar f51 = r(sum)
display "elec_mwh_2025 = " %20.6f f51
* f52 = elec_mwh_2026; expected 892348586.11
quietly summarize value if role == "ev2026"
scalar f52 = r(sum)
display "elec_mwh_2026 = " %20.6f f52
