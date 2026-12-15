"""Reprint the figures of question q72 of chain 920 from q72.csv alone.

Which month of 2026 had the most coal in the mix, and which the least?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q72.py [q72.csv]
"""
import csv, os, sys

SPEC = [["sum", "all_202501", "all_202501"], ["sum", "coal_202501", "coal_202501"], ["share", "coal_share_202501", "coal_202501", "all_202501"], ["sum", "all_202502", "all_202502"], ["sum", "coal_202502", "coal_202502"], ["share", "coal_share_202502", "coal_202502", "all_202502"], ["sum", "all_202503", "all_202503"], ["sum", "coal_202503", "coal_202503"], ["share", "coal_share_202503", "coal_202503", "all_202503"], ["sum", "all_202504", "all_202504"], ["sum", "coal_202504", "coal_202504"], ["share", "coal_share_202504", "coal_202504", "all_202504"], ["sum", "all_202505", "all_202505"], ["sum", "coal_202505", "coal_202505"], ["share", "coal_share_202505", "coal_202505", "all_202505"], ["sum", "all_202506", "all_202506"], ["sum", "coal_202506", "coal_202506"], ["share", "coal_share_202506", "coal_202506", "all_202506"], ["sum", "all_202507", "all_202507"], ["sum", "coal_202507", "coal_202507"], ["share", "coal_share_202507", "coal_202507", "all_202507"], ["sum", "all_202508", "all_202508"], ["sum", "coal_202508", "coal_202508"], ["share", "coal_share_202508", "coal_202508", "all_202508"], ["sum", "all_202509", "all_202509"], ["sum", "coal_202509", "coal_202509"], ["share", "coal_share_202509", "coal_202509", "all_202509"], ["sum", "all_202601", "all_202601"], ["sum", "coal_202601", "coal_202601"], ["share", "coal_share_202601", "coal_202601", "all_202601"], ["sum", "all_202602", "all_202602"], ["sum", "coal_202602", "coal_202602"], ["share", "coal_share_202602", "coal_202602", "all_202602"], ["sum", "all_202603", "all_202603"], ["sum", "coal_202603", "coal_202603"], ["share", "coal_share_202603", "coal_202603", "all_202603"], ["sum", "all_202604", "all_202604"], ["sum", "coal_202604", "coal_202604"], ["share", "coal_share_202604", "coal_202604", "all_202604"], ["sum", "all_202605", "all_202605"], ["sum", "coal_202605", "coal_202605"], ["share", "coal_share_202605", "coal_202605", "all_202605"], ["sum", "all_202606", "all_202606"], ["sum", "coal_202606", "coal_202606"], ["share", "coal_share_202606", "coal_202606", "all_202606"], ["sum", "all_202607", "all_202607"], ["sum", "coal_202607", "coal_202607"], ["share", "coal_share_202607", "coal_202607", "all_202607"], ["sum", "all_202608", "all_202608"], ["sum", "coal_202608", "coal_202608"], ["share", "coal_share_202608", "coal_202608", "all_202608"], ["sum", "all_202609", "all_202609"], ["sum", "coal_202609", "coal_202609"], ["share", "coal_share_202609", "coal_202609", "all_202609"]]
EXPECTED = {"all_202501": 402013089.79, "coal_202501": 82936717.3, "coal_share_202501": 20.630352445320558, "all_202502": 338691755.59, "coal_202502": 62127879.07, "coal_share_202502": 18.343487269648307, "all_202503": 333396778.12, "coal_202503": 49120641.81, "coal_share_202503": 14.733388272972434, "all_202504": 320773333.47, "coal_202504": 45545415.92, "coal_share_202504": 14.198629115240834, "all_202505": 345569321.15999997, "coal_202505": 48565732.76, "coal_share_202505": 14.053832266410557, "all_202506": 395109008.76, "coal_202506": 64293908.36, "coal_share_202506": 16.272448092686716, "all_202507": 446243573.3, "coal_202507": 80015195.21, "coal_share_202507": 17.930834189562095, "all_202508": 420651374.77, "coal_202508": 69563493.71, "coal_share_202508": 16.537089352919697, "all_202509": 368432055.59000003, "coal_202509": 58161402.18, "coal_share_202509": 15.78619484856209, "all_202601": 399301757.93, "coal_202601": 72396076.47, "coal_share_202601": 18.130668105571292, "all_202602": 342712913.24, "coal_202602": 55695753.63, "coal_share_202602": 16.25143129374777, "all_202603": 349451482.38, "coal_202603": 43696277.72, "coal_share_202603": 12.504247348558636, "all_202604": 328855215.44, "coal_202604": 39660558.15, "coal_share_202604": 12.060188279798199, "all_202605": 353845022.39, "coal_202605": 45048751.59, "coal_share_202605": 12.731209636841603, "all_202606": 397565958.56, "coal_202606": 55534434.6, "coal_share_202606": 13.968609083420516, "all_202607": 451966701.13, "coal_202607": 75639316.79, "coal_share_202607": 16.735595034078347, "all_202608": 449405554.71, "coal_202608": 70937356.58, "coal_share_202608": 15.784708452430158, "all_202609": 394918363.45, "coal_202609": 64285203.14, "coal_share_202609": 16.278099245222627}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q72.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
