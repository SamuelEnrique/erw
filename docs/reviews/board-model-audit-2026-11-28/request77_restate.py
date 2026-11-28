# Session 11414 (chain 770): five-tools data request 77 used. The desk's 999 rows of iso_trader_daily (ERCOT's six hubs
# and CAISO's three, 12 to 26 November 2026, full precision) set beside
#   (1) the same daily measures made again from the board's own hourly files (rounded to the cent), and
#   (2) the board file's week table (board.json "week"): the real time less day-ahead week and its change, the largest
#       real time less day-ahead hour and the hours 50 over, which end on 26 November and so lie inside the rows.
# Reads only the page files and the desk's CSV. Written to run from runs/c770/s11414/ of a worktree (as restate77.py),
# beside a copy of this folder's restate_board.py whose SITE goes three levels up: python restate77.py <path to the CSV>.
# Its printout: request77_restate.out.
import collections
import csv
import datetime as dt
import sys

import restate_board as rb

CSV = sys.argv[1]
rows = collections.defaultdict(dict)   # (hub id, variable) -> {date: value}
with open(CSV, encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        hub = r["entity"].replace(":", "-").replace("_", "-").lower()
        rows[(hub, r["variable"])][dt.date.fromisoformat(r["ts_utc"][:10])] = float(r["value"])

hubs = sorted({h for h, _ in rows})
print(f"rows read: {sum(len(v) for v in rows.values())}; hubs: {', '.join(hubs)}")
missing = collections.defaultdict(list)
for (hub, var), s in sorted(rows.items()):
    days = sorted(s)
    full = [days[0] + dt.timedelta(days=k) for k in range((days[-1] - days[0]).days + 1)]
    gap = [str(d) for d in full if d not in s]
    if gap:
        missing[",".join(gap)].append(f"{hub} {var}")
for g, who in missing.items():
    print(f"days absent inside the span ({g}): {len(who)} series, e.g. {who[0]}")

# (1) the daily measures from the board's hourly files
hh = dict(rb.series("eia-henry-hub-spot") or [])
cmp = collections.defaultdict(lambda: [0, 0, 0.0, None])   # var -> [n, within 0.005, largest gap, where]
for hub in hubs:
    h = rb.hourly(hub)
    if h is None:
        print(f"{hub}: no hourly file")
        continue
    iso = hub.split("-")[0]
    da, rt = rb.days_of(h, "da"), rb.days_of(h, "rt")
    mine = collections.defaultdict(dict)
    for d, hs in da.items():
        vals = [v for *_, v in hs]
        mine["da_mean_usd"][d] = sum(vals) / len(vals)
        for name, rule in (("da_onpeak_mean_usd", "all grids 5x16"), ("grid_onpeak", iso)):
            pk = [v for _, loc, v in hs if rb.on_peak(loc, rule)]
            if pk:
                mine[name][d] = sum(pk) / len(pk)
        off = [v for _, loc, v in hs if not rb.on_peak(loc, "all grids 5x16")]
        if off:
            mine["da_offpeak_mean_usd"][d] = sum(off) / len(off)
        gd = next((d - dt.timedelta(days=k) for k in range(0, 5) if d - dt.timedelta(days=k) in hh), None)
        if gd is not None:
            mine["implied_heat_rate"][d] = mine["da_mean_usd"][d] / hh[gd]
    for d, hs in rt.items():
        if d in da:
            dv = {u: v for u, _, v in da[d]}
            diffs = [v - dv[u] for u, _, v in hs if u in dv]
            if len(diffs) == len(hs):
                mine["rt_mean_usd"][d] = sum(v for *_, v in hs) / len(hs)
                mine["da_rt_spread_mean_usd"][d] = mine["rt_mean_usd"][d] - mine["da_mean_usd"][d]
                mine["da_rt_spread_max_usd"][d] = max(diffs)
                mine["hours_rt_over_da_50"][d] = float(sum(1 for x in diffs if x > 50))
    for (hb, var), s in rows.items():
        if hb != hub or var not in mine:
            continue
        for d, v in s.items():
            if d not in mine[var]:
                continue
            g = abs(mine[var][d] - v)
            c = cmp[var]
            c[0] += 1
            c[1] += g <= 0.005 + 1e-9 if var != "implied_heat_rate" else g <= 0.0005 + 1e-9
            if g > c[2]:
                c[2], c[3] = g, f"{hub} {d}"
    # the hours hold 16 November where the trader table does not
    for var in ("rt_mean_usd", "da_rt_spread_mean_usd"):
        d16 = dt.date(2026, 11, 16)
        if d16 in mine[var] and d16 not in rows.get((hub, var), {}):
            missing_note = f"{hub} {var}: 16 November in the board's hours ({mine[var][d16]:.4f}), absent from the trader table"
            print(missing_note)
print("\n(1) the trader table's daily figures against the board's hours (to the cent; heat rate to 0.0005)")
for var, (n, ok, g, where) in sorted(cmp.items()):
    print(f"  {var}: {ok} of {n} equal; largest gap {g:.4f} ({where})")

# (2) the week table
print("\n(2) the board's week table against the trader table's rows at full precision")
n = ok = 0
for w in rb.B["week"]:
    hub = w["hub"]
    if hub not in hubs:
        continue
    m = w["means"].get("da_rt_spread_mean_usd")
    s = rows.get((hub, "da_rt_spread_mean_usd"), {})
    if m:
        end = rb.day(m["end"])
        ds = sorted(d for d in s if d <= end)[-14:]
        last7, prev7 = ds[-7:], ds[-14:-7]
        if len(last7) == 7 and last7[-1] == end:
            v = sum(s[d] for d in last7) / 7
            line = f"  {hub}: week {v:.4f} (file {m['v']}) over {last7[0]} to {last7[-1]}"
            n += 1
            ok += abs(v - m["v"]) <= 0.00005 + 1e-9
            if len(prev7) == 7 and m.get("ch") is not None:
                ch = v - sum(s[d] for d in prev7) / 7
                n += 1
                ok += abs(ch - m["ch"]) <= 0.00005 + 1e-9
                line += f"; change {ch:.4f} (file {m['ch']}) on {prev7[0]} to {prev7[-1]}, {len(prev7)} days held"
            print(line)
        else:
            print(f"  {hub}: the rows do not reach the week's end {end}")
    for key, var, agg in (("max_spread", "da_rt_spread_max_usd", max), ("hours50", "hours_rt_over_da_50", sum)):
        x = w.get(key)
        s2 = rows.get((hub, var), {})
        if not x:
            continue
        end = rb.day(x["end"])
        ds = [d for d in s2 if end - dt.timedelta(days=7) < d <= end]
        if len(ds) == 7:
            v = agg(s2[d] for d in ds)
            n += 1
            good = abs(v - x["v"]) <= 0.005 + 1e-9
            ok += good
            if not good:
                print(f"  {hub} {key}: {v:.4f} against the file's {x['v']}")
print(f"  week figures equal: {ok} of {n}")
