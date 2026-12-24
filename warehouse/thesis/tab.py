"""Thesis Builder: one table of the warehouse, read whole (chain 975, session 31025). INTERNAL.

    from tab import read, values
    df, head = read("eia_uranium_supply_annual")      # head: the table's own header lines (what it is, its source, when retrieved)

A table that waits to land is read from its folder first: THESIS_TABLE_OVER, or the folder named in runs/tables_over.txt (course.py writes
it), then the folder THESIS_TABLES or the warehouse's own output. pandas comment="#" is not used: it cuts a line at a name that holds one.
"""
import io
import os
import re
import sys

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MAIN = "C:/Users/Shared/Documents/erw/warehouse/output"
HOWS = ("value", "last", "first", "sum", "mean", "min", "max", "count")


def folders():
    named = os.path.join(ROOT, "runs", "tables_over.txt")
    over = os.environ.get("THESIS_TABLE_OVER") or (open(named, encoding="utf-8").read().strip() if os.path.exists(named) else "")
    return [f for f in (over, os.environ.get("THESIS_TABLES") or MAIN) if f]


def path_of(name):
    if not re.fullmatch(r"[a-z0-9_]+", name):
        raise ValueError(f"{name!r} is not a table's name")
    for f in folders():
        p = os.path.join(f, name + ".csv")
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"no table {name} in {' or '.join(folders())}")


_KEPT = {}


def read(name):
    """(the table, its header lines)."""
    p = path_of(name)
    if p not in _KEPT:
        with open(p, encoding="utf-8") as f:
            lines = f.readlines()
        k = 0
        while k < len(lines) and lines[k].startswith("#"):
            k += 1
        _KEPT[p] = (pd.read_csv(io.StringIO("".join(lines[k:])), low_memory=False), [x.rstrip() for x in lines[:k]])
    return _KEPT[p]


def day_read(name):
    """The day a table was retrieved, by its own header, or None."""
    m = re.search(r"(?im)^# *retrieved:? *(20\d\d)-?(\d\d)-?(\d\d)", "\n".join(read(name)[1]))
    return "-".join(m.groups()) if m else None


def values(spec):
    """{period: value} of one series put together by period: table, entity, variable, by (year, month, quarter, day or all), how (one of
    HOWS), from and to (days, both included), times (a plain factor, such as 0.001). "value" wants one row a period and says so."""
    df, _ = read(spec["table"])
    d = df
    for k, v in dict(spec.get("where") or {}, **{k: spec[k] for k in ("entity", "variable") if spec.get(k) is not None}).items():
        if k not in d.columns:
            raise ValueError(f"{spec['table']} has no column {k}")
        want = {str(x) for x in (v if isinstance(v, list) else [v])}
        d = d[d[k].astype(str).isin(want)]
    if d.empty:
        raise ValueError(f"{spec['table']} has no row of {spec.get('entity')} | {spec.get('variable')}")
    ts = d["ts_utc"].astype(str) if "ts_utc" in d.columns else pd.Series([""] * len(d), index=d.index)
    keep = (ts.str[:10] >= str(spec.get("from") or "")) & (ts.str[:10] <= str(spec.get("to") or "9999"))
    d, ts = d[keep], ts[keep]
    by = spec.get("by") or "all"
    if by == "quarter":
        per = ts.str[:4] + "-Q" + ((ts.str[5:7].astype(int) + 2) // 3).astype(str)
    elif by in ("year", "month", "day"):
        per = ts.str[:{"year": 4, "month": 7, "day": 10}[by]]
    elif by == "all":
        per = pd.Series(["all"] * len(d), index=d.index)
    elif by in d.columns:
        per = d[by].astype(str)
    else:
        raise ValueError(f"by {by!r}: year, quarter, month, day, all or a column of the table")
    how = spec.get("how") or "value"
    if how not in HOWS:
        raise ValueError(f"how {how!r} is not one of {', '.join(HOWS)}")
    v = pd.to_numeric(d[spec.get("column") or "value"], errors="coerce")
    order = ts.argsort(kind="stable")
    g = v.iloc[order].groupby(per.iloc[order], sort=True)
    if how == "value":
        n = g.count()
        if (n > 1).any():
            raise ValueError(f"{spec['table']}: more than one row in {n[n > 1].index[0]}; say how (last, sum, mean ...)")
        how = "last"
    got = getattr(g, how)()
    t = float(spec.get("times") or 1)
    return {str(k): float(x) * t for k, x in got.items() if x == x}


if __name__ == "__main__":
    # python warehouse/thesis/tab.py TABLE [WORD]   its header, its series (those that hold WORD) with their first and last values
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    df_, head_ = read(sys.argv[1])
    print("\n".join(h[:400] for h in head_[:10]))
    print(df_.shape, list(df_.columns))
    if {"entity", "variable", "ts_utc", "value"} <= set(df_.columns):
        s = df_.sort_values("ts_utc")
        g_ = s.groupby(["entity", "variable"]).agg(n=("value", "size"), first=("ts_utc", "min"), last=("ts_utc", "max"), latest=("value", "last")).reset_index()
        if len(sys.argv) > 2:
            g_ = g_[(g_.entity.astype(str) + "|" + g_.variable.astype(str)).str.contains(sys.argv[2], case=False, regex=True)]
        pd.set_option("display.width", 220, "display.max_rows", 150, "display.max_colwidth", 70)
        print(g_.head(150).to_string(index=False))
    else:
        print(df_.head(12).to_string())
