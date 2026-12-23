#!/bin/bash
# Third route, awk on the raw rows, no temperature, no fit: 8 am to noon and 5 to 9 pm (standard time) on 25 December against the mean of
# that year's Sundays before 22 December, for four grids. Usage: hand_check.sh <dem.csv: ba,ts,value,region>
TZ=UTC gawk -F, 'BEGIN{o["pjm"]=5;o["miso"]=6;o["erco"]=6;o["ciso"]=8}
($1 in o)&&substr($2,6,2)=="12"{t=mktime(substr($2,1,4)" "substr($2,6,2)" "substr($2,9,2)" "substr($2,12,2)" 00 00")-o[$1]*3600;m=strftime("%m",t);if(m!="12")next
y=strftime("%Y",t);d=strftime("%d",t)+0;h=strftime("%H",t)+0;w=strftime("%u",t);p=(h>=8&&h<12)?"am":(h>=17&&h<21)?"pm":"";if(p==""||y<2019||y>2025)next
if(d==25){x[$1,y,p]+=$3;nx[$1,y,p]++}else if(w==7&&d<22){s[$1,y,p]+=$3;ns[$1,y,p]++}}
END{for(b in o)for(y=2019;y<=2025;y++)if(nx[b,y,"am"]&&nx[b,y,"pm"]&&ns[b,y,"am"]&&ns[b,y,"pm"]){a=(x[b,y,"am"]/nx[b,y,"am"])/(s[b,y,"am"]/ns[b,y,"am"])*100-100;e=(x[b,y,"pm"]/nx[b,y,"pm"])/(s[b,y,"pm"]/ns[b,y,"pm"])*100-100;n++;k+=e<a;printf "%s %d %+.1f%% %+.1f%%\n",b,y,a,e}
print k" of "n" grid-years: the evening falls further than the morning"}' "$1"
