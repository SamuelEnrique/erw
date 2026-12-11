# Chain 880: CAISO NP15 and SP15 day-ahead hourly prices, 1 January to 30 September Pacific time, 2025 and 2026.
# Pacific 1 Jan 00:00 = 08:00Z; 1 Oct 00:00 (daylight time) = 07:00Z. Prints mean of each hub and of both hubs pooled.
BEGIN{FS=","}
$2=="lmp_dam" && ($1=="caiso:TH_NP15_GEN-APND" || $1=="caiso:TH_SP15_GEN-APND") {
  for (y=2025; y<=2026; y++) { lo=y "-01-01T08:00:00Z"; hi=y "-10-01T07:00:00Z";
    if ($3>=lo && $3<hi) { k=$1 SUBSEP y; s[k]+=$4; n[k]++; s["all" SUBSEP y]+=$4; n["all" SUBSEP y]++ } } }
END{ for (k in s) { split(k,a,SUBSEP); printf "%s %s hours=%d mean=%.3f\n", a[1], a[2], n[k], s[k]/n[k] } }
