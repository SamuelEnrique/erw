"""Reprint the figures of question q391 of chain 920 from q391.csv alone.

How much power have the big new users, data centres among them, asked Texas's grid for, against the most Texas has ever used at once?
Expected (route 1, build.py): see EXPECTED below. Uses the csv module only.
Usage: python q391.py [q391.csv]
"""
import csv, os, sys

SPEC = [["val", "approved_to_energize_mw_newest", "n_approved_to_energize_mw"], ["val", "observed_nonsimultaneous_peak_mw_newest", "n_observed_nonsimultaneous_peak_mw"], ["val", "observed_simultaneous_peak_mw_newest", "n_observed_simultaneous_peak_mw"], ["val", "new_submissions_mw_newest", "n_new_submissions_mw"], ["val", "new_submissions_count_newest", "n_new_submissions_count"], ["val", "approved_to_energize_mw_first", "ap_first"], ["count", "approved_to_energize_mw_reports", "ap_all"], ["val", "observed_simultaneous_peak_mw_first", "sim_first"], ["count", "observed_simultaneous_peak_mw_reports", "sim_all"], ["pct", "approved_change", "approved_to_energize_mw_newest", "approved_to_energize_mw_first"], ["pct", "simultaneous_change", "observed_simultaneous_peak_mw_newest", "observed_simultaneous_peak_mw_first"], ["val", "ercot_record_mw", "peak"], ["share", "submissions_over_record", "new_submissions_mw_newest", "ercot_record_mw"], ["share", "approved_over_record", "approved_to_energize_mw_newest", "ercot_record_mw"]]
EXPECTED = {"approved_to_energize_mw_newest": 8927.0, "observed_nonsimultaneous_peak_mw_newest": 3900.0, "observed_simultaneous_peak_mw_newest": 3675.0, "new_submissions_mw_newest": 140000.0, "new_submissions_count_newest": 137.0, "approved_to_energize_mw_first": 6874.0, "approved_to_energize_mw_reports": 12.0, "observed_simultaneous_peak_mw_first": 3441.0, "observed_simultaneous_peak_mw_reports": 12.0, "approved_change": 29.866162350887393, "simultaneous_change": 6.800348735832618, "ercot_record_mw": 91133.727696, "submissions_over_record": 153.62040326826752, "approved_over_record": 9.7954952855416}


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
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "q391.csv")
    got = compute(rows(path), SPEC)
    bad = 0
    for k, v in got.items():
        e = EXPECTED[k]
        ok = (v == e) if isinstance(v, str) or isinstance(e, str) else abs(v - e) <= 1e-6 * max(1.0, abs(e))
        bad += (not ok)
        print(f"{k} = {v}" + ("" if ok else f"   EXPECTED {e}"))
    sys.exit(1 if bad else 0)
