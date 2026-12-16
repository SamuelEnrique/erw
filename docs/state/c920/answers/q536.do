* Reprint the figures of question q536 of chain 920 from q536.csv (Stata; not run here).
* How much of America's coal goes to steel mills and factories, against power plants?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q536.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_tons; expected 787828925.0
quietly summarize value if role == "all"
scalar f1 = r(sum)
display "total_tons = " %20.6f f1
* f2 = tons_coke_plant; expected 29899660.0
quietly summarize value if role == "c_coke_plant"
scalar f2 = r(sum)
display "tons_coke_plant = " %20.6f f2
* f3 = tons_commercial_institutional; expected 1245332.0
quietly summarize value if role == "c_commercial_institutional"
scalar f3 = r(sum)
display "tons_commercial_institutional = " %20.6f f3
* f4 = tons_electric_power_sector; expected 713078347.0
quietly summarize value if role == "c_electric_power_sector"
scalar f4 = r(sum)
display "tons_electric_power_sector = " %20.6f f4
* f5 = tons_industrial_plants_excluding_coke; expected 43605586.0
quietly summarize value if role == "c_industrial_plants_excluding_coke"
scalar f5 = r(sum)
display "tons_industrial_plants_excluding_coke = " %20.6f f5
* f6 = share_pct_coke_plant; expected 3.795197034686179
scalar f6 = f2/f1*100
display "share_pct_coke_plant = " %20.6f f6
* f7 = share_pct_commercial_institutional; expected 0.1580713731727989
scalar f7 = f3/f1*100
display "share_pct_commercial_institutional = " %20.6f f7
* f8 = share_pct_electric_power_sector; expected 90.51182615565936
scalar f8 = f4/f1*100
display "share_pct_electric_power_sector = " %20.6f f8
* f9 = share_pct_industrial_plants_excluding_coke; expected 5.534905436481657
scalar f9 = f5/f1*100
display "share_pct_industrial_plants_excluding_coke = " %20.6f f9
