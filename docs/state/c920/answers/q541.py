"""Reprint the figures of question q541 of chain 920 from q541.csv alone.

Which state sends the most natural gas to the other states, against ten years ago?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q541.py [q541.csv]
"""
import csv, os, sys

SPEC = [["argmin", "top_sender_2024", "net_2024"], ["min", "top_net_recv_2024", "net_2024"], ["scale", "top_net_sent_mmcf_2024", "top_net_recv_2024", -1], ["val", "pa_net_recv_2024", "pa_2024"], ["scale", "pa_net_sent_mmcf_2024", "pa_net_recv_2024", -1], ["val", "tx_net_recv_2024", "tx_2024"], ["scale", "tx_net_sent_mmcf_2024", "tx_net_recv_2024", -1], ["argmin", "top_sender_2014", "net_2014"], ["min", "top_net_recv_2014", "net_2014"], ["scale", "top_net_sent_mmcf_2014", "top_net_recv_2014", -1], ["val", "pa_net_recv_2014", "pa_2014"], ["scale", "pa_net_sent_mmcf_2014", "pa_net_recv_2014", -1], ["val", "tx_net_recv_2014", "tx_2014"], ["scale", "tx_net_sent_mmcf_2014", "tx_net_recv_2014", -1]]
EXPECTED = {"top_sender_2024": "PA", "top_net_recv_2024": -5459482.0, "top_net_sent_mmcf_2024": 5459482.0, "pa_net_recv_2024": -5459482.0, "pa_net_sent_mmcf_2024": 5459482.0, "tx_net_recv_2024": -3027897.0, "tx_net_sent_mmcf_2024": 3027897.0, "top_sender_2014": "PA", "top_net_recv_2014": -2851908.0, "top_net_sent_mmcf_2014": 2851908.0, "pa_net_recv_2014": -2851908.0, "pa_net_sent_mmcf_2014": 2851908.0, "tx_net_recv_2014": -2669863.0, "tx_net_sent_mmcf_2014": 2669863.0}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q541.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
