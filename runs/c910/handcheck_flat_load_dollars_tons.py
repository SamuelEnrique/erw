"""Chain 910: the flat-load dollars-and-tons card's numbers by another route.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_flat_load_dollars_tons.py <card.json>

The csv module only: no pandas, no code shared with q_flat_load_dollars_tons.py. Each table's file is streamed line by
line from the main copy's linked folder; hours are kept in plain dictionaries. The period, the size, the grids and the
measures (dollars, tons or both) are read from the card's own rows (the card says which grids it kept); every figure is
then recomputed from the tables and printed beside the card's.
"""
import csv
import json
import sys

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
HUBS = {"ERCOT": [("ercot_dam", "HB_HUBAVG")], "CAISO": [("caiso_dam", "TH_SP15_GEN-APND"), ("caiso_dam", "TH_NP15_GEN-APND")],
        "SPP": [("spp_dam", "SPPNORTH_HUB"), ("spp_dam", "SPPSOUTH_HUB")]}
BA = {"ERCOT": "eia930:ERCO", "CAISO": "eia930:CISO", "SPP": "eia930:SWPP"}


def stream(table):
    with open(IN + "\\" + table + ".csv", encoding="utf-8", newline="") as f:
        pos = f.tell()
        line = f.readline()
        while line.startswith("#"):
            pos = f.tell()
            line = f.readline()
        f.seek(pos)
        for r in csv.DictReader(f):
            yield r


with open(sys.argv[1], encoding="utf-8") as f:
    card = json.load(f)
n = card["numbers"]
rows = [r for r in card["rows"] if r["measure"] in ("price", "co2")]
has_usd, has_t = any(r["measure"] == "price" for r in rows), any(r["measure"] == "co2" for r in rows)
grids = sorted({r["grid"] for r in rows})
months = sorted({r["month"] for r in rows})
lo = months[0] + "-01T00:00:00Z"
y, m = int(months[-1][:4]), int(months[-1][5:7])
hi = (f"{y + 1}-01" if m == 12 else f"{y}-{m + 1:02d}") + "-01T00:00:00Z"
mw = float(n["mw"])
print("card:", card["question"])
print("grids kept by the card:", grids, "| window", lo, "to", hi, "| MW", mw, "| dollars", has_usd, "| tons", has_t)

want = {(mk, nd): g for g in grids for mk, nd in HUBS[g]}
price = {k: {} for k in want}          # (market, node) -> {hour: price}, the history first
if has_usd:
    for table in (["ercot_all_hub_prices_history"] if "ERCOT" in grids else []) + (["iso_hub_prices_history"] if set(grids) - {"ERCOT"} else []):
        for r in stream(table):
            k = (r["market"], r["node"])
            if k in price and lo <= r["ts_utc"] < hi and r["ts_utc"].endswith(":00:00Z") and r["ts_utc"] not in price[k]:
                price[k][r["ts_utc"]] = float(r["value"])
    for r in stream("iso_dam_hub_prices"):      # the daily table only where the history lacks the hour
        k = (r["market"], r["node"])
        if k in price and lo <= r["ts_utc"] < hi and r["ts_utc"].endswith(":00:00Z") and r["ts_utc"] not in price[k]:
            price[k][r["ts_utc"]] = float(r["value"])
rate = {g: {} for g in grids}
if has_t:
    ent = {BA[g]: g for g in grids}
    for r in stream("carbon_intensity_hourly"):
        if r["entity"] in ent and r["variable"] == "intensity_demand" and lo <= r["ts_utc"] < hi and r["value"] != "":
            rate[ent[r["entity"]]][r["ts_utc"]] = float(r["value"])

gp = {}
for g in grids:
    hubs = [price[k] for k in want if want[k] == g]
    hours = set(hubs[0])
    for h in hubs[1:]:
        hours &= set(h)
    gp[g] = {t: sum(h[t] for h in hubs) / len(hubs) for t in hours}
joint = None
for g in grids:
    own = set(gp[g]) if not has_t else set(rate[g]) if not has_usd else set(gp[g]) & set(rate[g])
    joint = own if joint is None else joint & own
print("hours: by hand", len(joint), "| card", n["hours"], "|", "MATCH" if len(joint) == n["hours"] else "DIFFER")
ok = len(joint) == n["hours"]
usd, t = {}, {}
checks = []
for g in grids:
    k = g.lower()
    if has_usd:
        sp = sum(gp[g][h] for h in joint)
        usd[g] = mw * sp
        checks += [(f"{k}_usd", usd[g], n[f"{k}_usd"], 1.0), (f"{k}_usd_mwh", sp / len(joint), n[f"{k}_usd_mwh"], 0.0005)]
    if has_t:
        sc = sum(rate[g][h] for h in joint)
        t[g] = mw * sc / 1000
        checks += [(f"{k}_t", t[g], n[f"{k}_t"], 0.5), (f"{k}_kg_mwh", sc / len(joint), n[f"{k}_kg_mwh"], 0.0005)]
if len(grids) > 1 and has_usd:
    checks.append(("usd_apart", max(usd.values()) - min(usd.values()), n["usd_apart"], 1.0))
if len(grids) > 1 and has_t:
    checks.append(("t_apart", max(t.values()) - min(t.values()), n["t_apart"], 0.5))
for label, mine, theirs, tol in checks:
    same = abs(mine - theirs) <= tol
    ok = ok and same
    print(f"{label}: by hand {mine:,.4f} | card {theirs:,.4f} | {'MATCH' if same else 'DIFFER'}")
print(len(checks) + 1, "figures;", "ALL MATCH" if ok else "NOT ALL MATCH")
sys.exit(0 if ok else 1)
