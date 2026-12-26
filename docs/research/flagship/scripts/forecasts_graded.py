"""Twenty years of the grid's own demand forecasts, graded against what was sold. Writes data/forecasts_graded.csv and data/forecasts_in_short.csv.

    a forecast   each planning area's forecast of its yearly energy, FERC Form 714, Part III, Schedule 2. A filing made in 2022 forecasts 2022 and the ten
                 years after. Promised: the sum of all filers' fourth year on over the sum of their first year, inside the one filing, on the filers that
                 give both years. No filer is compared with a sum it is not in
    what came    electricity sold to customers in the United States, EIA-861M, over the same span. For 2026, the twelve months to October 2026
    units        some filers report MWh as GWh or as kWh. The energy is set beside the same filer's peak: a filing whose load factor lies between 0.2 and
                 1.0 only when it is moved by a thousand is moved by a thousand; one that fits neither way is left out
    overlap      a utility inside a grid operator can file beside it, so energy is counted twice in the sums. The seven grid operators alone, who do not
                 overlap, are given beside the sums

Energy Research Warehouse (ERW), chain 1004."""

import datetime as dt

import polars as pl

import common as c

T, S = "ferc714_planning_area_forecasts", "eia_retail_sales_monthly"
ERCOT = "ferc714:58"
SEVEN = ["ferc714:58", "ferc714:119", "ferc714:203", "ferc714:146", "ferc714:24", "ferc714:100", "ferc714:76"]      # ERCOT, MISO, PJM, NYISO, California ISO, SPP, ISO New England, by respondent number


def filings():
    x = pl.scan_csv(c.path(T), skip_rows=c.head(T), infer_schema=False).select("entity", "variable", "ts_utc", "value", "x_report_year").collect()
    x = x.with_columns(v=pl.col("value").cast(pl.Float64), y=pl.col("ts_utc").str.slice(0, 4).cast(pl.Int32), filed=pl.col("x_report_year").cast(pl.Int32) + 1)
    w = x.pivot(on="variable", index=["entity", "filed", "y"], values="v", aggregate_function="first").with_columns(peak=pl.max_horizontal("summer_peak_forecast_mw", "winter_peak_forecast_mw"))
    lf = pl.col("net_energy_forecast_mwh") / (8760 * pl.col("peak"))
    fits = lambda k: (lf * k).is_between(0.2, 1.0)
    w = w.with_columns(twh=pl.when(fits(1)).then(pl.col("net_energy_forecast_mwh")).when(fits(1000)).then(pl.col("net_energy_forecast_mwh") * 1000).when(fits(0.001)).then(pl.col("net_energy_forecast_mwh") / 1000) / 1e6)
    return w.filter(pl.col("twh").is_not_null()).select("entity", "filed", "y", "twh")


def sold():
    s = pl.scan_csv(c.path(S), skip_rows=c.head(S), infer_schema=False).filter((pl.col("variable") == "retail_sales") & pl.col("entity").str.ends_with(":US:ALL")).select("ts_utc", "value").collect()
    s = s.with_columns(v=pl.col("value").cast(pl.Float64) / 1e6, d=pl.col("ts_utc").str.slice(0, 10).str.to_date()).unique(subset=["d"], keep="last")
    y = {r["y"]: r["v"] for r in s.group_by(pl.col("d").dt.year().alias("y")).agg(pl.col("v").sum(), n=pl.len()).filter(pl.col("n") == 12).iter_rows(named=True)}
    q = s.filter(pl.col("d").is_between(dt.date(2025, 11, 1), dt.date(2026, 10, 1)))
    assert q.height == 12 and 2026 not in y
    return y | {2026: q["v"].sum()}


def promised(p, f, n=4, only=None, drop=()):
    a = p.filter((pl.col("filed") == f) & pl.col("y").is_in([f, f + n]) & ~pl.col("entity").is_in(list(drop)))
    a = a.filter(pl.col("entity").is_in(only)) if only else a
    b = a.pivot(on="y", index="entity", values="twh").drop_nulls()
    if not b.height:
        return 0, None, None, None, None
    u, v = b[str(f)], b[str(f + n)]
    return b.height, u.sum(), v.sum(), 100 * (v.sum() / u.sum() - 1), 100 * (v / u - 1).median()


if __name__ == "__main__":
    p, s = filings(), sold()
    rows, grade = [], {}
    r1 = lambda v: "" if v is None else round(v, 1) + 0.0      # adding nought turns a minus nought into nought
    for f in range(2007, 2027):
        k, u, v, all_, med = promised(p, f)
        came = 100 * (s[f + 4] / s[f] - 1) if f + 4 <= 2026 else None
        seven = promised(p, f, only=SEVEN)[3]
        rest = promised(p, f, drop=(ERCOT,))[3]
        grade[f] = (all_, came)
        rows.append([f, k, round(u), round(v), r1(all_), r1(came), r1(seven), r1(rest), r1(med)])
        print(rows[-1])
    c.write("forecasts_graded", ["Growth in yearly electricity over four years: promised by the grid's planners, and what came, percent, by the year the forecast was filed",
                                 "Source: FERC Form 714, Part III, Schedule 2, ERW table %s (retrieved %s); EIA, retail sales of electricity, ERW table %s (retrieved %s)" % (T, c.retrieved(T), S, c.retrieved(S)),
                                 "promised: all filers' fourth year on over their first year, inside one filing. came: US retail sales over the same span; 2026 is the twelve months to October 2026"],
            ["filed", "filers", "first_year_twh", "fourth_year_on_twh", "promised_pct", "came_pct", "promised_by_the_seven_grid_operators_pct", "promised_without_ercot_pct", "median_filer_pct"], rows)
    short = []
    for name, span in (("2007 to 2016", range(2007, 2017)), ("2017 to 2019", range(2017, 2020)), ("2020 to 2022", range(2020, 2023))):
        a, b = (sum(grade[f][i] for f in span) / len(span) for i in (0, 1))
        short.append(["of every 100 promised in the filings of %s, came" % name, round(100 * b / a), ""])
        print("%s, %d filings: promised %.1f, came %.1f: %.0f of every 100" % (name, len(span), a, b, 100 * b / a))
    best = max((100 * (s[y + 4] / s[y] - 1), y) for y in range(2007, 2023))
    long = max((100 * (s[y + 4] / s[y] - 1), y) for y in s if y + 4 in s)
    print("the most that came in any four years since 2007: %.1f percent, from %d; since the sales begin in %d: %.1f from %d; the newest promise is %.1f times the first" % (*best, min(s), *long, grade[2026][0] / best[0]))
    k, u, v, all_, med = promised(p, 2026)
    e = p.filter((pl.col("filed") == 2026) & (pl.col("entity") == ERCOT) & pl.col("y").is_in([2026, 2030])).sort("y")["twh"].to_list()
    last = p.filter((pl.col("filed") == 2026) & pl.col("y").is_in([2026, 2030])).pivot(on="y", index="entity", values="twh").drop_nulls().with_columns(g=100 * (pl.col("2030") / pl.col("2026") - 1))
    print("filed in 2026: %d filers, %.0f to %.0f TWh, %.1f percent; ERCOT %.0f to %.0f (%+.0f percent), %.0f percent of all the added energy; without it %.1f; median filer %.1f, under 5 percent: %d" % (
        k, u, v, all_, e[0], e[1], 100 * (e[1] / e[0] - 1), 100 * (e[1] - e[0]) / (v - u), promised(p, 2026, drop=(ERCOT,))[3], med, last.filter(pl.col("g") < 5).height))
    one = max((100 * (s[y + 1] / s[y] - 1), y + 1) for y in range(2007, 2025))
    short += [["the most that came in any four years since 2007, from %d" % best[1], round(best[0], 1), "percent"], ["the same in average gigawatts", round((s[best[1] + 4] - s[best[1]]) / 8.76, 1), "GW"],
              ["the newest promise over that", round(grade[2026][0] / best[0], 1), "times"], ["the newest promise on what was sold in the twelve months to October 2026", round(s[2026] * all_ / 100 / 8.76), "GW"],
              ["sold in the twelve months to October 2026", round(s[2026]), "TWh"], ["the newest promise, a year at a time", round(100 * ((1 + all_ / 100) ** 0.25 - 1), 1), "percent"],
              ["the most that came in any one calendar year since 2007, in %d" % one[1], round(one[0], 1), "percent"], ["2026, ten months and the last two of 2025, over 2025", round(100 * (s[2026] / s[2025] - 1), 1), "percent"],
              ["ERCOT's filing of 2026, its first year", round(e[0]), "TWh"], ["ERCOT's filing of 2026, four years on", round(e[1]), "TWh"], ["ERCOT's growth in it", round(100 * (e[1] / e[0] - 1)), "percent"],
              ["ERCOT's part of all the added energy", round(100 * (e[1] - e[0]) / (v - u)), "percent"], ["the promise without ERCOT", round(promised(p, 2026, drop=(ERCOT,))[3], 1), "percent"],
              ["filers of 2026", k, ""], ["of them promising under 5 percent", last.filter(pl.col("g") < 5).height, ""], ["the median filer's promise", round(med, 1), "percent"]]
    c.write("forecasts_in_short", ["The grading of forecasts_graded.csv in short, and the newest promise taken apart", "Source: as forecasts_graded.csv"], ["what", "value", "unit"], short)
    for r in short:
        print("  ", r)
    print("in average gigawatts, on what was sold in the twelve months to October 2026 (%.0f TWh): the newest promise is %.0f GW by 2030, the best four years were %.0f GW" % (s[2026], s[2026] * all_ / 100 / 8.76, (s[best[1] + 4] - s[best[1]]) / 8.76))
