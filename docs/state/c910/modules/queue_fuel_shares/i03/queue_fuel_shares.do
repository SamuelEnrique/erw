* ERW Research, queue_fuel_shares: reproduces the card's shares from its CSV

clear all

import delimited "erw_2026_research_queue_fuel_shares.csv", varnames(7) rowrange(8) stringcols(_all) clear

destring mw hybrid, replace force

gen projects = 1

collapse (sum) mw projects hybrid, by(grid counted_as)

gen all_mw_row = mw if counted_as == "all"

gen all_projects_row = projects if counted_as == "all"

bysort grid: egen all_mw = max(all_mw_row)

bysort grid: egen all_projects = max(all_projects_row)

gen mw_share_pct = mw / all_mw * 100

gen projects_share_pct = projects / all_projects * 100

format mw %14.3f

format mw_share_pct projects_share_pct %12.6f

list grid counted_as projects mw mw_share_pct projects_share_pct hybrid, noobs
