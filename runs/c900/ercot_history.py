"""Chain 900, part E (session 21014): ERCOT's approved-to-energize MW, the public table's rows and the internal table's
together, in date order, with the change between documents and per year. No request.
    python runs/c900/ercot_history.py --root C:/Users/Shared/Documents/erw"""
import argparse, csv, datetime as dt, os

ap = argparse.ArgumentParser(); ap.add_argument("--root", required=True); a = ap.parse_args()
def rows(p):
    lines = [ln for ln in open(p, encoding="utf-8").read().splitlines() if not ln.startswith("#")]
    return list(csv.DictReader(lines))
pub = rows(os.path.join(a.root, "warehouse", "output", "ercot_large_load_status.csv"))
new = rows(os.path.join(a.root, "warehouse", "output", "analysis_internal", "ercot_large_load_overview.csv"))
for var in ("approved_to_energize_mw", "observed_nonsimultaneous_peak_mw"):
    pts = sorted({(r["ts_utc"][:10], float(r["value"]), "public" if r in pub else "internal") for r in pub + new if r["variable"] == var})
    print(f"{var}: {len(pts)} dated documents")
    prev = None
    for d, v, where in pts:
        ch = "" if prev is None else f"  change {v - prev[1]:+,.0f} MW over {(dt.date.fromisoformat(d) - dt.date.fromisoformat(prev[0])).days} days"
        print(f"  {d} {v:>8,.0f} ({where}){ch}")
        prev = (d, v)
    if var == "approved_to_energize_mw" and len(pts) > 1:
        (d0, v0, _), (d1, v1, _) = pts[0], pts[-1]
        days = (dt.date.fromisoformat(d1) - dt.date.fromisoformat(d0)).days
        print(f"  first to last: {v1 - v0:+,.0f} MW over {days} days, {365.25 * (v1 - v0) / days:,.0f} MW a year")
        last = [p for p in pts if p[1] == v1]
        print(f"  unchanged at {v1:,.0f} MW from {last[0][0]} to {last[-1][0]} ({len(last)} documents)")
