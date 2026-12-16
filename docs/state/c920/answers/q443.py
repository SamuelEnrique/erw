"""Reprint the figures of question q443 of chain 920 from q443.csv alone.

Which country makes the largest share of its electricity from wind and sun together, and where is the US?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q443.py [q443.csv]
"""
import csv, os, sys

SPEC = [["val", "tot_USA_2014", "tot_USA_2014"], ["sum", "ws_USA_2014", "ws_USA_2014"], ["sum", "wind_USA_2014", "wind_USA_2014"], ["share", "ws_share_USA_2014", "ws_USA_2014", "tot_USA_2014"], ["share", "wind_share_USA_2014", "wind_USA_2014", "tot_USA_2014"], ["val", "tot_USA_2024", "tot_USA_2024"], ["sum", "ws_USA_2024", "ws_USA_2024"], ["sum", "wind_USA_2024", "wind_USA_2024"], ["share", "ws_share_USA_2024", "ws_USA_2024", "tot_USA_2024"], ["share", "wind_share_USA_2024", "wind_USA_2024", "tot_USA_2024"], ["val", "tot_CAN_2014", "tot_CAN_2014"], ["sum", "ws_CAN_2014", "ws_CAN_2014"], ["sum", "wind_CAN_2014", "wind_CAN_2014"], ["share", "ws_share_CAN_2014", "ws_CAN_2014", "tot_CAN_2014"], ["share", "wind_share_CAN_2014", "wind_CAN_2014", "tot_CAN_2014"], ["val", "tot_CAN_2024", "tot_CAN_2024"], ["sum", "ws_CAN_2024", "ws_CAN_2024"], ["sum", "wind_CAN_2024", "wind_CAN_2024"], ["share", "ws_share_CAN_2024", "ws_CAN_2024", "tot_CAN_2024"], ["share", "wind_share_CAN_2024", "wind_CAN_2024", "tot_CAN_2024"], ["val", "tot_MEX_2014", "tot_MEX_2014"], ["sum", "ws_MEX_2014", "ws_MEX_2014"], ["sum", "wind_MEX_2014", "wind_MEX_2014"], ["share", "ws_share_MEX_2014", "ws_MEX_2014", "tot_MEX_2014"], ["share", "wind_share_MEX_2014", "wind_MEX_2014", "tot_MEX_2014"], ["val", "tot_MEX_2024", "tot_MEX_2024"], ["sum", "ws_MEX_2024", "ws_MEX_2024"], ["sum", "wind_MEX_2024", "wind_MEX_2024"], ["share", "ws_share_MEX_2024", "ws_MEX_2024", "tot_MEX_2024"], ["share", "wind_share_MEX_2024", "wind_MEX_2024", "tot_MEX_2024"]]
EXPECTED = {"tot_USA_2014": 4104796801.32, "ws_USA_2014": 210578971.79000002, "wind_USA_2014": 181655281.86, "ws_share_USA_2014": 5.130070548736616, "wind_share_USA_2014": 4.425439081456705, "tot_USA_2024": 4392552346.23, "ws_USA_2024": 755656318.27, "wind_USA_2024": 451904356.59, "ws_share_USA_2024": 17.20312608041104, "wind_share_USA_2024": 10.287967472439034, "tot_CAN_2014": 646188000.0, "ws_CAN_2014": 24414000.0, "wind_CAN_2014": 22315000.0, "ws_share_CAN_2014": 3.7781574402495868, "wind_share_CAN_2014": 3.4533293716379756, "tot_CAN_2024": 611344773.1999999, "ws_CAN_2024": 54211773.2, "wind_CAN_2024": 46361129.400000006, "ws_share_CAN_2024": 8.86762684110898, "wind_share_CAN_2024": 7.5834670438628375, "tot_MEX_2014": 301582700.0, "ws_MEX_2014": 6571700.0, "wind_MEX_2014": 6351000.0, "ws_share_MEX_2014": 2.1790706164511424, "wind_share_MEX_2014": 2.1058900261851887, "tot_MEX_2024": 386833963.495, "ws_MEX_2024": 43704840.400000006, "wind_MEX_2024": 19659217.1, "ws_share_MEX_2024": 11.298087687319862, "wind_share_MEX_2024": 5.082081449721026}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q443.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
