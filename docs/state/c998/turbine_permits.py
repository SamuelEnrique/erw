#!/usr/bin/env python3
"""Chain 998: how long an air permit for a gas turbine plant takes in Texas, by route, counted from the state agency's own list.

    turbine_permits.py LIST.xlsx        writes charts/aipower_2026_texas_permits.csv and prints the counts

LIST.xlsx is https://www.tceq.texas.gov/downloads/permitting/air/memos/turbine-lst.xlsx (version 2026.10.7, fetched once on 24 December 2026; robots.txt allows the path, and the
agency's linking policy calls its content public domain and asks to be acknowledged). It lists turbine projects of 20 MW or more that make electricity, for any use: utilities and plants
that sell to the grid stand in it beside datacenters'. Reciprocating engines are not in it.
Route: "standard" where the list marks S; "major source review" where it gives a PSD number or a nonattainment
number (N#); "case by case" where it gives neither.
The list is not complete: Fermi America's Project Matador (issued 25 February 2026, 208 days after it was received) and Pacifico's GW Ranch are not on it.
Days: issue date less the date received, which is not the whole wait: preparing the application comes before, and a received date can be set again. A row whose dates are not plain dates (renewals, amendments, splits) has no days and is left out of every median, and the count of such rows is printed.
Among those rows is one datacenter's: Abilene DC 1, LLC, 360 MW, standard, received 15 August 2024 and issued 21 August 2024 (6 days), amended in January 2025 (11 days).
A permit that stands in both the pending and the issued sheet counts as issued."""
import csv
import datetime as dt
import os
import statistics as st
import sys

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts", "aipower_2026_texas_permits.csv")


def clean(x):
    return " ".join(str(x).split()) if x is not None else ""


def rows(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    for sheet, state in (("Issued Turbine Air Permits", "issued"), ("Pending Turbine Air Permits", "pending")):
        for r in list(wb[sheet].iter_rows(values_only=True))[5:]:
            no = clean(r[0])
            if not no[:1].isdigit():
                continue
            route = "standard" if clean(r[2]) == "S" else "major source review" if clean(r[1]) or clean(r[2]).startswith("N") else "case by case"
            rec, iss = r[3], r[4]
            plain = isinstance(rec, dt.datetime) and (isinstance(iss, dt.datetime) or state == "pending")
            yield {"permit": no, "state": state, "route": route, "received": rec.date() if isinstance(rec, dt.datetime) else None, "issued": iss.date() if isinstance(iss, dt.datetime) else None,
                   "plain": plain, "days": (iss - rec).days if plain and state == "issued" else None, "company": clean(r[5]), "county": clean(r[7]), "turbine": clean(r[8]), "units": clean(r[9]), "mw": clean(r[11])}


def main(path):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    all_ = list(rows(path))
    done = {r["permit"] for r in all_ if r["state"] == "issued"}
    twice = [r["permit"] for r in all_ if r["state"] == "pending" and r["permit"] in done]
    all_ = [r for r in all_ if not (r["state"] == "pending" and r["permit"] in done)]
    odd = [r["permit"] for r in all_ if not r["plain"]]
    print(f"{sum(r['state'] == 'issued' for r in all_)} issued, {sum(r['state'] == 'pending' for r in all_)} pending; in both sheets, counted as issued: {', '.join(twice)}; dates not plain: {len(odd)}")
    ok = [r for r in all_ if r["plain"]]
    neg = [r["permit"] for r in ok if r["days"] is not None and r["days"] < 0]
    print("issued before received:", neg)
    ok = [r for r in ok if r["permit"] not in neg]
    for y in range(2015, 2027):
        line = []
        for route in ("standard", "major source review", "case by case"):
            d = [r["days"] for r in ok if r["days"] is not None and r["issued"].year == y and r["route"] == route]
            line.append(f"{route}: {len(d)}" + (f", median {st.median(d):g}, {min(d)} to {max(d)}" if d else ""))
        print(y, " | ".join(line))
    for a, b in ((2024, 2026), (2025, 2026)):
        for route in ("standard", "major source review", "case by case"):
            d = [r["days"] for r in ok if r["days"] is not None and a <= r["issued"].year <= b and r["route"] == route]
            if d:
                print(f"issued {a} to {b}, {route}: {len(d)}, median {st.median(d):g} days, {min(d)} to {max(d)}; within 45 days: {sum(x <= 45 for x in d)}")
    core = [r for r in ok if r["days"] is not None and r["issued"].year >= 2024 and r["route"] == "standard" and "Worth Power Core" in r["company"]]
    rest = [r["days"] for r in ok if r["days"] is not None and r["issued"].year >= 2024 and r["route"] == "standard" and "Worth Power Core" not in r["company"]]
    print(f"of the standard ones, Fort Worth Power Core holds {len(core)}; the other {len(rest)}: median {st.median(rest):g}, {min(rest)} to {max(rest)}")
    w = [r for r in ok if r["state"] == "pending"]
    as_of = dt.date(2026, 10, 7)
    for route in ("standard", "major source review", "case by case"):
        d = [(as_of - r["received"]).days for r in w if r["route"] == route]
        if d:
            print(f"pending on {as_of}, {route}: {len(d)}, waiting a median of {st.median(d):g} days, {min(d)} to {max(d)}")
    last = max(r["issued"] for r in ok if r["issued"] and r["route"] == "standard")
    print("last standard permit issued:", last, "| standard applications received after 1 June 2026:", sorted((str(r["received"]), str(r["issued"]), r["company"], r["mw"]) for r in ok if r["route"] == "standard" and r["received"] >= dt.date(2026, 6, 1)))
    keep = sorted((r for r in ok if (r["issued"] and r["issued"].year >= 2024) or r["state"] == "pending"), key=lambda r: (r["received"], r["permit"]))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("# Air permits for gas turbine plants of 20 MW or more in Texas, for any use: issued since 2024, and pending on 7 October 2026\n"
                "# Source: Texas Commission on Environmental Quality, turbine list, version 2026.10.7: https://www.tceq.texas.gov/downloads/permitting/air/memos/turbine-lst.xlsx\n"
                "# read 2026-12-24 by docs/state/c998/turbine_permits.py; days are the issue date less the date received, worked out here; mw as the list prints it\n")
        c = csv.writer(f, lineterminator="\n")
        c.writerow(["permit", "state", "route", "received", "issued", "days", "company", "county", "turbine", "units", "mw"])
        for r in keep:
            c.writerow([r["permit"], r["state"], r["route"], r["received"], r["issued"] or "", r["days"] if r["days"] is not None else "", r["company"], r["county"], r["turbine"], r["units"], r["mw"]])
    print(len(keep), "rows in", os.path.basename(OUT))


if __name__ == "__main__":
    main(sys.argv[1])
