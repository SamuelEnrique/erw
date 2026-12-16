* Reprint the figures of question q495 of chain 920 from q495.csv (Stata; not run here).
* How many new reactors have companies asked the regulator to build, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q495.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = applications; expected 6.0
quietly summarize value if role == "app"
scalar f1 = r(N)
display "applications = " %20.6f f1
* f2 = kind_construction_permit_application; expected 4.0
quietly summarize value if role == "kind_construction_permit_application"
scalar f2 = r(N)
display "kind_construction_permit_application = " %20.6f f2
* f3 = kind_early_site_permit_application; expected 1.0
quietly summarize value if role == "kind_early_site_permit_application"
scalar f3 = r(N)
display "kind_early_site_permit_application = " %20.6f f3
* f4 = kind_limited_work_authorization_application; expected 1.0
quietly summarize value if role == "kind_limited_work_authorization_application"
scalar f4 = r(N)
display "kind_limited_work_authorization_application = " %20.6f f4
