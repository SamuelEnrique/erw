"""The flagship's charts, drawn from the files in ../data and from nothing else. Usage: python charts.py [name ...]   (no name: all)
Energy Research Warehouse (ERW), chain 1004."""

import sys

import common as c
import style as s

EIA = "EIA, Form EIA-930, hourly demand"


def num(x):
    return float(x) if x not in ("", None) else None


def places():
    """Gigawatts added since 2019 on the quietest nights, stacked by place."""
    r = {int(q["year"]): q for q in c.read("night_floor_by_place")}
    b = r[2019]
    fig, ax = s.figure("Night demand added since 2019, by place",
                       "Gigawatts, 2 to 5 a.m. on the quietest tenth of nights, January to November, less the same in 2019. Lower 48 states.",
                       "Source: " + EIA + " by region and by PJM zone. Each place is measured on its own quietest nights. Data: data/night_floor_by_place.csv.", size=(8.4, 5.3), left=0.075, right=0.80, bottom=0.135)
    s.rules(ax)
    years = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
    for i, y in enumerate(years):
        if y == 2019:
            ax.text(i, 0.6, "base year\n%.0f GW" % (float(b["lower_48_mw"]) / 1000), ha="center", va="bottom", fontsize=9, color=s.GREY, linespacing=1.3)
            continue
        if not r[y]["lower_48_mw"]:
            ax.text(i, 0.6, "no total:\nbroken\nrecord", ha="center", va="bottom", fontsize=9, color=s.GREY, linespacing=1.3)
            continue
        d = lambda k: (float(r[y][k]) - float(b[k])) / 1000
        tex, two, rest = d("texas_mw"), d("dominion_mw") + d("aep_mw"), d("everywhere_else_mw")
        base = 0
        for v, col in ((tex, s.CARDINAL), (two, "#C46A6A"), (rest, s.PALE)):
            ax.bar(i, v, 0.62, bottom=base, color=col, edgecolor=s.PAGE, linewidth=1.4, zorder=2)
            base += v
        ax.text(i, base + 0.6, "%.1f" % base, ha="center", va="bottom", fontsize=11.5 if y == 2026 else 10, color=s.INK, fontweight="bold" if y == 2026 else "normal")
        if y == 2026:
            for v, lo, name in ((tex, 0, "Texas"), (two, tex, "Dominion and AEP\n(Virginia, Ohio, Indiana)"), (rest, tex + two, "Everywhere else")):
                ax.text(i + 0.47, lo + v / 2, "%s\n%.1f" % (name, v), va="center", ha="left", fontsize=10, color=s.INK, linespacing=1.3)
    ax.set_xticks(range(len(years)), [str(y) for y in years])
    ax.set_ylim(0, 47)
    ax.set_xlim(-0.5, 7.36)
    s.save(fig, "1_night_demand_by_place")


def shape():
    """What was added since 2019 by hour of the day, beside the same growth in the shape of 2019's demand."""
    r = c.read("shape_of_growth")
    h = [int(q["hour"]) for q in r]
    a, b = [float(q["demand_2019_gw"]) for q in r], [float(q["added_gw"]) for q in r]
    na, nb = (sum(v[i] for i in c.NIGHT) / 3 for v in (a, b))
    same = [v * nb / na for v in a]
    fig, ax = s.figure("Demand added between 2019 and 2026, by hour of the day",
                       "Gigawatts on the quietest tenth of weekdays, lower 48 states. Thin line: the same growth at night, if it had kept the daily shape that demand had in 2019.",
                       "Source: " + EIA + " by region, each region on its own clock. Data: data/shape_of_growth.csv.", size=(8.4, 5.2), left=0.06, right=0.79, bottom=0.115)
    s.rules(ax)
    ax.axvspan(6, 19.5, color="#F7F3EA", zorder=0, lw=0)
    ax.text(12.75, 4.2, "daylight: rooftop solar hides\npart of demand from the meters", ha="center", va="center", fontsize=9.5, color=s.GREY, linespacing=1.35)
    ax.plot(h, same, color=s.BLUE, lw=1.6, zorder=3)
    ax.plot(h, b, color=s.CARDINAL, lw=2.8, zorder=4)
    ax.text(23.4, same[-1] + 1.8, "In 2019's shape", color=s.INK, fontsize=10.5, va="center")
    ax.text(23.4, b[-1] - 1.4, "What was added", color=s.INK, fontsize=10.5, va="center", fontweight="bold")
    for i, dy in ((3, -3.0), (20, -3.0)):
        ax.plot([i], [b[i]], marker="o", ms=6, color=s.CARDINAL, mec=s.PAGE, mew=1.5, zorder=5)
        ax.text(i, b[i] + dy, "%.0f" % b[i], ha="center", va="center", fontsize=10.5, fontweight="bold", color=s.INK)
    ax.plot([20], [same[20]], marker="o", ms=5, color=s.BLUE, mec=s.PAGE, mew=1.5, zorder=5)
    ax.text(20, same[20] + 2.4, "%.0f" % same[20], ha="center", va="center", fontsize=10.5, color=s.INK)
    print("  night: 2019 %.1f GW, added %.1f; 8 p.m. %.1f, in 2019's shape %.1f; 2019 falls %.0f%% from 8 p.m. to 3 a.m." % (na, nb, b[20], same[20], 100 * (1 - a[3] / a[20])))
    ax.set_xticks([0, 3, 6, 9, 12, 15, 18, 21], ["midnight", "3 a.m.", "6 a.m.", "9 a.m.", "noon", "3 p.m.", "6 p.m.", "9 p.m."])
    ax.set_ylim(0, 64)
    ax.set_xlim(-0.4, 23.2)
    s.save(fig, "2_added_by_hour")


def records():
    """The meters' rise beside Berkeley Lab's count of datacenters."""
    r = c.read("two_counts")
    y = [int(q["year"]) for q in r]
    m = [num(q["added_since_2019_gw"]) for q in r]
    d = [float(q["datacenters_added_since_2019_gw"]) for q in r]
    fig, ax = s.figure("Growth since 2019: night demand on the grid, and power used by datacenters",
                       "Gigawatts. The first is read off the grid's meters, 2 to 5 a.m. on the quietest nights. The second is worked out from servers shipped and never touches a meter.",
                       "Source: " + EIA + "; Lawrence Berkeley National Laboratory, United States Data Center Energy Usage Report: 2025 Update (June 2026). Its 2025 is partly and its 2026 wholly a projection. "
                       "No meter figure for 2020. Data: data/two_counts.csv.", size=(8.4, 5.5), left=0.07, right=0.76, bottom=0.165)
    s.rules(ax)
    mi = [(a, b) for a, b in zip(y, m) if b is not None]
    ax.plot([mi[0][0], mi[1][0]], [mi[0][1], mi[1][1]], color=s.INK, lw=1.4, ls=(0, (2, 2)), zorder=3)
    ax.plot([p[0] for p in mi[1:]], [p[1] for p in mi[1:]], color=s.INK, lw=2.4, marker="o", ms=5.5, zorder=4)
    k = y.index(2024)
    ax.fill_between(y, 0, d, color=s.CARDINAL, alpha=0.10, lw=0, zorder=1)
    ax.plot(y[: k + 1], d[: k + 1], color=s.CARDINAL, lw=2.4, marker="o", ms=5.5, zorder=4)
    ax.plot(y[k:], d[k:], color=s.CARDINAL, lw=2.4, ls=(0, (4, 2)), zorder=3)
    ax.plot(y[k + 1:], d[k + 1:], color=s.CARDINAL, lw=0, marker="o", ms=5.5, mfc=s.PAGE, mew=1.8, zorder=5)
    ax.text(2026.15, m[-1], "Night demand, metered\n%.1f" % m[-1], va="center", fontsize=10.5, color=s.INK, linespacing=1.35)
    ax.text(2026.15, d[-1], "Datacenters, from\nservers shipped\n%.1f" % d[-1], va="center", fontsize=10.5, color=s.INK, fontweight="bold", linespacing=1.35)
    ax.annotate("", xy=(2026, m[-1] - 0.9), xytext=(2026, d[-1] + 0.9), arrowprops=dict(arrowstyle="-", color=s.LIGHT, lw=1.2))
    ax.text(2026.15, (m[-1] + d[-1]) / 2, "everything else: %.1f" % (m[-1] - d[-1]), va="center", fontsize=9.5, color=s.GREY)
    ax.set_xticks(y, [str(v) for v in y])
    ax.set_xlim(2018.7, 2026.05)
    ax.set_ylim(0, 47)
    s.save(fig, "3_meters_and_servers")


def gas():
    """Days a year when gas made more at night than at midday."""
    r = c.read("gas_night_days")
    y, v = [q["year_to_november"] for q in r], [int(q["days_night_above_midday"]) for q in r]
    fig, ax = s.figure("Days a year when US gas plants made more power at 3 a.m. than at midday",
                       "Days on which average gas-fired output from 2 to 5 a.m. was above that from 10 a.m. to 2 p.m. Years end on 30 November. Lower 48 states.",
                       "Source: EIA, Form EIA-930, hourly generation by fuel; California ISO for California. 350 to 365 days held a year. Data: data/gas_night_days.csv.", size=(8.4, 4.9), left=0.07, right=0.98, bottom=0.14)
    s.rules(ax)
    for i, n in enumerate(v):
        ax.bar(i, n, 0.62, color=s.CARDINAL if i == len(v) - 1 else s.PALE, zorder=2)
        ax.text(i, n + 2.5, str(n), ha="center", va="bottom", fontsize=11.5 if i == len(v) - 1 else 10.5, color=s.INK, fontweight="bold" if i == len(v) - 1 else "normal")
    ax.set_xticks(range(len(y)), y)
    ax.set_yticks([0, 50, 100, 150])
    ax.set_ylim(0, 168)
    ax.set_xlim(-0.55, len(y) - 0.45)
    s.save(fig, "4_gas_at_night")


def gashours():
    """Gas-fired output by hour of the day, 2021 and 2026."""
    r = c.read("gas_by_hour")
    h = [int(q["hour"]) for q in r]
    a, b = [float(q["gas_2021_gw"]) for q in r], [float(q["gas_2026_gw"]) for q in r]
    fig, ax = s.figure("US gas-fired power by hour of the day, in 2021 and in 2026",
                       "Gigawatts, the average of every day of the year to 30 November. Lower 48 states, each region on its own clock.",
                       "Source: EIA, Form EIA-930, hourly generation by fuel; California ISO for California. Data: data/gas_by_hour.csv.", size=(8.4, 5.0), left=0.065, right=0.905, bottom=0.115)
    s.rules(ax)
    ax.fill_between(h, a, b, color=s.CARDINAL, alpha=0.08, lw=0, zorder=1)
    ax.plot(h, a, color=s.BLUE, lw=2.2, zorder=3)
    ax.plot(h, b, color=s.CARDINAL, lw=2.8, zorder=4)
    ax.text(23.4, a[-1], "2021", color=s.INK, fontsize=11, va="center")
    ax.text(23.4, b[-1], "2026", color=s.INK, fontsize=11, va="center", fontweight="bold")
    for i in (3, 12):
        for v, col, dy, w in ((a, s.BLUE, -12, "normal"), (b, s.CARDINAL, 10, "bold")):
            ax.plot([i], [v[i]], marker="o", ms=6, color=col, mec=s.PAGE, mew=1.5, zorder=5)
            ax.text(i, v[i] + dy, "%.0f" % v[i], ha="center", va="center", fontsize=10.5, color=s.INK, fontweight=w)
    ax.text(3, 160, "%+d" % int(b[3] - a[3] + 0.5), ha="center", va="center", fontsize=10, color=s.GREY)
    k = [min(range(24), key=lambda i: v[i]) for v in (a, b)]
    print("  lowest hour: 2021 at %d (%.1f), 2026 at %d (%.1f; 3 a.m. %.1f); noon %.1f and %.1f" % (k[0], a[k[0]], k[1], b[k[1]], b[3], a[12], b[12]))
    ax.set_xticks([0, 3, 6, 9, 12, 15, 18, 21], ["midnight", "3 a.m.", "6 a.m.", "9 a.m.", "noon", "3 p.m.", "6 p.m.", "9 p.m."])
    ax.tick_params(axis="x", pad=9)
    ax.set_ylim(0, 262)
    ax.set_xlim(-0.4, 23.2)
    s.save(fig, "4_gas_by_hour")


def texas():
    """How often the Texas hub price was nearly free, by night and at midday."""
    r = c.read("texas_nights")
    y = [int(q["year_to_november"]) for q in r]
    n, d = [float(q["night_share_pct"]) for q in r], [float(q["midday_share_pct"]) for q in r]
    fig, ax = s.figure("How often wholesale power in Texas was nearly free, at night and at midday",
                       "Percentage of hours with a price under USD 5 a megawatt-hour, ERCOT hub average, real time. Years end on 30 November.",
                       "Source: ERCOT, historical real-time hub prices. Night is midnight to 5 a.m., midday 10 a.m. to 2 p.m., Central time. Data: data/texas_nights.csv.", size=(8.4, 4.9), left=0.06, right=0.83, bottom=0.14)
    s.rules(ax)
    ax.plot(y, d, color=s.BLUE, lw=2.4, marker="o", ms=5, zorder=3)
    ax.plot(y, n, color=s.CARDINAL, lw=2.6, marker="o", ms=5, zorder=4)
    ax.text(2026.2, d[-1], "Midday\n%.0f%%" % d[-1], va="center", fontsize=10.5, color=s.INK, linespacing=1.35)
    ax.text(2026.2, n[-1] + 0.55, "Night\n%s of 1,825 hours" % r[-1]["night_hours_under_5"], va="center", fontsize=10.5, color=s.INK, fontweight="bold", linespacing=1.35)
    ax.set_xticks(y, [str(v) for v in y])
    ax.yaxis.set_major_formatter(lambda v, p: "%d%%" % v)
    ax.set_xlim(2015.6, 2026.1)
    ax.set_ylim(0, 14.5)
    s.save(fig, "5_texas_nights")


ALL = {"places": places, "shape": shape, "records": records, "gashours": gashours, "texas": texas, "gas": gas}

if __name__ == "__main__":
    for k in sys.argv[1:] or ALL:
        ALL[k]()
