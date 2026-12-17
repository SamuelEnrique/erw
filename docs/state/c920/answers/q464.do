* Reprint the figures of question q464 of chain 920 from q464.csv (Stata; not run here).
* How much power plant capacity was out of service in the coldest hour of last winter, against a summer peak?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q464.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_winter; expected 11975.579096759258
quietly summarize value if role == "winter"
scalar f1 = r(mean)
display "mean_winter = " %20.6f f1
* f2 = max_winter; expected 21590.745
quietly summarize value if role == "winter"
scalar f2 = r(max)
display "max_winter = " %20.6f f2
* f3 = hours_winter; expected 2160.0
quietly summarize value if role == "winter"
scalar f3 = r(N)
display "hours_winter = " %20.6f f3
* f4 = max_winter_hour; expected 2025-12-01T15:00:00Z
quietly summarize value if role == "winter"
levelsof label if role == "winter" & value == r(max), local(f4) clean
display "max_winter_hour = `f4'"
* f5 = mean_summer; expected 10017.797322463768
quietly summarize value if role == "summer"
scalar f5 = r(mean)
display "mean_summer = " %20.6f f5
* f6 = max_summer; expected 17535.337
quietly summarize value if role == "summer"
scalar f6 = r(max)
display "max_summer = " %20.6f f6
* f7 = hours_summer; expected 2208.0
quietly summarize value if role == "summer"
scalar f7 = r(N)
display "hours_summer = " %20.6f f7
* f8 = max_summer_hour; expected 2026-06-01T03:00:00Z
quietly summarize value if role == "summer"
levelsof label if role == "summer" & value == r(max), local(f8) clean
display "max_summer_hour = `f8'"
* f9 = mean_feb2021; expected 18305.27050595238
quietly summarize value if role == "feb2021"
scalar f9 = r(mean)
display "mean_feb2021 = " %20.6f f9
* f10 = max_feb2021; expected 26192.88
quietly summarize value if role == "feb2021"
scalar f10 = r(max)
display "max_feb2021 = " %20.6f f10
* f11 = hours_feb2021; expected 672.0
quietly summarize value if role == "feb2021"
scalar f11 = r(N)
display "hours_feb2021 = " %20.6f f11
* f12 = max_feb2021_hour; expected 2021-02-18T06:00:00Z
quietly summarize value if role == "feb2021"
levelsof label if role == "feb2021" & value == r(max), local(f12) clean
display "max_feb2021_hour = `f12'"
* f13 = mean_winter_before; expected 14781.274958796295
quietly summarize value if role == "winter_before"
scalar f13 = r(mean)
display "mean_winter_before = " %20.6f f13
* f14 = max_winter_before; expected 22650.737
quietly summarize value if role == "winter_before"
scalar f14 = r(max)
display "max_winter_before = " %20.6f f14
* f15 = hours_winter_before; expected 2160.0
quietly summarize value if role == "winter_before"
scalar f15 = r(N)
display "hours_winter_before = " %20.6f f15
* f16 = max_winter_before_hour; expected 2024-12-04T07:00:00Z
quietly summarize value if role == "winter_before"
levelsof label if role == "winter_before" & value == r(max), local(f16) clean
display "max_winter_before_hour = `f16'"
* f17 = coldest_temp; expected 4.578
quietly summarize value if role == "coldest"
assert r(N) == 1
scalar f17 = r(mean)
display "coldest_temp = " %20.6f f17
* f18 = coldest_mean; expected 12587.510958333332
quietly summarize value if role == "coldest_day"
scalar f18 = r(mean)
display "coldest_mean = " %20.6f f18
* f19 = coldest_hours; expected 24.0
quietly summarize value if role == "coldest_day"
scalar f19 = r(N)
display "coldest_hours = " %20.6f f19
* f20 = winter_on_summer; expected 19.543036370933443
scalar f20 = (f1/f5-1)*100
display "winter_on_summer = " %20.6f f20
