* Reprint the figures of question q466 of chain 920 from q466.csv (Stata; not run here).
* What does California pay to keep power in reserve now, against three years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q466.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nr_2023; expected 3.9459895152505444
quietly summarize value if role == "nr_2023"
scalar f1 = r(mean)
display "nr_2023 = " %20.6f f1
* f2 = nr_hours_2023; expected 3672.0
quietly summarize value if role == "nr_2023"
scalar f2 = r(N)
display "nr_hours_2023 = " %20.6f f2
* f3 = nr_2024; expected 2.347704994553377
quietly summarize value if role == "nr_2024"
scalar f3 = r(mean)
display "nr_2024 = " %20.6f f3
* f4 = nr_hours_2024; expected 3672.0
quietly summarize value if role == "nr_2024"
scalar f4 = r(N)
display "nr_hours_2024 = " %20.6f f4
* f5 = nr_2025; expected 0.7974915332244009
quietly summarize value if role == "nr_2025"
scalar f5 = r(mean)
display "nr_2025 = " %20.6f f5
* f6 = nr_hours_2025; expected 3672.0
quietly summarize value if role == "nr_2025"
scalar f6 = r(N)
display "nr_hours_2025 = " %20.6f f6
* f7 = nr_2026; expected 1.9902497739651417
quietly summarize value if role == "nr_2026"
scalar f7 = r(mean)
display "nr_2026 = " %20.6f f7
* f8 = nr_hours_2026; expected 3672.0
quietly summarize value if role == "nr_2026"
scalar f8 = r(N)
display "nr_hours_2026 = " %20.6f f8
* f9 = rd_2023; expected 5.521078265250544
quietly summarize value if role == "rd_2023"
scalar f9 = r(mean)
display "rd_2023 = " %20.6f f9
* f10 = rd_hours_2023; expected 3672.0
quietly summarize value if role == "rd_2023"
scalar f10 = r(N)
display "rd_hours_2023 = " %20.6f f10
* f11 = rd_2024; expected 5.33237315087146
quietly summarize value if role == "rd_2024"
scalar f11 = r(mean)
display "rd_2024 = " %20.6f f11
* f12 = rd_hours_2024; expected 3672.0
quietly summarize value if role == "rd_2024"
scalar f12 = r(N)
display "rd_hours_2024 = " %20.6f f12
* f13 = rd_2025; expected 3.7751236383442266
quietly summarize value if role == "rd_2025"
scalar f13 = r(mean)
display "rd_2025 = " %20.6f f13
* f14 = rd_hours_2025; expected 3672.0
quietly summarize value if role == "rd_2025"
scalar f14 = r(N)
display "rd_hours_2025 = " %20.6f f14
* f15 = rd_2026; expected 3.071627216775599
quietly summarize value if role == "rd_2026"
scalar f15 = r(mean)
display "rd_2026 = " %20.6f f15
* f16 = rd_hours_2026; expected 3672.0
quietly summarize value if role == "rd_2026"
scalar f16 = r(N)
display "rd_hours_2026 = " %20.6f f16
* f17 = ru_2023; expected 5.747463828976035
quietly summarize value if role == "ru_2023"
scalar f17 = r(mean)
display "ru_2023 = " %20.6f f17
* f18 = ru_hours_2023; expected 3672.0
quietly summarize value if role == "ru_2023"
scalar f18 = r(N)
display "ru_hours_2023 = " %20.6f f18
* f19 = ru_2024; expected 3.2695867347494554
quietly summarize value if role == "ru_2024"
scalar f19 = r(mean)
display "ru_2024 = " %20.6f f19
* f20 = ru_hours_2024; expected 3672.0
quietly summarize value if role == "ru_2024"
scalar f20 = r(N)
display "ru_hours_2024 = " %20.6f f20
* f21 = ru_2025; expected 1.7943293464052288
quietly summarize value if role == "ru_2025"
scalar f21 = r(mean)
display "ru_2025 = " %20.6f f21
* f22 = ru_hours_2025; expected 3672.0
quietly summarize value if role == "ru_2025"
scalar f22 = r(N)
display "ru_hours_2025 = " %20.6f f22
* f23 = ru_2026; expected 4.181851887254902
quietly summarize value if role == "ru_2026"
scalar f23 = r(mean)
display "ru_2026 = " %20.6f f23
* f24 = ru_hours_2026; expected 3672.0
quietly summarize value if role == "ru_2026"
scalar f24 = r(N)
display "ru_hours_2026 = " %20.6f f24
* f25 = sr_2023; expected 4.252199128540305
quietly summarize value if role == "sr_2023"
scalar f25 = r(mean)
display "sr_2023 = " %20.6f f25
* f26 = sr_hours_2023; expected 3672.0
quietly summarize value if role == "sr_2023"
scalar f26 = r(N)
display "sr_hours_2023 = " %20.6f f26
* f27 = sr_2024; expected 2.4017331944444447
quietly summarize value if role == "sr_2024"
scalar f27 = r(mean)
display "sr_2024 = " %20.6f f27
* f28 = sr_hours_2024; expected 3672.0
quietly summarize value if role == "sr_2024"
scalar f28 = r(N)
display "sr_hours_2024 = " %20.6f f28
* f29 = sr_2025; expected 0.8160655964052288
quietly summarize value if role == "sr_2025"
scalar f29 = r(mean)
display "sr_2025 = " %20.6f f29
* f30 = sr_hours_2025; expected 3672.0
quietly summarize value if role == "sr_2025"
scalar f30 = r(N)
display "sr_hours_2025 = " %20.6f f30
* f31 = sr_2026; expected 2.0342157080610024
quietly summarize value if role == "sr_2026"
scalar f31 = r(mean)
display "sr_2026 = " %20.6f f31
* f32 = sr_hours_2026; expected 3672.0
quietly summarize value if role == "sr_2026"
scalar f32 = r(N)
display "sr_hours_2026 = " %20.6f f32
* f33 = ru_2026_on_2023; expected -27.24004862506566
scalar f33 = (f23/f17-1)*100
display "ru_2026_on_2023 = " %20.6f f33
* f34 = sr_2026_on_2023; expected -52.160854970136164
scalar f34 = (f31/f25-1)*100
display "sr_2026_on_2023 = " %20.6f f34
