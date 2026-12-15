"""Chain 906, Part D: what a ready niche's charts read with and without THESIS_TABLE_OVER (the corrected copies chain
905's runs read in place of three warehouse tables until window 1 lands row 58 of window 2's landing file). A run
started from the site sets no override and reads the warehouse's own table. For each drawable series of the nine niches
the fit check passes whose table has a corrected copy: both pulls, side by side. No model call, no request.

Usage: python runs/c906/override_effect.py --in-dir C:/Users/Shared/Documents/erw/warehouse/output --over runs/c875/tables
"""
import argparse
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for k in [k for k in os.environ if "ANTHROPIC" in k]:
    os.environ.pop(k)
os.environ.pop("THESIS_TABLE_OVER", None)
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import run as rn  # noqa: E402

ft, sr = rn.ft, rn.sr


def pull(e, in_dir, over):
    if over:
        os.environ["THESIS_TABLE_OVER"] = over
    else:
        os.environ.pop("THESIS_TABLE_OVER", None)
    try:
        return sr.pull(dict(e), sr.Count(None), in_dir)
    finally:
        os.environ.pop("THESIS_TABLE_OVER", None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--over", required=True)
    a = ap.parse_args()
    over = os.path.abspath(a.over)
    corrected = {f[:-4] for f in os.listdir(over) if f.endswith(".csv")}
    today = dt.datetime.now(dt.timezone.utc).date()
    cat = [e for e in sr.catalog(a.in_dir) if not rn.HELD_SERIES.search(f"{e['id']} {e.get('title', '')}")
           and not rn.NOT_SHOWN_SUBJECT.search(f"{e['id']} {e.get('title', '')}".replace("_", " "))]
    by_id = {e["id"]: e for e in cat}
    for r in ft.rank(cat, today, a.in_dir):
        if not r["ok"]:
            continue
        for f in r["drawable"]:
            e = by_id.get(f["id"])
            if not e or e.get("table") not in corrected:
                continue
            with_, without = pull(e, a.in_dir, over), pull(e, a.in_dir, "")
            pw = {p[0]: p[1] for p in with_["points"] if p[1] is not None}
            po = {p[0]: p[1] for p in without["points"] if p[1] is not None}
            print(f"{r['key']}: {f['id']}")
            print(f"  corrected copy: {len(pw)} values, {min(pw)} to {max(pw)}; the warehouse's own: {len(po)} values, {min(po)} to {max(po)}")
            for p in sorted(set(pw) | set(po))[-8:]:
                print(f"  {p}: corrected {pw.get(p, '-')}, warehouse {po.get(p, '-')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
