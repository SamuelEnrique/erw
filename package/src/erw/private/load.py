"""The private load run: a flat load's last twelve months at a hub's price, beside the same months on the reader's
own contract (chain 915, session 24005).

    from erw.private import Workspace, run_load
    ws = Workspace.open()
    run_load(ws, "site1")                                  # the contract terms typed under the label site1
    run_load(ws, "site1", mw=50, price=41.5, share=60)      # or typed for this run

It is the contract arithmetic of the ERW's Datacenters page (docs/methods/datacenter_cost.md, "The contract";
site/lib/datacenter.ts, contractResult) on the reader's own machine: a share of the load's energy at the contract's
price, the rest at what the market cost over the same twelve months. On the page the two terms are typed into a
browser; here they are the reader's typed terms (contract_price, contract_share, contract_mw of a terms file), and the
market is a public ERW table copied into the workspace.

Every figure is arithmetic on rows a table gave: the reader's terms and the hub's monthly mean price with its count of
intervals. A flat load draws its size in every interval, so its cost in a month is the month's mean price times the
month's hours times its size, exactly. The twelve months are the last twelve the copy holds whole; a month held in
part is never used, and with fewer than twelve whole months in a row the run is refused, not shortened.

One place on 14 December 2026: Texas, at an ERCOT trading hub (erw.private.run.WHOLESALE). For another place the run
is refused with the reason: the ERW holds no wholesale price table under a public license for it.

The run states and compares. It gives no advice. Sealed: no connection, no other program, no write outside the
workspace (erw/private/seal.py). The method: docs/methods/private_data.md, section 5.
"""

from __future__ import annotations

import json
from datetime import date, timedelta
from typing import Dict, List, Optional

import pandas as pd

from .. import ownfile
from .run import (PRIVATE_LINE, PUBLIC_COLUMNS, SEALED_LINE, WHOLESALE, PrivateRunRefused, _cell, _made_up_lines,
                  _money, _private, _public_months, _terms_in_force, _text, _write_csv, intervals_in_month,
                  no_folder_from_a_stopped_run)
from .seal import sealed
from .workspace import LICENSE, Workspace, now_utc

__all__ = ["run_load", "load_figures", "last_whole_months", "LOAD_FIELDS", "MONTHS"]

MONTHS = 12
# the Datacenters page's size field (site/lib/datacenter.ts, DEFAULTS and LIMITS): 0.1 to 10,000 MW, starting at 100.
# The contract's two fields start empty on the page: no value is assumed for either.
LOAD_FIELDS = [
    ("mw", 0.1, 10000.0, 100.0, "MW"),
    ("price", 0.0, 100000.0, None, "USD/MWh"),
    ("share", 0.0, 100.0, None, "pct"),
]
SIZE_FROM = "the Datacenters page's starting value (docs/methods/datacenter_cost.md, \"The reader's load\")"
MONTH_COLUMNS = ["month", "intervals", "hours", "hub_usd_per_mwh", "energy_mwh", "at_hub_usd", "contracted_usd",
                 "rest_at_hub_usd", "on_contract_usd", "contract_less_hub_usd"]


def _months_ending(last: str, n: int) -> List[str]:
    """The n calendar months that end with one month, oldest first: ("2026-02", 3) is 2025-12, 2026-01, 2026-02."""
    y, m = int(last[:4]), int(last[5:7])
    out = []
    for _ in range(n):
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
    return out[::-1]


def last_whole_months(prices: Dict[str, float], counts: Dict[str, float], tz: str, minutes: int, n: int = MONTHS):
    """(the last n months held whole, oldest first; the months of that span not held whole). A month is whole when its
    count of intervals equals the intervals of that calendar month on the grid's clock. With no whole month: ([], [])."""
    whole = sorted(m for m in prices if counts.get(m) == intervals_in_month(m, tz, minutes))
    if not whole:
        return [], []
    span = _months_ending(whole[-1], n)
    return span, [m for m in span if m not in whole]


def load_figures(mw: float, price: float, share_pct: float, months: List[Dict]) -> Dict:
    """The contract arithmetic over a span of months, for a flat load of mw megawatts.
    months: [{month, intervals, hours, hub}] with hub the month's mean price in USD/MWh. Returns {rows, sums}."""
    s = share_pct / 100.0
    rows = []
    for m in months:
        energy = mw * m["hours"]
        at_hub = m["hub"] * energy                      # a flat load: the mean price times the energy
        contracted = s * energy * price                 # the contracted share at the contract's price
        rest = (1.0 - s) * at_hub                       # the rest at what the market cost
        rows.append({"month": m["month"], "intervals": m["intervals"], "hours": m["hours"],
                     "hub_usd_per_mwh": m["hub"], "energy_mwh": energy, "at_hub_usd": at_hub,
                     "contracted_usd": contracted, "rest_at_hub_usd": rest, "on_contract_usd": contracted + rest,
                     "contract_less_hub_usd": contracted + rest - at_hub})
    hours = sum(r["hours"] for r in rows)
    energy = sum(r["energy_mwh"] for r in rows)
    at_hub = sum(r["at_hub_usd"] for r in rows)
    contracted = sum(r["contracted_usd"] for r in rows)
    rest = sum(r["rest_at_hub_usd"] for r in rows)
    total = contracted + rest
    sums = {
        "months": len(rows), "hours": hours, "energy_mwh": energy, "at_hub_usd": at_hub,
        "hub_usd_per_mwh": at_hub / energy, "contracted_usd": contracted, "rest_at_hub_usd": rest,
        "on_contract_usd": total, "on_contract_usd_per_mwh": total / energy,
        "contract_less_hub_usd": total - at_hub, "contract_less_hub_usd_per_mwh": (total - at_hub) / energy,
        "months_contract_price_above_hub": sum(1 for r in rows if price > r["hub_usd_per_mwh"]),
    }
    return {"rows": rows, "sums": sums}


def run_load(ws: Workspace, label: str, mw: Optional[float] = None, price: Optional[float] = None,
             share: Optional[float] = None, hub: Optional[str] = None) -> dict:
    """A flat load's last twelve whole months at the hub's price, beside the same months on the reader's contract.

    Reads private_<label>_terms (typed with the state, --state TX) and the public copy of the place's wholesale
    table. mw, price (USD/MWh), share (percent of the energy): typed for this run, when the terms do not hold them.
    hub: another of the place's hubs than the ERW's main one. Returns {folder, answer, inputs, rows, sums}. Sealed.
    """
    with no_folder_from_a_stopped_run(ws):
        with sealed(ws.root):
            return _run_load(ws, label, mw, price, share, hub)


def _run_load(ws: Workspace, label: str, mw, price, share, hub) -> dict:
    table = f"private_{label}_terms"
    terms = _private(ws, table)
    geos = sorted(set(terms["geo"])) if "geo" in terms.columns else []
    if len(geos) != 1 or not geos[0]:
        raise PrivateRunRefused(f"the terms of {table} name no state, so no price can be set beside them. Type them "
                                f"again with the state: python -m erw.private add FILE --label {label} --kind terms "
                                "--state TX --replace")
    geo = geos[0]
    conf = WHOLESALE.get(geo)
    if conf is None:
        raise PrivateRunRefused(f"the ERW holds no wholesale price table under a public license for {geo} "
                                "(14 December 2026), so there is no market price to set beside the contract. No "
                                "price is borrowed from another place.")
    entity = hub or conf["entity"]
    if entity not in conf["entities"]:
        raise PrivateRunRefused(f"hub is one of {', '.join(conf['entities'])}; got {hub!r}.")
    prices, price_rows, facts = _public_months(ws, conf["table"], entity, conf["variable"], "USD/MWh")
    counts, count_rows, _ = _public_months(ws, conf["table"], entity, conf["count"], "count")
    span, missing = last_whole_months(prices, counts, conf["tz"], conf["minutes"])
    if not span or missing:
        raise PrivateRunRefused(
            f"public/{conf['table']}.csv does not hold {MONTHS} whole months in a row for {entity}"
            + (f": of the {MONTHS} that end with {span[-1]}, not held whole: {', '.join(missing)}" if span else "")
            + ". If the copy was pulled from a date, pull the whole table. A month held in part is never used.")
    step = conf["minutes"] / 60.0
    months = [{"month": m, "intervals": int(counts[m]), "hours": counts[m] * step, "hub": prices[m]} for m in span]
    y, mo = int(span[-1][:4]), int(span[-1][5:7])
    last_day = date(y + (mo == 12), mo % 12 + 1, 1) - timedelta(days=1)
    in_force = _terms_in_force(terms, pd.Timestamp(last_day.isoformat(), tz="UTC"))

    x, origin = {}, {}

    def take(field, arg, name, missing_words):
        if arg is not None:
            x[field], origin[field] = float(arg), "typed for this run"
        elif in_force.get(name) is not None:
            x[field] = in_force[name][0]
            origin[field] = f"the reader's terms: {name} of {table}, holding from {in_force[name][1]}"
        elif missing_words is None:
            x[field], origin[field] = 100.0, SIZE_FROM
        else:
            raise PrivateRunRefused(missing_words)

    take("mw", mw, "contract_power", None)
    take("price", price, "contract_price",
         "the terms hold no contract_price on the last day of the twelve months. Write one in the terms file (USD/MWh), "
         "or pass it (--price): no price is assumed.")
    take("share", share, "contract_share",
         "the terms hold no contract_share on the last day of the twelve months. Write one in the terms file (pct of "
         "the energy), or pass it (--share): no share is assumed.")
    for field, low, high, _start, unit in LOAD_FIELDS:
        v = x[field]
        if v != v or v < low or v > high:
            raise PrivateRunRefused(f"{field} is {v:g} {unit}, outside what the run takes ({low:g} to {high:g}): "
                                    f"{origin[field]}.")

    f = load_figures(x["mw"], x["price"], x["share"], months)
    rows, sums = f["rows"], f["sums"]

    folder = ws.new_run(f"load_{label}")
    made = now_utc()
    units = {fld[0]: fld[4] for fld in LOAD_FIELDS}
    inputs = [{"field": fld[0], "value": repr(x[fld[0]]), "unit": units[fld[0]], "from": origin[fld[0]]}
              for fld in LOAD_FIELDS]
    figure_units = {
        "months": "count", "hours": "hours", "energy_mwh": "MWh", "at_hub_usd": "USD", "hub_usd_per_mwh": "USD/MWh",
        "contracted_usd": "USD", "rest_at_hub_usd": "USD", "on_contract_usd": "USD",
        "on_contract_usd_per_mwh": "USD/MWh", "contract_less_hub_usd": "USD",
        "contract_less_hub_usd_per_mwh": "USD/MWh", "months_contract_price_above_hub": "count",
    }
    _write_csv(folder / "load_inputs.csv", ["field", "value", "unit", "from"], inputs)
    _write_csv(folder / "load_figures.csv", ["key", "value", "unit"],
               [{"key": k, "value": _cell(float(v)), "unit": figure_units[k]} for k, v in sums.items()])
    _write_csv(folder / "load_months.csv", MONTH_COLUMNS,
               [{**r, **{c: _cell(float(r[c])) for c in MONTH_COLUMNS if c not in ("month", "intervals")}}
                for r in rows])
    own = terms.copy()
    own["ts_utc"] = own["ts_utc"].dt.strftime(ownfile.TS_FMT)
    own["value"] = own["value"].map(repr)
    own.to_csv(folder / "inputs_private_terms.csv", index=False, lineterminator="\n")
    expected = {m: intervals_in_month(m, conf["tz"], conf["minutes"]) for m in counts}
    public_rows = [dict(r, role="wholesale", table=conf["table"], license="public")
                   for r in price_rows.to_dict("records")]
    public_rows += [dict(r, role="wholesale_count", table=conf["table"], license="public",
                         x_intervals_in_month=expected[r["ts_utc"][:7]]) for r in count_rows.to_dict("records")]
    _write_csv(folder / "inputs_public.csv", PUBLIC_COLUMNS, public_rows)
    made_up = _made_up_lines(ws, [table], [facts])
    manifest = {
        "run": "load", "made": made, "label": label, "geo": geo, "license": LICENSE, "private_table": table,
        "made_up": bool(made_up),
        "wholesale": {"table": conf["table"], "entity": entity, "variable": conf["variable"], "count": conf["count"],
                      "minutes": conf["minutes"], "tz": conf["tz"], "what": conf["what"]},
        "months": span, "tables": [facts],
        "tool": "Datacenters, the contract (/cost-of-power)",
        "method": "docs/methods/datacenter_cost.md, \"The contract\"; docs/methods/private_data.md, section 5",
        "sealed": True,
    }
    with open(folder / "run.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, indent=1)
        fh.write("\n")
    _text(folder / "replicate.py", [LOAD_PY.strip("\n")])
    _text(folder / "replicate.do", [LOAD_DO.strip("\n")])

    lines = [
        "ERW private run: a flat load's last twelve months at the hub's price, beside the same months on the "
        "reader's contract",
        PRIVATE_LINE, *made_up,
        f"Made {made}. Label {label}; place {geo}.",
        "",
        "The numbers, and where each came from",
        f"- Load: {x['mw']:g} MW, flat ({origin['mw']}).",
        f"- Contract price: USD {_money(x['price'])} per MWh ({origin['price']}).",
        f"- Contract share: {x['share']:g} percent of the energy ({origin['share']}).",
        f"- Market: {conf['what']} ({conf['table']}, {entity}).",
        f"- Months: {span[0]} to {span[-1]}, the last {MONTHS} the copy holds whole ({sums['hours']:,.0f} hours).",
        "",
        "The twelve months",
        f"- At the hub's price: {sums['energy_mwh']:,.0f} MWh for USD {_money(sums['at_hub_usd'], 0)}, USD "
        f"{_money(sums['hub_usd_per_mwh'])} per MWh.",
        f"- On the contract: {x['share']:g} percent of the energy at USD {_money(x['price'])} per MWh is USD "
        f"{_money(sums['contracted_usd'], 0)}; the rest at the hub's price is USD {_money(sums['rest_at_hub_usd'], 0)}; "
        f"together USD {_money(sums['on_contract_usd'], 0)}, USD {_money(sums['on_contract_usd_per_mwh'])} per MWh.",
        f"- The contract year less the hub year: USD {_money(sums['contract_less_hub_usd'], 0)} (USD "
        f"{_money(sums['contract_less_hub_usd_per_mwh'])} per MWh).",
        f"- The contract's price was above the hub's monthly mean in {sums['months_contract_price_above_hub']} of the "
        f"{MONTHS} months.",
        "",
        "By month (USD)",
        "month | hours | hub USD/MWh | at the hub | on the contract | contract less hub",
    ]
    for r in rows:
        lines.append(f"{r['month']} | {r['hours']:,.2f} | {_money(r['hub_usd_per_mwh'])} | {_money(r['at_hub_usd'], 0)} | "
                     f"{_money(r['on_contract_usd'], 0)} | {_money(r['contract_less_hub_usd'], 0)}")
    lines += [
        "",
        "What the figures are not",
        "- They are the wholesale energy at a hub and nothing else: no delivery, no ancillary service or uplift "
        "charges, no capacity charge, no retailer's margin, no taxes (docs/methods/datacenter_cost.md, \"What will it "
        "cost\").",
        "- They are a flat load's: the same megawatts in every interval. A load with a shape of its own pays a "
        "different mean.",
        "- They are the Datacenters page's contract arithmetic: a share at the typed price, the rest at the market's "
        "figure for the same twelve months. A real contract has a shape, a settlement point, collateral and a term "
        "that are not here.",
        "- The price is a trading hub's. The public monthly table read here holds ERCOT's hubs, not its load zones.",
        "- They are twelve months that have passed. They say nothing of the months to come, and a difference between "
        "the two years is a difference, not a gain or a loss the reader would have had.",
        "",
        "Sources",
        f"- private/{table}.csv: the reader's own rows. License: private.",
        f"- public/{facts['table']}.csv. License: {facts['license']} Version: {facts['version']} Cite: {facts['cite']}",
        "",
        "To reproduce: python replicate.py (or, in Stata, do replicate.do) in this folder. Both read only the CSV "
        "files beside them.",
        SEALED_LINE,
    ]
    answer = _text(folder / "answer.txt", lines)
    ws.log("run", table, "series", len(rows), "a flat load at the hub beside the reader's contract")
    return {"folder": str(folder), "answer": answer, "inputs": inputs, "rows": rows, "sums": sums}


# ------------------------------------------------------------------------------------- the replication files

LOAD_PY = r'''
#!/usr/bin/env python3
"""ERW private run, a flat load's last twelve months at the hub's price beside the reader's contract: the replication.

PRIVATE. The files beside this one hold the reader's own figures. License: private.

It reads the files beside it (load_inputs.csv, inputs_public.csv, load_months.csv, load_figures.csv, run.json), finds
again the last twelve months the public rows hold whole, computes every figure again, and prints each beside the
figure the run wrote.

    python replicate.py

Exit 0 when every figure is within one part in a million of the run's (and within 0.000001 for a figure below 1),
1 when one is not, 2 when a file cannot be read. Standard library only. It opens no connection and writes nothing.
Method: docs/methods/private_data.md, section 5, in the ERW repository (github.com/SamuelEnrique/erw).
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOLERANCE = 1e-6
MONTHS = 12
MONTH_FIGURES = ["hours", "hub_usd_per_mwh", "energy_mwh", "at_hub_usd", "contracted_usd", "rest_at_hub_usd",
                 "on_contract_usd", "contract_less_hub_usd"]


def rows_of(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def close(got, said):
    return abs(got - said) <= TOLERANCE * max(1.0, abs(said))


def months_ending(last, n):
    y, m = int(last[:4]), int(last[5:7])
    out = []
    for _ in range(n):
        out.append("%04d-%02d" % (y, m))
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
    return out[::-1]


def main():
    try:
        with open(os.path.join(HERE, "run.json"), encoding="utf-8") as f:
            run = json.load(f)
        x = {r["field"]: float(r["value"]) for r in rows_of("load_inputs.csv")}
        public = rows_of("inputs_public.csv")
        shown_months = {r["month"]: r for r in rows_of("load_months.csv")}
        shown = {r["key"]: float(r["value"]) for r in rows_of("load_figures.csv")}
    except (OSError, ValueError, KeyError) as exc:
        print("a file beside this one could not be read: %s" % exc)
        return 2
    step = run["wholesale"]["minutes"] / 60.0
    # a month counts only when it holds every interval of the month
    count = {r["ts_utc"][:7]: float(r["value"]) for r in public
             if r["role"] == "wholesale_count" and float(r["value"]) == float(r["x_intervals_in_month"])}
    hub = {r["ts_utc"][:7]: float(r["value"]) for r in public if r["role"] == "wholesale" and r["ts_utc"][:7] in count}
    span = months_ending(max(hub), MONTHS)
    bad = 0
    if [m for m in span if m not in hub] or span != sorted(shown_months):
        print("the last %d whole months of the public rows are not the months of load_months.csv" % MONTHS)
        return 1
    mw, price, s = x["mw"], x["price"], x["share"] / 100.0
    total = {k: 0.0 for k in MONTH_FIGURES}
    above = 0
    print("month | figure | replication | the run | inside the tolerance")
    for m in span:
        hours = count[m] * step
        energy = mw * hours
        at_hub = hub[m] * energy
        contracted = s * energy * price
        rest = (1.0 - s) * at_hub
        mine = {"hours": hours, "hub_usd_per_mwh": hub[m], "energy_mwh": energy, "at_hub_usd": at_hub,
                "contracted_usd": contracted, "rest_at_hub_usd": rest, "on_contract_usd": contracted + rest,
                "contract_less_hub_usd": contracted + rest - at_hub}
        above += price > hub[m]
        for k in MONTH_FIGURES:
            total[k] += mine[k]
            said = float(shown_months[m][k])
            ok = close(mine[k], said)
            bad += not ok
            print("%s | %s | %.6f | %.6f | %s" % (m, k, mine[k], said, "yes" if ok else "NO"))
    on_contract = total["contracted_usd"] + total["rest_at_hub_usd"]
    sums = {
        "months": float(len(span)), "hours": total["hours"], "energy_mwh": total["energy_mwh"],
        "at_hub_usd": total["at_hub_usd"], "hub_usd_per_mwh": total["at_hub_usd"] / total["energy_mwh"],
        "contracted_usd": total["contracted_usd"], "rest_at_hub_usd": total["rest_at_hub_usd"],
        "on_contract_usd": on_contract, "on_contract_usd_per_mwh": on_contract / total["energy_mwh"],
        "contract_less_hub_usd": on_contract - total["at_hub_usd"],
        "contract_less_hub_usd_per_mwh": (on_contract - total["at_hub_usd"]) / total["energy_mwh"],
        "months_contract_price_above_hub": float(above),
    }
    for k, got in sums.items():
        ok = close(got, shown[k])
        bad += not ok
        print("the twelve months | %s | %.6f | %.6f | %s" % (k, got, shown[k], "yes" if ok else "NO"))
    n = len(span) * len(MONTH_FIGURES) + len(sums)
    print("%d of %d figures inside the tolerance" % (n - bad, n))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
'''

LOAD_DO = r'''
* ERW private run, a flat load's last twelve months at the hub's price beside the reader's contract: the replication
* in Stata.
* PRIVATE. The files beside this one hold the reader's own figures. License: private.
*
* Not run: Stata is not on the machine that wrote this file (chain 915, 14 December 2026). Its Python mirror,
* replicate.py in this folder, is run by the package's tests and prints N of N figures inside the tolerance.
*
* It reads load_inputs.csv, inputs_public.csv and load_months.csv beside it, and nothing else.
* Run it from this folder:  do replicate.do
* Method: docs/methods/private_data.md, section 5, in the ERW repository.

clear all
version 16

* the three numbers, each into a scalar: mw, price, share
import delimited using "load_inputs.csv", clear varnames(1) stringcols(_all)
destring value, replace
forvalues i = 1/`=_N' {
    local name = field[`i']
    scalar x_`name' = value[`i']
}

* the hub's monthly mean, for the months that hold every interval of the month
import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
gen month = substr(ts_utc, 1, 7)
destring value x_intervals_in_month, replace
preserve
keep if role == "wholesale_count" & value == x_intervals_in_month
keep month value
rename value intervals
tempfile whole
save `whole'
restore
keep if role == "wholesale"
keep month value
rename value hub
merge 1:1 month using `whole', keep(match) nogenerate

* the last twelve whole months (the run refuses unless they are twelve in a row; load_months.csv names them)
gsort -month
keep in 1/12
sort month

* a flat load: the month's mean price times its hours times its size; a share at the contract's price, the rest
* at the hub's. The intervals are of 15 minutes.
gen double hours = intervals * 0.25
gen double energy = scalar(x_mw) * hours
gen double at_hub = hub * energy
gen double contracted = scalar(x_share) / 100 * energy * scalar(x_price)
gen double rest = (1 - scalar(x_share) / 100) * at_hub
gen double on_contract = contracted + rest
gen double less_hub = on_contract - at_hub
format hours energy at_hub contracted rest on_contract less_hub %18.2f
list month hours hub at_hub on_contract less_hub, noobs
tempfile mine
save `mine'

* beside the figures the run wrote, month by month
import delimited using "load_months.csv", clear varnames(1) asdouble
merge 1:1 month using `mine', assert(match) nogenerate
assert reldif(at_hub, at_hub_usd) < 0.000001
assert reldif(on_contract, on_contract_usd) < 0.000001
assert reldif(less_hub, contract_less_hub_usd) < 0.000001

* the twelve months together
collapse (sum) hours energy at_hub contracted rest on_contract
gen double hub_usd_per_mwh = at_hub / energy
gen double on_contract_usd_per_mwh = on_contract / energy
gen double contract_less_hub = on_contract - at_hub
format hours energy at_hub contracted rest on_contract contract_less_hub %18.2f
list, noobs
display "every monthly figure of load_months.csv was made again from the rows beside it"
'''
