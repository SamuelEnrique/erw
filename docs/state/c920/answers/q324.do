* Reprint the figures of question q324 of chain 920 from q324.csv (Stata; not run here).
* Did Americans burn more oil in 2026 than in any year before?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q324.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = peak; expected 20802.16112328767
quietly summarize value if role == "yr"
scalar f1 = r(max)
display "peak = " %20.6f f1
* f2 = peak_year; expected 2005
quietly summarize value if role == "yr"
levelsof label if role == "yr" & value == r(max), local(f2) clean
display "peak_year = `f2'"
* f3 = low; expected 15230.545205479451
quietly summarize value if role == "yr"
scalar f3 = r(min)
display "low = " %20.6f f3
* f4 = low_year; expected 1983
quietly summarize value if role == "yr"
levelsof label if role == "yr" & value == r(min), local(f4) clean
display "low_year = `f4'"
* f5 = last; expected 20736.13403835617
quietly summarize value if role == "last"
assert r(N) == 1
scalar f5 = r(mean)
display "last = " %20.6f f5
* f6 = last_vs_peak; expected -0.3174049299021431
scalar f6 = (f5/f1-1)*100
display "last_vs_peak = " %20.6f f6
* f7 = ytd_kbbl_2017; expected 4206775.0
quietly summarize value if role == "ytd2017"
scalar f7 = r(sum)
display "ytd_kbbl_2017 = " %20.6f f7
* f8 = ytd_kbd_2017; expected 19843.278301886792
scalar f8 = f7*0.0047169811320754715
display "ytd_kbd_2017 = " %20.6f f8
* f9 = ytd_kbbl_2018; expected 4324430.0
quietly summarize value if role == "ytd2018"
scalar f9 = r(sum)
display "ytd_kbbl_2018 = " %20.6f f9
* f10 = ytd_kbd_2018; expected 20398.25471698113
scalar f10 = f9*0.0047169811320754715
display "ytd_kbd_2018 = " %20.6f f10
* f11 = ytd_kbbl_2019; expected 4336844.0
quietly summarize value if role == "ytd2019"
scalar f11 = r(sum)
display "ytd_kbbl_2019 = " %20.6f f11
* f12 = ytd_kbd_2019; expected 20456.811320754718
scalar f12 = f11*0.0047169811320754715
display "ytd_kbd_2019 = " %20.6f f12
* f13 = ytd_kbbl_2020; expected 3806152.0
quietly summarize value if role == "ytd2020"
scalar f13 = r(sum)
display "ytd_kbbl_2020 = " %20.6f f13
* f14 = ytd_kbd_2020; expected 17869.258215962444
scalar f14 = f13*0.004694835680751174
display "ytd_kbd_2020 = " %20.6f f14
* f15 = ytd_kbbl_2021; expected 4128672.0
quietly summarize value if role == "ytd2021"
scalar f15 = r(sum)
display "ytd_kbbl_2021 = " %20.6f f15
* f16 = ytd_kbd_2021; expected 19474.867924528302
scalar f16 = f15*0.0047169811320754715
display "ytd_kbd_2021 = " %20.6f f16
* f17 = ytd_kbbl_2022; expected 4245862.0
quietly summarize value if role == "ytd2022"
scalar f17 = r(sum)
display "ytd_kbbl_2022 = " %20.6f f17
* f18 = ytd_kbd_2022; expected 20027.650943396227
scalar f18 = f17*0.0047169811320754715
display "ytd_kbd_2022 = " %20.6f f18
* f19 = ytd_kbbl_2023; expected 4257913.0
quietly summarize value if role == "ytd2023"
scalar f19 = r(sum)
display "ytd_kbbl_2023 = " %20.6f f19
* f20 = ytd_kbd_2023; expected 20084.495283018867
scalar f20 = f19*0.0047169811320754715
display "ytd_kbd_2023 = " %20.6f f20
* f21 = ytd_kbbl_2024; expected 4319686.0
quietly summarize value if role == "ytd2024"
scalar f21 = r(sum)
display "ytd_kbbl_2024 = " %20.6f f21
* f22 = ytd_kbd_2024; expected 20280.215962441314
scalar f22 = f21*0.004694835680751174
display "ytd_kbd_2024 = " %20.6f f22
* f23 = ytd_kbbl_2025; expected 4373131.0
quietly summarize value if role == "ytd2025"
scalar f23 = r(sum)
display "ytd_kbbl_2025 = " %20.6f f23
* f24 = ytd_kbd_2025; expected 20627.976415094337
scalar f24 = f23*0.0047169811320754715
display "ytd_kbd_2025 = " %20.6f f24
* f25 = ytd_kbbl_2026; expected 4371350.0
quietly summarize value if role == "ytd2026"
scalar f25 = r(sum)
display "ytd_kbbl_2026 = " %20.6f f25
* f26 = ytd_kbd_2026; expected 20619.575471698114
scalar f26 = f25*0.0047169811320754715
display "ytd_kbd_2026 = " %20.6f f26
* f27 = ytd_2026_vs_2017; expected 3.9121417237670153
scalar f27 = (f26/f8-1)*100
display "ytd_2026_vs_2017 = " %20.6f f27
* f28 = ytd_2026_vs_2018; expected 1.084998485349531
scalar f28 = (f26/f10-1)*100
display "ytd_2026_vs_2018 = " %20.6f f28
* f29 = ytd_2026_vs_2019; expected 0.7956477106393578
scalar f29 = (f26/f12-1)*100
display "ytd_2026_vs_2019 = " %20.6f f29
* f30 = ytd_2026_vs_2020; expected 15.391334226055541
scalar f30 = (f26/f14-1)*100
display "ytd_2026_vs_2020 = " %20.6f f30
* f31 = ytd_2026_vs_2021; expected 5.87787065671479
scalar f31 = (f26/f16-1)*100
display "ytd_2026_vs_2021 = " %20.6f f31
* f32 = ytd_2026_vs_2022; expected 2.9555364729235256
scalar f32 = (f26/f18-1)*100
display "ytd_2026_vs_2022 = " %20.6f f32
* f33 = ytd_2026_vs_2023; expected 2.6641455567551597
scalar f33 = (f26/f20-1)*100
display "ytd_2026_vs_2023 = " %20.6f f33
* f34 = ytd_2026_vs_2024; expected 1.6733525416360973
scalar f34 = (f26/f22-1)*100
display "ytd_2026_vs_2024 = " %20.6f f34
* f35 = ytd_2026_vs_2025; expected -0.04072596956276042
scalar f35 = (f26/f24-1)*100
display "ytd_2026_vs_2025 = " %20.6f f35
