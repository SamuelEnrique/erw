* Reprint the figures of question q360 of chain 920 from q360.csv (Stata; not run here).
* How much of the energy America's city buses use is electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q360.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = diesel; expected 280684755.0
quietly summarize value if role == "diesel"
scalar f1 = r(sum)
display "diesel = " %20.6f f1
* f2 = n_diesel; expected 353.0
quietly summarize value if role == "diesel"
scalar f2 = r(N)
display "n_diesel = " %20.6f f2
* f3 = biodiesel; expected 15237443.0
quietly summarize value if role == "biodiesel"
scalar f3 = r(sum)
display "biodiesel = " %20.6f f3
* f4 = n_biodiesel; expected 134.0
quietly summarize value if role == "biodiesel"
scalar f4 = r(N)
display "n_biodiesel = " %20.6f f4
* f5 = gasoline; expected 7914372.0
quietly summarize value if role == "gasoline"
scalar f5 = r(sum)
display "gasoline = " %20.6f f5
* f6 = n_gasoline; expected 197.0
quietly summarize value if role == "gasoline"
scalar f6 = r(N)
display "n_gasoline = " %20.6f f6
* f7 = cng_gal_equivalent; expected 190152251.0
quietly summarize value if role == "cng_gal_equivalent"
scalar f7 = r(sum)
display "cng_gal_equivalent = " %20.6f f7
* f8 = n_cng_gal_equivalent; expected 139.0
quietly summarize value if role == "cng_gal_equivalent"
scalar f8 = r(N)
display "n_cng_gal_equivalent = " %20.6f f8
* f9 = electric_battery; expected 93834.289
quietly summarize value if role == "electric_battery"
scalar f9 = r(sum)
display "electric_battery = " %20.6f f9
* f10 = n_electric_battery; expected 190.0
quietly summarize value if role == "electric_battery"
scalar f10 = r(N)
display "n_electric_battery = " %20.6f f10
* f11 = hydrogen; expected 569.874
quietly summarize value if role == "hydrogen"
scalar f11 = r(sum)
display "hydrogen = " %20.6f f11
* f12 = n_hydrogen; expected 17.0
quietly summarize value if role == "hydrogen"
scalar f12 = r(N)
display "n_hydrogen = " %20.6f f12
