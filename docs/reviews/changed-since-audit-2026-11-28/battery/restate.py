"""The battery page's newer window, restated from its own public files.

Standard library only; none of the site's or the model's code. Reads, from the
repository root given as the first argument (default: three levels up):
  site/public/battery/erw_2026_battery_dispatch.csv  (the default case, hour by hour)
  replication/battery/page_figures.json              (what the page is said to show)
  site/data/battery_scenario_steps.json and the two earlier copies beside this file
Prints every figure with the page's value beside it. Writes nothing.
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PRODUCTS = ["regup", "regdn", "rrs", "ecrs", "nspin"]


def read_dispatch():
    path = os.path.join(ROOT, "site", "public", "battery", "erw_2026_battery_dispatch.csv")
    with open(path, encoding="utf-8") as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def num(x):
    return float(x)


def main():
    rows = read_dispatch()
    fig = json.load(open(os.path.join(ROOT, "replication", "battery", "page_figures.json"), encoding="utf-8"))
    page = {f["field"]: f["page"] for f in fig["figures"]}

    # 1. Revenue from prices and decisions, not from the revenue columns
    months = {}
    days = {}
    bad_rows = 0
    held_rows = 0
    for r in rows:
        m = r["local_month"]
        e = num(r["price_energy_usd_mwh"]) * (num(r["discharge_mw"]) - num(r["charge_mw"]))
        anc = {}
        for p in PRODUCTS:
            pr = num(r["price_%s_usd_mw" % p])
            aw = num(r["award_%s_mw" % p])
            anc[p] = 0.0 if pr == -999 or aw == -999 else pr * aw
        tot = e + sum(anc.values())
        if abs(tot - num(r["revenue_total_usd"])) > 1e-6:
            bad_rows += 1
        acc = months.setdefault(m, {"energy": 0.0, **{p: 0.0 for p in PRODUCTS}, "l12": r["in_last_twelve"]})
        acc["energy"] += e
        for p in PRODUCTS:
            acc[p] += anc[p]
        days.setdefault(m, set()).add(r["local_day"])
        held_rows += 1
    print("rows", held_rows, "rows whose revenue differs from price x decision:", bad_rows)
    ms = sorted(months)
    print("months", ms[0], "to", ms[-1], len(ms), "; days", sum(len(v) for v in days.values()))
    l12 = [m for m in ms if months[m]["l12"] == "1"]
    print("in_last_twelve months:", l12[0], "to", l12[-1], len(l12))
    for m in ms[-3:]:
        print("  days in", m, len(days[m]))

    # 2. The last twelve months, per MW, then per kW and for 100 MW
    tot = {k: sum(months[m][k] for m in l12) for k in ["energy"] + PRODUCTS}
    anc = sum(tot[p] for p in PRODUCTS)
    total = tot["energy"] + anc
    out = {
        "l12_kw_total": round(total / 1000, 2),
        "l12_total_usd": round(total * 100),
        "l12_energy_usd": round(tot["energy"] * 100),
        "l12_ancillary_usd": round(anc * 100),
        "l12_regup_usd": round(tot["regup"] * 100),
        "l12_regdn_usd": round(tot["regdn"] * 100),
        "l12_rrs_usd": round(tot["rrs"] * 100),
        "l12_ecrs_usd": round(tot["ecrs"] * 100),
        "l12_nspin_usd": round(tot["nspin"] * 100),
        "l12_share_ancillary": round(100 * anc / total),
    }
    print("unrounded per kW: %.6f" % (total / 1000))
    col = sum(num(r["revenue_total_usd"]) for r in rows if r["in_last_twelve"] == "1")
    print("the same from the file's revenue column: %.6f per kW (price x decision less column: %.6f per MW)" % (col / 1000, total - col))

    # 3. The finance, written from the note's section 11.1 (capex 1,110, fom 22, debt 20 percent at 8 over 20 years,
    # degradation 2.6, life 20, hurdle 12)
    capex, fom, share, rate, term, deg, life, hurdle = 1110.0, 22.0, 0.20, 0.08, 20, 0.026, 20, 0.12
    crf = rate / (1 - (1 + rate) ** -term)
    debt_kw = capex * share * crf
    rev = total / 1000
    flows = [-capex * (1 - share)] + [rev * (1 - deg) ** (t - 1) - fom - debt_kw for t in range(1, life + 1)]

    def npv(r):
        return sum(c / (1 + r) ** t for t, c in enumerate(flows))

    lo, hi = -0.99, 10.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if (npv(mid) > 0) == (npv(lo) > 0):
            lo = mid
        else:
            hi = mid
    out["debt_service"] = round(capex * 1000 * share * crf * 100)
    out["cover"] = round((rev - fom) / debt_kw, 2)
    out["npv_kw"] = round(npv(hurdle), 2)
    out["irr"] = round(100 * (lo + hi) / 2, 1)
    out["toll"] = round((1.25 * debt_kw + fom) / 12, 2)
    flc = [-capex * (1 - share)] + [col / 1000 * (1 - deg) ** (t - 1) - fom - debt_kw for t in range(1, life + 1)]
    print("NPV for 100 MW from the revenue column: %.0f" % (sum(c / (1 + hurdle) ** t for t, c in enumerate(flc)) * 100000))
    print("NPV for 100 MW: %.0f ; IRR unrounded %.4f ; cover unrounded %.4f" % (npv(hurdle) * 100000, 100 * (lo + hi) / 2, (rev - fom) / debt_kw))

    # 4. The bad month: the 10th percentile of the 36 months, nearest rank
    tots = sorted((sum(months[m][k] for k in ["energy"] + PRODUCTS), m) for m in ms)
    import math
    rank = max(1, math.ceil(0.10 * len(tots)))
    v, m = tots[rank - 1]
    out["p10_36_usd"] = round(v * 100)
    print("bad month (rank %d of %d): %s, %.0f for 100 MW" % (rank, len(tots), m, v * 100))

    agree = 0
    for k, v in out.items():
        p = page.get(k)
        ok = p is not None and abs(v - p) < 1e-9
        agree += ok
        print("%-22s restated %-14s page %-14s %s" % (k, v, p, "same" if ok else "DIFFERS"))
    print("agree", agree, "of", len(out))

    # 5. The steps file: its default cell against the dispatch file's months; and what the replay of 27 November moved
    for name in ["steps_before.json", "steps_bc6412977.json", "steps_15511cb2e.json"]:
        s = json.load(open(os.path.join(HERE, name), encoding="utf-8"))
        c = s["cases"]["ercot|foresight|4"]
        base = c["cells"]["86|1"]
        diff = []
        for i, m in enumerate(c["months"]):
            if m in months:
                mine = sum(months[m][k] for k in ["energy"] + PRODUCTS)
                if abs(mine - base[i]) > 0.005 or c["days"][i] != len(days[m]):
                    diff.append((m, round(base[i], 3), round(mine, 3), c["days"][i], len(days[m])))
        l12s = c.get("last_twelve")
        l12sum = sum(base[c["months"].index(m)] for m in c["months"] if l12s and l12s[0] <= m <= l12s[1])
        print(name, "built", s["built"], "months", c["first"], c["last"], "last twelve", l12s,
              "default cell's twelve months per kW %.4f" % (l12sum / 1000), "months differing from the dispatch file:", diff)


if __name__ == "__main__":
    main()
