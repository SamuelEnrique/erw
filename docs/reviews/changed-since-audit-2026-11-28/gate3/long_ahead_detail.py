"""Session 11417: the details behind two counts of section 30 (late starts per horizon; the method rule)."""
import json

with open("site/data/predict/long_ahead.json", encoding="utf-8") as f:
    la = json.load(f)
for p in la["places"]:
    days = [(h["horizon_days"], h["first_scored_day"]) for h in p["horizons"]]
    if any(d != "2016-07-01" for _, d in days):
        print("late", p["place"], days)
for p in la["places"]:
    for h in p["horizons"]:
        m2 = h["method_mae_last_2_years"]
        pick = "regression" if m2["regression"] < m2["regression_recent"] else "regression_recent"
        bad_years = [y["year"] for y in h["by_year"] if y["mae"]["erw"] != y["mae"][h["method"]]]
        if pick != h["method"] or bad_years:
            print("method", p["place"], h["horizon_days"], h["method"], m2, "years where erw != method:", bad_years)
