"""How big the gas fleet of the lower 48 was each November, and how much of it ran at 3 a.m. Writes data/gas_fleet.csv.

EIA's monthly list of generators (Form EIA-860M): every gas-fired unit that is on the operating list now with its first month, and every unit on the retired
list with its last. A unit is in the fleet of a November if it had started by then and had not yet retired. Net summer capacity, GW; units out of
service or on standby are still in the fleet. A unit whose capacity was changed without a new unit number counts at today's size in every year.
Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c

NOW, GONE = "eia860m_operating_generators", ["eia860m_retired_generators_all", "eia860m_retired_generators"]
KEEP = ["plant_id", "generator_id", "technology", "state", "net_summer_mw", "operating_year", "operating_month"]


def units(table, extra=()):
    d = pl.scan_csv(c.path(table), skip_rows=c.head(table), infer_schema=False).select(KEEP + list(extra)).collect()
    d = d.filter((pl.col("technology").str.starts_with("Natural Gas") | (pl.col("technology") == "Other Natural Gas")) & ~pl.col("state").is_in(["AK", "HI", "PR"]))
    n = lambda k: pl.col(k).cast(pl.Float64, strict=False)
    return d.with_columns(mw=n("net_summer_mw"), start=(n("operating_year") * 100 + n("operating_month")).cast(pl.Int64), key=pl.col("plant_id") + "|" + pl.col("generator_id"))


if __name__ == "__main__":
    a = units(NOW)
    b = pl.concat([units(t, ["retirement_date"]) for t in GONE]).unique(subset=["key"], keep="last").filter(~pl.col("key").is_in(a["key"].implode()))
    b = b.with_columns(end=pl.col("retirement_date").str.slice(0, 7).str.replace("-", "").cast(pl.Int64))
    three = {y: float(c.read("gas_by_hour")[3]["gas_%d_gw" % y]) for y in (2021, 2026)}
    rows = []
    for y in range(2019, 2027):
        t = y * 100 + 11
        x, z = a.filter(pl.col("start") <= t), b.filter((pl.col("start") <= t) & (pl.col("end") > t))
        year = pl.col("start").is_between(t - 99, t)
        opened = a.filter(year)["mw"].sum() + b.filter(year)["mw"].sum()
        shut = b.filter(pl.col("end").is_between(t - 99, t) & (pl.col("start") <= t))["mw"].sum()
        rows.append([y, x.height + z.height, round((x["mw"].sum() + z["mw"].sum()) / 1000, 1), round(opened / 1000, 1), round(shut / 1000, 1), three.get(y, "")])
    c.write("gas_fleet", ["Gas-fired power plants of the lower 48 each November, and what they made at 3 a.m. on average over the year to November", "Source: EIA, Form EIA-860M, ERW tables %s (retrieved %s) and %s; the hour from gas_by_hour.csv" % (NOW, c.retrieved(NOW), " and ".join(GONE)),
                          "Net summer capacity. The years run from December to November. %d units on the operating list and %d on the retired list state none and count as zero" % (a["mw"].null_count(), b["mw"].null_count())],
            ["november", "units", "fleet_gw", "opened_in_the_year_gw", "shut_in_the_year_gw", "made_at_3am_gw"], rows)
    for r in rows:
        print(r)
    p, q = [r for r in rows if r[0] in (2021, 2026)]
    since = [r for r in rows if r[0] > 2021]
    print("fleet %+.1f GW, %+.1f percent: opened %.1f, shut %.1f; at 3 a.m. %+.1f GW, %+.0f percent; share of the fleet running at 3 a.m. %.0f to %.0f percent" % (
        q[2] - p[2], 100 * (q[2] / p[2] - 1), sum(r[3] for r in since), sum(r[4] for r in since), q[5] - p[5], 100 * (q[5] / p[5] - 1), 100 * p[5] / p[2], 100 * q[5] / q[2]))
