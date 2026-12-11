# Q28 route 2: mean of hourly day-ahead prices over Jan 1 to Sep 30 local time, from raw rows.
# usage: awk -F, -v ENT=<entity> -v VAR=<variable> -v A0=<utc start 2025> -v A1=<utc end 2025> -v B0=... -v B1=... -f hubs_route2.awk file
/^#/ { next }
$1 != ENT || $2 != VAR { next }
{
  t = $3
  if (t >= A0 && t < A1) { if (!(t in seenA)) { seenA[t] = 1; sa += $4; na++ } else dupA++ }
  if (t >= B0 && t < B1) { if (!(t in seenB)) { seenB[t] = 1; sb += $4; nb++ } else dupB++ }
}
END {
  printf "%s 2025 hours %d mean %.3f dups %d\n", ENT, na, sa / na, dupA
  printf "%s 2026 hours %d mean %.3f dups %d\n", ENT, nb, sb / nb, dupB
}
