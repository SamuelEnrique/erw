* Reprint the figures of question q510 of chain 920 from q510.csv (Stata; not run here).
* How many of the country's power plants are cooled with water from rivers, lakes or the sea, against cooling towers?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q510.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = systems_type_DC; expected 99.0
quietly summarize value if role == "type_DC"
scalar f1 = r(N)
display "systems_type_DC = " %20.6f f1
* f2 = systems_type_HRI; expected 7.0
quietly summarize value if role == "type_HRI"
scalar f2 = r(N)
display "systems_type_HRI = " %20.6f f2
* f3 = systems_type_OC; expected 47.0
quietly summarize value if role == "type_OC"
scalar f3 = r(N)
display "systems_type_OC = " %20.6f f3
* f4 = systems_type_ON; expected 322.0
quietly summarize value if role == "type_ON"
scalar f4 = r(N)
display "systems_type_ON = " %20.6f f4
* f5 = systems_type_OT; expected 1.0
quietly summarize value if role == "type_OT"
scalar f5 = r(N)
display "systems_type_OT = " %20.6f f5
* f6 = systems_type_RC; expected 68.0
quietly summarize value if role == "type_RC"
scalar f6 = r(N)
display "systems_type_RC = " %20.6f f6
* f7 = systems_type_RF; expected 9.0
quietly summarize value if role == "type_RF"
scalar f7 = r(N)
display "systems_type_RF = " %20.6f f7
* f8 = systems_type_RI; expected 631.0
quietly summarize value if role == "type_RI"
scalar f8 = r(N)
display "systems_type_RI = " %20.6f f8
* f9 = systems_type_RN; expected 74.0
quietly summarize value if role == "type_RN"
scalar f9 = r(N)
display "systems_type_RN = " %20.6f f9
* f10 = systems_water_BE; expected 94.0
quietly summarize value if role == "water_BE"
scalar f10 = r(N)
display "systems_water_BE = " %20.6f f10
* f11 = systems_water_BR; expected 63.0
quietly summarize value if role == "water_BR"
scalar f11 = r(N)
display "systems_water_BR = " %20.6f f11
* f12 = systems_water_FR; expected 917.0
quietly summarize value if role == "water_FR"
scalar f12 = r(N)
display "systems_water_FR = " %20.6f f12
* f13 = systems_water_OT; expected 29.0
quietly summarize value if role == "water_OT"
scalar f13 = r(N)
display "systems_water_OT = " %20.6f f13
* f14 = systems_water_SA; expected 63.0
quietly summarize value if role == "water_SA"
scalar f14 = r(N)
display "systems_water_SA = " %20.6f f14
* f15 = systems_water_blank; expected 92.0
quietly summarize value if role == "water_blank"
scalar f15 = r(N)
display "systems_water_blank = " %20.6f f15
* f16 = plants; expected 754.0
quietly summarize value if role == "plant"
scalar f16 = r(N)
display "plants = " %20.6f f16
* f17 = plants_once_through; expected 205.0
quietly summarize value if role == "plant_once"
scalar f17 = r(N)
display "plants_once_through = " %20.6f f17
