#!/bin/bash
# every AI power page at both widths, into runs/c1002/<dir>
cd /c/Users/lossa/Documents/erw-c1002; O=runs/c1002/$1; rm -f $O/log.txt; mkdir -p $O
for w in ${2:-1440 390}; do for H in niche,wait,sellers,late,map trends,cost,return,compare,exit rules,capital,investors,first,startups buyers,believe,unknown,sources; do bash runs/c1002/look.sh $H $O $w >> $O/log.txt 2>&1; done; done
