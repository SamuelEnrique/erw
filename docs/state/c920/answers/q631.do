* Reprint the figures of question q631 of chain 920 from q631.csv (Stata; not run here).
* Which part of Britain uses the most electricity for each home?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q631.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = c_east_midlands_2024; expected 7221973.229
quietly summarize value if role == "c_east_midlands_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "c_east_midlands_2024 = " %20.6f f1
* f2 = m_east_midlands_2024; expected 2172086.0
quietly summarize value if role == "m_east_midlands_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "m_east_midlands_2024 = " %20.6f f2
* f3 = mwh_east_midlands_2024; expected 3.3249020660323763
scalar f3 = f1/f2
display "mwh_east_midlands_2024 = " %20.6f f3
* f4 = kwh_east_midlands_2024; expected 3324.9020660323763
scalar f4 = f3*1000
display "kwh_east_midlands_2024 = " %20.6f f4
* f5 = c_east_of_england_2024; expected 10141982.685
quietly summarize value if role == "c_east_of_england_2024"
assert r(N) == 1
scalar f5 = r(mean)
display "c_east_of_england_2024 = " %20.6f f5
* f6 = m_east_of_england_2024; expected 2799166.0
quietly summarize value if role == "m_east_of_england_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "m_east_of_england_2024 = " %20.6f f6
* f7 = mwh_east_of_england_2024; expected 3.623215873942453
scalar f7 = f5/f6
display "mwh_east_of_england_2024 = " %20.6f f7
* f8 = kwh_east_of_england_2024; expected 3623.215873942453
scalar f8 = f7*1000
display "kwh_east_of_england_2024 = " %20.6f f8
* f9 = c_london_2024; expected 12084705.37
quietly summarize value if role == "c_london_2024"
assert r(N) == 1
scalar f9 = r(mean)
display "c_london_2024 = " %20.6f f9
* f10 = m_london_2024; expected 3729075.0
quietly summarize value if role == "m_london_2024"
assert r(N) == 1
scalar f10 = r(mean)
display "m_london_2024 = " %20.6f f10
* f11 = mwh_london_2024; expected 3.2406710430870924
scalar f11 = f9/f10
display "mwh_london_2024 = " %20.6f f11
* f12 = kwh_london_2024; expected 3240.6710430870926
scalar f12 = f11*1000
display "kwh_london_2024 = " %20.6f f12
* f13 = c_north_east_2024; expected 3552926.076
quietly summarize value if role == "c_north_east_2024"
assert r(N) == 1
scalar f13 = r(mean)
display "c_north_east_2024 = " %20.6f f13
* f14 = m_north_east_2024; expected 1258553.0
quietly summarize value if role == "m_north_east_2024"
assert r(N) == 1
scalar f14 = r(mean)
display "m_north_east_2024 = " %20.6f f14
* f15 = mwh_north_east_2024; expected 2.8230245972954653
scalar f15 = f13/f14
display "mwh_north_east_2024 = " %20.6f f15
* f16 = kwh_north_east_2024; expected 2823.0245972954654
scalar f16 = f15*1000
display "kwh_north_east_2024 = " %20.6f f16
* f17 = c_north_west_2024; expected 10618209.039
quietly summarize value if role == "c_north_west_2024"
assert r(N) == 1
scalar f17 = r(mean)
display "c_north_west_2024 = " %20.6f f17
* f18 = m_north_west_2024; expected 3362999.0
quietly summarize value if role == "m_north_west_2024"
assert r(N) == 1
scalar f18 = r(mean)
display "m_north_west_2024 = " %20.6f f18
* f19 = mwh_north_west_2024; expected 3.1573631270779448
scalar f19 = f17/f18
display "mwh_north_west_2024 = " %20.6f f19
* f20 = kwh_north_west_2024; expected 3157.3631270779447
scalar f20 = f19*1000
display "kwh_north_west_2024 = " %20.6f f20
* f21 = c_south_east_2024; expected 14829042.482
quietly summarize value if role == "c_south_east_2024"
assert r(N) == 1
scalar f21 = r(mean)
display "c_south_east_2024 = " %20.6f f21
* f22 = m_south_east_2024; expected 4074216.0
quietly summarize value if role == "m_south_east_2024"
assert r(N) == 1
scalar f22 = r(mean)
display "m_south_east_2024 = " %20.6f f22
* f23 = mwh_south_east_2024; expected 3.6397290870194414
scalar f23 = f21/f22
display "mwh_south_east_2024 = " %20.6f f23
* f24 = kwh_south_east_2024; expected 3639.7290870194415
scalar f24 = f23*1000
display "kwh_south_east_2024 = " %20.6f f24
* f25 = c_south_west_2024; expected 9357420.047
quietly summarize value if role == "c_south_west_2024"
assert r(N) == 1
scalar f25 = r(mean)
display "c_south_west_2024 = " %20.6f f25
* f26 = m_south_west_2024; expected 2653568.0
quietly summarize value if role == "m_south_west_2024"
assert r(N) == 1
scalar f26 = r(mean)
display "m_south_west_2024 = " %20.6f f26
* f27 = mwh_south_west_2024; expected 3.526353968317375
scalar f27 = f25/f26
display "mwh_south_west_2024 = " %20.6f f27
* f28 = kwh_south_west_2024; expected 3526.353968317375
scalar f28 = f27*1000
display "kwh_south_west_2024 = " %20.6f f28
* f29 = c_west_midlands_2024; expected 8592949.245
quietly summarize value if role == "c_west_midlands_2024"
assert r(N) == 1
scalar f29 = r(mean)
display "c_west_midlands_2024 = " %20.6f f29
* f30 = m_west_midlands_2024; expected 2559236.0
quietly summarize value if role == "m_west_midlands_2024"
assert r(N) == 1
scalar f30 = r(mean)
display "m_west_midlands_2024 = " %20.6f f30
* f31 = mwh_west_midlands_2024; expected 3.3576228393942564
scalar f31 = f29/f30
display "mwh_west_midlands_2024 = " %20.6f f31
* f32 = kwh_west_midlands_2024; expected 3357.6228393942565
scalar f32 = f31*1000
display "kwh_west_midlands_2024 = " %20.6f f32
* f33 = c_yorkshire_humber_2024; expected 7699333.742
quietly summarize value if role == "c_yorkshire_humber_2024"
assert r(N) == 1
scalar f33 = r(mean)
display "c_yorkshire_humber_2024 = " %20.6f f33
* f34 = m_yorkshire_humber_2024; expected 2473868.0
quietly summarize value if role == "m_yorkshire_humber_2024"
assert r(N) == 1
scalar f34 = r(mean)
display "m_yorkshire_humber_2024 = " %20.6f f34
* f35 = mwh_yorkshire_humber_2024; expected 3.112265384410162
scalar f35 = f33/f34
display "mwh_yorkshire_humber_2024 = " %20.6f f35
* f36 = kwh_yorkshire_humber_2024; expected 3112.2653844101624
scalar f36 = f35*1000
display "kwh_yorkshire_humber_2024 = " %20.6f f36
* f37 = c_wales_2024; expected 4553868.16
quietly summarize value if role == "c_wales_2024"
assert r(N) == 1
scalar f37 = r(mean)
display "c_wales_2024 = " %20.6f f37
* f38 = m_wales_2024; expected 1443291.0
quietly summarize value if role == "m_wales_2024"
assert r(N) == 1
scalar f38 = r(mean)
display "m_wales_2024 = " %20.6f f38
* f39 = mwh_wales_2024; expected 3.155197503483359
scalar f39 = f37/f38
display "mwh_wales_2024 = " %20.6f f39
* f40 = kwh_wales_2024; expected 3155.197503483359
scalar f40 = f39*1000
display "kwh_wales_2024 = " %20.6f f40
* f41 = c_scotland_inc_unallocated_2024; expected 8800067.133
quietly summarize value if role == "c_scotland_inc_unallocated_2024"
assert r(N) == 1
scalar f41 = r(mean)
display "c_scotland_inc_unallocated_2024 = " %20.6f f41
* f42 = m_scotland_inc_unallocated_2024; expected 2802662.0
quietly summarize value if role == "m_scotland_inc_unallocated_2024"
assert r(N) == 1
scalar f42 = r(mean)
display "m_scotland_inc_unallocated_2024 = " %20.6f f42
* f43 = mwh_scotland_inc_unallocated_2024; expected 3.139895974969511
scalar f43 = f41/f42
display "mwh_scotland_inc_unallocated_2024 = " %20.6f f43
* f44 = kwh_scotland_inc_unallocated_2024; expected 3139.895974969511
scalar f44 = f43*1000
display "kwh_scotland_inc_unallocated_2024 = " %20.6f f44
* f45 = c_great_britain_inc_unallocated_2024; expected 97503554.566
quietly summarize value if role == "c_great_britain_inc_unallocated_2024"
assert r(N) == 1
scalar f45 = r(mean)
display "c_great_britain_inc_unallocated_2024 = " %20.6f f45
* f46 = m_great_britain_inc_unallocated_2024; expected 29344362.0
quietly summarize value if role == "m_great_britain_inc_unallocated_2024"
assert r(N) == 1
scalar f46 = r(mean)
display "m_great_britain_inc_unallocated_2024 = " %20.6f f46
* f47 = mwh_great_britain_inc_unallocated_2024; expected 3.3227355417030364
scalar f47 = f45/f46
display "mwh_great_britain_inc_unallocated_2024 = " %20.6f f47
* f48 = kwh_great_britain_inc_unallocated_2024; expected 3322.7355417030362
scalar f48 = f47*1000
display "kwh_great_britain_inc_unallocated_2024 = " %20.6f f48
* f49 = c_great_britain_2005; expected 119424904.276
quietly summarize value if role == "c_great_britain_2005"
assert r(N) == 1
scalar f49 = r(mean)
display "c_great_britain_2005 = " %20.6f f49
* f50 = m_great_britain_2005; expected 25948940.0
quietly summarize value if role == "m_great_britain_2005"
assert r(N) == 1
scalar f50 = r(mean)
display "m_great_britain_2005 = " %20.6f f50
* f51 = mwh_great_britain_2005; expected 4.602303765625879
scalar f51 = f49/f50
display "mwh_great_britain_2005 = " %20.6f f51
* f52 = kwh_great_britain_2005; expected 4602.303765625879
scalar f52 = f51*1000
display "kwh_great_britain_2005 = " %20.6f f52
* f53 = gb_kwh_2024; expected 3322.7355417030362
scalar f53 = f48*1
display "gb_kwh_2024 = " %20.6f f53
* f54 = gb_kwh_2005; expected 4602.303765625879
scalar f54 = f52*1
display "gb_kwh_2005 = " %20.6f f54
* f55 = gb_pct_2024_on_2005; expected -27.802776372124825
scalar f55 = (f53/f54-1)*100
display "gb_pct_2024_on_2005 = " %20.6f f55
* f56 = gb_meters_2024; expected 29344362.0
scalar f56 = f46*1
display "gb_meters_2024 = " %20.6f f56
* f57 = scotland_kwh; expected 3139.895974969511
scalar f57 = f44*1
display "scotland_kwh = " %20.6f f57
* f58 = london_kwh; expected 3240.6710430870926
scalar f58 = f12*1
display "london_kwh = " %20.6f f58
