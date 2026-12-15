"""Chain 906, Part D: the fit check of every listed niche on a later day, on today's tables (no row added), as a run
filters its catalog (held grids and, while BATTERIES_SHOWN is off, batteries; warehouse/thesis/run.py). Says which
niches would still fit on that day and which own series would no longer be current. No model call, no request.

Usage: THESIS_TABLE_OVER=... python runs/c906/fit_on_day.py --in-dir C:/Users/Shared/Documents/erw/warehouse/output --day 2027-01-01
"""
import argparse
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for k in [k for k in os.environ if "ANTHROPIC" in k]:
    os.environ.pop(k)
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import run as rn  # noqa: E402

ft, sr = rn.ft, rn.sr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--day", required=True)
    a = ap.parse_args()
    day = dt.date.fromisoformat(a.day)
    today = dt.datetime.now(dt.timezone.utc).date()
    cat = [e for e in sr.catalog(a.in_dir) if not rn.HELD_SERIES.search(f"{e['id']} {e.get('title', '')}")
           and not rn.NOT_SHOWN_SUBJECT.search(f"{e['id']} {e.get('title', '')}".replace("_", " "))]
    now = {r["key"]: r for r in ft.rank(cat, today, a.in_dir)}
    later = {r["key"]: r for r in ft.rank(cat, day, a.in_dir)}
    for key, r in now.items():
        l_ = later[key]
        lost = sorted({f["id"] for f in r["drawable"]} - {f["id"] for f in l_["drawable"]})
        print(f"{key}: today {'fits' if r['ok'] else 'refused'} ({len(r['drawable'])} drawable); on {day} "
              f"{'fits' if l_['ok'] else 'REFUSED'} ({len(l_['drawable'])} drawable)" + (f"; no longer drawn: {', '.join(lost)}" if lost else ""))
    print(f"{sum(1 for r in now.values() if r['ok'])} fit today; {sum(1 for r in later.values() if r['ok'])} on {day}, on today's tables")
    return 0


if __name__ == "__main__":
    sys.exit(main())
