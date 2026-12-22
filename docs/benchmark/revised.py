#!/usr/bin/env python3
"""The observations the archive holds with more than one value: what a publisher, or the ERW, has changed since the table was first kept.

Chain 980 part F. Reads only, from the private bucket erw-archive (warehouse/archive), so it runs on the data machine.
Usage: python docs/benchmark/revised.py <folder> <table> [<table> ...]      writes <folder>/revs/<table>.csv, every value kept, by run"""
import gzip, io, json, os, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")); sys.path.insert(0, os.path.join(ROOT, "warehouse", "archive"))
import archive as A

def one(t, out):
    b = A.Bucket(True); parts = sorted((o["name"][:-7], f"{t}/{m['name']}/{o['name']}", (o.get("metadata") or {}).get("size", 0)) for m in b.ls(t) for o in b.ls(f"{t}/{m['name']}") if o["name"].endswith(".csv.gz"))
    if sum(p[2] for p in parts) > 60e6: return t, "too large, not read"
    frames = []
    for _, p, _ in parts:
        d = pd.read_csv(io.BytesIO(gzip.decompress(b.get(p))), dtype=str, keep_default_na=False)
        if A.EXTRA in d.columns and d[A.EXTRA].ne("").any():
            x = pd.DataFrame([json.loads(v) if v else {} for v in d[A.EXTRA]], index=d.index); d = d.drop(columns=[A.EXTRA] + [c for c in x if c in d], errors="ignore").join(x)
        if "value" not in d or "ts_utc" not in d: return t, "not a series"
        d = d[d["_op"] == "upsert"] if "_op" in d else d; frames.append(d[[c for c in ("entity", "variable", "ts_utc", "value", "unit", "vintage", "retrieved_at", "_run_id") if c in d]])
    if not frames: return t, "nothing archived"
    d = pd.concat(frames); d["v"] = pd.to_numeric(d["value"], errors="coerce"); d = d.dropna(subset=["v"]).sort_values("_run_id", kind="stable"); k = ["entity", "variable", "ts_utc"]
    r = d[d.groupby(k)["v"].transform("nunique") > 1]; r.to_csv(f"{out}/{t}.csv", index=False); return t, f"{len(d)} lines, {r.groupby(k).ngroups} observations with more than one value"

if __name__ == "__main__":
    out = os.path.join(os.path.abspath(sys.argv[1]), "revs"); os.makedirs(out, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda t: one(t, out), sys.argv[2:]): print(*r, sep=" | ", flush=True)
