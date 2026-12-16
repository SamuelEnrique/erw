* Reprint the figures of question q619 of chain 920 from q619.csv (Stata; not run here).
* Which of France's island territories leans most on oil for its electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q619.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = oilmwh_corsica_2024; expected 882761.0
quietly summarize value if role == "oil_corsica_2024"
scalar f1 = r(sum)
display "oilmwh_corsica_2024 = " %20.6f f1
* f2 = totmwh_corsica_2024; expected 2255418.0
quietly summarize value if role == "tot_corsica_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "totmwh_corsica_2024 = " %20.6f f2
* f3 = oil_share_pct_2024_corsica; expected 39.13957412772267
scalar f3 = f1/f2*100
display "oil_share_pct_2024_corsica = " %20.6f f3
* f4 = oilmwh_french_guiana_2024; expected 545428.0
quietly summarize value if role == "oil_french_guiana_2024"
scalar f4 = r(sum)
display "oilmwh_french_guiana_2024 = " %20.6f f4
* f5 = totmwh_french_guiana_2024; expected 981332.0
quietly summarize value if role == "tot_french_guiana_2024"
assert r(N) == 1
scalar f5 = r(mean)
display "totmwh_french_guiana_2024 = " %20.6f f5
* f6 = oil_share_pct_2024_french_guiana; expected 55.58037442985656
scalar f6 = f4/f5*100
display "oil_share_pct_2024_french_guiana = " %20.6f f6
* f7 = oilmwh_guadeloupe_2024; expected 956513.0
quietly summarize value if role == "oil_guadeloupe_2024"
scalar f7 = r(sum)
display "oilmwh_guadeloupe_2024 = " %20.6f f7
* f8 = totmwh_guadeloupe_2024; expected 1691596.0
quietly summarize value if role == "tot_guadeloupe_2024"
assert r(N) == 1
scalar f8 = r(mean)
display "totmwh_guadeloupe_2024 = " %20.6f f8
* f9 = oil_share_pct_2024_guadeloupe; expected 56.54500247103918
scalar f9 = f7/f8*100
display "oil_share_pct_2024_guadeloupe = " %20.6f f9
* f10 = oilmwh_iles_du_ponant_2024; expected 8081.0
quietly summarize value if role == "oil_iles_du_ponant_2024"
scalar f10 = r(sum)
display "oilmwh_iles_du_ponant_2024 = " %20.6f f10
* f11 = totmwh_iles_du_ponant_2024; expected 9648.0
quietly summarize value if role == "tot_iles_du_ponant_2024"
assert r(N) == 1
scalar f11 = r(mean)
display "totmwh_iles_du_ponant_2024 = " %20.6f f11
* f12 = oil_share_pct_2024_iles_du_ponant; expected 83.75829187396351
scalar f12 = f10/f11*100
display "oil_share_pct_2024_iles_du_ponant = " %20.6f f12
* f13 = oilmwh_martinique_2024; expected 1163667.0
quietly summarize value if role == "oil_martinique_2024"
scalar f13 = r(sum)
display "oilmwh_martinique_2024 = " %20.6f f13
* f14 = totmwh_martinique_2024; expected 1548210.0
quietly summarize value if role == "tot_martinique_2024"
assert r(N) == 1
scalar f14 = r(mean)
display "totmwh_martinique_2024 = " %20.6f f14
* f15 = oil_share_pct_2024_martinique; expected 75.16209041409111
scalar f15 = f13/f14*100
display "oil_share_pct_2024_martinique = " %20.6f f15
* f16 = oilmwh_reunion_2018; expected 817623.0
quietly summarize value if role == "oil_reunion_2018"
scalar f16 = r(sum)
display "oilmwh_reunion_2018 = " %20.6f f16
* f17 = totmwh_reunion_2018; expected 2959632.0
quietly summarize value if role == "tot_reunion_2018"
assert r(N) == 1
scalar f17 = r(mean)
display "totmwh_reunion_2018 = " %20.6f f17
* f18 = oil_share_pct_2018_reunion; expected 27.625833211696587
scalar f18 = f16/f17*100
display "oil_share_pct_2018_reunion = " %20.6f f18
* f19 = oilmwh_reunion_2024; expected 189450.0
quietly summarize value if role == "oil_reunion_2024"
scalar f19 = r(sum)
display "oilmwh_reunion_2024 = " %20.6f f19
* f20 = totmwh_reunion_2024; expected 3064242.0
quietly summarize value if role == "tot_reunion_2024"
assert r(N) == 1
scalar f20 = r(mean)
display "totmwh_reunion_2024 = " %20.6f f20
* f21 = oil_share_pct_2024_reunion; expected 6.18260568192721
scalar f21 = f19/f20*100
display "oil_share_pct_2024_reunion = " %20.6f f21
* f22 = oilmwh_saint_barthelemy_2024; expected 150041.0
quietly summarize value if role == "oil_saint_barthelemy_2024"
scalar f22 = r(sum)
display "oilmwh_saint_barthelemy_2024 = " %20.6f f22
* f23 = totmwh_saint_barthelemy_2024; expected 150041.0
quietly summarize value if role == "tot_saint_barthelemy_2024"
assert r(N) == 1
scalar f23 = r(mean)
display "totmwh_saint_barthelemy_2024 = " %20.6f f23
* f24 = oil_share_pct_2024_saint_barthelemy; expected 100.0
scalar f24 = f22/f23*100
display "oil_share_pct_2024_saint_barthelemy = " %20.6f f24
* f25 = oilmwh_saint_martin_2024; expected 192532.0
quietly summarize value if role == "oil_saint_martin_2024"
scalar f25 = r(sum)
display "oilmwh_saint_martin_2024 = " %20.6f f25
* f26 = totmwh_saint_martin_2024; expected 194102.0
quietly summarize value if role == "tot_saint_martin_2024"
assert r(N) == 1
scalar f26 = r(mean)
display "totmwh_saint_martin_2024 = " %20.6f f26
* f27 = oil_share_pct_2024_saint_martin; expected 99.19114692275195
scalar f27 = f25/f26*100
display "oil_share_pct_2024_saint_martin = " %20.6f f27
* f28 = oilmwh_saint_pierre_miquelon_2024; expected 47834.0
quietly summarize value if role == "oil_saint_pierre_miquelon_2024"
scalar f28 = r(sum)
display "oilmwh_saint_pierre_miquelon_2024 = " %20.6f f28
* f29 = totmwh_saint_pierre_miquelon_2024; expected 47834.0
quietly summarize value if role == "tot_saint_pierre_miquelon_2024"
assert r(N) == 1
scalar f29 = r(mean)
display "totmwh_saint_pierre_miquelon_2024 = " %20.6f f29
* f30 = oil_share_pct_2024_saint_pierre_miquelon; expected 100.0
scalar f30 = f28/f29*100
display "oil_share_pct_2024_saint_pierre_miquelon = " %20.6f f30
* f31 = re_bio_2018; expected 211205.0
quietly summarize value if role == "re_bioenergy_2018"
assert r(N) == 1
scalar f31 = r(mean)
display "re_bio_2018 = " %20.6f f31
* f32 = reunion_bio_share_pct_2018; expected 7.136191256210231
scalar f32 = f31/f17*100
display "reunion_bio_share_pct_2018 = " %20.6f f32
* f33 = reunion_coal_mwh_2018; expected 1063325.0
quietly summarize value if role == "re_coal_2018"
assert r(N) == 1
scalar f33 = r(mean)
display "reunion_coal_mwh_2018 = " %20.6f f33
* f34 = re_bio_2024; expected 2069042.0
quietly summarize value if role == "re_bioenergy_2024"
assert r(N) == 1
scalar f34 = r(mean)
display "re_bio_2024 = " %20.6f f34
* f35 = reunion_bio_share_pct_2024; expected 67.52214740219604
scalar f35 = f34/f20*100
display "reunion_bio_share_pct_2024 = " %20.6f f35
* f36 = reunion_coal_mwh_2024; expected 40607.0
quietly summarize value if role == "re_coal_2024"
assert r(N) == 1
scalar f36 = r(mean)
display "reunion_coal_mwh_2024 = " %20.6f f36
* f37 = reunion_oil_share_pct_2018; expected 27.625833211696587
scalar f37 = f18*1
display "reunion_oil_share_pct_2018 = " %20.6f f37
