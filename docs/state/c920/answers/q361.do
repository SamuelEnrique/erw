* Reprint the figures of question q361 of chain 920 from q361.csv (Stata; not run here).
* How much less sunlight reaches the ground in December than in June, and where is December darkest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q361.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec_03047; expected 10.782608695652174
quietly summarize value if role == "d_03047"
scalar f1 = r(mean)
display "dec_03047 = " %20.6f f1
* f2 = jun_03047; expected 25.670833333333334
quietly summarize value if role == "j_03047"
scalar f2 = r(mean)
display "jun_03047 = " %20.6f f2
* f3 = dec_vs_jun_03047; expected -57.99665497554744
scalar f3 = (f1/f2-1)*100
display "dec_vs_jun_03047 = " %20.6f f3
* f4 = dec_03072; expected 9.61578947368421
quietly summarize value if role == "d_03072"
scalar f4 = r(mean)
display "dec_03072 = " %20.6f f4
* f5 = jun_03072; expected 24.35
quietly summarize value if role == "j_03072"
scalar f5 = r(mean)
display "jun_03072 = " %20.6f f5
* f6 = dec_vs_jun_03072; expected -60.51010483086567
scalar f6 = (f4/f5-1)*100
display "dec_vs_jun_03072 = " %20.6f f6
* f7 = dec_04222; expected 5.604347826086957
quietly summarize value if role == "d_04222"
scalar f7 = r(mean)
display "dec_04222 = " %20.6f f7
* f8 = jun_04222; expected 27.40416666666667
quietly summarize value if role == "j_04222"
scalar f8 = r(mean)
display "jun_04222 = " %20.6f f8
* f9 = dec_vs_jun_04222; expected -79.54928571900761
scalar f9 = (f7/f8-1)*100
display "dec_vs_jun_04222 = " %20.6f f9
* f10 = dec_12987; expected 9.476190476190476
quietly summarize value if role == "d_12987"
scalar f10 = r(mean)
display "dec_12987 = " %20.6f f10
* f11 = jun_12987; expected 22.686956521739127
quietly summarize value if role == "j_12987"
scalar f11 = r(mean)
display "jun_12987 = " %20.6f f11
* f12 = dec_vs_jun_12987; expected -58.23066673967401
scalar f12 = (f10/f11-1)*100
display "dec_vs_jun_12987 = " %20.6f f12
* f13 = dec_23907; expected 9.027777777777779
quietly summarize value if role == "d_23907"
scalar f13 = r(mean)
display "dec_23907 = " %20.6f f13
* f14 = jun_23907; expected 22.889473684210525
quietly summarize value if role == "j_23907"
scalar f14 = r(mean)
display "jun_23907 = " %20.6f f14
* f15 = dec_vs_jun_23907; expected -60.559260110881176
scalar f15 = (f13/f14-1)*100
display "dec_vs_jun_23907 = " %20.6f f15
* f16 = dec_53139; expected 9.054545454545455
quietly summarize value if role == "d_53139"
scalar f16 = r(mean)
display "dec_53139 = " %20.6f f16
* f17 = jun_53139; expected 28.317391304347826
quietly summarize value if role == "j_53139"
scalar f17 = r(mean)
display "jun_53139 = " %20.6f f17
* f18 = dec_vs_jun_53139; expected -68.02478958167582
scalar f18 = (f16/f17-1)*100
display "dec_vs_jun_53139 = " %20.6f f18
* f19 = dec_53151; expected 9.394444444444444
quietly summarize value if role == "d_53151"
scalar f19 = r(mean)
display "dec_53151 = " %20.6f f19
* f20 = jun_53151; expected 25.210526315789473
quietly summarize value if role == "j_53151"
scalar f20 = r(mean)
display "jun_53151 = " %20.6f f20
* f21 = dec_vs_jun_53151; expected -62.7360241243331
scalar f21 = (f19/f20-1)*100
display "dec_vs_jun_53151 = " %20.6f f21
* f22 = dec_93243; expected 7.1380952380952385
quietly summarize value if role == "d_93243"
scalar f22 = r(mean)
display "dec_93243 = " %20.6f f22
* f23 = jun_93243; expected 28.127272727272725
quietly summarize value if role == "j_93243"
scalar f23 = r(mean)
display "jun_93243 = " %20.6f f23
* f24 = dec_vs_jun_93243; expected -74.62215655492966
scalar f24 = (f22/f23-1)*100
display "dec_vs_jun_93243 = " %20.6f f24
* f25 = dec; expected 8.723030303030303
quietly summarize value if role == "d_all"
scalar f25 = r(mean)
display "dec = " %20.6f f25
* f26 = jun; expected 25.670114942528738
quietly summarize value if role == "j_all"
scalar f26 = r(mean)
display "jun = " %20.6f f26
* f27 = dec_vs_jun; expected -66.01873297973239
scalar f27 = (f25/f26-1)*100
display "dec_vs_jun = " %20.6f f27
