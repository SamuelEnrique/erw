"""Chain 760, five-tools data request 94 (the All grids audit's finding 1): each region's peak, prior peak, growth and net
import share under the builder's rule (a member counted when it reports 90 percent of the span's hours) beside the other
reading (each member counted over its own span, from its first hour held to its last; an hour kept when every member
active in it has a value), and which members the current rule drops. Reads the warehouse only, writes one CSV and prints.

    python runs/c760/nw_members.py BUILDER_DIR OUT_CSV
"""
import os
import sys

builder_dir, out_csv = sys.argv[1], sys.argv[2]
os.environ.setdefault("ERW_TABLES_DIR", r"C:\Users\Shared\Documents\erw\warehouse\output")
sys.path.insert(0, os.path.join(builder_dir, "warehouse", "derived"))
import datetime as dt  # noqa: E402

import pandas as pd  # noqa: E402
import siting_regions as sr  # noqa: E402

P = sr.Periods(dt.date(2026, 11, 28))
cov = sr.coverage_rows()
places, bas_index, dem, reg = sr.load_places(P, cov)
ti = sr.read("eia930_ba_supply_hourly", ["entity", "variable", "ts_utc", "value"],
             keep=lambda c: (c.variable == "total_interchange_mw") & P.wide(c.ts_utc))
ti["ba"] = ti.entity.str.replace("eia930:", "", regex=False)
ti["v"] = sr.num(ti.value)


def span_sum(frame, members):
    """Each member over its own span (first to last hour it holds in the frame); an hour kept when every member active
    in it has a value."""
    x = frame[frame.ba.isin(members) & frame.v.notna()]
    if x.empty:
        return pd.DataFrame(columns=["ts_utc", "v"])
    w = x.pivot_table(index="ts_utc", columns="ba", values="v", aggfunc="first").sort_index()
    active = pd.DataFrame({c: (w.index >= w[c].first_valid_index()) & (w.index <= w[c].last_valid_index())
                           for c in w.columns}, index=w.index)
    ok = (w.notna() | ~active).all(axis=1)
    w = w[ok]
    return pd.DataFrame({"ts_utc": w.index, "v": w.where(active[ok]).sum(axis=1).values})


def figures(f, t):
    pk, _ = sr.peak_of(f, P.inside(f.ts_utc))
    pp, _ = sr.peak_of(f, (f.ts_utc >= P.prior_start) & (f.ts_utc < P.start))
    g = (pk / pp - 1) * 100 if pk and pp else None
    j = f[P.inside(f.ts_utc)].merge(t, on="ts_utc", suffixes=("_d", "_t")).dropna()
    share = -j.v_t.sum() / j.v_d.sum() * 100 if len(j) else None
    return pk, pp, g, share, len(j)


rows = []
for p in places:
    if p["kind"] != "region":
        continue
    m = p["members"]
    dw = dem[P.wide(dem.ts_utc)]
    x = dw[dw.ba.isin(m) & dw.v.notna()]
    n_hours = x.ts_utc.nunique()
    held = x.groupby("ba").ts_utc.nunique()
    dropped = sorted(b for b in m if held.get(b, 0) < 0.9 * n_hours)
    cur = figures(sr.members_sum(dw, m), sr.members_sum(ti[P.inside(ti.ts_utc)], m))
    alt = figures(span_sum(dw, m), span_sum(ti[P.inside(ti.ts_utc)], m))
    rows.append(dict(region=p["id"], members=len(m), dropped=";".join(f"{b} ({held.get(b, 0)} of {n_hours} hours)" for b in dropped),
                     peak_now=sr.rnd(cur[0], 0), peak_span=sr.rnd(alt[0], 0),
                     prior_now=sr.rnd(cur[1], 0), prior_span=sr.rnd(alt[1], 0),
                     growth_now=sr.rnd(cur[2], 1), growth_span=sr.rnd(alt[2], 1),
                     import_share_now=sr.rnd(cur[3], 1), import_share_span=sr.rnd(alt[3], 1),
                     import_hours_now=cur[4], import_hours_span=alt[4]))
out = pd.DataFrame(rows)
with open(out_csv, "w", encoding="utf-8", newline="") as fh:
    fh.write(f"# Chain 760, five-tools data request 94: regions' figures under the 90 percent member rule (now) and each "
             f"member over its own span (span). Period {P.label}, prior {P.prior_label}. From eia930_ba_demand_hourly and "
             f"eia930_ba_supply_hourly (EIA-930, public) as on this machine, {dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}; "
             "runs/c760/nw_members.py with warehouse/derived/siting_regions.py's loaders and screen.\n")
    out.to_csv(fh, index=False)
print(out.to_string(index=False))
