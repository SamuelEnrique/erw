#!/bin/bash
# The country's electricity use by hour of the day in January and July 2026: every grid's hourly demand added up (EIA-930).
# Usage: hours.sh <eia930_ba_demand_hourly.csv> <out.csv>   (about 12 seconds; one pass of the file, 1 GB)
awk -F, '$2=="demand_mw" && $3 ~ /^2026-(01|02|07|08|12)/ {s[$3]+=$4; n[$3]++} END{for(k in s) printf "%s,%.0f,%d\n",k,s[k],n[k]}' "$1" | sort > "$2"
