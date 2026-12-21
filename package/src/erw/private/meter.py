"""The private meter run: the reader's own meter intervals at a hub's interval price (chain 915, session 24006).

    from erw.private import Workspace, run_meter
    ws = Workspace.open()
    run_meter(ws, "home")                       # the meter typed under the label home, with its state
    run_meter(ws, "home", hub="ercot:HB_NORTH")

What it sets side by side: what the energy the meter recorded cost at the hub's price interval by interval, and what
the same energy would have cost spread evenly over the same intervals. The first over the energy is the meter's own
energy-weighted price; the second is the plain mean of the hub's price over those intervals; their difference is what
the shape of the reader's use adds or takes away at the hub. The bills run and the load run read a monthly mean;
this run reads the intervals themselves.

Every figure is arithmetic on rows a table gave: the reader's typed meter (energy by interval of 15, 30 or 60
minutes) and the hub's 15-minute prices in a public ERW table copied into the workspace. A meter interval is priced
only when the copy holds every 15-minute price inside it; one that is not is counted, named by month and left out of
every sum. Nothing is estimated or filled.

One place on 14 December 2026: Texas, at an ERCOT trading hub (INTERVAL below). For another place the run is refused
with the reason: the ERW holds no interval price table under a public license for it.

The run states and compares. It gives no advice. Sealed: no connection, no other program, no write outside the
workspace (erw/private/seal.py). The method: docs/methods/private_data.md, section 5.
"""

from __future__ import annotations

import json
from datetime import timedelta
from typing import Dict, List, Optional

from .. import ownfile
from .public import read_public_rows
from .run import (PRIVATE_LINE, PUBLIC_COLUMNS, SEALED_LINE, STEP_HOURS, PrivateRunRefused, _made_up_lines, _money,
                  _private, _text, _write_csv,
                  no_folder_from_a_stopped_run)
from .seal import sealed
from .workspace import LICENSE, PrivateWorkspaceRefused, Workspace, now_utc

__all__ = ["run_meter", "price_intervals", "meter_figures", "INTERVAL"]

# the public tables that hold a hub's price by interval, by place. A new place is one entry here once a table under
# a public license holds its price.
INTERVAL = {
    "US-TX": {
        "table": "ercot_all_hub_prices_history", "variable": "spp_rtm", "unit": "USD/MWh", "minutes": 15,
        "tz": "America/Chicago", "entity": "ercot:HB_HUBAVG",
        "entities": ["ercot:HB_HUBAVG", "ercot:HB_BUSAVG", "ercot:HB_NORTH", "ercot:HB_SOUTH", "ercot:HB_WEST",
                     "ercot:HB_HOUSTON"],
        "what": "ERCOT's real-time settlement point price at the hub, by 15-minute interval",
    },
}
INTERVAL_COLUMNS = ["ts_utc", "local_start", "month", "energy_mwh", "hub_usd_per_mwh", "cost_usd"]
SUM_KEYS = ["intervals", "priced", "energy_all_mwh", "energy_mwh", "at_hub_usd", "meter_usd_per_mwh",
            "hub_mean_usd_per_mwh", "meter_less_mean_usd_per_mwh", "spread_evenly_usd", "at_hub_less_even_usd"]
SUM_UNITS = {"intervals": "count", "priced": "count", "energy_all_mwh": "MWh", "energy_mwh": "MWh",
             "at_hub_usd": "USD", "meter_usd_per_mwh": "USD/MWh", "hub_mean_usd_per_mwh": "USD/MWh",
             "meter_less_mean_usd_per_mwh": "USD/MWh", "spread_evenly_usd": "USD", "at_hub_less_even_usd": "USD"}
MONTH_COLUMNS = ["month"] + SUM_KEYS


def price_intervals(intervals: List[Dict], prices: Dict[str, float], minutes: int) -> List[Dict]:
    """Each meter interval with the hub's price over it and its cost at that price.
    intervals: [{ts (a UTC time), minutes, energy_mwh}]; prices: {the start of a price interval, written as the
    table writes it: USD/MWh}; minutes: the length of a price interval. The price of a meter interval is the plain
    mean of the price intervals inside it, and only when every one of them is held: otherwise None, and no cost."""
    out = []
    for iv in intervals:
        n, rest = divmod(int(iv["minutes"]), minutes)
        got = [prices.get((iv["ts"] + timedelta(minutes=minutes * j)).strftime(ownfile.TS_FMT)) for j in range(n)]
        whole = n >= 1 and rest == 0 and all(p is not None for p in got)
        price = sum(got) / n if whole else None
        out.append({"ts_utc": iv["ts"].strftime(ownfile.TS_FMT), "energy_mwh": iv["energy_mwh"],
                    "hub_usd_per_mwh": price, "cost_usd": None if price is None else price * iv["energy_mwh"]})
    return out


def _sums(rows: List[Dict]) -> Dict:
    priced = [r for r in rows if r["hub_usd_per_mwh"] is not None]
    energy = sum(r["energy_mwh"] for r in priced)
    cost = sum(r["cost_usd"] for r in priced) if priced else None
    mean = sum(r["hub_usd_per_mwh"] for r in priced) / len(priced) if priced else None
    own = cost / energy if priced and energy > 0 else None
    even = mean * energy if priced else None
    return {
        "intervals": len(rows), "priced": len(priced), "energy_all_mwh": sum(r["energy_mwh"] for r in rows),
        "energy_mwh": energy, "at_hub_usd": cost, "meter_usd_per_mwh": own, "hub_mean_usd_per_mwh": mean,
        "meter_less_mean_usd_per_mwh": None if own is None else own - mean,
        "spread_evenly_usd": even, "at_hub_less_even_usd": None if cost is None else cost - even,
    }


def meter_figures(rows: List[Dict]) -> Dict:
    """The sums by month and over every priced interval. rows: price_intervals' rows, each with its month.
    Returns {months: [one row a month, oldest first], sums}. Every sum but the two counts and the energy of all
    intervals is over the priced intervals alone."""
    months = sorted({r["month"] for r in rows})
    return {"months": [dict(_sums([r for r in rows if r["month"] == m]), month=m) for m in months],
            "sums": _sums(rows)}


def run_meter(ws: Workspace, label: str, hub: Optional[str] = None) -> dict:
    """The reader's meter intervals at the hub's interval price, beside the same energy spread evenly.

    Reads private_<label>_meter (typed with the state, --state TX) and the public copy of the place's interval
    price table. hub: another of the place's hubs than the ERW's main one. Returns {folder, answer, rows, months,
    sums}. Sealed.
    """
    with no_folder_from_a_stopped_run(ws):
        with sealed(ws.root):
            return _run_meter(ws, label, hub)


def _num(v) -> str:
    return "" if v is None else repr(float(v))


def _run_meter(ws: Workspace, label: str, hub: Optional[str]) -> dict:
    table = f"private_{label}_meter"
    meter = _private(ws, table)
    variables = sorted(set(meter["variable"]))
    if variables not in (["energy_use"], ["load"]) or "freq" not in meter.columns:
        raise PrivateRunRefused(f"private/{table}.csv is not a meter table typed by erw.private (kind meter).")
    hours = STEP_HOURS.get(meter["freq"].iloc[0])
    if hours is None or meter["freq"].nunique() != 1:
        raise PrivateRunRefused(f"the meter's intervals are {sorted(set(meter['freq']))}: one of PT15M, PT30M, PT1H.")
    geos = sorted(set(meter["geo"])) if "geo" in meter.columns else []
    if len(geos) != 1 or not geos[0]:
        raise PrivateRunRefused(f"the meter of {table} names no state, so no price can be set beside it. Type it "
                                f"again with the state: python -m erw.private add FILE --label {label} --kind meter "
                                "--tz ZONE --state TX --replace")
    geo = geos[0]
    conf = INTERVAL.get(geo)
    if conf is None:
        raise PrivateRunRefused(f"the ERW holds no interval price table under a public license for {geo} "
                                "(14 December 2026), so there is no price to set beside the meter's intervals. No "
                                "price is borrowed from another place.")
    entity = hub or conf["entity"]
    if entity not in conf["entities"]:
        raise PrivateRunRefused(f"hub is one of {', '.join(conf['entities'])}; got {hub!r}.")

    meter = meter.sort_values("ts_utc").reset_index(drop=True)
    step = int(round(hours * 60))
    first, last = meter["ts_utc"].iloc[0], meter["ts_utc"].iloc[-1]
    last_price = last + timedelta(minutes=step - conf["minutes"])
    how = f"python -m erw.private pull {conf['table']} --start {first:%Y-%m-%d}"
    try:
        public, facts = read_public_rows(ws, conf["table"], entity, conf["variable"],
                                         first.strftime(ownfile.TS_FMT), last_price.strftime(ownfile.TS_FMT))
    except PrivateWorkspaceRefused as exc:
        raise PrivateRunRefused(f"{exc} Copy the meter's days first: {how}")
    if len(public) and "unit" in public.columns:
        other = sorted(set(public["unit"]) - {conf["unit"]})
        if other:
            raise PrivateRunRefused(f"public/{conf['table']}.csv holds {conf['variable']} of {entity} in "
                                    f"{', '.join(other)}, where the run reads {conf['unit']}. Nothing is converted.")
    prices: Dict[str, float] = {}
    for r in public.to_dict("records"):
        try:
            value = float(r["value"])
        except ValueError:
            continue
        if value != value:   # not a number: an interval not held
            continue
        if r["ts_utc"] in prices:
            raise PrivateRunRefused(f"public/{conf['table']}.csv holds {conf['variable']} of {entity} more than once "
                                    f"for {r['ts_utc']}. The run reads one price an interval and chooses none.")
        prices[r["ts_utc"]] = value
    if not prices:
        raise PrivateRunRefused(f"public/{conf['table']}.csv holds no price of {entity} from {first:%Y-%m-%d %H:%M} to "
                                f"{last_price:%Y-%m-%d %H:%M} UTC, the meter's span. Copy those days: {how}")

    energy = meter["value"] if variables == ["energy_use"] else meter["value"] * hours
    rows = price_intervals([{"ts": t, "minutes": step, "energy_mwh": float(e)}
                            for t, e in zip(meter["ts_utc"], energy)], prices, conf["minutes"])
    for r, t in zip(rows, meter["ts_utc"]):
        local = t.tz_convert(conf["tz"])
        r["local_start"], r["month"] = local.isoformat(), f"{local:%Y-%m}"
    f = meter_figures(rows)
    months, sums = f["months"], f["sums"]
    if sums["priced"] == 0:
        raise PrivateRunRefused(
            f"none of the meter's {len(rows)} intervals has every {conf['minutes']}-minute price of {entity} inside "
            f"it in public/{conf['table']}.csv ({len(prices)} prices held in the meter's span). A meter interval "
            f"starts on a quarter hour; if the copy is short, copy the meter's days: {how}")
    short = [m for m in months if m["priced"] < m["intervals"]]

    folder = ws.new_run(f"meter_{label}")
    made = now_utc()
    _write_csv(folder / "meter_intervals.csv", INTERVAL_COLUMNS,
               [dict(r, energy_mwh=_num(r["energy_mwh"]), hub_usd_per_mwh=_num(r["hub_usd_per_mwh"]),
                     cost_usd=_num(r["cost_usd"])) for r in rows])
    _write_csv(folder / "meter_months.csv", MONTH_COLUMNS,
               [dict({k: (m[k] if k in ("intervals", "priced") else _num(m[k])) for k in SUM_KEYS}, month=m["month"])
                for m in months])
    _write_csv(folder / "meter_figures.csv", ["key", "value", "unit"],
               [{"key": k, "value": _num(sums[k]), "unit": SUM_UNITS[k]} for k in SUM_KEYS])
    own = meter.copy()
    own["ts_utc"] = own["ts_utc"].dt.strftime(ownfile.TS_FMT)
    own["value"] = own["value"].map(repr)
    own.to_csv(folder / "inputs_private_meter.csv", index=False, lineterminator="\n")
    _write_csv(folder / "inputs_public.csv", PUBLIC_COLUMNS,
               [dict(r, role="wholesale_interval", table=conf["table"], license="public")
                for r in public.to_dict("records")])
    made_up = _made_up_lines(ws, [table], [facts])
    manifest = {
        "run": "meter", "made": made, "label": label, "geo": geo, "license": LICENSE, "private_table": table,
        "made_up": bool(made_up),
        "wholesale": {"table": conf["table"], "entity": entity, "variable": conf["variable"],
                      "minutes": conf["minutes"], "tz": conf["tz"], "what": conf["what"]},
        "meter_minutes": step, "months": [m["month"] for m in months], "tables": [facts],
        "method": "docs/methods/private_data.md, section 5, \"The meter run\"",
        "sealed": True,
    }
    with open(folder / "run.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, indent=1)
        fh.write("\n")
    _text(folder / "replicate.py", [METER_PY.strip("\n")])
    _text(folder / "replicate.do", [METER_DO.strip("\n")])

    def mwh(v) -> str:
        return "" if v is None else f"{v:,.4f}"

    lines = [
        "ERW private run: the reader's meter intervals at the hub's interval price, beside the same energy spread "
        "evenly",
        PRIVATE_LINE, *made_up,
        f"Made {made}. Label {label}; place {geo}.",
        "",
        "The numbers, and where each came from",
        f"- Meter: {len(rows)} intervals of {step} minutes, {first:%Y-%m-%d %H:%M} to {last:%Y-%m-%d %H:%M} UTC "
        f"(private/{table}.csv), {mwh(sums['energy_all_mwh'])} MWh.",
        f"- Market: {conf['what']} ({conf['table']}, {entity}).",
        f"- Priced: {sums['priced']} of {sums['intervals']} intervals. A meter interval is priced when the copy holds "
        f"every {conf['minutes']}-minute price inside it; its price is their plain mean.",
    ]
    if short:
        lines.append("- Not priced, counted and left out of every sum below: "
                     + "; ".join(f"{m['intervals'] - m['priced']} in {m['month']}" for m in short)
                     + ". Nothing is estimated in their place.")
    lines += [
        "",
        "The priced intervals together",
        f"- Energy: {mwh(sums['energy_mwh'])} MWh.",
        f"- At the hub's price, interval by interval: USD {_money(sums['at_hub_usd'])}, USD "
        f"{_money(sums['meter_usd_per_mwh'])} per MWh (the meter's own energy-weighted price).",
        f"- The plain mean of the hub's price over the same intervals: USD {_money(sums['hub_mean_usd_per_mwh'])} per "
        f"MWh. The same energy spread evenly over them: USD {_money(sums['spread_evenly_usd'])}.",
        f"- The meter's price less the plain mean: USD {_money(sums['meter_less_mean_usd_per_mwh'])} per MWh (USD "
        f"{_money(sums['at_hub_less_even_usd'])} over the energy).",
        "",
        f"By month, on the grid's clock ({conf['tz']})",
        "month | intervals | priced | MWh priced | at the hub USD | meter USD/MWh | hub mean USD/MWh | meter less mean",
    ]
    for m in months:
        lines.append(f"{m['month']} | {m['intervals']} | {m['priced']} | {mwh(m['energy_mwh'])} | "
                     f"{_money(m['at_hub_usd'])} | {_money(m['meter_usd_per_mwh'])} | "
                     f"{_money(m['hub_mean_usd_per_mwh'])} | {_money(m['meter_less_mean_usd_per_mwh'])}")
    lines += [
        "",
        "What the figures are not",
        "- They are the wholesale energy at a hub and nothing else: no delivery, no ancillary service or uplift "
        "charges, no capacity charge, no retailer's margin, no taxes. They are not what a retail plan charges, and "
        "they are not a bill.",
        "- The price is a trading hub's, not a load zone's and not the meter's own point on the grid.",
        "- Within a meter interval longer than the price's, the energy is taken as even across the price intervals "
        "inside it: the meter says no more.",
        "- They are intervals that have passed. They say nothing of the months to come, and a difference between "
        "the two prices is a difference, not a gain or a loss the reader would have had.",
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
    ws.log("run", table, "series", len(rows), "the reader's meter intervals at the hub's interval price")
    return {"folder": str(folder), "answer": answer, "rows": rows, "months": months, "sums": sums}


# ------------------------------------------------------------------------------------- the replication files

METER_PY = r'''
#!/usr/bin/env python3
"""ERW private run, the reader's meter intervals at the hub's interval price: the replication.

PRIVATE. The files beside this one hold the reader's own figures. License: private.

It reads the files beside it (inputs_private_meter.csv, inputs_public.csv, meter_intervals.csv, meter_months.csv,
meter_figures.csv, run.json), prices every meter interval again from the public rows, sums again by month and over
all, and compares each figure with the one the run wrote. The month of an interval on the grid's clock is read from
meter_intervals.csv (local_start), and checked to be the same moment as the interval's UTC start.

    python replicate.py

Exit 0 when every figure is within one part in a million of the run's (and within 0.000001 for a figure below 1),
1 when one is not, 2 when a file cannot be read. Standard library only. It opens no connection and writes nothing.
Method: docs/methods/private_data.md, section 5, in the ERW repository (github.com/SamuelEnrique/erw).
"""
import csv
import json
import os
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
TOLERANCE = 1e-6
TS = "%Y-%m-%dT%H:%M:%SZ"
STEP = {"PT15M": 15, "PT30M": 30, "PT1H": 60}
COUNTS = ["intervals", "priced"]
FIGURES = ["energy_all_mwh", "energy_mwh", "at_hub_usd", "meter_usd_per_mwh", "hub_mean_usd_per_mwh",
           "meter_less_mean_usd_per_mwh", "spread_evenly_usd", "at_hub_less_even_usd"]


def rows_of(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def close(got, said):
    if got is None or said is None:
        return got is None and said is None
    return abs(got - said) <= TOLERANCE * max(1.0, abs(said))


def number(text):
    return None if text == "" else float(text)


def sums(rows):
    priced = [r for r in rows if r["price"] is not None]
    energy = sum(r["energy"] for r in priced)
    cost = sum(r["cost"] for r in priced) if priced else None
    mean = sum(r["price"] for r in priced) / len(priced) if priced else None
    own = cost / energy if priced and energy > 0 else None
    even = mean * energy if priced else None
    return {"intervals": float(len(rows)), "priced": float(len(priced)),
            "energy_all_mwh": sum(r["energy"] for r in rows), "energy_mwh": energy, "at_hub_usd": cost,
            "meter_usd_per_mwh": own, "hub_mean_usd_per_mwh": mean,
            "meter_less_mean_usd_per_mwh": None if own is None else own - mean,
            "spread_evenly_usd": even, "at_hub_less_even_usd": None if cost is None else cost - even}


def main():
    try:
        with open(os.path.join(HERE, "run.json"), encoding="utf-8") as f:
            run = json.load(f)
        meter = rows_of("inputs_private_meter.csv")
        public = rows_of("inputs_public.csv")
        shown = {r["ts_utc"]: r for r in rows_of("meter_intervals.csv")}
        shown_months = {r["month"]: r for r in rows_of("meter_months.csv")}
        shown_sums = {r["key"]: number(r["value"]) for r in rows_of("meter_figures.csv")}
        minutes = int(run["wholesale"]["minutes"])
        prices = {r["ts_utc"]: float(r["value"]) for r in public if r["role"] == "wholesale_interval"}
        step = STEP[meter[0]["freq"]]
    except (OSError, ValueError, KeyError, IndexError) as exc:
        print("a file beside this one could not be read: %s" % exc)
        return 2
    bad, checked, rows = 0, 0, []
    for r in sorted(meter, key=lambda r: r["ts_utc"]):
        start = datetime.strptime(r["ts_utc"], TS)
        value = float(r["value"])
        energy = value if r["variable"] == "energy_use" else value * step / 60.0
        got = [prices.get((start + timedelta(minutes=minutes * j)).strftime(TS)) for j in range(step // minutes)]
        whole = step % minutes == 0 and step >= minutes and all(p is not None for p in got)
        price = sum(got) / len(got) if whole else None
        cost = None if price is None else price * energy
        said = shown.get(r["ts_utc"])
        if said is None:
            print("%s is not in meter_intervals.csv" % r["ts_utc"])
            return 1
        local = datetime.fromisoformat(said["local_start"])
        same_moment = (local.astimezone(timezone.utc).replace(tzinfo=None) == start
                       and said["month"] == said["local_start"][:7])
        for name, mine, theirs in (("energy_mwh", energy, number(said["energy_mwh"])),
                                   ("hub_usd_per_mwh", price, number(said["hub_usd_per_mwh"])),
                                   ("cost_usd", cost, number(said["cost_usd"]))):
            checked += 1
            if not close(mine, theirs):
                bad += 1
                print("%s | %s | %r | %r | NO" % (r["ts_utc"], name, mine, theirs))
        checked += 1
        if not same_moment:
            bad += 1
            print("%s | local_start and month | NO" % r["ts_utc"])
        rows.append({"month": said["month"], "energy": energy, "price": price, "cost": cost})
    if len(shown) != len(meter):
        print("meter_intervals.csv holds %d intervals, the meter %d" % (len(shown), len(meter)))
        return 1
    print("%d interval figures made again (energy, price, cost, the local start): %d outside the tolerance"
          % (checked, bad))
    months = sorted({r["month"] for r in rows})
    if months != sorted(shown_months):
        print("the months of the intervals are not the months of meter_months.csv")
        return 1
    print("where | figure | replication | the run | inside the tolerance")
    for where, mine, theirs in ([(m, sums([r for r in rows if r["month"] == m]),
                                  {k: number(shown_months[m][k]) for k in COUNTS + FIGURES}) for m in months]
                                + [("all priced intervals", sums(rows), shown_sums)]):
        for k in COUNTS + FIGURES:
            checked += 1
            ok = close(mine[k], theirs[k])
            bad += not ok
            print("%s | %s | %s | %s | %s" % (where, k, "" if mine[k] is None else "%.6f" % mine[k],
                                              "" if theirs[k] is None else "%.6f" % theirs[k], "yes" if ok else "NO"))
    print("%d of %d figures inside the tolerance" % (checked - bad, checked))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
'''

METER_DO = r'''
* ERW private run, the reader's meter intervals at the hub's interval price: the replication in Stata.
* PRIVATE. The files beside this one hold the reader's own figures. License: private.
*
* Not run: Stata is not on the machine that wrote this file (chain 915, 14 December 2026). Its Python mirror,
* replicate.py in this folder, is run by the package's tests and prints N of N figures inside the tolerance.
*
* It reads inputs_private_meter.csv, inputs_public.csv, meter_intervals.csv and meter_months.csv beside it, and
* nothing else. Run it from this folder:  do replicate.do
* Method: docs/methods/private_data.md, section 5, in the ERW repository.

clear all
version 16

* the meter: the start of each interval as a Stata time, and its energy in MWh
import delimited using "inputs_private_meter.csv", clear varnames(1) stringcols(_all)
local freq = freq[1]
local step = cond("`freq'" == "PT15M", 15, cond("`freq'" == "PT30M", 30, 60))
local kind = variable[1]
destring value, replace
gen double start = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
gen double energy = cond("`kind'" == "energy_use", value, value * `step' / 60)
keep ts_utc start energy
tempfile meter
save `meter'

* the hub's prices, of 15 minutes each, put on the meter interval each lies in. A meter interval is priced only when
* every price inside it is held; its price is their plain mean.
import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
keep if role == "wholesale_interval"
destring value, replace
gen double t = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
gen double start = floor(t / (`step' * 60000)) * (`step' * 60000)
collapse (mean) hub = value (count) held = value, by(start)
keep if held == `step' / 15
keep start hub
merge 1:1 start using `meter', keep(using match) nogenerate
gen double cost = hub * energy
tempfile mine
save `mine'

* beside the intervals the run wrote
import delimited using "meter_intervals.csv", clear varnames(1) asdouble stringcols(1 2 3)
merge 1:1 ts_utc using `mine', assert(match) nogenerate
assert reldif(energy, energy_mwh) < 0.000001
assert missing(hub) == missing(hub_usd_per_mwh)
assert reldif(hub, hub_usd_per_mwh) < 0.000001 if !missing(hub)
assert reldif(cost, cost_usd) < 0.000001 if !missing(hub)

* by month on the grid's clock (the month the run wrote beside each interval), over the priced intervals
gen byte one = 1
gen byte is_priced = !missing(hub)
gen double energy_priced = energy * is_priced
gen double cost_priced = cond(is_priced, cost, 0)
collapse (sum) n = one n_priced = is_priced energy_all = energy energy_priced cost_priced ///
    (mean) hub_mean = hub, by(month)
gen double own_price = cost_priced / energy_priced
gen double less_mean = own_price - hub_mean
gen double even = hub_mean * energy_priced
format energy_all energy_priced cost_priced own_price hub_mean less_mean even %18.6f
list, noobs
tempfile months
save `months'

import delimited using "meter_months.csv", clear varnames(1) asdouble stringcols(1)
merge 1:1 month using `months', assert(match) nogenerate
assert intervals == n
assert priced == n_priced
assert reldif(energy_all, energy_all_mwh) < 0.000001
assert reldif(energy_priced, energy_mwh) < 0.000001
assert reldif(cost_priced, at_hub_usd) < 0.000001 if priced > 0
assert reldif(hub_mean, hub_mean_usd_per_mwh) < 0.000001 if priced > 0
assert reldif(own_price, meter_usd_per_mwh) < 0.000001 if priced > 0 & energy_priced > 0
display "every monthly figure of meter_months.csv was made again from the rows beside it"
'''
