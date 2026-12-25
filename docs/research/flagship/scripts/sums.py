"""Every figure the piece quotes, worked out from the files in ../data and from nothing else. Prints the table of sums. ERW, chain 1004."""

import common as c


def f(x):
    return float(x)


def row(name, key, value):
    return [r for r in c.read(name) if r[key] == str(value)][0]


if __name__ == "__main__":
    p19, p25, p26 = (row("night_floor_by_place", "year", y) for y in (2019, 2025, 2026))
    us = lambda r: f(r["lower_48_mw"]) / 1000
    print("night floor, GW: %.1f less %.1f = %.1f, %.1f percent; last year %.1f less %.1f = %.1f" % (us(p26), us(p19), us(p26) - us(p19), 100 * (us(p26) / us(p19) - 1), us(p26), us(p25), us(p26) - us(p25)))
    print("Texas in 2019 %.1f; the rise is %.2f of it" % (f(p19["texas_mw"]) / 1000, (us(p26) - us(p19)) / (f(p19["texas_mw"]) / 1000)))
    d = {k: (f(p26[k]) - f(p19[k])) / 1000 for k in ("texas_mw", "dominion_mw", "aep_mw", "everywhere_else_mw", "other_18_pjm_zones_mw")}
    three, base = d["texas_mw"] + d["dominion_mw"] + d["aep_mw"], (f(p19["texas_mw"]) + f(p19["dominion_mw"]) + f(p19["aep_mw"])) / 1000
    print("three places: %.1f + %.1f + %.1f = %.1f of %.1f = %.1f percent, on %.1f of %.1f = %.1f percent" % (d["texas_mw"], d["dominion_mw"], d["aep_mw"], three, us(p26) - us(p19), 100 * three / (us(p26) - us(p19)), base, us(p19), 100 * base / us(p19)))
    r = {(q["region"], q["year"]): f(q["night_floor_mw"]) / 1000 for q in c.read("night_floor_by_region")}
    slow19 = f(p19["other_18_pjm_zones_mw"]) / 1000 + sum(r[(k, "2019")] for k in ("ny", "ne"))
    slow = d["other_18_pjm_zones_mw"] + sum(r[(k, "2026")] - r[(k, "2019")] for k in ("ny", "ne"))
    print("the still fifth: PJM's other eighteen %.1f GW %+.2f; New York %.1f %+.2f; New England %.1f %+.2f; together %.1f GW = %.1f percent of the base, %+.1f GW = %.1f percent of the rise, %.1f percent growth" % (
        f(p19["other_18_pjm_zones_mw"]) / 1000, d["other_18_pjm_zones_mw"], *(v for k in ("ny", "ne") for v in (r[(k, "2019")], r[(k, "2026")] - r[(k, "2019")])), slow19, 100 * slow19 / us(p19), slow, 100 * slow / (us(p26) - us(p19)), 100 * slow / slow19))
    st = [q for q in c.read("bills_by_state") if q["group"] == "still"]
    s19, s26 = sum(f(q["sold_2019_gw"]) for q in st), sum(f(q["sold_2026_gw"]) for q in st)
    print("its bills: %.1f to %.1f GW, %+.1f percent, %d states and the District" % (s19, s26, 100 * (s26 / s19 - 1), len(st) - 1))
    h = {int(q["hour"]): q for q in c.read("shape_of_growth")}
    a, b = (lambda i: f(h[i]["demand_2019_gw"])), (lambda i: f(h[i]["added_gw"]))
    n19, nad = sum(a(i) for i in c.NIGHT) / 3, sum(b(i) for i in c.NIGHT) / 3
    print("shape: 2019 %.1f at 8 p.m., %.1f at 3 a.m., %.1f percent less; added %.1f at 8 p.m., %.1f at 3 a.m.; in 2019's shape %.1f x %.1f / %.1f = %.1f at 8 p.m." % (a(20), a(3), 100 * (1 - a(3) / a(20)), b(20), b(3), a(20), nad, n19, a(20) * nad / n19))
    t = row("two_counts", "year", 2026)
    t25 = row("two_counts", "year", 2025)
    b19, b26 = row("bills", "year_to_october", 2019), row("bills", "year_to_october", 2026)
    g = {k: f(b26[k + "_gw"]) - f(b19[k + "_gw"]) for k in ("homes", "commercial", "industrial", "transport", "all")}
    dc = f(t["datacenters_added_since_2019_gw"])
    print("bills:", {k: round(v, 1) for k, v in g.items()})
    print("servers: %s less 9.8 = %.1f; plus homes %.1f and factories %.1f = %.1f; share of the rise %.0f percent; rest %.1f" % (t["datacenters_average_gw"], dc, g["homes"], g["industrial"], dc + g["homes"] + g["industrial"], 100 * dc / f(t["added_since_2019_gw"]), f(t["added_since_2019_gw"]) - dc))
    print("the ruler: 2026 9.8 + %.1f = %.1f; 2025 9.8 + %.1f = %.1f" % (f(t["added_since_2019_gw"]), 9.8 + f(t["added_since_2019_gw"]), f(t25["added_since_2019_gw"]), 9.8 + f(t25["added_since_2019_gw"])))
    print("Berkeley Lab's 2030: 649 TWh / 8.76 = %.1f GW, %.1f above 2026; floor %.0f" % (649 / 8.76, 649 / 8.76 - f(t["datacenters_average_gw"]), us(p26) + 649 / 8.76 - f(t["datacenters_average_gw"])))
    v = {int(q["hour"]): q for q in c.read("night_growth_by_fuel")}
    fuels = [k for k in v[0] if k != "hour"]
    for name, hrs in (("2 to 5 a.m.", c.NIGHT), ("all hours", range(24))):
        m = {k: sum(f(v[i][k]) for i in hrs) / len(list(hrs)) for k in fuels}
        print("made, %s: total %.1f;" % (name, sum(m.values())), " ".join("%s %+.1f" % (k[:-3], x) for k, x in m.items()), "; gas and coal %.1f = %.0f percent" % (m["gas_gw"] + m["coal_gw"], 100 * (m["gas_gw"] + m["coal_gw"]) / sum(m.values())))
    q = {int(x["hour"]): x for x in c.read("gas_by_hour")}
    low = {y: min(q, key=lambda i: f(q[i]["gas_%d_gw" % y])) for y in (2021, 2026)}
    print("gas: 3 a.m. %s to %s; noon %s to %s; quietest hour of the average day 2021 %d:00, 2026 %d:00 (%s)" % (q[3]["gas_2021_gw"], q[3]["gas_2026_gw"], q[12]["gas_2021_gw"], q[12]["gas_2026_gw"], low[2021], low[2026], q[low[2026]]["gas_2026_gw"]))
    e = {x["year_to_november"]: x for x in c.read("gas_night_days")}
    print("days gas ran higher at night than at midday: 2019 %s of %s; 2026 %s of %s = %.0f percent" % (e["2019"]["days_night_above_midday"], e["2019"]["days_held"], e["2026"]["days_night_above_midday"], e["2026"]["days_held"], 100 * f(e["2026"]["days_night_above_midday"]) / f(e["2026"]["days_held"])))
    z = c.read("batteries")[0]
    print("batteries: %s GWh / %.1f GW = %.1f hours; power %s GW" % (z["energy_gwh"], us(p26) - us(p19), f(z["energy_gwh"]) / (us(p26) - us(p19)), z["power_gw"]))
    x = {int(k["year_to_november"]): k for k in c.read("texas_nights")}
    y = range(2016, 2025)
    print("Texas: under USD 5 at night, 2016 to 2024: %d hours in %d years = %.0f a year, %.1f percent; 2025 %s; 2026 %s of %s on %s nights; midday 2026 %s percent, 2016 to 2020 %d hours in all" % (
        sum(int(x[i]["night_hours_under_5"]) for i in y), len(y), sum(int(x[i]["night_hours_under_5"]) for i in y) / len(y), 100 * sum(int(x[i]["night_hours_under_5"]) for i in y) / sum(int(x[i]["night_hours"]) for i in y),
        x[2025]["night_hours_under_5"], x[2026]["night_hours_under_5"], x[2026]["night_hours"], x[2026]["nights_with_one"], x[2026]["midday_share_pct"], sum(int(x[i]["midday_hours_under_5"]) for i in range(2016, 2021))))
    k = c.read("quietest_hour")[0]
    print("Dominion: lowest hour of 2026 %s MW at %s; average hour of 2019 %s MW" % (k["lowest_2026_mw"], k["lowest_hour_at"], k["average_2019_mw"]))
    for w in c.read("night_floor_by_texas_zone")[:2]:
        print("%s: %s to %s MW, %+d" % (w["name"], w["2019"], w["2026"], int(w["change_2019_to_2026"])))
    m = c.read("ercot_large_loads")
    print("ERCOT's large loads: approved %s to %s (%+d), drawn together %s to %s (%+d), %s to %s; the most ever together %d" % (m[0]["approved_to_switch_on_mw"], m[-1]["approved_to_switch_on_mw"], int(m[-1]["approved_to_switch_on_mw"]) - int(m[0]["approved_to_switch_on_mw"]),
          m[0]["drawn_simultaneous_peak_mw"], m[-1]["drawn_simultaneous_peak_mw"], int(m[-1]["drawn_simultaneous_peak_mw"]) - int(m[0]["drawn_simultaneous_peak_mw"]), m[0]["report"], m[-1]["report"], max(int(i["drawn_simultaneous_peak_mw"]) for i in m)))
    o = c.read("night_floor_other_rules")
    print("other rules: " + "; ".join("%s %+.1f" % (i["rule"], f(i["rise_gw"])) for i in o))
    n = {i["year"]: i for i in c.read("floor_average_peak")}
    for i in ("night_floor_gw", "average_hour_gw", "ten_highest_days_gw", "highest_hour_gw"):
        print("%s: %s to %s, %+.1f GW, %+.1f percent" % (i, n["2019"][i], n["2026"][i], f(n["2026"][i]) - f(n["2019"][i]), 100 * (f(n["2026"][i]) / f(n["2019"][i]) - 1)))
    w = row("quiet_nights_by_month", "year", 2026)
    mild = sum(int(w[str(i)]) for i in (3, 4, 5, 9, 10, 11))
    print("the quietest nights of 2026 in March to May and September to November: %d of %d = %.0f percent" % (mild, sum(int(w[str(i)]) for i in range(1, 12)), 100 * mild / sum(int(w[str(i)]) for i in range(1, 12))))
    s = {i["year_to_october"]: f(i["twh"]) for i in c.read("rooftop_solar")}
    print("small-scale solar: %.1f to %.1f TWh, %.1f times" % (s["2019"], s["2026"], s["2026"] / s["2019"]))
    l = {i["november"]: i for i in c.read("gas_fleet")}
    print("gas fleet: %s to %s GW, %+.1f percent; at 3 a.m. %s to %s, %+.0f percent; gas and other at night %+.1f" % (
        l["2021"]["fleet_gw"], l["2026"]["fleet_gw"], 100 * (f(l["2026"]["fleet_gw"]) / f(l["2021"]["fleet_gw"]) - 1), l["2021"]["made_at_3am_gw"], l["2026"]["made_at_3am_gw"],
        100 * (f(l["2026"]["made_at_3am_gw"]) / f(l["2021"]["made_at_3am_gw"]) - 1), sum(f(v[i]["gas_gw"]) + f(v[i]["other_gw"]) for i in c.NIGHT) / 3))
    new = sum(f(l[str(i)]["opened_in_the_year_gw"]) for i in range(2022, 2027))
    up = f(l["2026"]["made_at_3am_gw"]) - f(l["2021"]["made_at_3am_gw"])
    print("gas plants opened since November 2021: %.1f GW, shut %.1f; of the %.1f GW more at 3 a.m., at least %.1f came from plants already there" % (new, sum(f(l[str(i)]["shut_in_the_year_gw"]) for i in range(2022, 2027)), up, up - new))
