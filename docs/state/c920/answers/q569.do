* Reprint the figures of question q569 of chain 920 from q569.csv (Stata; not run here).
* How much of Kazakhstan's electricity comes from coal, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q569.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = output_mwh_2025; expected 123782240.2
quietly summarize value if role == "out2025"
scalar f1 = r(sum)
display "output_mwh_2025 = " %20.6f f1
* f2 = classes_mwh_2025; expected 123782240.2
quietly summarize value if role == "cl2025"
scalar f2 = r(sum)
display "classes_mwh_2025 = " %20.6f f2
* f3 = wind_solar_mwh_2025; expected 7520186.7
quietly summarize value if role == "ws2025"
scalar f3 = r(sum)
display "wind_solar_mwh_2025 = " %20.6f f3
* f4 = hydro_mwh_2025; expected 10402519.8
quietly summarize value if role == "hy2025"
scalar f4 = r(sum)
display "hydro_mwh_2025 = " %20.6f f4
* f5 = output_mwh_2022; expected 113552093.4
quietly summarize value if role == "out2022"
scalar f5 = r(sum)
display "output_mwh_2022 = " %20.6f f5
* f6 = classes_mwh_2022; expected 113552093.4
quietly summarize value if role == "cl2022"
scalar f6 = r(sum)
display "classes_mwh_2022 = " %20.6f f6
* f7 = wind_solar_mwh_2022; expected 4218288.0
quietly summarize value if role == "ws2022"
scalar f7 = r(sum)
display "wind_solar_mwh_2022 = " %20.6f f7
* f8 = hydro_mwh_2022; expected 9201246.0
quietly summarize value if role == "hy2022"
scalar f8 = r(sum)
display "hydro_mwh_2022 = " %20.6f f8
* f9 = output_change_pct; expected 9.009210216814889
scalar f9 = (f1/f5-1)*100
display "output_change_pct = " %20.6f f9
* f10 = wind_solar_ratio; expected 1.782758005143319
scalar f10 = f3/f7
display "wind_solar_ratio = " %20.6f f10
