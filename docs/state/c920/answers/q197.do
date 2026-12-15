* Reprint the figures of question q197 of chain 920 from q197.csv (Stata; not run here).
* When the clocks went back on 1 November, did the country's evening peak come an hour earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q197.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = B00; expected 408750.0
quietly summarize value if role == "b00"
scalar f1 = r(mean)
display "B00 = " %20.6f f1
* f2 = B01; expected 394854.45454545453
quietly summarize value if role == "b01"
scalar f2 = r(mean)
display "B01 = " %20.6f f2
* f3 = B02; expected 384276.0
quietly summarize value if role == "b02"
scalar f3 = r(mean)
display "B02 = " %20.6f f3
* f4 = B03; expected 378857.9090909091
quietly summarize value if role == "b03"
scalar f4 = r(mean)
display "B03 = " %20.6f f4
* f5 = B04; expected 377986.9090909091
quietly summarize value if role == "b04"
scalar f5 = r(mean)
display "B04 = " %20.6f f5
* f6 = B05; expected 384709.0909090909
quietly summarize value if role == "b05"
scalar f6 = r(mean)
display "B05 = " %20.6f f6
* f7 = B06; expected 402122.45454545453
quietly summarize value if role == "b06"
scalar f7 = r(mean)
display "B06 = " %20.6f f7
* f8 = B07; expected 420375.9090909091
quietly summarize value if role == "b07"
scalar f8 = r(mean)
display "B07 = " %20.6f f8
* f9 = B08; expected 430916.0909090909
quietly summarize value if role == "b08"
scalar f9 = r(mean)
display "B08 = " %20.6f f9
* f10 = B09; expected 435599.36363636365
quietly summarize value if role == "b09"
scalar f10 = r(mean)
display "B09 = " %20.6f f10
* f11 = B10; expected 438009.0909090909
quietly summarize value if role == "b10"
scalar f11 = r(mean)
display "B10 = " %20.6f f11
* f12 = B11; expected 438966.8181818182
quietly summarize value if role == "b11"
scalar f12 = r(mean)
display "B11 = " %20.6f f12
* f13 = B12; expected 440230.0
quietly summarize value if role == "b12"
scalar f13 = r(mean)
display "B12 = " %20.6f f13
* f14 = B13; expected 440897.2
quietly summarize value if role == "b13"
scalar f14 = r(mean)
display "B13 = " %20.6f f14
* f15 = B14; expected 444924.3
quietly summarize value if role == "b14"
scalar f15 = r(mean)
display "B14 = " %20.6f f15
* f16 = B15; expected 451428.8
quietly summarize value if role == "b15"
scalar f16 = r(mean)
display "B15 = " %20.6f f16
* f17 = B16; expected 459895.1
quietly summarize value if role == "b16"
scalar f17 = r(mean)
display "B16 = " %20.6f f17
* f18 = B17; expected 468224.2
quietly summarize value if role == "b17"
scalar f18 = r(mean)
display "B17 = " %20.6f f18
* f19 = B18; expected 474775.2
quietly summarize value if role == "b18"
scalar f19 = r(mean)
display "B18 = " %20.6f f19
* f20 = B19; expected 475195.1
quietly summarize value if role == "b19"
scalar f20 = r(mean)
display "B19 = " %20.6f f20
* f21 = B20; expected 473584.7
quietly summarize value if role == "b20"
scalar f21 = r(mean)
display "B20 = " %20.6f f21
* f22 = B21; expected 463759.3
quietly summarize value if role == "b21"
scalar f22 = r(mean)
display "B21 = " %20.6f f22
* f23 = B22; expected 446729.6
quietly summarize value if role == "b22"
scalar f23 = r(mean)
display "B22 = " %20.6f f23
* f24 = B23; expected 427096.5
quietly summarize value if role == "b23"
scalar f24 = r(mean)
display "B23 = " %20.6f f24
* f25 = A00; expected 417437.7
quietly summarize value if role == "a00"
scalar f25 = r(mean)
display "A00 = " %20.6f f25
* f26 = A01; expected 405461.5
quietly summarize value if role == "a01"
scalar f26 = r(mean)
display "A01 = " %20.6f f26
* f27 = A02; expected 396915.6
quietly summarize value if role == "a02"
scalar f27 = r(mean)
display "A02 = " %20.6f f27
* f28 = A03; expected 393067.2
quietly summarize value if role == "a03"
scalar f28 = r(mean)
display "A03 = " %20.6f f28
* f29 = A04; expected 392889.8
quietly summarize value if role == "a04"
scalar f29 = r(mean)
display "A04 = " %20.6f f29
* f30 = A05; expected 398741.1
quietly summarize value if role == "a05"
scalar f30 = r(mean)
display "A05 = " %20.6f f30
* f31 = A06; expected 414642.6
quietly summarize value if role == "a06"
scalar f31 = r(mean)
display "A06 = " %20.6f f31
* f32 = A07; expected 431494.7
quietly summarize value if role == "a07"
scalar f32 = r(mean)
display "A07 = " %20.6f f32
* f33 = A08; expected 442979.4
quietly summarize value if role == "a08"
scalar f33 = r(mean)
display "A08 = " %20.6f f33
* f34 = A09; expected 448456.9
quietly summarize value if role == "a09"
scalar f34 = r(mean)
display "A09 = " %20.6f f34
* f35 = A10; expected 448811.7
quietly summarize value if role == "a10"
scalar f35 = r(mean)
display "A10 = " %20.6f f35
* f36 = A11; expected 448468.5
quietly summarize value if role == "a11"
scalar f36 = r(mean)
display "A11 = " %20.6f f36
* f37 = A12; expected 448567.9
quietly summarize value if role == "a12"
scalar f37 = r(mean)
display "A12 = " %20.6f f37
* f38 = A13; expected 449099.1
quietly summarize value if role == "a13"
scalar f38 = r(mean)
display "A13 = " %20.6f f38
* f39 = A14; expected 450543.9
quietly summarize value if role == "a14"
scalar f39 = r(mean)
display "A14 = " %20.6f f39
* f40 = A15; expected 451298.8888888889
quietly summarize value if role == "a15"
scalar f40 = r(mean)
display "A15 = " %20.6f f40
* f41 = A16; expected 458983.3
quietly summarize value if role == "a16"
scalar f41 = r(mean)
display "A16 = " %20.6f f41
* f42 = A17; expected 468567.3
quietly summarize value if role == "a17"
scalar f42 = r(mean)
display "A17 = " %20.6f f42
* f43 = A18; expected 476924.3
quietly summarize value if role == "a18"
scalar f43 = r(mean)
display "A18 = " %20.6f f43
* f44 = A19; expected 478606.5
quietly summarize value if role == "a19"
scalar f44 = r(mean)
display "A19 = " %20.6f f44
* f45 = A20; expected 473784.3
quietly summarize value if role == "a20"
scalar f45 = r(mean)
display "A20 = " %20.6f f45
* f46 = A21; expected 463258.9
quietly summarize value if role == "a21"
scalar f46 = r(mean)
display "A21 = " %20.6f f46
* f47 = A22; expected 449183.0
quietly summarize value if role == "a22"
scalar f47 = r(mean)
display "A22 = " %20.6f f47
* f48 = A23; expected 433360.2
quietly summarize value if role == "a23"
scalar f48 = r(mean)
display "A23 = " %20.6f f48
* f49 = nb17; expected 10.0
quietly summarize value if role == "b17"
scalar f49 = r(N)
display "nb17 = " %20.6f f49
* f50 = na17; expected 10.0
quietly summarize value if role == "a17"
scalar f50 = r(N)
display "na17 = " %20.6f f50
