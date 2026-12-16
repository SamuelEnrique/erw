* Reprint the figures of question q381 of chain 920 from q381.csv (Stata; not run here).
* Were there more strong storms on the sun hitting the Earth this year than in the years before, the kind that bring the northern lights far south?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q381.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = days_kp7_1932; expected 3.0
quietly summarize value if role == "d1932"
scalar f1 = r(N)
display "days_kp7_1932 = " %20.6f f1
* f2 = days_kp7_1933; expected 1.0
quietly summarize value if role == "d1933"
scalar f2 = r(N)
display "days_kp7_1933 = " %20.6f f2
* f3 = days_kp7_1936; expected 3.0
quietly summarize value if role == "d1936"
scalar f3 = r(N)
display "days_kp7_1936 = " %20.6f f3
* f4 = days_kp7_1937; expected 10.0
quietly summarize value if role == "d1937"
scalar f4 = r(N)
display "days_kp7_1937 = " %20.6f f4
* f5 = days_kp7_1938; expected 18.0
quietly summarize value if role == "d1938"
scalar f5 = r(N)
display "days_kp7_1938 = " %20.6f f5
* f6 = days_kp7_1939; expected 17.0
quietly summarize value if role == "d1939"
scalar f6 = r(N)
display "days_kp7_1939 = " %20.6f f6
* f7 = days_kp7_1940; expected 18.0
quietly summarize value if role == "d1940"
scalar f7 = r(N)
display "days_kp7_1940 = " %20.6f f7
* f8 = days_kp7_1941; expected 11.0
quietly summarize value if role == "d1941"
scalar f8 = r(N)
display "days_kp7_1941 = " %20.6f f8
* f9 = days_kp7_1942; expected 6.0
quietly summarize value if role == "d1942"
scalar f9 = r(N)
display "days_kp7_1942 = " %20.6f f9
* f10 = days_kp7_1943; expected 7.0
quietly summarize value if role == "d1943"
scalar f10 = r(N)
display "days_kp7_1943 = " %20.6f f10
* f11 = days_kp7_1944; expected 3.0
quietly summarize value if role == "d1944"
scalar f11 = r(N)
display "days_kp7_1944 = " %20.6f f11
* f12 = days_kp7_1945; expected 3.0
quietly summarize value if role == "d1945"
scalar f12 = r(N)
display "days_kp7_1945 = " %20.6f f12
* f13 = days_kp7_1946; expected 18.0
quietly summarize value if role == "d1946"
scalar f13 = r(N)
display "days_kp7_1946 = " %20.6f f13
* f14 = days_kp7_1947; expected 17.0
quietly summarize value if role == "d1947"
scalar f14 = r(N)
display "days_kp7_1947 = " %20.6f f14
* f15 = days_kp7_1948; expected 9.0
quietly summarize value if role == "d1948"
scalar f15 = r(N)
display "days_kp7_1948 = " %20.6f f15
* f16 = days_kp7_1949; expected 16.0
quietly summarize value if role == "d1949"
scalar f16 = r(N)
display "days_kp7_1949 = " %20.6f f16
* f17 = days_kp7_1950; expected 13.0
quietly summarize value if role == "d1950"
scalar f17 = r(N)
display "days_kp7_1950 = " %20.6f f17
* f18 = days_kp7_1951; expected 21.0
quietly summarize value if role == "d1951"
scalar f18 = r(N)
display "days_kp7_1951 = " %20.6f f18
* f19 = days_kp7_1952; expected 15.0
quietly summarize value if role == "d1952"
scalar f19 = r(N)
display "days_kp7_1952 = " %20.6f f19
* f20 = days_kp7_1953; expected 5.0
quietly summarize value if role == "d1953"
scalar f20 = r(N)
display "days_kp7_1953 = " %20.6f f20
* f21 = days_kp7_1954; expected 2.0
quietly summarize value if role == "d1954"
scalar f21 = r(N)
display "days_kp7_1954 = " %20.6f f21
* f22 = days_kp7_1955; expected 4.0
quietly summarize value if role == "d1955"
scalar f22 = r(N)
display "days_kp7_1955 = " %20.6f f22
* f23 = days_kp7_1956; expected 19.0
quietly summarize value if role == "d1956"
scalar f23 = r(N)
display "days_kp7_1956 = " %20.6f f23
* f24 = days_kp7_1957; expected 25.0
quietly summarize value if role == "d1957"
scalar f24 = r(N)
display "days_kp7_1957 = " %20.6f f24
* f25 = days_kp7_1958; expected 18.0
quietly summarize value if role == "d1958"
scalar f25 = r(N)
display "days_kp7_1958 = " %20.6f f25
* f26 = days_kp7_1959; expected 20.0
quietly summarize value if role == "d1959"
scalar f26 = r(N)
display "days_kp7_1959 = " %20.6f f26
* f27 = days_kp7_1960; expected 27.0
quietly summarize value if role == "d1960"
scalar f27 = r(N)
display "days_kp7_1960 = " %20.6f f27
* f28 = days_kp7_1961; expected 14.0
quietly summarize value if role == "d1961"
scalar f28 = r(N)
display "days_kp7_1961 = " %20.6f f28
* f29 = days_kp7_1962; expected 1.0
quietly summarize value if role == "d1962"
scalar f29 = r(N)
display "days_kp7_1962 = " %20.6f f29
* f30 = days_kp7_1963; expected 10.0
quietly summarize value if role == "d1963"
scalar f30 = r(N)
display "days_kp7_1963 = " %20.6f f30
* f31 = days_kp7_1964; expected 2.0
quietly summarize value if role == "d1964"
scalar f31 = r(N)
display "days_kp7_1964 = " %20.6f f31
* f32 = days_kp7_1965; expected 2.0
quietly summarize value if role == "d1965"
scalar f32 = r(N)
display "days_kp7_1965 = " %20.6f f32
* f33 = days_kp7_1966; expected 8.0
quietly summarize value if role == "d1966"
scalar f33 = r(N)
display "days_kp7_1966 = " %20.6f f33
* f34 = days_kp7_1967; expected 9.0
quietly summarize value if role == "d1967"
scalar f34 = r(N)
display "days_kp7_1967 = " %20.6f f34
* f35 = days_kp7_1968; expected 5.0
quietly summarize value if role == "d1968"
scalar f35 = r(N)
display "days_kp7_1968 = " %20.6f f35
* f36 = days_kp7_1969; expected 9.0
quietly summarize value if role == "d1969"
scalar f36 = r(N)
display "days_kp7_1969 = " %20.6f f36
* f37 = days_kp7_1970; expected 9.0
quietly summarize value if role == "d1970"
scalar f37 = r(N)
display "days_kp7_1970 = " %20.6f f37
* f38 = days_kp7_1971; expected 2.0
quietly summarize value if role == "d1971"
scalar f38 = r(N)
display "days_kp7_1971 = " %20.6f f38
* f39 = days_kp7_1972; expected 11.0
quietly summarize value if role == "d1972"
scalar f39 = r(N)
display "days_kp7_1972 = " %20.6f f39
* f40 = days_kp7_1973; expected 12.0
quietly summarize value if role == "d1973"
scalar f40 = r(N)
display "days_kp7_1973 = " %20.6f f40
* f41 = days_kp7_1974; expected 8.0
quietly summarize value if role == "d1974"
scalar f41 = r(N)
display "days_kp7_1974 = " %20.6f f41
* f42 = days_kp7_1975; expected 2.0
quietly summarize value if role == "d1975"
scalar f42 = r(N)
display "days_kp7_1975 = " %20.6f f42
* f43 = days_kp7_1976; expected 6.0
quietly summarize value if role == "d1976"
scalar f43 = r(N)
display "days_kp7_1976 = " %20.6f f43
* f44 = days_kp7_1977; expected 4.0
quietly summarize value if role == "d1977"
scalar f44 = r(N)
display "days_kp7_1977 = " %20.6f f44
* f45 = days_kp7_1978; expected 18.0
quietly summarize value if role == "d1978"
scalar f45 = r(N)
display "days_kp7_1978 = " %20.6f f45
* f46 = days_kp7_1979; expected 9.0
quietly summarize value if role == "d1979"
scalar f46 = r(N)
display "days_kp7_1979 = " %20.6f f46
* f47 = days_kp7_1980; expected 3.0
quietly summarize value if role == "d1980"
scalar f47 = r(N)
display "days_kp7_1980 = " %20.6f f47
* f48 = days_kp7_1981; expected 12.0
quietly summarize value if role == "d1981"
scalar f48 = r(N)
display "days_kp7_1981 = " %20.6f f48
* f49 = days_kp7_1982; expected 15.0
quietly summarize value if role == "d1982"
scalar f49 = r(N)
display "days_kp7_1982 = " %20.6f f49
* f50 = days_kp7_1983; expected 10.0
quietly summarize value if role == "d1983"
scalar f50 = r(N)
display "days_kp7_1983 = " %20.6f f50
* f51 = days_kp7_1984; expected 11.0
quietly summarize value if role == "d1984"
scalar f51 = r(N)
display "days_kp7_1984 = " %20.6f f51
* f52 = days_kp7_1985; expected 6.0
quietly summarize value if role == "d1985"
scalar f52 = r(N)
display "days_kp7_1985 = " %20.6f f52
* f53 = days_kp7_1986; expected 5.0
quietly summarize value if role == "d1986"
scalar f53 = r(N)
display "days_kp7_1986 = " %20.6f f53
* f54 = days_kp7_1987; expected 1.0
quietly summarize value if role == "d1987"
scalar f54 = r(N)
display "days_kp7_1987 = " %20.6f f54
* f55 = days_kp7_1988; expected 8.0
quietly summarize value if role == "d1988"
scalar f55 = r(N)
display "days_kp7_1988 = " %20.6f f55
* f56 = days_kp7_1989; expected 13.0
quietly summarize value if role == "d1989"
scalar f56 = r(N)
display "days_kp7_1989 = " %20.6f f56
* f57 = days_kp7_1990; expected 12.0
quietly summarize value if role == "d1990"
scalar f57 = r(N)
display "days_kp7_1990 = " %20.6f f57
* f58 = days_kp7_1991; expected 27.0
quietly summarize value if role == "d1991"
scalar f58 = r(N)
display "days_kp7_1991 = " %20.6f f58
* f59 = days_kp7_1992; expected 12.0
quietly summarize value if role == "d1992"
scalar f59 = r(N)
display "days_kp7_1992 = " %20.6f f59
* f60 = days_kp7_1993; expected 6.0
quietly summarize value if role == "d1993"
scalar f60 = r(N)
display "days_kp7_1993 = " %20.6f f60
* f61 = days_kp7_1994; expected 11.0
quietly summarize value if role == "d1994"
scalar f61 = r(N)
display "days_kp7_1994 = " %20.6f f61
* f62 = days_kp7_1995; expected 2.0
quietly summarize value if role == "d1995"
scalar f62 = r(N)
display "days_kp7_1995 = " %20.6f f62
* f63 = days_kp7_1996; expected 2.0
quietly summarize value if role == "d1996"
scalar f63 = r(N)
display "days_kp7_1996 = " %20.6f f63
* f64 = days_kp7_1997; expected 4.0
quietly summarize value if role == "d1997"
scalar f64 = r(N)
display "days_kp7_1997 = " %20.6f f64
* f65 = days_kp7_1998; expected 6.0
quietly summarize value if role == "d1998"
scalar f65 = r(N)
display "days_kp7_1998 = " %20.6f f65
* f66 = days_kp7_1999; expected 5.0
quietly summarize value if role == "d1999"
scalar f66 = r(N)
display "days_kp7_1999 = " %20.6f f66
* f67 = days_kp7_2000; expected 14.0
quietly summarize value if role == "d2000"
scalar f67 = r(N)
display "days_kp7_2000 = " %20.6f f67
* f68 = days_kp7_2001; expected 14.0
quietly summarize value if role == "d2001"
scalar f68 = r(N)
display "days_kp7_2001 = " %20.6f f68
* f69 = days_kp7_2002; expected 9.0
quietly summarize value if role == "d2002"
scalar f69 = r(N)
display "days_kp7_2002 = " %20.6f f69
* f70 = days_kp7_2003; expected 10.0
quietly summarize value if role == "d2003"
scalar f70 = r(N)
display "days_kp7_2003 = " %20.6f f70
* f71 = days_kp7_2004; expected 10.0
quietly summarize value if role == "d2004"
scalar f71 = r(N)
display "days_kp7_2004 = " %20.6f f71
* f72 = days_kp7_2005; expected 15.0
quietly summarize value if role == "d2005"
scalar f72 = r(N)
display "days_kp7_2005 = " %20.6f f72
* f73 = days_kp7_2006; expected 3.0
quietly summarize value if role == "d2006"
scalar f73 = r(N)
display "days_kp7_2006 = " %20.6f f73
* f74 = days_kp7_2010; expected 1.0
quietly summarize value if role == "d2010"
scalar f74 = r(N)
display "days_kp7_2010 = " %20.6f f74
* f75 = days_kp7_2011; expected 3.0
quietly summarize value if role == "d2011"
scalar f75 = r(N)
display "days_kp7_2011 = " %20.6f f75
* f76 = days_kp7_2012; expected 2.0
quietly summarize value if role == "d2012"
scalar f76 = r(N)
display "days_kp7_2012 = " %20.6f f76
* f77 = days_kp7_2013; expected 2.0
quietly summarize value if role == "d2013"
scalar f77 = r(N)
display "days_kp7_2013 = " %20.6f f77
* f78 = days_kp7_2015; expected 6.0
quietly summarize value if role == "d2015"
scalar f78 = r(N)
display "days_kp7_2015 = " %20.6f f78
* f79 = days_kp7_2017; expected 3.0
quietly summarize value if role == "d2017"
scalar f79 = r(N)
display "days_kp7_2017 = " %20.6f f79
* f80 = days_kp7_2018; expected 1.0
quietly summarize value if role == "d2018"
scalar f80 = r(N)
display "days_kp7_2018 = " %20.6f f80
* f81 = days_kp7_2021; expected 2.0
quietly summarize value if role == "d2021"
scalar f81 = r(N)
display "days_kp7_2021 = " %20.6f f81
* f82 = days_kp7_2023; expected 5.0
quietly summarize value if role == "d2023"
scalar f82 = r(N)
display "days_kp7_2023 = " %20.6f f82
* f83 = days_kp7_2024; expected 13.0
quietly summarize value if role == "d2024"
scalar f83 = r(N)
display "days_kp7_2024 = " %20.6f f83
* f84 = days_kp7_2025; expected 8.0
quietly summarize value if role == "d2025"
scalar f84 = r(N)
display "days_kp7_2025 = " %20.6f f84
* f85 = days_kp7_2026; expected 7.0
quietly summarize value if role == "d2026"
scalar f85 = r(N)
display "days_kp7_2026 = " %20.6f f85
