"""The replication files a private run writes beside its answer (chain 915, session 24002).

Four texts, written as they are into a run's folder: a Python file and a Stata file for each of the two runs. Each
reads only the CSV files beside it, recomputes the run's figures by the rules of docs/methods/private_data.md, and
sets them beside the figures the run wrote. The Python files use the standard library alone, open no connection and
write nothing; the tests run them. The Stata files were not run: Stata is not on the machine that wrote them, and
each says so in its first lines.

The Python files were written from the method note, not copied from erw/private/run.py, so that a slip in one does
not pass in the other.
"""

BILLS_PY = r'''
#!/usr/bin/env python3
"""ERW private run, the bills beside the prices held for the place and the months: the replication.

PRIVATE. The files beside this one hold the reader's own figures. License: private.

It reads the files beside it (run.json, inputs_private.csv, inputs_public.csv), computes every figure of
bills_vs_prices.csv again from those rows, and prints each beside the figure the run wrote.

    python replicate.py

Exit 0 when every figure is within 0.000001 of the run's, 1 when one is not, 2 when a file cannot be read.
Standard library only. It opens no connection and writes nothing. Method: docs/methods/private_data.md in the ERW
repository (github.com/SamuelEnrique/erw).
"""
import csv
import json
import os
import sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
TOLERANCE = 1e-6
FIGURES = ["bill_usd_per_mwh", "retail_usd_per_mwh", "bill_less_retail_usd_per_mwh", "at_retail_usd",
           "amount_less_at_retail_usd", "wholesale_usd_per_mwh", "wholesale_energy_usd", "wholesale_share_pct"]


def rows_of(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def over_days(first, last, by_month):
    """The mean over a period's days of a monthly price, each day at its own month's; None when a month is not held."""
    total, days, d = 0.0, 0, first
    while d <= last:
        month = "%04d-%02d" % (d.year, d.month)
        if month not in by_month:
            return None
        total += by_month[month]
        days += 1
        d += timedelta(days=1)
    return total / days


def main():
    try:
        with open(os.path.join(HERE, "run.json"), encoding="utf-8") as f:
            run = json.load(f)
        private, public, shown = rows_of("inputs_private.csv"), rows_of("inputs_public.csv"), rows_of("bills_vs_prices.csv")
    except (OSError, ValueError) as exc:
        print("a file beside this one could not be read: %s" % exc)
        return 2
    # the bills: one a billing period, from the reader's typed rows
    bills = {}
    for r in private:
        b = bills.setdefault(r["ts_utc"][:10], {"last": r["x_period_end"]})
        b[r["variable"]] = float(r["value"])
    # the prices by month; a wholesale month counts only when it holds every interval of the month
    retail = {r["ts_utc"][:7]: float(r["value"]) for r in public if r["role"] == "retail"}
    whole = {r["ts_utc"][:7] for r in public
             if r["role"] == "wholesale_count" and float(r["value"]) == float(r["x_intervals_in_month"])}
    wholesale = {r["ts_utc"][:7]: float(r["value"]) for r in public
                 if r["role"] == "wholesale" and r["ts_utc"][:7] in whole}
    bad = 0
    print("the bills of %s (%s, sector %s), %d bills" % (run["label"], run["geo"], run["sector"], len(bills)))
    print("period | figure | replication | the run | inside the tolerance")
    for row in shown:
        b = bills[row["period_start"]]
        first, last = date.fromisoformat(row["period_start"]), date.fromisoformat(b["last"])
        mwh, usd = b["billed_energy"], b["billed_amount"]
        price = usd / mwh if mwh > 0 else None
        r, w = over_days(first, last, retail), over_days(first, last, wholesale)
        mine = {
            "bill_usd_per_mwh": price, "retail_usd_per_mwh": r,
            "bill_less_retail_usd_per_mwh": None if price is None or r is None else price - r,
            "at_retail_usd": None if r is None else r * mwh,
            "amount_less_at_retail_usd": None if r is None else usd - r * mwh,
            "wholesale_usd_per_mwh": w, "wholesale_energy_usd": None if w is None else w * mwh,
            "wholesale_share_pct": None if w is None or usd <= 0 else 100.0 * w * mwh / usd,
        }
        for key in FIGURES:
            got, said = mine[key], row[key]
            if got is None or said == "":
                ok = got is None and said == ""
            else:
                ok = abs(got - float(said)) <= TOLERANCE
            bad += not ok
            print("%s | %s | %s | %s | %s" % (row["period_start"], key, "" if got is None else "%.6f" % got, said,
                                             "yes" if ok else "NO"))
    total = len(shown) * len(FIGURES)
    print("%d of %d figures inside the tolerance" % (total - bad, total))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
'''

BILLS_DO = r'''
* ERW private run, the bills beside the prices held for the place and the months: the replication in Stata.
* PRIVATE. The files beside this one hold the reader's own figures. License: private.
*
* Not run: Stata is not on the machine that wrote this file (chain 915, 14 December 2026). Its Python mirror,
* replicate.py in this folder, is run by the package's tests and prints N of N figures inside the tolerance.
*
* It reads inputs_private.csv, inputs_public.csv and bills_vs_prices.csv beside it, and nothing else.
* Run it from this folder:  do replicate.do
* Method: docs/methods/private_data.md in the ERW repository.

clear all
version 16

* the public prices by month: retail, and wholesale where the month holds every interval
import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
gen month = substr(ts_utc, 1, 7)
destring value x_intervals_in_month, replace   // destring keeps every digit (double where a float would not)
preserve
keep if role == "retail"
keep month value
rename value retail
tempfile retail
save `retail', emptyok
restore
preserve
keep if role == "wholesale_count" & value == x_intervals_in_month
keep month
tempfile whole
save `whole', emptyok
restore
keep if role == "wholesale"
keep month value
rename value wholesale
merge 1:1 month using `whole', keep(match) nogenerate
tempfile wholesale
save `wholesale', emptyok

* the bills: one row a billing period, then one row a day of it
import delimited using "inputs_private.csv", clear varnames(1) stringcols(_all)
destring value, replace
keep ts_utc x_period_end variable value
reshape wide value, i(ts_utc x_period_end) j(variable) string
rename valuebilled_energy energy_mwh
rename valuebilled_amount amount_usd
gen period_start = substr(ts_utc, 1, 10)
gen first = date(period_start, "YMD")
gen last = date(x_period_end, "YMD")
gen days = last - first + 1
expand days
bysort period_start: gen day = first + _n - 1
gen month = string(year(day)) + "-" + string(month(day), "%02.0f")
merge m:1 month using `retail', keep(master match) nogenerate
merge m:1 month using `wholesale', keep(master match) nogenerate

* a monthly price over a bill's days: the mean over the days, each at its own month's price; empty when a month is not held
collapse (mean) retail wholesale (count) n_retail = retail n_wholesale = wholesale, by(period_start days energy_mwh amount_usd)
replace retail = . if n_retail < days
replace wholesale = . if n_wholesale < days
gen double bill = amount_usd / energy_mwh if energy_mwh > 0
gen double bill_less_retail = bill - retail
gen double at_retail = retail * energy_mwh
gen double amount_less_at_retail = amount_usd - at_retail
gen double wholesale_energy = wholesale * energy_mwh
gen double wholesale_share = 100 * wholesale_energy / amount_usd if amount_usd > 0
format bill retail bill_less_retail wholesale wholesale_share %12.4f
list period_start days energy_mwh amount_usd bill retail bill_less_retail wholesale wholesale_share, noobs
tempfile mine
save `mine'

* beside the figures the run wrote
import delimited using "bills_vs_prices.csv", clear varnames(1) asdouble
capture destring retail_usd_per_mwh wholesale_usd_per_mwh bill_usd_per_mwh wholesale_share_pct, replace
merge 1:1 period_start using `mine', assert(match) nogenerate
assert abs(bill - bill_usd_per_mwh) < 0.00001 if !missing(bill_usd_per_mwh)
assert missing(retail) == missing(retail_usd_per_mwh)
assert abs(retail - retail_usd_per_mwh) < 0.00001 if !missing(retail_usd_per_mwh)
assert missing(wholesale) == missing(wholesale_usd_per_mwh)
assert abs(wholesale - wholesale_usd_per_mwh) < 0.00001 if !missing(wholesale_usd_per_mwh)
assert abs(wholesale_share - wholesale_share_pct) < 0.00001 if !missing(wholesale_share_pct)
display "every figure of bills_vs_prices.csv was made again from the rows beside it"
'''

BATTERY_PY = r'''
#!/usr/bin/env python3
"""ERW private run, what a battery saves a customer on the reader's own terms and meter: the replication.

PRIVATE. The files beside this one hold the reader's own figures. License: private.

It reads the files beside it (battery_inputs.csv, battery_figures.csv, and the reader's typed meter rows,
inputs_private_meter.csv), finds the meter's highest interval again, computes the tool's figures again from the nine
numbers, and prints each beside the figure the run wrote.

    python replicate.py

Exit 0 when every figure is within 0.000001 of the run's, 1 when one is not, 2 when a file cannot be read.
Standard library only. It opens no connection and writes nothing. The arithmetic: docs/methods/battery_customer.md,
section 3, in the ERW repository (github.com/SamuelEnrique/erw).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOLERANCE = 1e-6
HOURS = {"PT15M": 0.25, "PT30M": 0.5, "PT1H": 1.0}


def rows_of(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    try:
        x = {r["field"]: float(r["value"]) for r in rows_of("battery_inputs.csv")}
        shown = {r["key"]: r["value"] for r in rows_of("battery_figures.csv")}
        meter = rows_of("inputs_private_meter.csv")
    except (OSError, ValueError, KeyError) as exc:
        print("a file beside this one could not be read: %s" % exc)
        return 2
    # the peak: the highest interval of the meter, in kW (energy in MWh over the interval's hours, or power in MW)
    peak = max(float(r["value"]) * 1000.0 / (HOURS[r["freq"]] if r["variable"] == "energy_use" else 1.0) for r in meter)
    eta = x["roundTrip"] / 100.0
    # rule 1: what comes off the peak is the smallest of the battery's power (85 percent of it at 4 hours or more),
    # its energy over the peak's hours, and the peak itself
    by_power = (0.85 if x["batteryKwh"] >= 4 * x["batteryKw"] else 1.0) * x["batteryKw"]
    by_energy = x["batteryKwh"] / x["peakHours"]
    shaved = min(by_power, by_energy, x["peakKw"])
    demand = shaved * x["demandCharge"]
    # rules 4 to 6: one cycle a day, no more than the peak through its hours; when it does not pay, the peak alone
    out_full = min(x["batteryKwh"], x["peakKw"] * x["peakHours"])
    per_day = out_full * x["peakRate"] - (out_full / eta) * x["offPeakRate"]
    if per_day > 0:
        out_kwh, energy = out_full, per_day * x["days"]
    else:
        out_kwh = shaved * x["peakHours"]
        energy = (out_kwh * x["peakRate"] - (out_kwh / eta) * x["offPeakRate"]) * x["days"]
    mine = {
        "peakKw (from the meter)": (peak, x["peakKw"]),
        "shaved_kw": (shaved, float(shown["shaved_kw"])),
        "demand_saving_month_usd": (demand, float(shown["demand_saving_month_usd"])),
        "demand_before_month_usd": (x["peakKw"] * x["demandCharge"], float(shown["demand_before_month_usd"])),
        "duration_hours": (x["batteryKwh"] / x["batteryKw"], float(shown["duration_hours"])),
        "out_kwh_day": (out_kwh, float(shown["out_kwh_day"])),
        "in_kwh_day": (out_kwh / eta, float(shown["in_kwh_day"])),
        "energy_saving_month_usd": (energy, float(shown["energy_saving_month_usd"])),
        "saving_month_usd": (demand + energy, float(shown["saving_month_usd"])),
        "saving_year_usd": (12 * (demand + energy), float(shown["saving_year_usd"])),
        "break_even_peak_rate_usd_per_kwh": (x["offPeakRate"] / eta, float(shown["break_even_peak_rate_usd_per_kwh"])),
    }
    bad = 0
    print("figure | replication | the run | inside the tolerance")
    for key, (got, said) in mine.items():
        ok = abs(got - said) <= TOLERANCE
        bad += not ok
        print("%s | %.6f | %.6f | %s" % (key, got, said, "yes" if ok else "NO"))
    pays = "yes" if per_day > 0 else "no"
    ok = pays == shown["moving_energy_pays"]
    bad += not ok
    print("moving_energy_pays | %s | %s | %s" % (pays, shown["moving_energy_pays"], "yes" if ok else "NO"))
    total = len(mine) + 1
    print("%d of %d figures inside the tolerance" % (total - bad, total))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
'''

BATTERY_DO = r'''
* ERW private run, what a battery saves a customer on the reader's own terms and meter: the replication in Stata.
* PRIVATE. The files beside this one hold the reader's own figures. License: private.
*
* Not run: Stata is not on the machine that wrote this file (chain 915, 14 December 2026). Its Python mirror,
* replicate.py in this folder, is run by the package's tests and prints N of N figures inside the tolerance.
*
* It reads battery_inputs.csv and battery_figures.csv beside it, and nothing else.
* Run it from this folder:  do replicate.do
* The arithmetic: docs/methods/battery_customer.md, section 3, in the ERW repository.

clear all
version 16

* the nine numbers, each into a scalar of its field's name
import delimited using "battery_inputs.csv", clear varnames(1) stringcols(_all)
destring value, replace
forvalues i = 1/`=_N' {
    local name = field[`i']
    scalar `name' = value[`i']
}

* what comes off the peak: the smallest of the battery's power (85 percent of it when it holds 4 hours or more),
* its energy over the peak's hours, and the peak
scalar shaved = min(cond(batteryKwh >= 4 * batteryKw, 0.85, 1) * batteryKw, batteryKwh / peakHours, peakKw)
scalar demand = shaved * demandCharge
* one cycle a day, no more than the peak through its hours: out at the peak rate, that over the round trip in off peak
scalar eta = roundTrip / 100
scalar outkwh = min(batteryKwh, peakKw * peakHours)
scalar perday = outkwh * peakRate - (outkwh / eta) * offPeakRate
* when moving energy does not pay, the battery cycles for the peak alone and the loss is a cost
scalar forpeak = shaved * peakHours
scalar energy = cond(perday > 0, perday, forpeak * peakRate - (forpeak / eta) * offPeakRate) * days
scalar month = demand + energy
scalar year = 12 * month

display "off the peak (kW): " %12.4f shaved
display "saved on the demand charge, a month (USD): " %12.4f demand
display "saved by moving energy, a month (USD): " %12.4f energy
display "saved a month (USD): " %12.4f month
display "saved a year (USD): " %12.4f year

* beside the figures the run wrote
import delimited using "battery_figures.csv", clear varnames(1) stringcols(_all)
list key value unit, noobs
'''
