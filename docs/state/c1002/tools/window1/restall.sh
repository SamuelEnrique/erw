#!/bin/bash
cd /c/Users/lossa/Documents/erw-c1002; O=runs/c1002/fin; mkdir -p $O/lng $O/geo; rm -f $O/log.txt
for w in 1440 390; do
 PAGE=us-lng-export-terminals bash runs/c1002/look.sh niche,believe,trends,unit,capital,companies,unknown,sources $O/lng $w >> $O/log.txt 2>&1
 for H in niche,map,trends,wells,committee,exit,capital cost,return,compare,buyers,impair,investors,startups suppliers,first,toolmakers,believe,conditions,unknown,sources; do PAGE=next-generation-geothermal bash runs/c1002/look.sh $H $O/geo $w >> $O/log.txt 2>&1; done
done
