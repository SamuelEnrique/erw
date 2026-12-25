"""Chain 1003, page /cost-of-power/battery/awards: every main figure worked out again from the resource-hour tables, not from the
monthly ones the page reads. Read only. Usage: awards.py dam | model | rt | price | offers | basis"""
import sys, polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
F = pl.Float64
def scan(t): return pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)
def n(c): return pl.col(c).cast(F, strict=False)
CT = pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago")
pl.Config.set_tbl_rows(80); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(230); pl.Config.set_float_precision(3)
AS = {"regup": ["x_regup_award_mw"], "regdn": ["x_regdn_award_mw"], "rrs": ["x_rrspfr_award_mw", "x_rrsffr_award_mw", "x_rrsufr_award_mw"],
      "ecrs": ["x_ecrs_award_mw"], "nonspin": ["x_nonspin_award_mw"]}

def awards():
    cols = ["entity", "ts_utc", "value", "node", "x_resource_status", "x_lsl_mw", "x_energy_award_mw", "x_energy_price_usd_per_mwh"] + sum(AS.values(), []) + [f"x_{s}_mcpc" for s in AS]
    return scan("ercot_dam_esr_awards").select(cols).with_columns(CT.alias("ct")).with_columns(
        pl.col("ct").dt.strftime("%Y-%m").alias("m"), pl.col("ct").dt.date().alias("day"), n("value").alias("hsl"), n("x_energy_award_mw").alias("e"),
        n("x_energy_price_usd_per_mwh").alias("p"), *[pl.sum_horizontal([n(c).fill_null(0) for c in cs]).alias(s) for s, cs in AS.items()],
        *[n(f"x_{s}_mcpc").alias(s + "_p") for s in AS])

def dam():
    a = awards().select("entity", "ts_utc", "ct", "m", "day", "hsl", "e", "p", "x_resource_status", *AS, *[s + "_p" for s in AS]).collect(engine="streaming")
    print("rows", a.height, "distinct resource-hours", a.select("entity", "ts_utc").n_unique())
    lack = {s: a.filter((pl.col(s) != 0) & pl.col(s + "_p").is_null()).height for s in AS}
    print("awards without a price", lack, a.filter((pl.col("e") != 0) & pl.col("p").is_null()).height)
    mw = a.group_by("m", "entity").agg(pl.col("hsl").max()).group_by("m").agg(pl.col("hsl").sum().alias("mw"), pl.len().alias("res"), (pl.col("hsl") <= 0).sum().alias("zero_hsl"))
    # the same fleet measured by the hour, to see what the month's highest-limit sum adds
    hr = a.group_by("m", "ts_utc").agg(pl.col("hsl").sum(), (pl.col("hsl") * (pl.col("x_resource_status") != "OUT")).sum().alias("in_")).group_by("m").agg(pl.col("hsl").mean().alias("mw_avg_hour"), pl.col("in_").mean().alias("mw_avg_not_out"), pl.col("hsl").max().alias("mw_top_hour"))
    any_ = pl.any_horizontal([pl.col("e").fill_null(0) != 0] + [pl.col(s) != 0 for s in AS])
    g = a.group_by("m").agg(pl.col("day").n_unique().alias("days"), pl.len().alias("rh"), (pl.col("e").fill_null(0) != 0).sum().alias("rh_e"), pl.col("entity").filter(any_).n_unique().alias("res_aw"),
        pl.col("e").filter(pl.col("e") > 0).sum().alias("sold"), (-pl.col("e").filter(pl.col("e") < 0)).sum().alias("bought"),
        (pl.col("e") * pl.col("p")).filter(pl.col("e") > 0).sum().alias("sold_usd"), (-(pl.col("e") * pl.col("p")).filter(pl.col("e") < 0)).sum().alias("bought_usd"),
        *[(pl.col(s) * pl.col(s + "_p")).sum().alias(s + "_usd") for s in AS])
    g = g.join(mw, on="m").join(hr, on="m").sort("m").with_columns(((pl.col("sold_usd") - pl.col("bought_usd")) / pl.col("mw") / 1000).alias("E_kw"), (pl.sum_horizontal([s + "_usd" for s in AS]) / pl.col("mw") / 1000).alias("A_kw"))
    print(g.select("m", "days", "res", "zero_hsl", "res_aw", "mw", "mw_avg_hour", "mw_avg_not_out", "mw_top_hour", "E_kw", "A_kw", (pl.col("E_kw") + pl.col("A_kw")).alias("T_kw"), "rh", "rh_e"))
    y = g.filter(pl.col("m").is_between(pl.lit("2026-01"), pl.lit("2026-08")))
    print("2026 E, A", y["E_kw"].sum(), y["A_kw"].sum(), "share of hours with energy award", g["rh_e"].sum(), g["rh"].sum(), "to Aug", g.filter(pl.col("m") < "2026-09")["rh_e"].sum(), g.filter(pl.col("m") < "2026-09")["rh"].sum())
    print("USD per kW by service", {s: round((y[s + "_usd"] / y["mw"] / 1000).sum(), 3) for s in AS})
    print("priced: sold USD/MWh", y["sold_usd"].sum() / y["sold"].sum(), "bought USD/MWh", y["bought_usd"].sum() / y["bought"].sum(), "MWh bought per MWh sold", y["bought"].sum() / y["sold"].sum())
    # duplicates: one settlement point with several resources of one name stem; limits that jump
    t = a.group_by("m", "entity").agg(pl.col("hsl").max().alias("hi"), pl.col("hsl").median().alias("mid"))
    print("Aug: sum of highest limits over 1.5 times the median", t.filter((pl.col("m") == "2026-08") & (pl.col("hi") > 1.5 * pl.col("mid"))).select(pl.len(), pl.col("hi").sum(), pl.col("mid").sum()))
    print(t.filter(pl.col("m") == "2026-08").sort("hi", descending=True).head(8))
    print("resources with fewer hours than the month", a.filter(pl.col("m") == "2026-08").group_by("entity").agg(pl.len(), pl.col("hsl").max()).filter(pl.col("len") < 744))

def model():
    b = scan("battery_stack_monthly").filter((pl.col("entity") == "ercot:HB_HUBAVG") & pl.col("variable").str.starts_with("dayahead_") & pl.col("ts_utc").is_between(pl.lit("2025-12-01T00:00:00Z"), pl.lit("2026-08-01T00:00:00Z"))).select("variable", pl.col("ts_utc").str.slice(0, 7).alias("m"), n("value")).collect()
    p = b.filter(pl.col("variable").str.contains("_(2|4)h_(revenue|discharged|days_held)")).pivot(on="m", index="variable", values="value", sort_columns=True).with_columns(pl.sum_horizontal(pl.col("^2026.*$")).alias("sum26")).sort("variable")
    print(p)

def hub(var, lo="2025-12-06", hi="2026-09-03"):
    """The hub average's price by interval start, the two hub tables together, each interval once."""
    q = [scan(t).filter((pl.col("entity") == "ercot:HB_HUBAVG") & (pl.col("variable") == var) & (pl.col("ts_utc") >= lo) & (pl.col("ts_utc") < hi)).select("ts_utc", n("value").alias("hp")).collect(engine="streaming")
         for t in ("ercot_all_hub_prices_history", "iso_rtm_hub_prices" if var == "spp_rtm" else "iso_dam_hub_prices")]
    both = pl.concat(q); u = both.group_by("ts_utc").agg(pl.col("hp").first(), pl.col("hp").n_unique().alias("k"))
    print(var, "intervals", u.height, "two prices for one interval", u.filter(pl.col("k") > 1).height)
    return u.select("ts_utc", "hp")

def rt():
    h = hub("spp_rtm", "2026-02-01", "2026-08-29").with_columns(pl.col("ts_utc").str.slice(14, 2).cast(pl.Int32).alias("mi"), (pl.col("ts_utc").str.slice(0, 13) + ":00:00Z").alias("hr"))
    w = h.pivot(on="mi", index="hr", values="hp").rename({"hr": "ts_utc", "0": "h1", "15": "h2", "30": "h3", "45": "h4"})
    ras = ["x_as_regup_mwh", "x_as_regdn_mwh", "x_as_rrspfr_mwh", "x_as_rrsffr_mwh", "x_as_rrsufr_mwh", "x_as_ecrs_mwh", "x_as_nspin_mwh"]
    s = scan("ercot_sced_esr_hourly").select("entity", "ts_utc", *[n(f"x_net_q{i}_mwh").alias(f"q{i}") for i in (1, 2, 3, 4)], n("x_discharge_mwh").alias("dis"), n("x_charge_mwh").alias("chg"), *[n(c) for c in ras], pl.lit(1).alias("in_rt")).collect(engine="streaming")
    a = awards().filter((pl.col("m") >= "2026-02") & (pl.col("day") <= pl.date(2026, 8, 27))).select("entity", "ts_utc", "hsl", pl.col("e").fill_null(0), pl.col("p").fill_null(0), *AS, *[pl.col(x + "_p").fill_null(0) for x in AS], pl.lit(1).alias("in_da")).collect(engine="streaming")
    print("rows sced, da", s.height, a.height, "sced repeated", s.height - s.select("entity", "ts_utc").n_unique())
    j = s.join(a, on=["entity", "ts_utc"], how="full", coalesce=True).join(w, on="ts_utc", how="left").with_columns(CT.dt.strftime("%Y-%m").alias("m"), pl.col("e").fill_null(0), pl.col("p").fill_null(0), pl.col("dis").fill_null(0), pl.col("chg").fill_null(0))
    print("no hub price", j.filter(pl.any_horizontal([pl.col(f"h{i}").is_null() for i in (1, 2, 3, 4)])).height, "in one file only", j.filter(pl.col("in_rt").is_null()).height, j.filter(pl.col("in_da").is_null()).height)
    j = j.with_columns((pl.col("e") * pl.col("p") + pl.sum_horizontal([pl.col(x).fill_null(0) * pl.col(x + "_p").fill_null(0) for x in AS])).alias("da_usd"),
        pl.sum_horizontal([(pl.col(f"q{i}").fill_null(0) - pl.col("e") / 4) * pl.col(f"h{i}") for i in (1, 2, 3, 4)]).alias("dev_usd"),
        pl.min_horizontal(pl.col("dis"), pl.col("e").clip(0, None)).alias("both"))
    mw = j.group_by("m", "entity").agg(pl.col("hsl").max()).group_by("m").agg(pl.col("hsl").sum().alias("mw"))
    g = j.group_by("m").agg(pl.col("da_usd").sum(), pl.col("dev_usd").sum(), pl.col("dis").sum(), pl.col("chg").sum(), pl.col("e").clip(0, None).sum().alias("sold"), (-pl.col("e").clip(None, 0)).sum().alias("bought"), pl.col("both").sum(),
        *[pl.col(c).sum() for c in ras], *[pl.col(x).sum() for x in AS]).join(mw, on="m").sort("m").with_columns((pl.col("da_usd") / pl.col("mw") / 1000).alias("DA_kw"), (pl.col("dev_usd") / pl.col("mw") / 1000).alias("DEV_kw"))
    print(g.select("m", "mw", "DA_kw", "DEV_kw", "dis", "sold", "chg", "bought", "both")); t = g.sum()
    six = g.filter(pl.col("m") < "2026-08"); print("Feb to Jul DA, DEV", six["DA_kw"].sum(), six["DEV_kw"].sum())
    print("totals", t.select("dis", "sold", "chg", "bought", "both").row(0), "sold/dis", t["sold"][0] / t["dis"][0], "sold and put out in the same hour / dis", t["both"][0] / t["dis"][0], "/ sold", t["both"][0] / t["sold"][0])
    print({c: round(t[c][0]) for c in ras + list(AS)})
    days = {"2026-02": 28, "2026-03": 31, "2026-04": 30, "2026-05": 31, "2026-06": 30, "2026-07": 31, "2026-08": 27}
    print("MWh out per MW a day", sum(r["dis"] / r["mw"] for r in g.iter_rows(named=True)) / sum(days.values()))
    r = j.group_by("entity").agg(pl.col("da_usd").sum(), pl.col("dev_usd").sum(), pl.col("hsl").max())
    r = r.filter(pl.col("hsl") > 0); neg = r.filter(pl.col("dev_usd") < 0)
    print("resources with MW", r.height, "with real-time energy money below zero over the span", neg.height, "their MW", neg["hsl"].sum(), "their DA usd", neg["da_usd"].sum(), "their deviation usd", neg["dev_usd"].sum())
    dd = j.with_columns(CT.dt.date().alias("d")).group_by("d").agg(pl.col("dev_usd").sum(), pl.col("da_usd").sum()); print("days fleet deviation below zero", dd.filter(pl.col("dev_usd") < 0).height, "of", dd.height)

def price():
    """The page's 'price' part: what the fleet and the model net on a MWh, and the charging each has paid for in it."""
    a = awards().filter((pl.col("m") >= "2026-01") & (pl.col("m") <= "2026-08")).select("m", "entity", "ts_utc", "hsl", pl.col("e").fill_null(0), pl.col("p").fill_null(0)).collect(engine="streaming")
    mw = a.group_by("m", "entity").agg(pl.col("hsl").max()).group_by("m").agg(pl.col("hsl").sum().alias("mw"))
    g = a.group_by("m").agg(pl.col("e").clip(0, None).sum().alias("s"), (-pl.col("e").clip(None, 0)).sum().alias("b"), (pl.col("e").clip(0, None) * pl.col("p")).sum().alias("su"), (-(pl.col("e").clip(None, 0) * pl.col("p"))).sum().alias("bu")).join(mw, on="m").sort("m")
    S, B, SU, BU = [(g[c] / g["mw"]).sum() for c in ("s", "b", "su", "bu")]
    PM = 16931.482 / 440.299
    print("per MW: sold", S, "bought", B, "a day", S / 243, "sell price", SU / S, "buy price", BU / B, "net per MWh sold", (SU - BU) / S, "bought per sold", B / S, "model net", PM)
    print("page's price part USD/kW", S * (PM - (SU - BU) / S) / 1000)
    full = SU / S - BU / B / 0.86; print("with the model's own 1/0.86 MWh bought for each sold: net", full, "price part", S * (PM - full) / 1000)
    d = hub("spp_dam", "2026-01-01", "2026-09-02"); j = a.join(d, on="ts_utc", how="left")
    print("node less hub, sold and bought, by month"); print(j.group_by("m").agg(((pl.col("p") - pl.col("hp")) * pl.col("e").clip(0, None)).sum() / pl.col("e").clip(0, None).sum(), (((pl.col("p") - pl.col("hp")) * pl.col("e").clip(None, 0)).sum() / pl.col("e").clip(None, 0).sum()).alias("bought")).sort("m"))

if __name__ == "__main__":
    {"dam": dam, "model": model, "rt": rt, "price": price}[sys.argv[1]]()
