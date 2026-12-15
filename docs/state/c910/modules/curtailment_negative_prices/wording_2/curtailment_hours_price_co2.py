"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_hours_price_co2). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_curtailment_hours_price_co2.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)      # one row for each hour of the day, Pacific standard time (UTC-8)
hc, ho = int(d["curtailment_hours"].sum()), int(d["other_hours"].sum())
pc, po = d["price_sum_curtailment"].sum(), d["price_sum_other"].sum()      # USD per MWh summed over the hours
rc, ro = d["rate_sum_curtailment"].sum(), d["rate_sum_other"].sum()        # kg CO2 per MWh summed over the hours
period = int(d["hours_in_period"].iloc[0])
print("hours_period=%d" % period)
print("hours_compared=%d" % (hc + ho))
print("hours_with_price=%d" % d["hours_with_price"].iloc[0])
print("hours_with_rate=%d" % d["hours_with_rate"].iloc[0])
print("threshold_mwh=%.6f" % d["threshold_mwh"].iloc[0])
print("curtailment_hours=%d" % hc)
print("other_hours=%d" % ho)
print("curtailed_mwh=%.6f" % d["curtailed_mwh"].sum())
print("curtailment_hours_not_compared=%d" % d["curtailment_hours_not_compared"].sum())
print("curtailed_mwh_not_compared=%.6f" % d["curtailed_mwh_not_compared"].sum())
print("curtailed_mwh_other_hours=%.6f" % d["curtailed_mwh_other_hours"].sum())
print("share_compared_pct=%.6f" % ((hc + ho) / period * 100))
print("share_curtailment_hours_pct=%.6f" % (hc / (hc + ho) * 100))
print("price_curtailment_usd_mwh=%.4f" % (pc / hc))
print("price_other_usd_mwh=%.4f" % (po / ho))
print("price_apart_usd_mwh=%.4f" % (pc / hc - po / ho))
print("price_all_usd_mwh=%.4f" % ((pc + po) / (hc + ho)))
print("rate_curtailment_kg_mwh=%.4f" % (rc / hc))
print("rate_other_kg_mwh=%.4f" % (ro / ho))
print("rate_apart_kg_mwh=%.4f" % (rc / hc - ro / ho))
print("rate_all_kg_mwh=%.4f" % ((rc + ro) / (hc + ho)))
marginal = "marginal_sum_curtailment" in d.columns
if marginal:
    mc, mo = d["marginal_sum_curtailment"].sum(), d["marginal_sum_other"].sum()
    print("marginal_curtailment_kg_mwh=%.4f" % (mc / hc))
    print("marginal_other_kg_mwh=%.4f" % (mo / ho))
    print("marginal_all_kg_mwh=%.4f" % ((mc + mo) / (hc + ho)))
# the hours of the day with the most curtailed MWh (every curtailment hour of the period; a tie by the earlier hour)
d["mwh_all"] = d["curtailed_mwh"] + d["curtailed_mwh_not_compared"]
top = d[d["mwh_all"] > 0].sort_values(["mwh_all", "hour_of_day_pst"], ascending=[False, True]).head(3)
print("curtailed_mwh_all=%.6f" % d["mwh_all"].sum())
for i, k in enumerate(top["hour_of_day_pst"]):
    print("top_hour_%d=%d" % (i + 1, k))
print("top_hours_mwh=%.6f" % top["mwh_all"].sum())
print("top_hours_share_pct=%.6f" % (top["mwh_all"].sum() / d["mwh_all"].sum() * 100))
th = int(top["curtailment_hours"].sum())
print("top_hours_curtailment_hours=%d" % th)
if th:
    print("top_hours_price_curtailment_usd_mwh=%.4f" % (top["price_sum_curtailment"].sum() / th))
    print("top_hours_rate_curtailment_kg_mwh=%.4f" % (top["rate_sum_curtailment"].sum() / th))
mw = d["mw"].iloc[0]
if pd.notna(mw) and float(mw) > 0:      # a load of a stated MW: in the curtailment hours, and in every hour compared
    mw = float(mw)
    print("mw=%.6f" % mw)
    print("load_curtailment_mwh=%.3f" % (mw * hc))
    print("load_curtailment_usd=%.2f" % (mw * pc))
    print("load_curtailment_t=%.3f" % (mw * rc / 1000))
    print("load_all_mwh=%.3f" % (mw * (hc + ho)))
    print("load_all_usd=%.2f" % (mw * (pc + po)))
    print("load_all_t=%.3f" % (mw * (rc + ro) / 1000))
    if marginal:
        print("load_curtailment_t_marginal=%.3f" % (mw * mc / 1000))
        print("load_all_t_marginal=%.3f" % (mw * (mc + mo) / 1000))
if "price_below_zero_hours" in d.columns:      # the hours by their day-ahead price, when the question asked about a price below zero
    nb, nbc = int(d["price_below_zero_hours"].sum()), int(d["price_below_zero_curtailment_hours"].sum())
    nbn, nbcn = int(d["price_below_zero_hours_not_compared"].sum()), int(d["price_below_zero_curtailment_hours_not_compared"].sum())
    print("price_below_zero_hours=%d" % nb)
    print("price_below_zero_curtailment_hours=%d" % nbc)
    print("price_below_zero_other_hours=%d" % (nb - nbc))
    print("price_below_zero_share_pct=%.6f" % (nb / (hc + ho) * 100))
    print("price_below_zero_share_of_curtailment_hours_pct=%.6f" % (nbc / hc * 100))
    print("price_below_zero_share_of_other_hours_pct=%.6f" % ((nb - nbc) / ho * 100))
    print("price_zero_hours=%d" % d["price_zero_hours"].sum())      # a price of exactly zero is not below zero
    print("price_zero_curtailment_hours=%d" % d["price_zero_curtailment_hours"].sum())
    print("hours_with_price_not_compared=%d" % (d["hours_with_price"].iloc[0] - (hc + ho)))      # a price and no CO2 rate
    print("price_below_zero_hours_not_compared=%d" % nbn)
    print("price_below_zero_curtailment_hours_not_compared=%d" % nbcn)
    print("price_below_zero_hours_with_price=%d" % (nb + nbn))      # over every hour of the period that holds a price
    print("price_below_zero_curtailment_hours_with_price=%d" % (nbc + nbcn))
    if nb:
        print("curtailment_share_of_price_below_zero_pct=%.6f" % (nbc / nb * 100))
