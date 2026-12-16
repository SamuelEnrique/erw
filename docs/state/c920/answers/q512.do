* Reprint the figures of question q512 of chain 920 from q512.csv (Stata; not run here).
* What does the power from the federal government's dams in the West sell for, against a home's price?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q512.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = energy_sold_boulder_canyon_project_fy2008; expected 3871372.0
quietly summarize value if role == "energy_sold_boulder_canyon_project_fy2008"
assert r(N) == 1
scalar f1 = r(mean)
display "energy_sold_boulder_canyon_project_fy2008 = " %20.6f f1
* f2 = energy_sold_boulder_canyon_project_fy2025; expected 2939453.0
quietly summarize value if role == "energy_sold_boulder_canyon_project_fy2025"
assert r(N) == 1
scalar f2 = r(mean)
display "energy_sold_boulder_canyon_project_fy2025 = " %20.6f f2
* f3 = power_rate_boulder_canyon_project_fy2008; expected 17.64
quietly summarize value if role == "power_rate_boulder_canyon_project_fy2008"
assert r(N) == 1
scalar f3 = r(mean)
display "power_rate_boulder_canyon_project_fy2008 = " %20.6f f3
* f4 = power_rate_boulder_canyon_project_fy2025; expected 24.39
quietly summarize value if role == "power_rate_boulder_canyon_project_fy2025"
assert r(N) == 1
scalar f4 = r(mean)
display "power_rate_boulder_canyon_project_fy2025 = " %20.6f f4
* f5 = energy_sold_central_arizona_project_fy2008; expected 4441233.0
quietly summarize value if role == "energy_sold_central_arizona_project_fy2008"
assert r(N) == 1
scalar f5 = r(mean)
display "energy_sold_central_arizona_project_fy2008 = " %20.6f f5
* f6 = energy_sold_central_valley_project_fy2008; expected 7006479.0
quietly summarize value if role == "energy_sold_central_valley_project_fy2008"
assert r(N) == 1
scalar f6 = r(mean)
display "energy_sold_central_valley_project_fy2008 = " %20.6f f6
* f7 = energy_sold_central_valley_project_fy2025; expected 6403372.0
quietly summarize value if role == "energy_sold_central_valley_project_fy2025"
assert r(N) == 1
scalar f7 = r(mean)
display "energy_sold_central_valley_project_fy2025 = " %20.6f f7
* f8 = power_rate_central_valley_project_fy2008; expected 28.5
quietly summarize value if role == "power_rate_central_valley_project_fy2008"
assert r(N) == 1
scalar f8 = r(mean)
display "power_rate_central_valley_project_fy2008 = " %20.6f f8
* f9 = power_rate_central_valley_project_fy2025; expected 18.24
quietly summarize value if role == "power_rate_central_valley_project_fy2025"
assert r(N) == 1
scalar f9 = r(mean)
display "power_rate_central_valley_project_fy2025 = " %20.6f f9
* f10 = energy_sold_falcon_amistad_project_fy2008; expected 200268.0
quietly summarize value if role == "energy_sold_falcon_amistad_project_fy2008"
assert r(N) == 1
scalar f10 = r(mean)
display "energy_sold_falcon_amistad_project_fy2008 = " %20.6f f10
* f11 = energy_sold_falcon_amistad_project_fy2025; expected 41849.0
quietly summarize value if role == "energy_sold_falcon_amistad_project_fy2025"
assert r(N) == 1
scalar f11 = r(mean)
display "energy_sold_falcon_amistad_project_fy2025 = " %20.6f f11
* f12 = energy_sold_loveland_area_projects_fy2008; expected 2657748.0
quietly summarize value if role == "energy_sold_loveland_area_projects_fy2008"
assert r(N) == 1
scalar f12 = r(mean)
display "energy_sold_loveland_area_projects_fy2008 = " %20.6f f12
* f13 = energy_sold_loveland_area_projects_fy2025; expected 2178058.0
quietly summarize value if role == "energy_sold_loveland_area_projects_fy2025"
assert r(N) == 1
scalar f13 = r(mean)
display "energy_sold_loveland_area_projects_fy2025 = " %20.6f f13
* f14 = power_rate_loveland_area_projects_fy2008; expected 32.42
quietly summarize value if role == "power_rate_loveland_area_projects_fy2008"
assert r(N) == 1
scalar f14 = r(mean)
display "power_rate_loveland_area_projects_fy2008 = " %20.6f f14
* f15 = power_rate_loveland_area_projects_fy2025; expected 39.84
quietly summarize value if role == "power_rate_loveland_area_projects_fy2025"
assert r(N) == 1
scalar f15 = r(mean)
display "power_rate_loveland_area_projects_fy2025 = " %20.6f f15
* f16 = energy_sold_olmsted_fy2025; expected 20850.0
quietly summarize value if role == "energy_sold_olmsted_fy2025"
assert r(N) == 1
scalar f16 = r(mean)
display "energy_sold_olmsted_fy2025 = " %20.6f f16
* f17 = energy_sold_parker_davis_project_fy2008; expected 1343545.0
quietly summarize value if role == "energy_sold_parker_davis_project_fy2008"
assert r(N) == 1
scalar f17 = r(mean)
display "energy_sold_parker_davis_project_fy2008 = " %20.6f f17
* f18 = energy_sold_parker_davis_project_fy2025; expected 1422239.0
quietly summarize value if role == "energy_sold_parker_davis_project_fy2025"
assert r(N) == 1
scalar f18 = r(mean)
display "energy_sold_parker_davis_project_fy2025 = " %20.6f f18
* f19 = power_rate_parker_davis_project_fy2008; expected 9.11
quietly summarize value if role == "power_rate_parker_davis_project_fy2008"
assert r(N) == 1
scalar f19 = r(mean)
display "power_rate_parker_davis_project_fy2008 = " %20.6f f19
* f20 = power_rate_parker_davis_project_fy2025; expected 30.62
quietly summarize value if role == "power_rate_parker_davis_project_fy2025"
assert r(N) == 1
scalar f20 = r(mean)
display "power_rate_parker_davis_project_fy2025 = " %20.6f f20
* f21 = energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2008; expected 10684148.0
quietly summarize value if role == "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2008"
assert r(N) == 1
scalar f21 = r(mean)
display "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2008 = " %20.6f f21
* f22 = energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2025; expected 10084903.0
quietly summarize value if role == "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2025"
assert r(N) == 1
scalar f22 = r(mean)
display "energy_sold_pick_sloan_missouri_basin_program_eastern_division_fy2025 = " %20.6f f22
* f23 = power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2008; expected 24.49
quietly summarize value if role == "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2008"
assert r(N) == 1
scalar f23 = r(mean)
display "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2008 = " %20.6f f23
* f24 = power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2025; expected 30.0
quietly summarize value if role == "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2025"
assert r(N) == 1
scalar f24 = r(mean)
display "power_rate_pick_sloan_missouri_basin_program_eastern_division_fy2025 = " %20.6f f24
* f25 = energy_sold_provo_river_project_fy2008; expected 18909.0
quietly summarize value if role == "energy_sold_provo_river_project_fy2008"
assert r(N) == 1
scalar f25 = r(mean)
display "energy_sold_provo_river_project_fy2008 = " %20.6f f25
* f26 = energy_sold_provo_river_project_fy2025; expected 20911.0
quietly summarize value if role == "energy_sold_provo_river_project_fy2025"
assert r(N) == 1
scalar f26 = r(mean)
display "energy_sold_provo_river_project_fy2025 = " %20.6f f26
* f27 = energy_sold_salt_lake_city_area_integrated_projects_fy2008; expected 6222445.0
quietly summarize value if role == "energy_sold_salt_lake_city_area_integrated_projects_fy2008"
assert r(N) == 1
scalar f27 = r(mean)
display "energy_sold_salt_lake_city_area_integrated_projects_fy2008 = " %20.6f f27
* f28 = energy_sold_salt_lake_city_area_integrated_projects_fy2025; expected 4694297.0
quietly summarize value if role == "energy_sold_salt_lake_city_area_integrated_projects_fy2025"
assert r(N) == 1
scalar f28 = r(mean)
display "energy_sold_salt_lake_city_area_integrated_projects_fy2025 = " %20.6f f28
* f29 = power_rate_salt_lake_city_area_integrated_projects_fy2008; expected 25.28
quietly summarize value if role == "power_rate_salt_lake_city_area_integrated_projects_fy2008"
assert r(N) == 1
scalar f29 = r(mean)
display "power_rate_salt_lake_city_area_integrated_projects_fy2008 = " %20.6f f29
* f30 = power_rate_salt_lake_city_area_integrated_projects_fy2025; expected 31.38
quietly summarize value if role == "power_rate_salt_lake_city_area_integrated_projects_fy2025"
assert r(N) == 1
scalar f30 = r(mean)
display "power_rate_salt_lake_city_area_integrated_projects_fy2025 = " %20.6f f30
* f31 = energy_sold_wapa_total_fy2008; expected 36446147.0
quietly summarize value if role == "energy_sold_wapa_total_fy2008"
assert r(N) == 1
scalar f31 = r(mean)
display "energy_sold_wapa_total_fy2008 = " %20.6f f31
* f32 = energy_sold_wapa_total_fy2025; expected 27821288.0
quietly summarize value if role == "energy_sold_wapa_total_fy2025"
assert r(N) == 1
scalar f32 = r(mean)
display "energy_sold_wapa_total_fy2025 = " %20.6f f32
* f33 = energy_sold_washoe_project_fy2008; expected 0.0
quietly summarize value if role == "energy_sold_washoe_project_fy2008"
assert r(N) == 1
scalar f33 = r(mean)
display "energy_sold_washoe_project_fy2008 = " %20.6f f33
* f34 = energy_sold_washoe_project_fy2025; expected 15356.0
quietly summarize value if role == "energy_sold_washoe_project_fy2025"
assert r(N) == 1
scalar f34 = r(mean)
display "energy_sold_washoe_project_fy2025 = " %20.6f f34
* f35 = home_price_fy2025; expected 170.45000000000002
quietly summarize value if role == "home"
scalar f35 = r(mean)
display "home_price_fy2025 = " %20.6f f35
* f36 = home_months; expected 12.0
quietly summarize value if role == "home"
scalar f36 = r(N)
display "home_months = " %20.6f f36
