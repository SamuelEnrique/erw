"""Reprint the figures of question q440 of chain 920 from q440.csv alone.

How much more electricity does the government's outlook expect the country to use in 2050 than now?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q440.py [q440.csv]
"""
import csv, os, sys

SPEC = [["val", "mwh_2025_altelec", "altelec2025"], ["val", "mwh_2050_altelec", "altelec2050"], ["pct", "change_altelec", "mwh_2050_altelec", "mwh_2025_altelec"], ["val", "mwh_2025_alttrnp", "alttrnp2025"], ["val", "mwh_2050_alttrnp", "alttrnp2050"], ["pct", "change_alttrnp", "mwh_2050_alttrnp", "mwh_2025_alttrnp"], ["val", "mwh_2025_cb2026", "cb20262025"], ["val", "mwh_2050_cb2026", "cb20262050"], ["pct", "change_cb2026", "mwh_2050_cb2026", "mwh_2025_cb2026"], ["val", "mwh_2025_electrnp", "electrnp2025"], ["val", "mwh_2050_electrnp", "electrnp2050"], ["pct", "change_electrnp", "mwh_2050_electrnp", "mwh_2025_electrnp"], ["val", "mwh_2025_highZTC", "highZTC2025"], ["val", "mwh_2050_highZTC", "highZTC2050"], ["pct", "change_highZTC", "mwh_2050_highZTC", "mwh_2025_highZTC"], ["val", "mwh_2025_higheldmd", "higheldmd2025"], ["val", "mwh_2050_higheldmd", "higheldmd2050"], ["pct", "change_higheldmd", "mwh_2050_higheldmd", "mwh_2025_higheldmd"], ["val", "mwh_2025_highogs", "highogs2025"], ["val", "mwh_2050_highogs", "highogs2050"], ["pct", "change_highogs", "mwh_2050_highogs", "mwh_2025_highogs"], ["val", "mwh_2025_hm2026", "hm20262025"], ["val", "mwh_2050_hm2026", "hm20262050"], ["pct", "change_hm2026", "mwh_2050_hm2026", "mwh_2025_hm2026"], ["val", "mwh_2025_lm2026", "lm20262025"], ["val", "mwh_2050_lm2026", "lm20262050"], ["pct", "change_lm2026", "mwh_2050_lm2026", "mwh_2025_lm2026"], ["val", "mwh_2025_lowZTC", "lowZTC2025"], ["val", "mwh_2050_lowZTC", "lowZTC2050"], ["pct", "change_lowZTC", "mwh_2050_lowZTC", "mwh_2025_lowZTC"], ["val", "mwh_2025_lowogs", "lowogs2025"], ["val", "mwh_2050_lowogs", "lowogs2050"], ["pct", "change_lowogs", "mwh_2050_lowogs", "mwh_2025_lowogs"]]
EXPECTED = {"mwh_2025_altelec": 4298274414.0, "mwh_2050_altelec": 6031317383.0, "change_altelec": 40.31950504033128, "mwh_2025_alttrnp": 4298184082.0, "mwh_2050_alttrnp": 5439089355.0, "change_alttrnp": 26.543890425212368, "mwh_2025_cb2026": 4298273438.0, "mwh_2050_cb2026": 5995214844.0, "change_cb2026": 39.47960571790872, "mwh_2025_electrnp": 4298182617.0, "mwh_2050_electrnp": 5477446777.0, "change_electrnp": 27.436343801117747, "mwh_2025_highZTC": 4298280762.0, "mwh_2050_highZTC": 5990945312.0, "change_highZTC": 39.38003689671494, "mwh_2025_higheldmd": 4298276855.0, "mwh_2050_higheldmd": 6469613770.0, "change_higheldmd": 50.51645085341996, "mwh_2025_highogs": 4298273438.0, "mwh_2050_highogs": 6104432617.0, "change_highogs": 42.02057419223686, "mwh_2025_hm2026": 4299468750.0, "mwh_2050_hm2026": 6343937988.0, "change_hm2026": 47.55167107564162, "mwh_2025_lm2026": 4296988281.0, "mwh_2050_lm2026": 5677584473.0, "change_lm2026": 32.12939160445431, "mwh_2025_lowZTC": 4298280762.0, "mwh_2050_lowZTC": 6024969727.0, "change_lowZTC": 40.171618854338575, "mwh_2025_lowogs": 4298274414.0, "mwh_2050_lowogs": 5794699219.0, "change_lowogs": 34.81454790615424}


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def compute(rows, spec):
    by = {}
    for r in rows:
        by.setdefault(r["role"], []).append(r)
    f = {}
    for s in spec:
        op, name = s[0], s[1]
        if op in ("sum", "mean", "val", "max", "min", "count", "argmax", "argmin"):
            vals = [float(r["value"]) for r in by[s[2]]]
            if op == "sum": f[name] = sum(vals)
            elif op == "mean": f[name] = sum(vals) / len(vals)
            elif op == "val":
                assert len(vals) == 1, (name, len(vals)); f[name] = vals[0]
            elif op == "max": f[name] = max(vals)
            elif op == "min": f[name] = min(vals)
            elif op == "count": f[name] = len(vals)
            elif op == "argmax":
                f[name] = max(by[s[2]], key=lambda r: float(r["value"]))["label"]
            elif op == "argmin":
                f[name] = min(by[s[2]], key=lambda r: float(r["value"]))["label"]
        elif op == "pct": f[name] = (f[s[2]] / f[s[3]] - 1) * 100
        elif op == "share": f[name] = f[s[2]] / f[s[3]] * 100
        elif op == "diff": f[name] = f[s[2]] - f[s[3]]
        elif op == "ratio": f[name] = f[s[2]] / f[s[3]]
        elif op == "scale": f[name] = f[s[2]] * s[3]
        elif op == "rank":
            key = [float(r["value"]) for r in by[s[2]] if r["label"] == s[3]]
            assert len(key) == 1, (name, s[3])
            f[name] = 1 + sum(1 for r in by[s[2]] if float(r["value"]) < key[0])
        else:
            raise ValueError(op)
    return f


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q440.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
