"""The same check as sums.py for the two short pages: every figure of page_texas.md and page_forecasts.md worked out from ../data and looked up in the text.
Energy Research Warehouse (ERW), chain 1004."""

import sys

import sums as s


def texas():
    X, Y, W = s.table("texas_free_power", "year"), s.table("texas_why", "year"), s.table("texas_free_power_other_rules", "rule")
    mean = lambda k: sum(X[str(y)][k] for y in range(2015, 2021)) / 6
    a, m, b = Y["2019"], Y["2024"], Y["2026"]
    gap = lambda r: r["dearest_median_price_usd"] - r["its_median_price_usd"]
    row = lambda name, k: ("| %s | %.1f | %.1f | %.1f |", name, a[k], m[k], b[k])
    lines = [
        ("in %.0f hours of the day and %.0f of the night. In an average year from 2015 to 2020 it was %.0f of the day and %.0f of the night", X["2026"]["day_hours_under_5"], X["2026"]["night_hours_under_5"], mean("day_hours_under_5"), mean("night_hours_under_5")),
        ("in one hour out of %.0f.", mean("night_hours_held") / mean("night_hours_under_5")),
        ("in four hours out of %s", format(round(X["2026"]["night_hours_held"]), ",")),
        row("Demand", "night_load_gw"), row("Wind", "night_wind_gw"), row("Left for everything else", "night_load_less_wind_gw"),
        ("has added %.1f gigawatts of demand and %.1f of wind", b["night_load_gw"] - m["night_load_gw"], b["night_wind_gw"] - m["night_wind_gw"]),
        ("went from %.1f gigawatts in 2019 to %.1f in 2026", a["day_solar_gw"], b["day_solar_gw"]),
        ("The two stood USD %.0f a megawatt-hour apart in 2019 and stand USD %.0f apart in 2026", gap(a), gap(b)),
        ("%.0f hours a year against %.0f", X["2026"]["all_hours_under_5"], mean("all_hours_under_5") + 1e-9),
        ("the last good year was 2024, with %.0f such hours. The next had %.0f.", X["2024"]["night_hours_under_5"], X["2025"]["night_hours_under_5"]),
        ("still fell under USD 5 in %.0f hours", W["West hub, under 5"]["night_2026"]),
        ("there were %.0f such night hours in 2024, %.0f in 2025 and %.0f in 2026", *[Y[y]["night_hours_under_5_february_to_april"] for y in ("2024", "2025", "2026")]),
    ]
    claims = [
        ("the cheapest hour is 3 a.m. from 2015 to 2023 and 10 a.m. in 2026", all(Y[str(y)]["cheapest_hour"] == 3 for y in range(2015, 2024)) and b["cheapest_hour"] == 10),
        ("the dearest hour is 3 p.m. in 2019 and 7 p.m. in 2026", a["dearest_hour"] == 15 and b["dearest_hour"] == 19),
        ("no year since 2019 had more wind at night than 2026", max(range(2019, 2027), key=lambda y: Y[str(y)]["night_wind_gw"]) == 2026),
    ]
    return s.check(s.page("page_texas.md"), lines, claims)


def forecasts():
    F = s.table("forecasts_graded", "filed")
    N = {r["what"]: s.num(r["value"]) for r in s.c.read("forecasts_in_short")}
    v = lambda start: [x for k, x in N.items() if k.startswith(start)][0]
    more = s.lab_gw(s.BERKELEY_2030_TWH) - s.table("two_counts", "year")["2026"]["datacenters_average_gw"]
    spans = ["2007 to 2016", "2017 to 2019", "2020 to 2022"]
    lines = [("| %s | %.0f |", k, v("of every 100 promised in the filings of " + k)) for k in spans] + [
        ("Now they promise %.0f percent in four years. The most any four years have brought since 2007 is %.0f.", F["2026"]["promised_pct"], v("the most that came in any four years")),
        ("it comes to %.0f gigawatts, around the clock, by 2030. The best four years since 2007 brought %.0f.", v("the newest promise on what was sold"), v("the same in average gigawatts")),
        ("A year at a time it is %.1f percent; the best single year since 2007 was %.1f, in 2010, on the way out of a recession, and the latest is %.1f", v("the newest promise, a year"), v("the most that came in any one calendar year since 2007, in 2010"), v("2026, ten months")),
        ("goes from %.0f terawatt-hours in 2026 to %.0f in 2030. Without ERCOT the promise is %.0f percent", v("ERCOT's filing of 2026, its first year"), v("ERCOT's filing of 2026, four years on"), v("the promise without ERCOT")),
        ("More than half of the %.0f filers, %.0f of them, promise less than 5", v("filers of 2026"), v("of them promising under 5 percent")),
        ("averaging %.0f gigawatts more in 2030 than in 2026", more),
        ("a use for the other %.0f", v("the newest promise on what was sold") - more),
        ("promise %.1f percent on their own", F["2026"]["promised_by_the_seven_grid_operators_pct"]),
    ]
    claims = [
        ("one seventh came of the promises of 2007 to 2016", abs(v("of every 100 promised in the filings of 2007") / 100 - 1 / 7) < 0.01),
        ("nearly twice as much came of those of 2020 to 2022", 1.7 < v("of every 100 promised in the filings of 2020") / 100 < 2),
        ("sixteen filings are graded", sum(1 for r in F.values() if r["came_pct"] != "") == 16),
        ("ERCOT is a little over a third", 0.333 < v("ERCOT's part of all the added energy") / 100 < 0.37),
        ("a year of 6 percent", round(v("the newest promise, a year")) == 6),
    ]
    return s.check(s.page("page_forecasts.md"), lines, claims)


if __name__ == "__main__":
    sys.exit(1 if texas() + forecasts() else 0)
