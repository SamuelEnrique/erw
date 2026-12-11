"""Chain 865 (11 December 2026): the year in review. What the average US home (a residential customer of a utility) paid a month for electricity, the
twelve months to September of each year, 2016 to 2026.

A month's average bill is the residential price times residential sales over residential customers, all three from EIA
Form 861M as the ERW holds them: eia_retail_electricity_prices (eia:retail_price:US:RES, USD/MWh) and
eia_retail_sales_monthly (eia:retail_sales:US:RES, MWh; eia:customers:US:RES, a count). That is revenue a customer: the
whole bill, fixed charges and taxes as utilities report them in revenue, not a rate times a usage someone assumed.
A year here is October to September (the newest month held is September 2026), the twelve months' bills averaged.
Second route: bill_awk.sh sums the same rows with awk; the script stops unless both agree to the cent for every year.
Writes ../data/household_bill.csv and motion/specs/posts/2026-12-30/bill.json (kind "bars" of motion/src/PostFilm.tsx).
usage: build_bill.py <eia_retail_electricity_prices.csv> <eia_retail_sales_monthly.csv> <route 2 output>   (from the repository root)
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "household_bill.csv")
OUT = os.path.join(HERE, "..", "..", "..", "..", "..", "..", "motion", "specs", "posts", "2026-12-30", "bill.json")
YEARS = list(range(2016, 2027))


def window(y):
    return ["%d-%02d" % (y - 1, m) for m in (10, 11, 12)] + ["%d-%02d" % (y, m) for m in range(1, 10)]


def read(path, var):
    out, retrieved = {}, ""
    with io.open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                if "Retrieved:" in line and not retrieved:
                    retrieved = line[line.index("Retrieved:"):].strip()
                continue
            f = line.split(",", 6)
            if f[0].endswith(":US:RES") and f[1] == var:
                k = f[2][:7]
                assert k not in out, (var, k)
                out[k] = float(f[3])
    return out, retrieved


def main():
    price, r_p = read(sys.argv[1], "retail_price")
    sales, r_s = read(sys.argv[2], "retail_sales")
    cust, _ = read(sys.argv[2], "customers")
    route2 = {}
    with io.open(sys.argv[3], encoding="utf-8") as fh:
        for line in fh:
            y, v = line.split()
            route2[int(y)] = float(v)
    year = {}
    for y in YEARS:
        bills = [price[m] * sales[m] / cust[m] for m in window(y)]     # a missing month stops the script here
        year[y] = sum(bills) / 12.0
        assert abs(year[y] - route2[y]) < 0.005, (y, year[y], route2[y])
    up_1y = year[2026] - year[2025]
    ratio = year[2026] / year[2021]
    assert 1.30 < ratio < 1.34 and 11.0 < up_1y < 11.5, (ratio, up_1y)

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with io.open(DATA, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Energy Research Warehouse (ERW), chain 865: the average US residential customer's monthly electricity bill, October to September of each year, 2016 to 2026\n")
        fh.write("# Source: EIA Form 861M by the ERW tables eia_retail_electricity_prices (%s) and eia_retail_sales_monthly (%s); a month's bill = residential price x residential sales / residential customers, United States\n" % (r_p, r_s))
        fh.write("# Dollars as EIA printed them (2026 months preliminary), not adjusted for inflation. A year = October of the year before to September. Route 2 (awk) agrees to the cent.\n")
        fh.write("year_to_september,usd_a_month,usd_a_year\n")
        for y in YEARS:
            fh.write("%d,%.2f,%.2f\n" % (y, year[y], 12 * year[y]))

    rows = [{"label": str(y), "name": "October %d to September %d" % (y - 1, y), "value": round(year[y], 2), "display": "$%.0f" % year[y],
             "tone": "cardinal" if y == 2026 else "mark", "tick": True} for y in YEARS]
    spec = {
        "id": "bill", "kind": "bars", "frames": 300,
        "title": "The average US home now pays $%.0f a month for electricity, %.0f%% more than five years ago" % (year[2026], 100 * (ratio - 1)),
        "titleLines": 3,
        "source": "Source: EIA Form 861M, via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly). Residential revenue a customer, US, the 12 months to September of each year. Not adjusted for inflation.",
        "lead": 2, "yMax": 180,
        "yTicks": [{"v": 0, "label": "$0"}, {"v": 50, "label": "$50"}, {"v": 100, "label": "$100"}, {"v": 150, "label": "$150"}],
        "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a month: the average home's\nelectricity bill, 12 months to September"},
        "rows": rows,
        "shapes": {"ig": {"yMax": 165, "yTicks": [{"v": 0, "label": "$0"}, {"v": 50, "label": "$50"}, {"v": 100, "label": "$100"}, {"v": 150, "label": "$150"}],
                          "safeTop": 0, "safeBottom": 140, "scale": 1.15, "titleLines": 4, "tickerScale": 1.1,
                          "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a month: the average\nhome's electricity bill,\n12 months to September"}}},
        "facts": {"bill_2026": round(year[2026], 2), "bill_2025": round(year[2025], 2), "bill_2021": round(year[2021], 2), "up_one_year": round(up_1y, 2),
                  "ratio_2021": round(ratio, 4), "a_year_2026": round(12 * year[2026], 2)},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print(" ".join("%d $%.2f" % (y, year[y]) for y in YEARS), "| +1y %.2f | x2021 %.3f" % (up_1y, ratio))


if __name__ == "__main__":
    main()
