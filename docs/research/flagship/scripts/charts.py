"""The flagship's charts, drawn from the files in ../data and from nothing else. Usage: python charts.py [name ...]   (no name: all)
Charts 1 to 5 belong to draft.md, 6 to page_texas.md, 7 to page_forecasts.md. charts/earlier/ holds pictures of earlier drafts, drawn on
counts that were since replaced. Energy Research Warehouse (ERW), chain 1004."""

import sys

import common as c
import style as s

EIA = "EIA, Form EIA-930, hourly demand"
HOURS = ([0, 3, 6, 9, 12, 15, 18, 21], ["midnight", "3 a.m.", "6 a.m.", "9 a.m.", "noon", "3 p.m.", "6 p.m.", "9 p.m."])


def under():
    """Hours a year under 359 GW, with the quietest hour of each year beneath."""
    r = {int(q["year"]): q for q in c.read("quietest_hour_of_the_year")}
    fig, ax = s.figure("Hours a year when the lower 48 states drew less than 359 gigawatts",
                       "All balancing authorities added hour by hour, 1 January to 30 November. Under each year: its quietest hour.",
                       "Source: " + EIA + " of every balancing authority. 2020 has no count: one utility's record is blank nearly all year. Data: data/quietest_hour_of_the_year.csv.", size=(8.4, 5.0), left=0.065, right=0.985, bottom=0.215)
    s.rules(ax)
    years = list(range(2019, 2027))
    for i, y in enumerate(years):
        if y not in r:
            ax.text(i, 8, "no count", ha="center", va="bottom", fontsize=9, color=s.GREY)
            continue
        v = int(r[y]["hours_under_359"])
        ax.bar(i, v, 0.62, color=s.PALE, zorder=2)
        last = y == 2026
        ax.text(i, v + 7, str(v), ha="center", va="bottom", fontsize=17 if last else 11, color=s.CARDINAL if last else s.INK, fontweight="bold" if last else "normal")
    ax.set_xticks(range(len(years)), ["%d\n%s" % (y, "%.0f GW" % float(r[y]["quietest_hour_gw"]) if y in r else "") for y in years], linespacing=1.55)
    ax.set_yticks([0, 100, 200, 300, 400, 500])
    ax.set_ylim(0, 505)
    ax.set_xlim(-0.55, len(years) - 0.45)
    s.save(fig, "1_hours_under_359")


def shape():
    """What was added since 2019 by hour of the day."""
    r = c.read("shape_of_growth")
    h, a, b = [int(q["hour"]) for q in r], [float(q["demand_2019_gw"]) for q in r], [float(q["added_gw"]) for q in r]
    fig, ax = s.figure("Demand added between 2019 and 2026, by hour of the day",
                       "Gigawatts on the quietest tenth of weekdays, lower 48 states, and the rise as a percentage of that hour in 2019.",
                       "Source: " + EIA + ". Data: data/shape_of_growth.csv.", size=(8.4, 4.9), left=0.06, right=0.985, bottom=0.115)
    s.rules(ax)
    ax.axvspan(6, 19.5, color="#F7F3EA", zorder=0, lw=0)
    ax.text(12.75, 6.5, "daylight: solar panels on roofs hide\npart of demand from the grid's meters", ha="center", va="center", fontsize=9.5, color=s.GREY, linespacing=1.35)
    ax.plot(h, b, color=s.CARDINAL, lw=2.8, zorder=4)
    low = min(h, key=lambda i: b[i])
    for i, dy in ((3, 4.4), (low, 4.4), (20, -4.2)):
        ax.plot([i], [b[i]], marker="o", ms=6, color=s.CARDINAL, mec=s.PAGE, mew=1.5, zorder=5)
        ax.text(i, b[i] + dy, "%+.0f GW, %+.0f%%" % (b[i], 100 * b[i] / a[i]), ha="center", va="center", fontsize=10.5, fontweight="bold" if i == 3 else "normal", color=s.INK)
        print("  hour %d: 2019 %.1f, added %.1f, %.1f percent" % (i, a[i], b[i], 100 * b[i] / a[i]))
    ax.set_xticks(*HOURS)
    ax.tick_params(axis="x", pad=9)
    ax.set_ylim(0, 52)
    ax.set_xlim(-0.4, 23.4)
    s.save(fig, "2_added_by_hour")


def places():
    """What every region added at the country's hundred quietest hours."""
    r = [q for q in c.read("quietest_hours_by_region") if q["region"] != "The lower 48"][::-1]
    names = {"Dominion's zone of PJM": "Dominion's zone (Virginia)", "AEP's zone of PJM": "AEP's zone (Virginia to Michigan)", "The rest of PJM": "The rest of PJM (New Jersey to Chicago)"}
    fig, ax = s.figure("What each region added to the country's quietest hours since 2019",
                       "Gigawatts added by 2026, and the rise in percent. All regions are read at the same hundred hours of each year.",
                       "Source: " + EIA + " by balancing authority and by PJM zone. The Southeast and Florida are drawn together because customers moved from one meter to the other in 2022. "
                       "Data: data/quietest_hours_by_region.csv.", size=(8.4, 6.0), left=0.335, right=0.97, bottom=0.095)
    s.rules(ax, "x")
    for i, q in enumerate(r):
        v = float(q["change_2019_to_2026"]) / 1000
        top = i >= len(r) - 2
        ax.barh(i, v, 0.66, color=s.CARDINAL if top else s.PALE, zorder=2)
        ax.text(v + 0.15, i, "%.1f" % v, va="center", ha="left", fontsize=11 if top else 10.5, color=s.INK, fontweight="bold" if top else "normal")
        ax.text(v + (1.35 if v >= 10 else 1.02), i, "%+.0f%%" % (100 * (float(q["2026"]) / float(q["2019"]) - 1)), va="center", ha="left", fontsize=10, color=s.GREY)
    ax.set_yticks(range(len(r)), [names.get(q["region"], q["region"]) for q in r])
    for t in ax.get_yticklabels():
        t.set_color(s.INK)
        t.set_fontsize(10.5)
    ax.set_xticks([0, 5, 10, 15])
    ax.set_xlim(0, 16.6)
    ax.set_ylim(-0.6, len(r) - 0.4)
    print("  bars add up to %.1f GW" % (sum(float(q["change_2019_to_2026"]) for q in r) / 1000))
    s.save(fig, "3_quietest_hours_by_region")


def gas():
    """Gas-fired output by hour of the day, 2021 and 2026."""
    r = c.read("gas_by_hour")
    h, a, b = [int(q["hour"]) for q in r], [float(q["gas_2021_gw"]) for q in r], [float(q["gas_2026_gw"]) for q in r]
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
    print("  3 a.m. %.1f to %.1f, noon %.1f to %.1f" % (a[3], b[3], a[12], b[12]))
    ax.set_xticks(*HOURS)
    ax.tick_params(axis="x", pad=9)
    ax.set_ylim(0, 262)
    ax.set_xlim(-0.4, 23.2)
    s.save(fig, "4_gas_by_hour")


def texas():
    """Nearly free hours in Texas a year, by night and by day."""
    r = c.read("texas_free_power")
    y, n, d = ([int(q[k]) for q in r] for k in ("year", "night_hours_under_5", "day_hours_under_5"))
    fig, ax = s.figure("Hours when wholesale power in Texas was nearly free, by night and by day",
                       "Hours with a price under USD 5 a megawatt-hour, ERCOT hub average, real time, 1 January to 30 November of each year.",
                       "Source: ERCOT, historical real-time hub prices. Night is midnight to 5 a.m., day 9 a.m. to 4 p.m., Central time. Data: data/texas_free_power.csv.", size=(8.4, 4.9), left=0.06, right=0.875, bottom=0.135)
    s.rules(ax)
    ax.plot(y, d, color=s.BLUE, lw=2.4, marker="o", ms=5, zorder=3.5, clip_on=False)
    ax.plot(y, n, color=s.CARDINAL, lw=2.6, marker="o", ms=5, zorder=4, clip_on=False)
    ax.text(2026.2, d[-1], "Day\n%d hours" % d[-1], va="center", fontsize=10.5, color=s.INK, linespacing=1.35)
    ax.text(2026.2, n[-1] + 9, "Night\n%d hours" % n[-1], va="center", fontsize=10.5, color=s.INK, fontweight="bold", linespacing=1.35)
    ax.set_xticks(y, [str(v) for v in y])
    ax.set_xlim(2014.7, 2026.15)
    ax.set_ylim(0, 322)
    s.save(fig, "6_texas_free_power")


def texas_hours():
    """Nearly free hours in Texas by hour of the day: the mean of 2015 to 2020, and 2026."""
    r = c.read("texas_free_power_by_hour")
    h, a, b = [int(q["hour"]) for q in r], [float(q["mean_of_2015_to_2020"]) for q in r], [float(q["2026"]) for q in r]
    fig, ax = s.figure("Nearly free hours in Texas, by the hour of the day",
                       "Hours a year with a price under USD 5 a megawatt-hour, ERCOT hub average, real time, January to November.",
                       "Source: ERCOT, historical real-time hub prices. Hours are named by their start, Central time. Data: data/texas_free_power_by_hour.csv.", size=(8.4, 4.7), left=0.055, right=0.985, bottom=0.135)
    s.rules(ax)
    for k in h:
        ax.bar(k - 0.21, a[k], 0.38, color=s.BLUE, zorder=2)
        ax.bar(k + 0.21, b[k], 0.38, color=s.CARDINAL, zorder=2)
    ax.text(2.6, 37.5, "2015 to 2020, average year", ha="center", fontsize=10.5, color=s.INK)
    ax.text(13.2, 44.6, "2026", ha="center", fontsize=11, color=s.INK, fontweight="bold")
    ax.set_xticks(*HOURS)
    ax.set_ylim(0, 54)
    ax.set_xlim(-0.7, 23.7)
    print("  night %.0f and %.0f; day %.0f and %.0f" % (sum(a[:5]), sum(b[:5]), sum(a[9:16]), sum(b[9:16])))
    s.save(fig, "5_texas_by_hour_of_day")


def forecasts():
    """Promised growth and what came, by the year the forecast was filed."""
    r = c.read("forecasts_graded")
    y, p = [int(q["filed"]) for q in r], [float(q["promised_pct"]) for q in r]
    g = [(int(q["filed"]), float(q["came_pct"])) for q in r if q["came_pct"] != ""]
    fig, ax = s.figure("Four-year growth in US electricity: what planners promised, what came",
                       "Percent, by the year the forecast was filed. The last four promises have not come due.",
                       "Source: FERC Form 714, forecasts of 82 to 156 planning areas a year, added; EIA, retail sales of electricity. The growth promised in 2022 is graded on the twelve months to October 2026. "
                       "Data: data/forecasts_graded.csv.", size=(8.4, 4.9), left=0.06, right=0.9, bottom=0.155)
    s.rules(ax)
    ax.plot(y, p, color=s.BLUE, lw=2.4, marker="o", ms=5, zorder=3)
    ax.plot([k for k, _ in g], [v for _, v in g], color=s.CARDINAL, lw=2.6, marker="o", ms=5, zorder=4)
    ax.text(2026.25, p[-1], "Promised\n%.0f%%" % p[-1], va="center", fontsize=10.5, color=s.INK, linespacing=1.35)
    ax.text(2020.9, 8.5, "Came", va="center", ha="center", fontsize=10.5, color=s.INK, fontweight="bold")
    ax.set_xticks([k for k in y if k % 2 == 0], [str(k) for k in y if k % 2 == 0])
    ax.yaxis.set_major_formatter(lambda v, _: "%d%%" % v)
    ax.set_xlim(2006.6, 2026.2)
    ax.set_ylim(-2, 29.5)
    s.save(fig, "7_forecasts_graded")


ALL = {"under": under, "shape": shape, "places": places, "gas": gas, "texas": texas, "texas_hours": texas_hours, "forecasts": forecasts}

if __name__ == "__main__":
    for k in sys.argv[1:] or ALL:
        ALL[k]()
