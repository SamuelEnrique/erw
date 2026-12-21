"""The private runs: the reader's own rows beside public ERW tables, inside a seal (chain 915, session 24002).

    from erw.private import Workspace, run_bills, run_battery
    ws = Workspace.open()
    run_bills(ws, "home", sector="RES")                     # the bills beside the retail and wholesale prices held
    run_battery(ws, "home", battery_kw=5, battery_kwh=13.5)  # the customer battery, on the reader's terms and meter

Each run reads <workspace>/private/ and <workspace>/public/ and writes one new folder under <workspace>/runs/:

    answer.txt          the answer in words: every figure, what it was made from, each table with its license
    *.csv               the figures, and the input rows the run used (inputs_private.csv, inputs_public.csv)
    run.json            what was asked and which copy of each table was read
    replicate.py        recomputes every figure from the CSVs beside it (standard library; no connection; no write)
    replicate.do        the same in Stata

A run states and compares. It gives no advice. Every figure is arithmetic on rows a table gave: the reader's typed
tables and the public copies. A price that is not held for a month is left empty and the answer says which month is
missing; nothing is estimated, carried over from another month or borrowed from another place.

Both runs are sealed (erw/private/seal.py): no connection, no other program, no write outside the workspace.

The method, with each rule and its reason: docs/methods/private_data.md.
"""

from __future__ import annotations

import csv
import json
import shutil
from contextlib import contextmanager
from datetime import date, datetime, timedelta, timezone
from typing import Dict, List, Optional, Tuple

import pandas as pd

from .. import ownfile
from . import replication
from .public import read_public
from .seal import PrivateRunLeak, sealed
from .workspace import LICENSE, MADE_UP_LINE, PrivateWorkspaceRefused, Workspace, now_utc

__all__ = ["run_bills", "run_battery", "PrivateRunRefused", "RETAIL", "SECTORS", "WHOLESALE", "FIELDS",
           "period_price", "saving", "intervals_in_month"]

# the retail side: EIA's average retail price by state and sector, a month (docs/methods/eia_retail_electricity_prices.md)
RETAIL = {"table": "eia_retail_electricity_prices", "variable": "retail_price",
          "what": "EIA's average retail price of electricity for the state and sector, a month"}
SECTORS = {"RES": "residential", "COM": "commercial", "IND": "industrial", "ALL": "all sectors"}
# the wholesale side, by the place of the bills: only a table whose license verdict is public is named here. On
# 14 December 2026 the ERW's public monthly wholesale price is held for ERCOT's hubs alone; the tables that hold the
# other grids' hub prices are "license needed" and a private run does not read them.
WHOLESALE = {
    "US-TX": {
        "table": "ercot_peak_premium_monthly", "variable": "all_mean", "count": "n_intervals", "minutes": 15,
        "tz": "America/Chicago", "entity": "ercot:HB_HUBAVG",
        "entities": ["ercot:HB_HUBAVG", "ercot:HB_BUSAVG", "ercot:HB_NORTH", "ercot:HB_SOUTH", "ercot:HB_WEST",
                     "ercot:HB_HOUSTON"],
        "what": "ERCOT's real-time settlement point price at the hub, the plain mean of the month's 15-minute "
                "intervals (docs/methods/ercot_peak_premium.md)",
    },
}
# What a battery saves a customer (docs/methods/battery_customer.md, section 2): the nine fields, the least and the
# most each takes, whether it takes zero, and the tool's own starting value (None: the tool starts it empty)
FIELDS = [
    ("peakKw", 0, 1e6, False, None, "kW"),
    ("demandCharge", 0, 500, True, None, "USD/kW-month"),
    ("peakRate", 0, 1, True, None, "USD/kWh"),
    ("offPeakRate", 0, 1, True, None, "USD/kWh"),
    ("batteryKw", 0, 1e6, False, None, "kW"),
    ("batteryKwh", 0, 1e7, False, None, "kWh"),
    ("peakHours", 0, 24, False, 4.0, "hours"),
    ("days", 0, 31, True, 21.0, "days a month"),
    ("roundTrip", 1, 100, False, 86.0, "pct"),
]
DEFAULT_FROM = "the tool's starting value (docs/methods/battery_customer.md, section 2)"
STEP_HOURS = {"PT15M": 0.25, "PT30M": 0.5, "PT1H": 1.0}


class PrivateRunRefused(ValueError):
    """The run was not made. The message says what is missing and how to supply it. Nothing was written."""


# ------------------------------------------------------------------------------------------------- the arithmetic

def month_of(d: date) -> str:
    return f"{d.year:04d}-{d.month:02d}"


def period_price(start: date, end: date, by_month: Dict[str, float]) -> Tuple[Optional[float], List[str]]:
    """A monthly price over a billing period: the mean over the period's days, each day at its own month's price.
    Returns (the price, the months not held). With a month not held the price is None: nothing is filled."""
    days = (end - start).days + 1
    total, missing = 0.0, []
    d = start
    while d <= end:
        m = month_of(d)
        if m in by_month:
            total += by_month[m]
        elif m not in missing:
            missing.append(m)
        d += timedelta(days=1)
    return (None if missing else total / days), missing


def intervals_in_month(month: str, tz: str, minutes: int) -> int:
    """The intervals of a calendar month on a local clock: 2,976 of 15 minutes in a month of 31 days, four fewer in
    the month daylight saving begins, four more in the month it ends."""
    from zoneinfo import ZoneInfo

    y, m = int(month[:4]), int(month[5:7])
    zone = ZoneInfo(tz)
    a = datetime(y, m, 1, tzinfo=zone).astimezone(timezone.utc)
    b = datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=zone).astimezone(timezone.utc)
    return int((b - a).total_seconds() // (minutes * 60))


def saving(x: Dict[str, float]) -> Dict:
    """What a battery saves a customer: the nine numbers to the tool's figures, by the rules of
    docs/methods/battery_customer.md, section 3. In a clone the tests hold this to the tool's own cases
    (replication/battery_customer/)."""
    eta = x["roundTrip"] / 100.0
    long_ = x["batteryKwh"] >= 4 * x["batteryKw"]  # rule 1: 4 hours or more is counted at 85 percent of its power
    by_power, by_energy, by_peak = (0.85 if long_ else 1.0) * x["batteryKw"], x["batteryKwh"] / x["peakHours"], x["peakKw"]
    shaved = min(by_power, by_energy, by_peak)
    limit = ("the peak itself" if shaved == by_peak else "the battery's power" if shaved == by_power
             else "the battery's energy")
    demand = shaved * x["demandCharge"]
    out_full = min(x["batteryKwh"], x["peakKw"] * x["peakHours"])  # rule 4: no more than the peak through its hours
    per_day = out_full * x["peakRate"] - (out_full / eta) * x["offPeakRate"]
    shifts = per_day > 0
    for_peak = shaved * x["peakHours"]
    if shifts:
        out_kwh, in_kwh, energy = out_full, out_full / eta, per_day * x["days"]
    else:  # rule 6: run for the peak alone; the energy lost is a cost
        out_kwh, in_kwh = for_peak, for_peak / eta
        energy = (out_kwh * x["peakRate"] - in_kwh * x["offPeakRate"]) * x["days"]
    month = demand + energy
    return {
        "shaved_kw": shaved, "limit": limit, "demand_saving_month_usd": demand,
        "demand_before_month_usd": x["peakKw"] * x["demandCharge"], "duration_hours": x["batteryKwh"] / x["batteryKw"],
        "moving_energy_pays": shifts, "out_kwh_day": out_kwh, "in_kwh_day": in_kwh,
        "energy_saving_month_usd": energy, "saving_month_usd": month, "saving_year_usd": 12 * month,
        "break_even_peak_rate_usd_per_kwh": x["offPeakRate"] / eta,
    }


# ------------------------------------------------------------------------------------------------------ the reads

def _private(ws: Workspace, table: str) -> pd.DataFrame:
    try:
        path = ws.path_of(table)
    except PrivateWorkspaceRefused as exc:
        raise PrivateRunRefused(f"{exc} Type the file first: python -m erw.private add FILE --label LABEL --kind KIND")
    df = ownfile.read_file(str(path))
    if "x_license" not in df.columns or set(df["x_license"]) != {LICENSE}:
        raise PrivateRunRefused(f"private/{table}.csv was not typed by erw.private (its rows do not all say "
                                f"x_license {LICENSE}). Add the file again.")
    return df


def _public_months(ws: Workspace, table: str, entity: str, variable: str, unit: str):
    """{month: value} of one entity and variable of a public copy, the rows as written, and the copy's facts.
    A row without a number is a month not held. A row in another unit, or a month that appears twice, is refused:
    nothing is converted and nothing is chosen."""
    try:
        df, facts = read_public(ws, table)
    except PrivateWorkspaceRefused as exc:
        raise PrivateRunRefused(f"{exc} Copy it first: python -m erw.private pull {table}")
    rows = df[(df["entity"] == entity) & (df["variable"] == variable)]
    if "unit" in rows.columns:
        other = sorted(set(rows["unit"]) - {unit})
        if other:
            raise PrivateRunRefused(f"public/{table}.csv holds {variable} of {entity} in {', '.join(other)}, where the "
                                    f"run reads {unit}. Nothing is converted. Copy the table again: python -m "
                                    f"erw.private pull {table}")
    months: Dict[str, float] = {}
    for r in rows.to_dict("records"):
        try:
            value = float(r["value"])
        except ValueError:
            continue
        if value != value:   # a not-a-number is a month not held
            continue
        month = r["ts_utc"][:7]
        if month in months:
            raise PrivateRunRefused(f"public/{table}.csv holds {variable} of {entity} more than once for {month}. "
                                    "The run reads one value a month and chooses none.")
        months[month] = value
    return months, rows, facts


def _made_up_lines(ws: Workspace, private_tables: List[str], public_facts: List[Optional[dict]]) -> List[str]:
    """The lines an answer opens with when a file behind it says it is made up: a typed table whose file said so, a
    public copy whose header says so. Empty when none does."""
    out = []
    mine = []
    for t in private_tables:
        with open(ws.path_of(t), encoding="utf-8", newline="") as f:
            head = []
            for text in f:
                if not text.startswith("#"):
                    break
                head.append(text.rstrip("\r\n"))
        if MADE_UP_LINE in head:
            mine.append(t)
    if mine:
        out.append(f"FIXTURE. The file typed as {', '.join(mine)} said in its first lines that it is made up: these "
                   "are not anyone's figures.")
    theirs = [f["table"] for f in public_facts if f and f.get("fixture")]
    if theirs:
        out.append(f"FIXTURE. The copy of {', '.join(theirs)} says in its header that it is made up: these are not "
                   "the table's prices.")
    if out:
        out.append("So this answer is a demonstration of the form, not a finding.")
    return out


def _money(v: Optional[float], places: int = 2) -> str:
    return "" if v is None else f"{v:,.{places}f}"


def _cell(v: Optional[float]) -> str:
    return "" if v is None else repr(round(v, 6))


def _write_csv(path, columns: List[str], rows: List[Dict]) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def _text(path, lines: List[str]) -> str:
    text = "\n".join(lines) + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return text


SEALED_LINE = ("Nothing was sent: the run was sealed to this workspace (no connection, no other program, no write "
               "outside it).")
PRIVATE_LINE = "PRIVATE. This folder holds the reader's own figures. License: private. Not ERW data."


# ----------------------------------------------------------------------------------------------------- the bills

BILL_COLUMNS = ["period_start", "period_end", "days", "energy_mwh", "amount_usd", "bill_usd_per_mwh",
                "retail_usd_per_mwh", "bill_less_retail_usd_per_mwh", "at_retail_usd", "amount_less_at_retail_usd",
                "wholesale_usd_per_mwh", "wholesale_energy_usd", "wholesale_share_pct", "retail_missing",
                "wholesale_missing"]
PUBLIC_COLUMNS = ["role", "table", "entity", "variable", "ts_utc", "value", "unit", "source", "retrieved_at",
                  "license", "x_intervals_in_month"]


def bill_figures(bills: List[Dict], retail: Dict[str, float], wholesale: Dict[str, float]) -> List[Dict]:
    """One row a bill: its own price, the retail and wholesale prices over its days, and the differences.
    bills: [{start: date, end: date, energy_mwh, amount_usd}]; retail, wholesale: {month: USD/MWh}."""
    out = []
    for b in bills:
        mwh, usd = b["energy_mwh"], b["amount_usd"]
        price = usd / mwh if mwh > 0 else None
        r, r_missing = period_price(b["start"], b["end"], retail)
        w, w_missing = period_price(b["start"], b["end"], wholesale)
        out.append({
            "period_start": b["start"].isoformat(), "period_end": b["end"].isoformat(),
            "days": (b["end"] - b["start"]).days + 1, "energy_mwh": mwh, "amount_usd": usd,
            "bill_usd_per_mwh": price, "retail_usd_per_mwh": r,
            "bill_less_retail_usd_per_mwh": None if price is None or r is None else price - r,
            "at_retail_usd": None if r is None else r * mwh,
            "amount_less_at_retail_usd": None if r is None else usd - r * mwh,
            "wholesale_usd_per_mwh": w, "wholesale_energy_usd": None if w is None else w * mwh,
            "wholesale_share_pct": None if w is None or usd <= 0 else 100.0 * w * mwh / usd,
            "retail_missing": ";".join(r_missing), "wholesale_missing": ";".join(w_missing),
        })
    return out


@contextmanager
def no_folder_from_a_stopped_run(ws: Workspace):
    """Around a sealed run: if a stop ends it, also one the seal raises only at its end (a stop that was caught on
    the way), the folder the run had begun or written is taken away. A reader never finds an answer from a run in
    which a call was stopped. Only folders this Workspace object made in this run are touched."""
    already = len(ws.made)
    try:
        yield
    except PrivateRunLeak:
        for folder in ws.made[already:]:
            shutil.rmtree(folder, ignore_errors=True)
        del ws.made[already:]
        try:
            ws.log("stopped", "", "", "", "the seal ended a run; nothing of it is kept")
        except OSError:   # the stop is what the reader must see, not a log that could not be written
            pass
        raise


def run_bills(ws: Workspace, label: str, sector: str = "RES", hub: Optional[str] = None) -> dict:
    """The reader's bills beside the retail and wholesale prices the ERW holds for the place and the months.

    label: the label the bills were typed under (private_<label>_bills). sector: RES, COM, IND or ALL, EIA's sector
    of the account. hub: for a place with a public wholesale table, another of its hubs than the ERW's main one.
    Returns {folder, answer, rows, sums}. Sealed: no connection, no write outside the workspace.
    """
    with no_folder_from_a_stopped_run(ws):
        with sealed(ws.root):
            return _run_bills(ws, label, sector, hub)


def _run_bills(ws: Workspace, label: str, sector: str, hub: Optional[str]) -> dict:
    if sector not in SECTORS:
        raise PrivateRunRefused(f"sector is one of {', '.join(SECTORS)} ({', '.join(SECTORS.values())}); got {sector!r}.")
    table = f"private_{label}_bills"
    own = _private(ws, table)
    geos = sorted(set(own["geo"])) if "geo" in own.columns else []
    if len(geos) != 1 or not geos[0]:
        raise PrivateRunRefused(f"the bills of {table} name no state, so no price can be set beside them. Type them "
                                "again with the state: python -m erw.private add FILE --label "
                                f"{label} --kind bills --state TX --replace")
    geo = geos[0]
    state = geo.split("-")[1]
    bills = []
    for ts, g in own.groupby("ts_utc"):
        v = dict(zip(g["variable"], g["value"]))
        start = ts.date()
        bills.append({"start": start, "end": date.fromisoformat(g["x_period_end"].iloc[0]),
                      "energy_mwh": float(v["billed_energy"]), "amount_usd": float(v["billed_amount"])})
    bills.sort(key=lambda b: b["start"])

    retail_entity = f"eia:retail_price:{state}:{sector}"
    retail, retail_rows, retail_facts = _public_months(ws, RETAIL["table"], retail_entity, RETAIL["variable"], "USD/MWh")
    if not retail:
        raise PrivateRunRefused(f"public/{RETAIL['table']}.csv holds no row for {retail_entity}. If the copy was "
                                "pulled from a date, pull the whole table.")
    tables = [retail_facts]
    public_rows = [dict(r, role="retail", table=RETAIL["table"], license="public")
                   for r in retail_rows.to_dict("records")]

    wholesale, wconf, why = {}, None, ""
    conf = WHOLESALE.get(geo)
    if conf is None:
        why = (f"the ERW holds no wholesale price table under a public license for {geo} (14 December 2026): the "
               "wholesale columns are left empty")
    else:
        entity = hub or conf["entity"]
        if entity not in conf["entities"]:
            raise PrivateRunRefused(f"hub is one of {', '.join(conf['entities'])}; got {hub!r}.")
        try:
            prices, price_rows, wfacts = _public_months(ws, conf["table"], entity, conf["variable"], "USD/MWh")
            counts, count_rows, _ = _public_months(ws, conf["table"], entity, conf["count"], "count")
        except PrivateRunRefused as exc:
            why = f"public/{conf['table']}.csv is not in the workspace, so the wholesale columns are left empty ({exc})"
        else:
            wconf = {k: conf[k] for k in ("table", "variable", "count", "minutes", "tz", "what")}
            wconf["entity"] = entity
            tables.append(wfacts)
            partial = []
            for m, p in sorted(prices.items()):
                expected = intervals_in_month(m, conf["tz"], conf["minutes"])
                if counts.get(m) == expected:
                    wholesale[m] = p
                else:
                    partial.append(m)
            expected_of = {m: intervals_in_month(m, conf["tz"], conf["minutes"]) for m in counts}
            public_rows += [dict(r, role="wholesale", table=conf["table"], license="public")
                            for r in price_rows.to_dict("records")]
            public_rows += [dict(r, role="wholesale_count", table=conf["table"], license="public",
                                 x_intervals_in_month=expected_of[r["ts_utc"][:7]])
                            for r in count_rows.to_dict("records")]
            wconf["partial_months"] = partial

    rows = bill_figures(bills, retail, wholesale)
    with_r = [r for r in rows if r["retail_usd_per_mwh"] is not None]
    with_w = [r for r in rows if r["wholesale_usd_per_mwh"] is not None]

    def sums(part):
        mwh = sum(r["energy_mwh"] for r in part)
        usd = sum(r["amount_usd"] for r in part)
        return {"bills": len(part), "energy_mwh": mwh, "amount_usd": usd,
                "bill_usd_per_mwh": usd / mwh if mwh > 0 else None}

    all_sum, r_sum, w_sum = sums(rows), sums(with_r), sums(with_w)
    if with_r:
        at = sum(r["at_retail_usd"] for r in with_r)
        r_sum.update(at_retail_usd=at, retail_usd_per_mwh=at / r_sum["energy_mwh"] if r_sum["energy_mwh"] > 0 else None,
                     amount_less_at_retail_usd=r_sum["amount_usd"] - at)
    if with_w:
        we = sum(r["wholesale_energy_usd"] for r in with_w)
        w_sum.update(wholesale_energy_usd=we,
                     wholesale_usd_per_mwh=we / w_sum["energy_mwh"] if w_sum["energy_mwh"] > 0 else None,
                     wholesale_share_pct=100.0 * we / w_sum["amount_usd"] if w_sum["amount_usd"] > 0 else None)

    folder = ws.new_run(f"bills_{label}")
    made = now_utc()
    numeric = [c for c in BILL_COLUMNS if c not in ("period_start", "period_end", "days", "retail_missing",
                                                    "wholesale_missing")]
    _write_csv(folder / "bills_vs_prices.csv", BILL_COLUMNS,
               [{**r, **{c: _cell(r[c]) for c in numeric}} for r in rows])
    own_out = own.copy()
    own_out["ts_utc"] = own_out["ts_utc"].dt.strftime(ownfile.TS_FMT)
    own_out["value"] = own_out["value"].map(repr)
    own_out.to_csv(folder / "inputs_private.csv", index=False, lineterminator="\n")
    _write_csv(folder / "inputs_public.csv", PUBLIC_COLUMNS, public_rows)
    made_up = _made_up_lines(ws, [table], tables)
    manifest = {
        "run": "bills", "made": made, "label": label, "geo": geo, "sector": sector, "license": LICENSE,
        "made_up": bool(made_up),
        "private_table": table, "retail": {"table": RETAIL["table"], "entity": retail_entity,
                                           "variable": RETAIL["variable"], "what": RETAIL["what"]},
        "wholesale": wconf, "wholesale_empty_because": why, "tables": tables,
        "method": "docs/methods/private_data.md", "sealed": True,
    }
    with open(folder / "run.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1)
        f.write("\n")
    _text(folder / "replicate.py", [replication.BILLS_PY.strip("\n")])
    _text(folder / "replicate.do", [replication.BILLS_DO.strip("\n")])

    lines = [
        "ERW private run: the bills beside the prices held for the place and the months",
        PRIVATE_LINE, *made_up,
        f"Made {made}. Label {label}; place {geo}; sector {SECTORS[sector]} ({sector}).",
        "",
        "What was set beside what",
        f"- The reader's bills: private/{table}.csv, {all_sum['bills']} bills, {bills[0]['start']} to {bills[-1]['end']}.",
        f"- Retail: {RETAIL['what']} ({RETAIL['table']}, {retail_entity}).",
        ("- Wholesale: " + wconf["what"] + f" ({wconf['table']}, {wconf['entity']})." if wconf
         else f"- Wholesale: none. {why[:1].upper() + why[1:]}."),
        "- A monthly price over a bill's days: the mean over the days, each day at its own month's price. A month "
        "that is not held leaves the cell empty; the month is named in the last columns.",
        "",
        "The bills (USD/MWh; 10 USD/MWh is 1 cent/kWh)",
        "period | days | MWh | USD | the bill | retail | bill less retail | wholesale | wholesale share of the bill",
    ]
    for r in rows:
        share = "" if r["wholesale_share_pct"] is None else f"{r['wholesale_share_pct']:.1f}%"
        lines.append(f"{r['period_start']} to {r['period_end']} | {r['days']} | {r['energy_mwh']:.3f} | "
                     f"{_money(r['amount_usd'])} | {_money(r['bill_usd_per_mwh'])} | {_money(r['retail_usd_per_mwh'])} | "
                     f"{_money(r['bill_less_retail_usd_per_mwh'])} | {_money(r['wholesale_usd_per_mwh'])} | {share}")
    lines += ["", "In sum",
              f"- All {all_sum['bills']} bills: {all_sum['energy_mwh']:.3f} MWh for USD {_money(all_sum['amount_usd'])}, "
              f"USD {_money(all_sum['bill_usd_per_mwh'])} per MWh."]
    if with_r:
        lines.append(
            f"- The {r_sum['bills']} bills with a retail price held for every day: {r_sum['energy_mwh']:.3f} MWh for USD "
            f"{_money(r_sum['amount_usd'])} (USD {_money(r_sum['bill_usd_per_mwh'])} per MWh). The same energy at the "
            f"state's average {SECTORS[sector]} price: USD {_money(r_sum['at_retail_usd'])} (USD "
            f"{_money(r_sum['retail_usd_per_mwh'])} per MWh). The bills less that: USD "
            f"{_money(r_sum['amount_less_at_retail_usd'])}.")
    else:
        lines.append("- No bill has a retail price held for every one of its days.")
    missing_r = sorted({m for r in rows for m in r["retail_missing"].split(";") if m})
    if missing_r:
        lines.append(f"- Months with no retail price in the copy: {', '.join(missing_r)}. The copy's last month "
                     f"for this state and sector is {max(retail)}.")
    if with_w:
        lines.append(
            f"- The {w_sum['bills']} bills with a wholesale price held for every day: the same energy at the hub's "
            f"price is USD {_money(w_sum['wholesale_energy_usd'])} (USD {_money(w_sum['wholesale_usd_per_mwh'])} per "
            f"MWh), {w_sum['wholesale_share_pct']:.1f}% of those bills' USD {_money(w_sum['amount_usd'])}.")
    elif wconf:
        lines.append("- No bill has a wholesale price held for every one of its days.")
    if wconf and wconf.get("partial_months"):
        lines.append(f"- Months the wholesale table holds in part only, not used: {', '.join(wconf['partial_months'])}.")
    lines += ["",
              "What the comparison is not",
              "- The state's average price is the average over every customer of the sector in the state, on every "
              "utility and plan. A difference from it is a difference, not an overcharge or a saving.",
              "- The wholesale price is the hub's energy price alone. A bill also pays for delivery, capacity, "
              "programs and taxes, so the share says how much of the bill the energy at the hub would be, not what "
              "the energy cost the supplier.",
              "",
              "Sources",
              f"- private/{table}.csv: the reader's own rows. License: private. Read {own['retrieved_at'].iloc[0]}."]
    for t in tables:
        lines.append(f"- public/{t['table']}.csv. License: {t['license']} Version: {t['version']} Cite: {t['cite']}")
    lines += ["",
              "To reproduce: python replicate.py (or, in Stata, do replicate.do) in this folder. Both read only the "
              "CSV files beside them.",
              SEALED_LINE]
    answer = _text(folder / "answer.txt", lines)
    ws.log("run", table, "series", len(rows), "bills beside held prices")
    return {"folder": str(folder), "answer": answer, "rows": rows,
            "sums": {"all": all_sum, "with_retail": r_sum, "with_wholesale": w_sum}}


# --------------------------------------------------------------------------------------------------- the battery

def _terms_in_force(terms: pd.DataFrame, as_of: pd.Timestamp) -> Dict[str, Tuple[float, str]]:
    """{variable: (value, the date it holds from)}: for each term the newest row on or before a day."""
    held = terms[terms["ts_utc"] <= as_of].sort_values("ts_utc")
    return {v: (float(g["value"].iloc[-1]), f"{g['ts_utc'].iloc[-1]:%Y-%m-%d}") for v, g in held.groupby("variable")}


def run_battery(ws: Workspace, label: str, battery_kw: Optional[float] = None, battery_kwh: Optional[float] = None,
                round_trip: Optional[float] = None) -> dict:
    """What a battery saves the reader, by the ERW's customer battery arithmetic, with the reader's contract terms
    and meter in place of the fields a visitor types and of the tool's starting values.

    Reads private_<label>_terms and private_<label>_meter. battery_kw, battery_kwh, round_trip (percent): the
    battery asked about, when the terms do not name it. Returns {folder, answer, inputs, figures}. Sealed.
    """
    with no_folder_from_a_stopped_run(ws):
        with sealed(ws.root):
            return _run_battery(ws, label, battery_kw, battery_kwh, round_trip)


def _run_battery(ws: Workspace, label: str, battery_kw, battery_kwh, round_trip) -> dict:
    terms_table, meter_table = f"private_{label}_terms", f"private_{label}_meter"
    terms, meter = _private(ws, terms_table), _private(ws, meter_table)
    variables = sorted(set(meter["variable"]))
    if variables not in (["energy_use"], ["load"]) or "freq" not in meter.columns:
        raise PrivateRunRefused(f"private/{meter_table}.csv is not a meter table typed by erw.private (kind meter).")
    hours = STEP_HOURS.get(meter["freq"].iloc[0])
    if hours is None or meter["freq"].nunique() != 1:
        raise PrivateRunRefused(f"the meter's intervals are {sorted(set(meter['freq']))}: one of PT15M, PT30M, PT1H.")
    kw = meter["value"] * 1000.0 / (hours if variables == ["energy_use"] else 1.0)
    top = int(kw.idxmax())
    peak_kw, peak_at = float(kw.loc[top]), meter["ts_utc"].loc[top]
    first, last = meter["ts_utc"].min(), meter["ts_utc"].max()
    in_force = _terms_in_force(terms, last)

    x, origin = {}, {}

    def put(field, value, came_from):
        x[field], origin[field] = float(value), came_from

    put("peakKw", peak_kw, f"the reader's meter: the highest interval of {meter_table} ({len(meter)} intervals, "
        f"{first:%Y-%m-%d} to {last:%Y-%m-%d} UTC), the one starting {peak_at:%Y-%m-%dT%H:%MZ}")

    def term(name):
        return in_force.get(name)

    def from_terms(name):
        return f"the reader's terms: {name} of {terms_table}, holding from {term(name)[1]}"

    if term("demand_charge") is None:
        raise PrivateRunRefused("the terms hold no demand_charge. Write one in the terms file (0, in USD/kW-month, "
                                "when the plan has none): no value is assumed.")
    put("demandCharge", term("demand_charge")[0], from_terms("demand_charge"))
    if term("energy_rate_peak") is not None and term("energy_rate_offpeak") is not None:
        put("peakRate", term("energy_rate_peak")[0], from_terms("energy_rate_peak"))
        put("offPeakRate", term("energy_rate_offpeak")[0], from_terms("energy_rate_offpeak"))
    elif term("energy_rate") is not None:
        put("peakRate", term("energy_rate")[0], from_terms("energy_rate") + " (one rate for every hour)")
        put("offPeakRate", term("energy_rate")[0], from_terms("energy_rate") + " (one rate for every hour)")
    else:
        raise PrivateRunRefused("the terms hold no energy rate. Write energy_rate_peak and energy_rate_offpeak, or "
                                "energy_rate for a plan with one rate, in the terms file: no value is assumed.")
    for field, arg, name, scale, unit in (("batteryKw", battery_kw, "battery_power", 1000.0, "kW"),
                                          ("batteryKwh", battery_kwh, "battery_energy", 1000.0, "kWh")):
        if arg is not None:
            put(field, arg, "typed for this run")
        elif term(name) is not None:
            put(field, term(name)[0] * scale, from_terms(name))
        else:
            raise PrivateRunRefused(f"no battery is named: pass its power and energy (--battery-kw, --battery-kwh), "
                                    f"or write {name} in the terms file. No size is assumed ({unit}).")
    if term("peak_start_hour") is not None and term("peak_end_hour") is not None:
        put("peakHours", term("peak_end_hour")[0] - term("peak_start_hour")[0],
            f"the reader's terms: peak_end_hour less peak_start_hour of {terms_table}")
    else:
        put("peakHours", 4.0, DEFAULT_FROM)
    if term("peak_days_monthly") is not None:
        put("days", term("peak_days_monthly")[0], from_terms("peak_days_monthly"))
    else:
        put("days", 21.0, DEFAULT_FROM)
    if round_trip is not None:
        put("roundTrip", round_trip, "typed for this run")
    elif term("round_trip") is not None:
        put("roundTrip", term("round_trip")[0], from_terms("round_trip"))
    else:
        put("roundTrip", 86.0, DEFAULT_FROM)
    for field, low, high, zero, _start, unit in FIELDS:
        v = x[field]
        if v != v or v < low or v > high or (v == 0 and not zero):   # v != v: not a number, typed as nan
            raise PrivateRunRefused(f"{field} is {v:g} {unit}, outside what the tool takes ({low:g} to {high:g}"
                                    f"{'' if zero else ', not zero'}): {origin[field]}. A rate above USD 1 per kWh is "
                                    "most often a rate written in cents.")

    s = saving(x)
    folder = ws.new_run(f"battery_{label}")
    made = now_utc()
    units = {f[0]: f[5] for f in FIELDS}
    inputs = [{"field": f[0], "value": repr(x[f[0]]), "unit": units[f[0]], "from": origin[f[0]]} for f in FIELDS]
    figure_units = {
        "shaved_kw": "kW", "limit": "", "demand_saving_month_usd": "USD", "demand_before_month_usd": "USD",
        "duration_hours": "hours", "moving_energy_pays": "", "out_kwh_day": "kWh", "in_kwh_day": "kWh",
        "energy_saving_month_usd": "USD", "saving_month_usd": "USD", "saving_year_usd": "USD",
        "break_even_peak_rate_usd_per_kwh": "USD/kWh",
    }
    figures = [{"key": k, "value": (repr(round(v, 6)) if isinstance(v, float) else ("yes" if v is True else "no"
                if v is False else str(v))), "unit": figure_units[k]} for k, v in s.items()]
    _write_csv(folder / "battery_inputs.csv", ["field", "value", "unit", "from"], inputs)
    _write_csv(folder / "battery_figures.csv", ["key", "value", "unit"], figures)
    for name, df in (("inputs_private_terms.csv", terms), ("inputs_private_meter.csv", meter)):
        out = df.copy()
        out["ts_utc"] = out["ts_utc"].dt.strftime(ownfile.TS_FMT)
        out["value"] = out["value"].map(repr)
        out.to_csv(folder / name, index=False, lineterminator="\n")
    made_up = _made_up_lines(ws, [terms_table, meter_table], [])
    manifest = {"run": "battery", "made": made, "label": label, "license": LICENSE, "made_up": bool(made_up),
                "private_tables": [terms_table, meter_table], "tables": [],
                "tool": "What a battery saves a customer (/battery/customer)",
                "method": "docs/methods/battery_customer.md, section 3; docs/methods/private_data_battery.md",
                "sealed": True}
    with open(folder / "run.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1)
        f.write("\n")
    _text(folder / "replicate.py", [replication.BATTERY_PY.strip("\n")])
    _text(folder / "replicate.do", [replication.BATTERY_DO.strip("\n")])

    lines = [
        "ERW private run: what a battery saves a customer, on the reader's own terms and meter",
        PRIVATE_LINE, *made_up,
        f"Made {made}. Label {label}.",
        "",
        "The nine numbers, and where each came from",
    ]
    lines += [f"- {i['field']}: {float(i['value']):g} {i['unit']} ({i['from']})." for i in inputs]
    lines += [
        "",
        "The figures (the tool's arithmetic, docs/methods/battery_customer.md, section 3)",
        f"- Off the peak: {s['shaved_kw']:.1f} kW, set by {s['limit']}. On the demand charge that is USD "
        f"{_money(s['demand_saving_month_usd'], 0)} a month, of USD {_money(s['demand_before_month_usd'], 0)} before.",
        (f"- Moving energy pays at these rates: {s['out_kwh_day']:.0f} kWh out in the peak hours and "
         f"{s['in_kwh_day']:.0f} kWh in off peak, a day; USD {_money(s['energy_saving_month_usd'], 0)} a month."
         if s["moving_energy_pays"] else
         f"- Moving energy does not pay at these rates (it would from a peak rate of USD "
         f"{s['break_even_peak_rate_usd_per_kwh']:.3f} per kWh): the figures count the battery run for the peak "
         f"alone, and the energy is USD {_money(s['energy_saving_month_usd'], 0)} a month."),
        f"- Together: USD {_money(s['saving_month_usd'], 0)} a month, USD {_money(s['saving_year_usd'], 0)} a year "
        "(twelve times the month).",
        "",
        "What the figures are not",
        "- They are the saving on the bill alone, modeled on the nine numbers above. The price of the battery, its "
        "upkeep and wear, taxes, fixed charges, solar and any program payment are not in them, so they give no "
        "payback and no return (docs/methods/battery_customer.md, section 10).",
        "- The peak is the highest interval the meter table holds; a table that covers part of a year may miss the "
        "year's peak.",
        "",
        "Sources",
        f"- private/{terms_table}.csv and private/{meter_table}.csv: the reader's own rows. License: private.",
        "- No ERW table is read: the tool reads none. The arithmetic and the three starting values are the ERW's.",
        "",
        "To reproduce: python replicate.py (or, in Stata, do replicate.do) in this folder. Both read only the CSV "
        "files beside them.",
        SEALED_LINE,
    ]
    answer = _text(folder / "answer.txt", lines)
    ws.log("run", terms_table, "series", len(figures), "the customer battery on the reader's terms and meter")
    return {"folder": str(folder), "answer": answer, "inputs": inputs, "figures": s}
