"""Every figure draft.md quotes, worked out again from the files in ../data and from nothing else, and looked up in the text.

Each line below holds a piece of the draft's own wording with its figures left out, and the sums that fill them. The figure is worked out, rounded as the
text rounds it, put back into the wording and searched for in draft.md. A line that is not found word for word is printed as MISSING and the script ends with
exit code 1, so the text and the data cannot drift apart. Three figures come from Berkeley Lab's report and are typed in below with their place in it.

Energy Research Warehouse (ERW), chain 1004."""

import os
import re
import sys

import common as c

HERE = os.path.dirname(os.path.abspath(__file__))
# United States Data Center Energy Usage Report: 2025 Update (June 2026), the text on page 5: the reference case of 2030, and the low and the high end of the range
BERKELEY_2030_TWH, BERKELEY_LOW, BERKELEY_HIGH = 649, 521, 843


def table(name, key):
    return {r[key]: {k: num(v) for k, v in r.items()} for r in c.read(name)}


def num(v):
    try:
        return float(v)
    except ValueError:
        return v


def lab_gw(twh):
    """A year's terawatt-hours as average gigawatts."""
    return twh / 8.76


def flat(t):
    """The draft without line breaks, bold marks and doubled blanks."""
    return re.sub("[ ]+", " ", t.replace("*", "").replace(chr(10), " "))


def page(name):
    return flat(open(os.path.join(HERE, "..", name), encoding="utf-8").read())


def check(text, lines, claims):
    """Prints every line and claim and returns how many are wrong."""
    bad = 0
    for q, *v in lines:
        s = q % tuple(v)
        ok = s in text
        bad += not ok
        print("ok      " if ok else "MISSING ", s)
    for s, ok in claims:
        bad += not ok
        print("holds   " if ok else "FALSE   ", s)
    print("%d figures' lines and %d claims, %d wrong" % (len(lines), len(claims), bad))
    return bad


if __name__ == "__main__":
    text = page("draft.md")
    H, D = table("quietest_hour_of_the_year", "year"), table("quietest_day", "year")
    G, O = table("quietest_hour_by_grid", "place"), table("quietest_hour_since_2016", "year")
    S, R = table("shape_of_growth", "hour"), table("quietest_hours_by_region", "region")
    N, T, Z = table("repair_season", "year"), table("two_counts", "year"), table("quietest_hours_by_texas_zone", "zone")
    B, L = table("bills", "year_to_october"), [{k: num(v) for k, v in r.items()} for r in c.read("ercot_large_loads")]
    F, M, V = table("night_growth_by_fuel", "hour"), table("gas_night_days", "year_to_november"), table("gas_by_hour", "hour")
    P, U = table("gas_fleet", "november"), [{k: num(v) for k, v in r.items()} for r in c.read("batteries")][0]
    X, W = table("texas_free_power", "year"), table("texas_free_power_other_rules", "rule")
    K, Q, A = table("same_temperature", "nights"), table("quietest_hour", "place"), table("floor_average_peak", "year")
    E = table("rooftop_solar", "year_to_october")

    a, b = H["2019"], H["2026"]
    rise = b["quietest_hour_gw"] - a["quietest_hour_gw"]
    all19, all26 = R["The lower 48"]["2019"] / 1000, R["The lower 48"]["2026"] / 1000
    hundred = all26 - all19
    gw = lambda k, y: R[k][y] / 1000
    add = lambda k: gw(k, "2026") - gw(k, "2019")
    two = ("Texas", "Dominion's zone of PJM")
    quiet = ("New York", "New England", "The rest of PJM")
    fuels = ("gas_gw", "coal_gw", "nuclear_gw", "wind_gw", "solar_gw", "hydro_gw", "oil_gw", "other_gw")
    night = {k: sum(F[str(h)][k] for h in (2, 3, 4)) / 3 for k in fuels}
    whole = {k: sum(F[str(h)][k] for h in range(24)) / 24 for k in fuels}
    servers = T["2026"]["datacenters_average_gw"] - T["2019"]["datacenters_average_gw"]
    late = T["2026"]["datacenters_average_gw"] - T["2024"]["datacenters_average_gw"]
    before = [str(y) for y in range(2015, 2021)]
    mean = lambda k: sum(X[y][k] for y in before) / len(before)
    grids = [("Eastern grid", "The Eastern grid"), ("Western grid", "The Western grid"), ("Texas", "Texas (ERCOT)"), ("Dominion's zone", "Dominion's zone")]
    lab = lab_gw
    opened = sum(P[str(y)]["opened_in_the_year_gw"] for y in range(2022, 2027))
    early = [O[str(y)]["quietest_hour_gw"] for y in range(2016, 2022)]
    bills = lambda k: B["2026"][k] - B["2019"][k]
    peaks = A["2026"]["ten_highest_days_gw"] - A["2019"]["ten_highest_days_gw"]
    mild = K["mild nights, 45 to 65 F, in steps of 2"]

    lines = [
        ("the lower 48 states drew %.0f gigawatts (GW), averaged from midnight to midnight", D["2019"]["our_quietest_day_gw"]),
        ("when they drew %.1f", b["quietest_hour_gw"]),
        ("The quietest hour of 2019 had been %.1f GW. The rise is %.0f GW, or %.0f percent", a["quietest_hour_gw"], rise, 100 * rise / a["quietest_hour_gw"]),
        ("has risen %.0f percent", 100 * rise / a["quietest_hour_gw"]),
        ("took %.0f percent of it", 100 * sum(add(k) for k in two) / hundred),
        ("the country spent %.0f hours of 2019 below 359 GW, and none of 2026", a["hours_under_359"]),
        ("%s MW) at two in the morning".replace("%s MW)", "%s megawatts (MW)"), format(round(Q["Dominion"]["lowest_2026_mw"]), ",")),
        ("beats the average hour of 2019, which was %s", format(round(Q["Dominion"]["average_2019_mw"]), ",")),
        ("Their quietest hour stood between %.0f and %.0f GW in every year to 2021. In 2026 it was %.0f.", min(early), max(early), O["2026"]["quietest_hour_gw"]),
        ("it stood at %.0f GW at 8 p.m. and had sunk to %.0f by 3 a.m.", S["20"]["demand_2019_gw"], S["3"]["demand_2019_gw"]),
        ("than at 8 p.m.: %.0f GW against %.0f.", S["3"]["added_gw"], S["20"]["added_gw"]),
        ("In them %.0f GW of the country's %.0f GW of reactors were out of service, against %.0f GW in July and August", N["2026"]["out_at_the_hundred_quietest_hours_gw"], N["2026"]["fleet_gw"], N["2026"]["out_in_july_and_august_gw"]),
        ("carries %.0f GW more in the evening and %.0f more at night", S["20"]["added_gw"], S["3"]["added_gw"]),
        ("and the %.0f GW comes apart. Texas took %.1f of it and Dominion's zone %.1f. Together they drew %.0f percent of the total in 2019 and have taken %.0f percent of the growth", hundred, add(two[0]), add(two[1]), 100 * sum(gw(k, "2019") for k in two) / all19, 100 * sum(add(k) for k in two) / hundred),
        ("The national rise over those hours is %.0f percent", 100 * hundred / all19),
        ("It has them averaging %.1f GW in 2019 and %.1f GW in 2026. The difference, %.1f GW, would fill", T["2019"]["datacenters_average_gw"], T["2026"]["datacenters_average_gw"], servers),
        ("rose by %.1f GW on average: %.1f to commerce, the class that holds most datacenters, %.1f to homes and %.1f to factories", bills("all_gw"), bills("commercial_gw"), bills("homes_gw"), bills("industrial_gw")),
        ("The largest slice of the growth in Texas, %.1f of %.1f GW, went to Far West Texas", Z["FWEST"]["change_2019_to_2026"] / 1000, add("Texas")),
        ("had approval to draw %s MW, and that the most they had drawn together that month was %s", format(round(L[-1]["approved_to_switch_on_mw"]), ","), format(round(L[-1]["drawn_simultaneous_peak_mw"]), ",")),
        ("the approvals had risen by %s MW and the draw by %s", format(round(L[-1]["approved_to_switch_on_mw"] - L[0]["approved_to_switch_on_mw"]), ","), format(round(L[-1]["drawn_simultaneous_peak_mw"] - L[0]["drawn_simultaneous_peak_mw"]), ",")),
        ("came to make %.0f GW more between 2 and 5 a.m.", sum(night.values())),
        ("Gas plants made %.0f GW more, wind farms %.0f more, coal plants %.0f less", night["gas_gw"], night["wind_gw"], -night["coal_gw"]),
        ("there were %.0f days on which US gas plants made more power from 2 to 5 a.m.", M["2021"]["days_night_above_midday"]),
        ("there were %.0f, of the %.0f that can be read", M["2026"]["days_night_above_midday"], M["2026"]["days_held"]),
        ("the gas fleet is %.1f percent bigger than in November 2021. At 3 a.m. it makes %.0f percent more", 100 * (P["2026"]["fleet_gw"] / P["2021"]["fleet_gw"] - 1), 100 * (V["3"]["gas_2026_gw"] / V["3"]["gas_2021_gw"] - 1)),
        ("that would be %.0f GW of the %.0f", opened, night["gas_gw"]),
        ("would carry the added %.0f GW for %.1f hours", hundred, U["energy_gwh"] / hundred),
        ("in %.0f hours of the night (midnight to 5 a.m.) and %.0f of the day (9 a.m. to 4 p.m.), on the average of 2015 to 2020. In 2026 it did so in %.0f and %.0f", mean("night_hours_under_5"), mean("day_hours_under_5"), X["2026"]["night_hours_under_5"], X["2026"]["day_hours_under_5"]),
        ("as late as 2024, which had %.0f such hours of the night", X["2024"]["night_hours_under_5"]),
        ("nights of 45 to 65 F rose by %.0f GW as well", mild["rise_gw"]),
        ("average less than the %.0f GW of 2026", b["hundred_quietest_gw"]),
        ("averaging %.0f GW by then, %.0f more than in 2026", lab(BERKELEY_2030_TWH), lab(BERKELEY_2030_TWH) - T["2026"]["datacenters_average_gw"]),
        ("(%.0f to %.0f over the laboratory's whole range)", lab(BERKELEY_LOW) - T["2026"]["datacenters_average_gw"] + b["quietest_hour_gw"], lab(BERKELEY_HIGH) - T["2026"]["datacenters_average_gw"] + b["quietest_hour_gw"]),
        ("each region's ten busiest days are up %.0f GW, added together, or %.0f percent", peaks, 100 * peaks / A["2019"]["ten_highest_days_gw"]),
        ("2019 then has at least %.0f hours under 359 GW, and 2026 a quietest hour of at least %.1f", a["hours_under_359_at_least"], b["quietest_at_least_gw"]),
        ("EIA's line sits %.1f lower. It has Easter Sunday 2019 at %.1f GW", -D["2026"]["eia_less_ours_as_published_median_gw"], D["2019"]["eia_quietest_day_gw"]),
        ("Lubbock's move into the Texas grid is at most %.1f GW", Z["NORTH"]["change_2019_to_2026"] / 1000),
        ("the two together rose by %.0f GW", night["gas_gw"] + night["other_gw"]),
        ("At the West hub, behind its wires, %.0f of them remain", W["West hub, under 5"]["night_2026"]),
        # the table of sums
        ("%.1f - %.1f = %.1f GW; / %.1f = %.0f%%; since 2021, %.1f - %.1f = %.1f; / %.1f = %.0f%%", b["quietest_hour_gw"], a["quietest_hour_gw"], rise, a["quietest_hour_gw"], 100 * rise / a["quietest_hour_gw"], b["quietest_hour_gw"], H["2021"]["quietest_hour_gw"], b["quietest_hour_gw"] - H["2021"]["quietest_hour_gw"], rise, 100 * (b["quietest_hour_gw"] - H["2021"]["quietest_hour_gw"]) / rise),
        ("Texas %s / %s = %.0f%%; Dominion %s / %s = %.0f%%", *[v for k in ("Texas (ERCOT)", "Dominion's zone") for v in (format(round(G[k]["hours_of_2019_under_2026s_quietest"]), ","), format(round(G[k]["hours_of_2019_counted"]), ","), 100 * G[k]["hours_of_2019_under_2026s_quietest"] / G[k]["hours_of_2019_counted"])]),
        ("%.1f + %.1f = %.1f GW; / %.1f = %.0f%%; (%.1f + %.1f) / %.1f = %.0f%%", add(two[0]), add(two[1]), sum(add(k) for k in two), hundred, 100 * sum(add(k) for k in two) / hundred, gw(two[0], "2019"), gw(two[1], "2019"), all19, 100 * sum(gw(k, "2019") for k in two) / all19),
        ("(%.1f + %.1f + %.1f) / %.1f = %.0f%%; (%.1f + %.1f + %.1f) / %.1f = %.0f%%", *[gw(k, "2019") for k in quiet], all19, 100 * sum(gw(k, "2019") for k in quiet) / all19, *[add(k) for k in quiet], hundred, 100 * sum(add(k) for k in quiet) / hundred),
        ("%.1f - %.1f = %.1f GW; / %.1f = %.0f%%; in 2025 and 2026, %.1f - %.1f = %.1f GW", T["2026"]["datacenters_average_gw"], T["2019"]["datacenters_average_gw"], servers, hundred, 100 * servers / hundred, T["2026"]["datacenters_average_gw"], T["2024"]["datacenters_average_gw"], late),
        ("night (%.1f - %.1f) / %.1f = %.0f%%; all hours (%.1f - %.1f) / %.1f = %.0f%%", night["gas_gw"], -night["coal_gw"], sum(night.values()), 100 * (night["gas_gw"] + night["coal_gw"]) / sum(night.values()), whole["gas_gw"], -whole["coal_gw"], sum(whole.values()), 100 * (whole["gas_gw"] + whole["coal_gw"]) / sum(whole.values())),
        ("%.1f / %.1f = +%.1f%%; opened %.1f GW; at 3 a.m. %.1f / %.1f = +%.0f%%", P["2026"]["fleet_gw"], P["2021"]["fleet_gw"], 100 * (P["2026"]["fleet_gw"] / P["2021"]["fleet_gw"] - 1), opened, V["3"]["gas_2026_gw"], V["3"]["gas_2021_gw"], 100 * (V["3"]["gas_2026_gw"] / V["3"]["gas_2021_gw"] - 1)),
        ("%.1f GWh / %.1f GW = %.1f hours", U["energy_gwh"], hundred, U["energy_gwh"] / hundred),
        ("%.0f in 2026 against %.0f, the mean of 2015 to 2020", X["2026"]["all_hours_under_5"], mean("all_hours_under_5") + 1e-9),
        ("%d TWh / 8.76 = %.1f GW; - %.1f = %.1f; + %.1f = %.0f", BERKELEY_2030_TWH, lab(BERKELEY_2030_TWH), T["2026"]["datacenters_average_gw"], lab(BERKELEY_2030_TWH) - T["2026"]["datacenters_average_gw"], b["quietest_hour_gw"], lab(BERKELEY_2030_TWH) - T["2026"]["datacenters_average_gw"] + b["quietest_hour_gw"]),
    ]
    for show, k in grids:
        g = G[k]
        unit = " GW" if show == "Eastern grid" else ""
        lines.append(("| %s | %.1f%s | %.1f%s | %.0f%% | %.0f%% |", show, g["quietest_2019_gw"], unit, g["quietest_2026_gw"], unit, g["rise_pct"], 100 * g["hours_of_2019_under_2026s_quietest"] / g["hours_of_2019_counted"]))

    # what the text says in words
    small = 100 * (E["2026"]["twh"] / E["2019"]["twh"])
    claims = [
        ("the quietest hour of 2026 is above the quietest day of 2019, by EIA's line and by ours", b["quietest_at_least_gw"] > max(D["2019"]["eia_quietest_day_gw"], D["2019"]["our_quietest_day_gw"])),
        ("the quietest day of 2019 was Easter Sunday, by EIA's line and by ours", D["2019"]["eia_day"] == D["2019"]["our_day"] == D["2019"]["easter_sunday"]),
        ("no hour of 2026 is under 359 GW, at the most hostile", b["hours_under_359_at_most"] == 0),
        ("nine tenths of the rise since 2021", 0.85 < (b["quietest_hour_gw"] - H["2021"]["quietest_hour_gw"]) / rise < 0.95),
        ("the rise is about what Texas draws in those hours", abs(gw("Texas", "2026") / hundred - 1) < 0.05),
        ("datacenters: a little over half of the rise (%.0f percent)" % (100 * servers / hundred), 0.5 < servers / hundred < 0.6),
        ("half of the laboratory's growth in 2025 and 2026 (%.0f percent)" % (100 * late / servers), 0.45 < late / servers < 0.55),
        ("small solar: three times as much (%.0f percent)" % small, 280 < small < 320),
        ("all hundred quietest hours of 2026 in spring or autumn", N["2026"]["of_the_hundred_in_spring_or_autumn"] == 100),
        ("a fifth of the total and a twentieth of the growth", 0.19 < sum(gw(k, "2019") for k in quiet) / all19 < 0.215 and 0.045 < sum(add(k) for k in quiet) / hundred < 0.055),
        ("the national figure fits the Northwest and nobody else: nearest others %s" % ", ".join("%s %.0f" % (k, v["change_pct"]) for k, v in sorted(R.items(), key=lambda t: abs(t[1]["change_pct"] - 100 * hundred / all19)) if k not in ("The lower 48", "Northwest"))[:60],
         [k for k, v in R.items() if k != "The lower 48" and abs(v["change_pct"] - 100 * hundred / all19) < 3] == ["Northwest"]),
        ("Far West is the largest slice in Texas", max((v["change_2019_to_2026"], k) for k, v in Z.items() if k != "system")[1] == "FWEST"),
        ("gas and coal: about 70 percent of the night, under a quarter of the day", 0.65 < (night["gas_gw"] + night["coal_gw"]) / sum(night.values()) < 0.75 and 0.15 < (whole["gas_gw"] + whole["coal_gw"]) / sum(whole.values()) < 0.25),
        ("twice as many nearly free hours", 1.9 < X["2026"]["all_hours_under_5"] / mean("all_hours_under_5") < 2.2),
        ("at USD 0, 10 and 15 the last two years have the fewest night hours of the twelve, at 20 not", all(sorted(range(2015, 2027), key=lambda y: W["under %d" % p]["night_%d" % y])[:2] in ([2025, 2026], [2026, 2025]) for p in (0, 10, 15)) and sorted(range(2015, 2027), key=lambda y: W["under 20"]["night_%d" % y])[0] == 2022),
        ("EIA's line within 0.2 GW of ours on the median day, but for 2026", all(abs(r["eia_less_ours_as_published_median_gw"]) < 0.2 for y, r in D.items() if y != "2026")),
    ]
    sys.exit(1 if check(text, lines, claims) else 0)
