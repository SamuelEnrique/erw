* Reprint the figures of question q93 of chain 920 from q93.csv (Stata; not run here).
* How much new generating capacity is planned to switch on in 2027, and which source leads?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q93.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_mw; expected 94302.9
quietly summarize value if role == "p_all"
scalar f1 = r(sum)
display "all_mw = " %20.6f f1
* f2 = all_units; expected 918.0
quietly summarize value if role == "p_all"
scalar f2 = r(N)
display "all_units = " %20.6f f2
* f3 = uc_mw; expected 49858.4
quietly summarize value if role == "p_uc"
scalar f3 = r(sum)
display "uc_mw = " %20.6f f3
* f4 = uc_share_pct; expected 52.87048436474383
scalar f4 = f3/f1*100
display "uc_share_pct = " %20.6f f4
* f5 = added26_mw; expected 47033.2
quietly summarize value if role == "a26"
scalar f5 = r(sum)
display "added26_mw = " %20.6f f5
* f6 = biomass_mw; expected 84.0
quietly summarize value if role == "p_biomass"
scalar f6 = r(sum)
display "biomass_mw = " %20.6f f6
* f7 = biomass_share_pct; expected 0.08907467320729268
scalar f7 = f6/f1*100
display "biomass_share_pct = " %20.6f f7
* f8 = geothermal_mw; expected 112.5
quietly summarize value if role == "p_geothermal"
scalar f8 = r(sum)
display "geothermal_mw = " %20.6f f8
* f9 = geothermal_share_pct; expected 0.11929643733119555
scalar f9 = f8/f1*100
display "geothermal_share_pct = " %20.6f f9
* f10 = hydro_mw; expected 32.4
quietly summarize value if role == "p_hydro"
scalar f10 = r(sum)
display "hydro_mw = " %20.6f f10
* f11 = hydro_share_pct; expected 0.034357373951384315
scalar f11 = f10/f1*100
display "hydro_share_pct = " %20.6f f11
* f12 = natural_gas_mw; expected 10743.0
quietly summarize value if role == "p_natural_gas"
scalar f12 = r(sum)
display "natural_gas_mw = " %20.6f f12
* f13 = natural_gas_share_pct; expected 11.392014455546967
scalar f13 = f12/f1*100
display "natural_gas_share_pct = " %20.6f f13
* f14 = petroleum_mw; expected 150.6
quietly summarize value if role == "p_petroleum"
scalar f14 = r(sum)
display "petroleum_mw = " %20.6f f14
* f15 = petroleum_share_pct; expected 0.15969816410736043
scalar f15 = f14/f1*100
display "petroleum_share_pct = " %20.6f f15
* f16 = solar_mw; expected 45289.4
quietly summarize value if role == "p_solar"
scalar f16 = r(sum)
display "solar_mw = " %20.6f f16
* f17 = solar_share_pct; expected 48.025458389932865
scalar f17 = f16/f1*100
display "solar_share_pct = " %20.6f f17
* f18 = storage_mw; expected 27992.4
quietly summarize value if role == "p_storage"
scalar f18 = r(sum)
display "storage_mw = " %20.6f f18
* f19 = storage_share_pct; expected 29.68349859866452
scalar f19 = f18/f1*100
display "storage_share_pct = " %20.6f f19
* f20 = wind_mw; expected 9898.6
quietly summarize value if role == "p_wind"
scalar f20 = r(sum)
display "wind_mw = " %20.6f f20
* f21 = wind_share_pct; expected 10.496601907258421
scalar f21 = f20/f1*100
display "wind_share_pct = " %20.6f f21
