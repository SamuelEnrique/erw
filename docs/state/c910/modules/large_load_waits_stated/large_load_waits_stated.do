* ERW Research, large_load_waits_stated: reproduces the card's counts from its CSV

* Counts only: the statements are not added, averaged or ranked

clear all

import delimited "erw_2026_research_large_load_waits_stated.csv", varnames(6) rowrange(7) stringcols(_all) bindquote(strict) clear

destring page, replace force

display "statements=" _N

count if wait_basis == "measured"

display "measured=" r(N)

count if wait_basis == "expected"

display "expected=" r(N)

count if wait_basis == "general statement"

display "general_statement=" r(N)

count if wait_basis == "what happened, no duration written"

display "no_duration_written=" r(N)

egen long document = group(source_url)

quietly summarize document

display "documents=" r(max)

egen long entity = group(parties)

quietly summarize entity

display "entities=" r(max)

gen double day = date(event_date, "YMD")

quietly summarize day

display "oldest_document=" %tdCCYY-NN-DD r(min)

display "newest_document=" %tdCCYY-NN-DD r(max)

list stage_class wait_basis duration_as_stated parties event_date, noobs
