#!/usr/bin/env python3
"""Chain 1003, first read of /battery/customer: the bill saving worked out from the printed tariffs, with no code of the site or of the replication.

    python docs/state/c1003/code/battery_customer.py

Run from the worktree's root; read only. The page reads no table: the inputs are the example it opens on and the tariffs in
replication/battery_customer/cases.json. The bill is built hour by hour for one day and one month, with and without the battery, so a kW or a kWh
counted twice, or a battery asked for more than its power, shows."""
import calendar, datetime as dt, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")


def bill(load, dem, pk, off, days):
    """USD a month: the highest hour on the demand charge, the kWh of the peak-rate hours and of the off-peak hours."""
    return max(load["peak"]) * dem + days * (sum(load["peak"]) * pk + sum(load["off"]) * off)


def month(P, dem, pk, off, K, E, H, days, rt, share=None, by_power=True):
    """The saving, as the difference of two bills. The customer draws P in each of the H peak hours; what is taken off the metered peak and the
    kWh put out are counted apart, as the page does (share of power for the peak, the whole of the energy for the shift)."""
    share = (0.85 if E >= 4 * K else 1.0) if share is None else share
    kw = min(share * K, E / H, P)
    out = min(E, P * H, K * H) if by_power else min(E, P * H)
    if out * pk <= out / rt * off: out = kw * H          # moving energy does not pay: only what the peak needs
    before = P * dem + days * P * H * pk
    after = (P - kw) * dem + days * ((P * H - out) * pk + out / rt * off)
    return {"kw": kw, "out": out, "in": out / rt, "demand": kw * dem, "energy": days * (out * pk - out / rt * off), "month": before - after, "year": 12 * (before - after)}


def show(name, r): print(f"  {name:58s} kW {r['kw']:7.1f}  out {r['out']:6.0f}  in {r['in']:6.0f}  peak {r['demand']:8.2f}  energy {r['energy']:8.2f}  month {r['month']:9.2f}  year {r['year']:10.2f}")


EX = dict(P=400, dem=5.36, pk=0.1218, off=0.0609, K=100, E=400, H=4, days=26, rt=0.86)
print("1. The example"); show("as the page opens", month(**EX))
print("   demand charge before:", 400 * 5.36, " a day:", round(400 * .1218 - 400 / .86 * .0609, 4))

print("2. The replication's cases, against the figures the repository says the page prints")
cases = json.load(open("replication/battery_customer/cases.json", encoding="utf-8"))["cases"]
pagef = json.load(open("replication/battery_customer/page_figures.json", encoding="utf-8"))
num = lambda s: float(re.sub(r"[^0-9.\-]", "", str(s)))
pf = pagef.get("cases", pagef); pf = {c["id"]: c for c in pf} if isinstance(pf, list) else pf
n = ok = 0; words = []
for c in cases:
    t = c["typed"]
    if not t["peakKw"]: continue
    r = month(*[float(t[k]) for k in ("peakKw", "demandCharge", "peakRate", "offPeakRate", "batteryKw", "batteryKwh", "peakHours", "days")], float(t["roundTrip"]) / 100, by_power=False)   # the page's own rule; the limit is section 3
    lim = month(*[float(t[k]) for k in ("peakKw", "demandCharge", "peakRate", "offPeakRate", "batteryKw", "batteryKwh", "peakHours", "days")], float(t["roundTrip"]) / 100)
    if lim["out"] < r["out"]: print(f"     {c['id']}: {r['out']} kWh out in {t['peakHours']} hours from {t['batteryKw']} kW; its power allows {lim['out']}; year {r['year']:.0f}, with the limit {lim['year']:.0f}")
    show(c["id"], r); c["r"] = r
    x = {k: float(t[k]) for k in t}; day = r["out"] * x["peakRate"] - r["in"] * x["offPeakRate"];
    mine = {"sum_battery_kw": x["batteryKw"], "sum_battery_kwh": x["batteryKwh"], "sum_hours": x["batteryKwh"] / x["batteryKw"], "sum_month": r["month"], "sum_year": r["year"], "sum_demand": r["demand"], "sum_energy": r["energy"],
            "tile_year": r["year"], "tile_month": r["month"], "tile_demand": r["demand"], "tile_shaved_kw": r["kw"], "tile_peak_kw": x["peakKw"], "tile_demand_before": x["peakKw"] * x["demandCharge"], "tile_energy": r["energy"],
            "tile_out_kwh": r["out"], "tile_in_kwh": r["in"], "tile_days": x["days"], "how_peak_hours": x["peakHours"], "how_power_kw": x["batteryKw"] * (0.85 if x["batteryKwh"] >= 4 * x["batteryKw"] else 1), "how_rated_kw": x["batteryKw"],
            "how_energy_kw": x["batteryKwh"] / x["peakHours"], "how_peak_kw": x["peakKw"], "how_shaved_kw": r["kw"], "how_demand_charge": x["demandCharge"], "how_demand": r["demand"], "shift_out_kwh": r["out"], "shift_in_kwh": r["in"],
            "shift_per_day": day, "shift_month": r["energy"], "shift_days": x["days"], "noshift_break_even": x["offPeakRate"] / x["roundTrip"] * 100, "noshift_kwh": r["out"], "noshift_month": r["energy"]}
    for f in pf[c["id"]]["figures"]:
        if f["key"] not in mine: words.append(f["key"]); continue
        n += 1; same = abs(num(f["shown"]) - mine[f["key"]]) <= f["tolerance"] + 1e-6; ok += same
        if not same: print("     DIFFERS", f["key"], f["shown"], mine[f["key"]])
print(f"   {ok} of {n} inside half the last digit shown; {len(words)} more are words ({', '.join(sorted(set(words)))})")
srp = {c["id"]: c["r"]["month"] for c in cases if c["id"].startswith("srp")}
yr = 2 * srp["srp-e32-summer-peak"] + 4 * srp["srp-e32-summer"] + 6 * srp["srp-e32-winter"]
print(f"   Salt River's year by season {yr:.2f}; twelve Julys {12 * srp['srp-e32-summer-peak']:.2f}, {100 * (12 * srp['srp-e32-summer-peak'] / yr - 1):.1f} percent more")

print("3. A battery asked for more than its power: 100 kW held to 4 hours puts out 400 kWh at most")
for E in (400, 600, 800, 1600):
    a = month(**{**EX, "E": E}, by_power=False); b = month(**{**EX, "E": E})
    print(f"   {E} kWh: without the limit {a['out']:.0f} kWh in 4 hours ({a['out'] / 4:.0f} kW), year {a['year']:.0f}; with it {b['out']:.0f} kWh, year {b['year']:.0f}")
print("4. The step at 4 hours: a smaller battery that saves more")
for K, E in ((100, 400), (100, 399), (100, 345), (101, 400)): show(f"{K} kW, {E} kWh", month(**{**EX, "K": K, "E": E}))
print("   85 percent for every battery:"); show("100 kW, 399 kWh", month(**{**EX, "E": 399}, share=.85))
print("5. The other choices on the example")
show("21 days, the page's starting value", month(**{**EX, "days": 21}))
show("88 percent round trip (Lazard, commercial, low end)", month(**{**EX, "rt": .88}))
show("92 percent round trip (Lazard, commercial, high end)", month(**{**EX, "rt": .92}))
show("every rate 9.5 percent higher (2027's average increase)", month(**{**EX, "dem": 5.36 * 1.095, "pk": .1218 * 1.095, "off": .0609 * 1.095}))
show("the peak in the mid-peak hours (0.1066)", month(**{**EX, "pk": .1066}))
print("6. The calendar")


def nerc(y):
    last = lambda m, wd: max(d for d in (dt.date(y, m, i + 1) for i in range(calendar.monthrange(y, m)[1])) if d.weekday() == wd)
    nth = lambda m, wd, k: [d for d in (dt.date(y, m, i + 1) for i in range(calendar.monthrange(y, m)[1])) if d.weekday() == wd][k - 1]
    h = [dt.date(y, 1, 1), last(5, 0), dt.date(y, 7, 4), nth(9, 0, 1), nth(11, 3, 4), dt.date(y, 12, 25)]
    return {d + dt.timedelta(1) if d.weekday() == 6 else d for d in h}


for y in (2026, 2027):
    ds = [dt.date(y, 1, 1) + dt.timedelta(i) for i in range(366 if calendar.isleap(y) else 365)]
    wk = sum(d.weekday() < 5 for d in ds); ms = [d for d in ds if d.weekday() < 6 and d not in nerc(y)]
    show(f"{y}: {wk} weekdays ({wk / 12:.2f} a month); Mon to Sat less holidays {len(ms)}", month(**{**EX, "days": len(ms) / 12}))
