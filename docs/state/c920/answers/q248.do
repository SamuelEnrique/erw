* Reprint the figures of question q248 of chain 920 from q248.csv (Stata; not run here).
* Did Americans buy more gasoline in 2026 than in 2019, before the pandemic?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q248.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = kbd_2017; expected 9293.142857142857
quietly summarize value if role == "g2017"
scalar f1 = r(mean)
display "kbd_2017 = " %20.6f f1
* f2 = kbd_2018; expected 9315.285714285714
quietly summarize value if role == "g2018"
scalar f2 = r(mean)
display "kbd_2018 = " %20.6f f2
* f3 = kbd_2019; expected 9311.142857142857
quietly summarize value if role == "g2019"
scalar f3 = r(mean)
display "kbd_2019 = " %20.6f f3
* f4 = kbd_2020; expected 7909.857142857143
quietly summarize value if role == "g2020"
scalar f4 = r(mean)
display "kbd_2020 = " %20.6f f4
* f5 = kbd_2021; expected 8668.42857142857
quietly summarize value if role == "g2021"
scalar f5 = r(mean)
display "kbd_2021 = " %20.6f f5
* f6 = kbd_2022; expected 8788.857142857143
quietly summarize value if role == "g2022"
scalar f6 = r(mean)
display "kbd_2022 = " %20.6f f6
* f7 = kbd_2023; expected 8918.857142857143
quietly summarize value if role == "g2023"
scalar f7 = r(mean)
display "kbd_2023 = " %20.6f f7
* f8 = kbd_2024; expected 8951.857142857143
quietly summarize value if role == "g2024"
scalar f8 = r(mean)
display "kbd_2024 = " %20.6f f8
* f9 = kbd_2025; expected 8919.285714285714
quietly summarize value if role == "g2025"
scalar f9 = r(mean)
display "kbd_2025 = " %20.6f f9
* f10 = kbd_2026; expected 8766.42857142857
quietly summarize value if role == "g2026"
scalar f10 = r(mean)
display "kbd_2026 = " %20.6f f10
* f11 = pct_26_19; expected -5.850133480622299
scalar f11 = (f10/f3-1)*100
display "pct_26_19 = " %20.6f f11
* f12 = pct_26_25; expected -1.7137823336269786
scalar f12 = (f10/f9-1)*100
display "pct_26_25 = " %20.6f f12
