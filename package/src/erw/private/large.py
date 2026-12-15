"""The private large-load run: a large load's own intervals on its own contract, beside the hub's interval price, the
grid's two carbon rates and what the public record holds of the wait to connect there (chain 906, session 22105).

    from erw.private import Workspace, run_large
    ws = Workspace.open()
    run_large(ws, "site1")        # the meter and the terms typed under the label site1, the meter with its state

    python -m erw.private add load.csv --label site1 --kind meter --tz America/Chicago --state TX
    python -m erw.private add contract.csv --label site1 --kind terms --state TX
    python -m erw.private pull ercot_all_hub_prices_history --start 2026-01-01
    python -m erw.private pull carbon_intensity_hourly --start 2026-01-01
    python -m erw.private pull epa_avert_marginal_co2_hourly
    python -m erw.private pull interconnection_durations_summary
    python -m erw.private pull ercot_large_load_status
    python -m erw.private large --label site1

The second of the decisions the ERW answers in dollars and tons (docs/architecture/three-phases.md: which site, which
battery or which contract), on the reader's own rows: the load's intervals as its meter recorded them and the
contract's terms as the reader typed them. Over the same intervals it sets side by side:

- the energy at the hub's price, interval by interval, and the same energy on the contract: in each interval the
  contract's share of the energy at the contract's price and the rest at the hub's price, by the terms in force at
  the interval's start. This is the Datacenters page's contract arithmetic (docs/methods/datacenter_cost.md, "The
  contract"), taken interval by interval on the load's own shape;
- the CO2 of the same energy at the grid's average rate of the hour (EIA-930) and at the marginal rate EPA's AVERT
  gives the hour's month and local standard hour (2023's fleet), as the battery tab reads it
  (docs/methods/avert_marginal.md);
- what the public record holds of the wait to connect on the same grid: Berkeley Lab's months from request to
  operation for the grid's generation and storage projects, and ERCOT's own large load status report. Neither is a
  large load's measured wait: no public table holds one for Texas (docs/methods/datacenter_cost.md, "How long a large
  load waits").

Every figure is arithmetic on rows a table gave. An interval is in the contract's sums only when the copy holds every
hub price inside it and the terms hold a price and a share at its start; it is in the carbon sums only when both
rates are held for its hour. Every other interval is counted, named by month and left out of those sums. Nothing is
estimated or filled.

One place on 14 December 2026: Texas (PLACES below). For another place the run is refused with the reason.

The run states and compares. It gives no advice. Sealed: no connection, no other program, no write outside the
workspace (erw/private/seal.py). The method: docs/methods/private_data.md, section 5, "The large-load run".
"""

from __future__ import annotations

import json
from datetime import timedelta
from typing import Dict, List, Optional, Tuple

from .. import ownfile
from .load import LOAD_FIELDS
from .meter import INTERVAL, price_intervals
from .public import read_public, read_public_rows
from .run import (PRIVATE_LINE, PUBLIC_COLUMNS, SEALED_LINE, STEP_HOURS, PrivateRunRefused, _made_up_lines, _money,
                  _private, _text, _write_csv)
from .seal import sealed
from .workspace import LICENSE, PrivateWorkspaceRefused, Workspace, now_utc

__all__ = ["run_large", "large_rows", "large_figures", "marginal_profile", "choose_waits", "PLACES"]

# the public tables a large-load run reads beside the hub's interval price (meter.INTERVAL), by place. Each is public
# by erw.license on 14 December 2026. A new place is one entry here, and one in meter.INTERVAL, once tables under a
# public license hold its prices, its two rates and its waits.
PLACES = {
    "US-TX": {
        "average": {
            "table": "carbon_intensity_hourly", "entity": "eia930:ERCO", "variable": "intensity_demand",
            "unit": "kgCO2/MWh",
            "what": "the grid's average CO2 rate in the hour: EIA-930's CO2 consumed over its demand, ERCOT's balancing "
                    "authority (docs/methods/emissions.md)",
        },
        "marginal": {
            "table": "epa_avert_marginal_co2_hourly", "entity": "avert:texas", "variable": "co2_rate_marginal",
            "unit": "kgCO2/MWh", "standard_utc": -6,
            "what": "EPA AVERT's marginal CO2 rate, 2023's fossil fleet: the mean of 2023's hours with the same month "
                    "and local standard hour, UTC-6 (docs/methods/avert_marginal.md)",
        },
        "durations": {
            "table": "interconnection_durations_summary", "entity": "lbnl_durations:ercot",
            "variables": ["median_months", "p25_months", "p75_months", "projects", "median_months_5y", "projects_5y"],
            "what": "Berkeley Lab's months from interconnection request to commercial operation, ERCOT's generation "
                    "and storage projects that began operating in a year (docs/methods/interconnection_durations.md)",
        },
        "status": {
            "table": "ercot_large_load_status", "entity": "ercot:large_load",
            "variables": ["approved_to_energize_mw", "observed_nonsimultaneous_peak_mw", "observed_simultaneous_peak_mw",
                          "new_submissions_count", "new_submissions_mw"],
            "what": "ERCOT's Large Load Interconnection Status Update, the figures its newest report states in words",
        },
    },
}
CELLS = 288   # 12 months x 24 local standard hours: the marginal profile is used only whole

INTERVAL_COLUMNS = ["ts_utc", "local_start", "month", "energy_mwh", "mw", "hub_usd_per_mwh", "at_hub_usd",
                    "contract_usd_per_mwh", "contract_share_pct", "contracted_usd", "rest_at_hub_usd",
                    "on_contract_usd", "average_kg_per_mwh", "average_t", "marginal_kg_per_mwh", "marginal_t",
                    "contract_mw", "block_mwh", "on_block_usd"]
SUM_KEYS = ["intervals", "energy_all_mwh", "peak_mw", "priced", "on_terms", "compared", "energy_mwh", "at_hub_usd",
            "load_usd_per_mwh", "hub_mean_usd_per_mwh", "contracted_usd", "rest_at_hub_usd", "on_contract_usd",
            "on_contract_usd_per_mwh", "contract_less_hub_usd", "contract_less_hub_usd_per_mwh",
            "intervals_contract_above_hub", "carbon_intervals", "energy_carbon_mwh", "average_t",
            "average_kg_per_mwh", "average_mean_kg_per_mwh", "marginal_t", "marginal_kg_per_mwh",
            "marginal_mean_kg_per_mwh", "marginal_less_average_t",
            "block_compared", "block_energy_mwh", "block_contract_mwh", "block_at_hub_usd", "on_block_usd",
            "on_block_usd_per_mwh", "block_less_hub_usd", "block_less_hub_usd_per_mwh", "block_bought_mwh",
            "block_sold_mwh", "intervals_load_below_block"]
COUNT_KEYS = ("intervals", "priced", "on_terms", "compared", "intervals_contract_above_hub", "carbon_intervals",
              "block_compared", "intervals_load_below_block")
SUM_UNITS = {
    "intervals": "count", "energy_all_mwh": "MWh", "peak_mw": "MW", "priced": "count", "on_terms": "count",
    "compared": "count", "energy_mwh": "MWh", "at_hub_usd": "USD", "load_usd_per_mwh": "USD/MWh",
    "hub_mean_usd_per_mwh": "USD/MWh", "contracted_usd": "USD", "rest_at_hub_usd": "USD", "on_contract_usd": "USD",
    "on_contract_usd_per_mwh": "USD/MWh", "contract_less_hub_usd": "USD", "contract_less_hub_usd_per_mwh": "USD/MWh",
    "intervals_contract_above_hub": "count", "carbon_intervals": "count", "energy_carbon_mwh": "MWh",
    "average_t": "tCO2", "average_kg_per_mwh": "kgCO2/MWh", "average_mean_kg_per_mwh": "kgCO2/MWh",
    "marginal_t": "tCO2", "marginal_kg_per_mwh": "kgCO2/MWh", "marginal_mean_kg_per_mwh": "kgCO2/MWh",
    "marginal_less_average_t": "tCO2",
    "block_compared": "count", "block_energy_mwh": "MWh", "block_contract_mwh": "MWh", "block_at_hub_usd": "USD",
    "on_block_usd": "USD", "on_block_usd_per_mwh": "USD/MWh", "block_less_hub_usd": "USD",
    "block_less_hub_usd_per_mwh": "USD/MWh", "block_bought_mwh": "MWh", "block_sold_mwh": "MWh",
    "intervals_load_below_block": "count",
}
MONTH_COLUMNS = ["month"] + SUM_KEYS
WAIT_COLUMNS = ["what", "table", "entity", "variable", "ts_utc", "value", "unit"]
TERMS_READ = ("contract_price", "contract_share")
# the term contract_mw, typed as contract_power in MW (intake.TERMS): read when the terms hold it, as a fixed block
# (chain 906, session 22114). Without it the block's figures are empty and the answer says so.
BLOCK = "contract_power"


def _in_force(changes: List[Tuple[object, float]], ts) -> Optional[float]:
    """The value of the newest change on or before ts; None when every change is later. changes: sorted by time."""
    held = None
    for since, value in changes:
        if since <= ts:
            held = value
        else:
            break
    return held


def _hour(ts):
    return ts.replace(minute=0, second=0, microsecond=0)


def large_rows(intervals: List[Dict], prices: Dict[str, float], minutes: int,
               terms: Dict[str, List[Tuple[object, float]]], average: Dict[str, float],
               profile: Dict[Tuple[int, int], float], standard_utc: int) -> List[Dict]:
    """Each interval's figures. intervals: [{ts (a UTC time), minutes, energy_mwh}]; prices: {the start of a price
    interval as the table writes it: USD/MWh}; minutes: a price interval's length; terms: {contract_price or
    contract_share: [(the UTC time it holds from, value)], sorted}; average: {the start of an hour as the table writes
    it: kgCO2/MWh}; profile: {(month, local standard hour): kgCO2/MWh}; standard_utc: the profile's local standard
    offset in hours.

    The hub's price of an interval is meter.price_intervals': the plain mean of the price intervals inside it, only
    when every one is held. The contract: share s at the contract's price, the rest (1 - s) at the hub's price, by the
    terms in force at the interval's start. The fixed block, when terms holds contract_power: the block's energy
    (its MW for the interval's length) at the contract's price, and the load's energy above the block bought, or below
    it sold, at the hub's price in the same interval. The CO2: the interval's energy at the rate of the hour it starts
    in (average) and at the profile's rate for its month and local standard hour (marginal), in tonnes."""
    rows = price_intervals(intervals, prices, minutes)
    for r, iv in zip(rows, intervals):
        ts, energy = iv["ts"], iv["energy_mwh"]
        r["mw"] = energy * 60.0 / iv["minutes"]
        r["at_hub_usd"] = r.pop("cost_usd")
        price = _in_force(terms.get("contract_price", []), ts)
        share = _in_force(terms.get("contract_share", []), ts)
        on = price is not None and share is not None
        r["contract_usd_per_mwh"] = price if on else None
        r["contract_share_pct"] = share if on else None
        if on and r["hub_usd_per_mwh"] is not None:
            s = share / 100.0
            r["contracted_usd"] = s * energy * price
            r["rest_at_hub_usd"] = (1.0 - s) * r["at_hub_usd"]
            r["on_contract_usd"] = r["contracted_usd"] + r["rest_at_hub_usd"]
        else:
            r["contracted_usd"] = r["rest_at_hub_usd"] = r["on_contract_usd"] = None
        block = _in_force(terms.get(BLOCK, []), ts)
        held = block is not None and price is not None
        r["contract_mw"] = block if held else None
        r["block_mwh"] = block * iv["minutes"] / 60.0 if held else None
        r["on_block_usd"] = (r["block_mwh"] * price + (energy - r["block_mwh"]) * r["hub_usd_per_mwh"]
                             if held and r["hub_usd_per_mwh"] is not None else None)
        a = average.get(_hour(ts).strftime(ownfile.TS_FMT))
        local = ts + timedelta(hours=standard_utc)
        m = profile.get((local.month, local.hour))
        r["average_kg_per_mwh"], r["average_t"] = a, None if a is None else a * energy / 1000.0
        r["marginal_kg_per_mwh"], r["marginal_t"] = m, None if m is None else m * energy / 1000.0
    return rows


def _sums(rows: List[Dict]) -> Dict:
    compared = [r for r in rows if r["contracted_usd"] is not None]
    carbon = [r for r in rows if r["average_t"] is not None and r["marginal_t"] is not None]
    energy = sum(r["energy_mwh"] for r in compared)
    at_hub = sum(r["at_hub_usd"] for r in compared) if compared else None
    contracted = sum(r["contracted_usd"] for r in compared) if compared else None
    rest = sum(r["rest_at_hub_usd"] for r in compared) if compared else None
    total = contracted + rest if compared else None
    less = None if total is None else total - at_hub

    def per(v):
        return None if v is None or energy <= 0 else v / energy

    e_c = sum(r["energy_mwh"] for r in carbon)
    avg_t = sum(r["average_t"] for r in carbon) if carbon else None
    mar_t = sum(r["marginal_t"] for r in carbon) if carbon else None
    blocked = [r for r in rows if r["on_block_usd"] is not None]
    e_b = sum(r["energy_mwh"] for r in blocked)
    b_hub = sum(r["at_hub_usd"] for r in blocked) if blocked else None
    on_block = sum(r["on_block_usd"] for r in blocked) if blocked else None
    b_less = None if on_block is None else on_block - b_hub
    return {
        "intervals": len(rows), "energy_all_mwh": sum(r["energy_mwh"] for r in rows),
        "peak_mw": max(r["mw"] for r in rows) if rows else None,
        "priced": sum(1 for r in rows if r["hub_usd_per_mwh"] is not None),
        "on_terms": sum(1 for r in rows if r["contract_usd_per_mwh"] is not None),
        "compared": len(compared), "energy_mwh": energy, "at_hub_usd": at_hub, "load_usd_per_mwh": per(at_hub),
        "hub_mean_usd_per_mwh": (sum(r["hub_usd_per_mwh"] for r in compared) / len(compared)) if compared else None,
        "contracted_usd": contracted, "rest_at_hub_usd": rest, "on_contract_usd": total,
        "on_contract_usd_per_mwh": per(total), "contract_less_hub_usd": less,
        "contract_less_hub_usd_per_mwh": per(less),
        "intervals_contract_above_hub": sum(1 for r in compared if r["contract_usd_per_mwh"] > r["hub_usd_per_mwh"]),
        "carbon_intervals": len(carbon), "energy_carbon_mwh": e_c,
        "average_t": avg_t, "average_kg_per_mwh": None if not carbon or e_c <= 0 else avg_t * 1000.0 / e_c,
        "average_mean_kg_per_mwh": (sum(r["average_kg_per_mwh"] for r in carbon) / len(carbon)) if carbon else None,
        "marginal_t": mar_t, "marginal_kg_per_mwh": None if not carbon or e_c <= 0 else mar_t * 1000.0 / e_c,
        "marginal_mean_kg_per_mwh": (sum(r["marginal_kg_per_mwh"] for r in carbon) / len(carbon)) if carbon else None,
        "marginal_less_average_t": None if not carbon else mar_t - avg_t,
        "block_compared": len(blocked), "block_energy_mwh": e_b,
        "block_contract_mwh": sum(r["block_mwh"] for r in blocked), "block_at_hub_usd": b_hub,
        "on_block_usd": on_block, "on_block_usd_per_mwh": None if not blocked or e_b <= 0 else on_block / e_b,
        "block_less_hub_usd": b_less,
        "block_less_hub_usd_per_mwh": None if b_less is None or e_b <= 0 else b_less / e_b,
        "block_bought_mwh": sum(max(0.0, r["energy_mwh"] - r["block_mwh"]) for r in blocked),
        "block_sold_mwh": sum(max(0.0, r["block_mwh"] - r["energy_mwh"]) for r in blocked),
        "intervals_load_below_block": sum(1 for r in blocked if r["energy_mwh"] < r["block_mwh"]),
    }


def large_figures(rows: List[Dict]) -> Dict:
    """The sums by month and over every interval. rows: large_rows' rows, each with its month. Returns {months: [one
    row a month, oldest first], sums}. The money sums are over the compared intervals alone (a hub price and the terms
    in force), the CO2 sums over the intervals with both rates."""
    months = sorted({r["month"] for r in rows})
    return {"months": [dict(_sums([r for r in rows if r["month"] == m]), month=m) for m in months],
            "sums": _sums(rows)}


def marginal_profile(rows: List[Dict], standard_utc: int) -> Tuple[Dict[Tuple[int, int], float], int]:
    """{(month, local standard hour): the plain mean of the hours held}, and the count of hours read, from a marginal
    table's rows ({ts_utc as written, value}). The hour's local standard time is its UTC start plus standard_utc
    hours. A row with no number is passed over."""
    from datetime import datetime

    cells: Dict[Tuple[int, int], List[float]] = {}
    n = 0
    for r in rows:
        try:
            value = float(r["value"])
        except ValueError:
            continue
        if value != value:
            continue
        local = datetime.strptime(r["ts_utc"], ownfile.TS_FMT) + timedelta(hours=standard_utc)
        cells.setdefault((local.month, local.hour), []).append(value)
        n += 1
    return {k: sum(v) / len(v) for k, v in cells.items()}, n


def choose_waits(durations: List[Dict], status: List[Dict], dconf: dict, sconf: dict) -> List[Dict]:
    """The rows of the waits the answer states, as written: of the durations, every listed variable of the newest year
    that holds a median; of the status reports, every listed variable of the newest report. Rows: {table, entity,
    variable, ts_utc, value, unit}; a row with no number is passed over."""
    def numbered(rows, conf):
        out = []
        for r in rows:
            if r["entity"] != conf["entity"] or r["variable"] not in conf["variables"]:
                continue
            try:
                value = float(r["value"])
            except ValueError:
                continue
            if value == value:
                out.append(r)
        return out

    chosen = []
    d = numbered(durations, dconf)
    years = [r["ts_utc"] for r in d if r["variable"] == "median_months"]
    if years:
        year = max(years)
        chosen += [dict(r, what="durations") for r in d if r["ts_utc"] == year]
    s = numbered(status, sconf)
    if s:
        day = max(r["ts_utc"] for r in s)
        chosen += [dict(r, what="status") for r in s if r["ts_utc"] == day]
    order = {v: i for i, v in enumerate(dconf["variables"] + sconf["variables"])}
    return sorted(chosen, key=lambda r: (r["what"], order[r["variable"]]))


def run_large(ws: Workspace, label: str, hub: Optional[str] = None) -> dict:
    """A large load's own intervals on its own contract, beside the hub's price, the grid's two carbon rates and the
    waits to connect.

    Reads private_<label>_meter (typed with the state, --state TX) and private_<label>_terms (contract_price and
    contract_share), and the public copies of the place's five tables (PLACES and meter.INTERVAL). hub: another of the
    place's hubs than the ERW's main one. Returns {folder, answer, rows, months, sums, waits}. Sealed.
    """
    with sealed(ws.root):
        return _run_large(ws, label, hub)


def _num(v) -> str:
    return "" if v is None else repr(float(v))


def _numbers(df, table: str, what: str, unit: str) -> Dict[str, float]:
    """{ts_utc as written: value} of rows already filtered to one entity and variable. A row in another unit, or a time
    held twice, is refused; a row with no number is a time not held."""
    if len(df) and "unit" in df.columns:
        other = sorted(set(df["unit"]) - {unit})
        if other:
            raise PrivateRunRefused(f"public/{table}.csv holds {what} in {', '.join(other)}, where the run reads "
                                    f"{unit}. Nothing is converted.")
    out: Dict[str, float] = {}
    for r in df.to_dict("records"):
        try:
            value = float(r["value"])
        except ValueError:
            continue
        if value != value:
            continue
        if r["ts_utc"] in out:
            raise PrivateRunRefused(f"public/{table}.csv holds {what} more than once for {r['ts_utc']}. The run reads "
                                    "one value a time and chooses none.")
        out[r["ts_utc"]] = value
    return out


def _run_large(ws: Workspace, label: str, hub: Optional[str]) -> dict:
    meter_table, terms_table = f"private_{label}_meter", f"private_{label}_terms"
    meter = _private(ws, meter_table)
    terms = _private(ws, terms_table)
    variables = sorted(set(meter["variable"]))
    if variables not in (["energy_use"], ["load"]) or "freq" not in meter.columns:
        raise PrivateRunRefused(f"private/{meter_table}.csv is not a meter table typed by erw.private (kind meter).")
    hours = STEP_HOURS.get(meter["freq"].iloc[0])
    if hours is None or meter["freq"].nunique() != 1:
        raise PrivateRunRefused(f"the load's intervals are {sorted(set(meter['freq']))}: one of PT15M, PT30M, PT1H.")
    geos = sorted(set(meter["geo"])) if "geo" in meter.columns else []
    if len(geos) != 1 or not geos[0]:
        raise PrivateRunRefused(f"the meter of {meter_table} names no state, so no grid can be set beside it. Type it "
                                f"again with the state: python -m erw.private add FILE --label {label} --kind meter "
                                "--tz ZONE --state TX --replace")
    geo = geos[0]
    term_geos = sorted(g for g in set(terms["geo"]) if isinstance(g, str) and g) if "geo" in terms.columns else []
    if term_geos and term_geos != [geo]:
        raise PrivateRunRefused(f"the terms of {terms_table} are typed for {', '.join(term_geos)} and the meter for "
                                f"{geo}: one place a run. Type the terms again with the meter's state (--replace).")
    conf, place = INTERVAL.get(geo), PLACES.get(geo)
    if conf is None or place is None:
        raise PrivateRunRefused(f"the ERW holds no interval price, carbon rate and wait tables under a public license "
                                f"for {geo} (14 December 2026), so there is nothing to set beside the load. No figure "
                                "is borrowed from another place.")
    entity = hub or conf["entity"]
    if entity not in conf["entities"]:
        raise PrivateRunRefused(f"hub is one of {', '.join(conf['entities'])}; got {hub!r}.")

    changes: Dict[str, List[Tuple[object, float]]] = {}
    for v in TERMS_READ:
        g = terms[terms["variable"] == v].sort_values("ts_utc")
        changes[v] = [(t, float(x)) for t, x in zip(g["ts_utc"], g["value"])]
    lacking = [v for v in TERMS_READ if not changes[v]]
    if lacking:
        raise PrivateRunRefused(f"the terms of {terms_table} hold no {' and no '.join(lacking)}. Write each in the "
                                "terms file (contract_price in USD/MWh, contract_share in pct, each with the date it "
                                "holds from): no term is assumed.")
    g = terms[terms["variable"] == BLOCK].sort_values("ts_utc")
    changes[BLOCK] = [(t, float(x)) for t, x in zip(g["ts_utc"], g["value"])]
    limits = {"contract_price": LOAD_FIELDS[1], "contract_share": LOAD_FIELDS[2], BLOCK: LOAD_FIELDS[0]}
    for v in TERMS_READ + (BLOCK,):
        _f, low, high, _s, unit = limits[v]
        for since, x in changes[v]:
            if x != x or x < low or x > high:
                raise PrivateRunRefused(f"{v} from {since:%Y-%m-%d} is {x:g} {unit}, outside what the run takes "
                                        f"({low:g} to {high:g}).")

    meter = meter.sort_values("ts_utc").reset_index(drop=True)
    step = int(round(hours * 60))
    first, last = meter["ts_utc"].iloc[0], meter["ts_utc"].iloc[-1]
    since = f"{first:%Y-%m-%d}"

    def copy(table, read, how):
        try:
            return read()
        except PrivateWorkspaceRefused as exc:
            raise PrivateRunRefused(f"{exc} The large-load run reads it beside the load. Copy it first: {how}")

    last_price = last + timedelta(minutes=step - conf["minutes"])
    public, price_facts = copy(conf["table"], lambda: read_public_rows(
        ws, conf["table"], entity, conf["variable"], first.strftime(ownfile.TS_FMT),
        last_price.strftime(ownfile.TS_FMT)), f"python -m erw.private pull {conf['table']} --start {since}")
    prices = _numbers(public, conf["table"], f"{conf['variable']} of {entity}", conf["unit"])
    if not prices:
        raise PrivateRunRefused(f"public/{conf['table']}.csv holds no price of {entity} from {first:%Y-%m-%d %H:%M} to "
                                f"{last_price:%Y-%m-%d %H:%M} UTC, the load's span. Copy those days: python -m "
                                f"erw.private pull {conf['table']} --start {since}")
    ac, mc, dc, sc = place["average"], place["marginal"], place["durations"], place["status"]
    avg_rows, avg_facts = copy(ac["table"], lambda: read_public_rows(
        ws, ac["table"], ac["entity"], ac["variable"], _hour(first).strftime(ownfile.TS_FMT),
        _hour(last + timedelta(minutes=step - 1)).strftime(ownfile.TS_FMT)),
        f"python -m erw.private pull {ac['table']} --start {since}")
    average = _numbers(avg_rows, ac["table"], f"{ac['variable']} of {ac['entity']}", ac["unit"])
    mar_rows, mar_facts = copy(mc["table"], lambda: read_public_rows(
        ws, mc["table"], mc["entity"], mc["variable"], "0", "9999"), f"python -m erw.private pull {mc['table']}")
    _numbers(mar_rows, mc["table"], f"{mc['variable']} of {mc['entity']}", mc["unit"])   # the unit, and no hour twice
    profile, mar_hours = marginal_profile(mar_rows.to_dict("records"), mc["standard_utc"])
    if len(profile) != CELLS:
        raise PrivateRunRefused(f"public/{mc['table']}.csv holds {len(profile)} of the {CELLS} months and local "
                                f"standard hours of {mc['entity']}; the run uses the profile only whole. Copy the "
                                f"whole table: python -m erw.private pull {mc['table']}")
    dur_df, dur_facts = copy(dc["table"], lambda: read_public(ws, dc["table"]),
                             f"python -m erw.private pull {dc['table']}")
    st_df, st_facts = copy(sc["table"], lambda: read_public(ws, sc["table"]),
                           f"python -m erw.private pull {sc['table']}")
    dur_rows = [r for r in dur_df.to_dict("records") if r["entity"] == dc["entity"] and r["variable"] in dc["variables"]]
    st_rows = [r for r in st_df.to_dict("records") if r["entity"] == sc["entity"] and r["variable"] in sc["variables"]]
    waits = choose_waits(dur_rows, st_rows, dc, sc)
    if not any(w["what"] == "durations" for w in waits):
        raise PrivateRunRefused(f"public/{dc['table']}.csv holds no median_months of {dc['entity']}. Copy the whole "
                                f"table again: python -m erw.private pull {dc['table']}")
    if not any(w["what"] == "status" for w in waits):
        raise PrivateRunRefused(f"public/{sc['table']}.csv holds no figure of {sc['entity']}. Copy the whole table "
                                f"again: python -m erw.private pull {sc['table']}")

    energy = meter["value"] if variables == ["energy_use"] else meter["value"] * hours
    intervals = [{"ts": t, "minutes": step, "energy_mwh": float(e)} for t, e in zip(meter["ts_utc"], energy)]
    rows = large_rows(intervals, prices, conf["minutes"], changes, average, profile, mc["standard_utc"])
    for r, t in zip(rows, meter["ts_utc"]):
        local = t.tz_convert(conf["tz"])
        r["local_start"], r["month"] = local.isoformat(), f"{local:%Y-%m}"
    f = large_figures(rows)
    months, sums = f["months"], f["sums"]
    if sums["compared"] == 0:
        raise PrivateRunRefused(
            f"none of the load's {len(rows)} intervals has both every {conf['minutes']}-minute price of {entity} "
            f"inside it ({sums['priced']} priced) and the contract's terms in force at its start ({sums['on_terms']} "
            f"on the terms). The terms hold from {min(c[0][0] for c in changes.values()):%Y-%m-%d}; if the copy is "
            f"short, copy the load's days: python -m erw.private pull {conf['table']} --start {since}")
    if sums["carbon_intervals"] == 0:
        raise PrivateRunRefused(f"none of the load's {len(rows)} intervals has the grid's average rate in "
                                f"public/{ac['table']}.csv ({len(average)} hours held in the load's span). Copy the "
                                f"load's days: python -m erw.private pull {ac['table']} --start {since}")
    not_compared = [m for m in months if m["compared"] < m["intervals"]]
    no_carbon = [m for m in months if m["carbon_intervals"] < m["intervals"]]
    facts = [price_facts, avg_facts, mar_facts, dur_facts, st_facts]

    folder = ws.new_run(f"large_{label}")
    made = now_utc()
    _write_csv(folder / "large_intervals.csv", INTERVAL_COLUMNS,
               [dict({k: _num(r[k]) for k in INTERVAL_COLUMNS[3:]}, ts_utc=r["ts_utc"], local_start=r["local_start"],
                     month=r["month"]) for r in rows])
    _write_csv(folder / "large_months.csv", MONTH_COLUMNS,
               [dict({k: (m[k] if k in COUNT_KEYS else _num(m[k])) for k in SUM_KEYS}, month=m["month"])
                for m in months])
    _write_csv(folder / "large_figures.csv", ["key", "value", "unit"],
               [{"key": k, "value": _num(sums[k]), "unit": SUM_UNITS[k]} for k in SUM_KEYS])
    _write_csv(folder / "large_waits.csv", WAIT_COLUMNS, [dict(w, table=dc["table"] if w["what"] == "durations"
                                                               else sc["table"]) for w in waits])
    for df, table, name in ((meter, meter_table, "inputs_private_meter.csv"),
                            (terms, terms_table, "inputs_private_terms.csv")):
        own = df.copy()
        own["ts_utc"] = own["ts_utc"].dt.strftime(ownfile.TS_FMT)
        own["value"] = own["value"].map(repr)
        own.to_csv(folder / name, index=False, lineterminator="\n")
    public_rows = [dict(r, role="wholesale_interval", table=conf["table"], license="public")
                   for r in public.to_dict("records")]
    public_rows += [dict(r, role="carbon_average", table=ac["table"], license="public")
                    for r in avg_rows.to_dict("records")]
    public_rows += [dict(r, role="carbon_marginal", table=mc["table"], license="public")
                    for r in mar_rows.to_dict("records")]
    public_rows += [dict(r, role="wait_durations", table=dc["table"], license="public") for r in dur_rows]
    public_rows += [dict(r, role="wait_status", table=sc["table"], license="public") for r in st_rows]
    _write_csv(folder / "inputs_public.csv", PUBLIC_COLUMNS, public_rows)
    made_up = _made_up_lines(ws, [meter_table, terms_table], facts)
    manifest = {
        "run": "large", "made": made, "label": label, "geo": geo, "license": LICENSE,
        "private_tables": [meter_table, terms_table], "made_up": bool(made_up),
        "wholesale": {"table": conf["table"], "entity": entity, "variable": conf["variable"],
                      "minutes": conf["minutes"], "tz": conf["tz"], "what": conf["what"]},
        "average": {k: ac[k] for k in ("table", "entity", "variable", "unit", "what")},
        "marginal": {k: mc[k] for k in ("table", "entity", "variable", "unit", "standard_utc", "what")},
        "durations": {k: dc[k] for k in ("table", "entity", "variables", "what")},
        "status": {k: sc[k] for k in ("table", "entity", "variables", "what")},
        "terms_read": list(TERMS_READ), "block_term": BLOCK,
        "meter_minutes": step, "months": [m["month"] for m in months],
        "tables": facts,
        "method": "docs/methods/private_data.md, section 5, \"The large-load run\"",
        "sealed": True,
    }
    with open(folder / "run.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, indent=1)
        fh.write("\n")
    _text(folder / "replicate.py", [LARGE_PY.strip("\n")])
    _text(folder / "replicate.do", [LARGE_DO.strip("\n").replace("@STANDARD_UTC@", str(int(mc["standard_utc"])))
                                    .replace("@PRICE_MINUTES@", str(int(conf["minutes"])))])

    def mwh(v) -> str:
        return "" if v is None else f"{v:,.4f}"

    def tco2(v) -> str:
        return "" if v is None else f"{v:,.3f}"

    def said(changes_of):
        return "; ".join(f"{x:g} from {t:%Y-%m-%d}" for t, x in changes_of)

    by = {(w["what"], w["variable"]): w for w in waits}

    def wait(what, variable, fmt="{:,.1f}"):
        w = by.get((what, variable))
        return "not held" if w is None else fmt.format(float(w["value"]))

    year = next(w["ts_utc"][:4] for w in waits if w["what"] == "durations")
    day = next(w["ts_utc"][:10] for w in waits if w["what"] == "status")
    unread = sorted(set(terms["variable"]) - set(TERMS_READ) - {BLOCK})
    lines = [
        "ERW private run: a large load's own intervals on its own contract, beside the hub's price, the grid's two "
        "carbon rates and the waits to connect",
        PRIVATE_LINE, *made_up,
        f"Made {made}. Label {label}; place {geo}.",
        "",
        "The numbers, and where each came from",
        f"- Load: {len(rows)} intervals of {step} minutes, {first:%Y-%m-%d %H:%M} to {last:%Y-%m-%d %H:%M} UTC "
        f"(private/{meter_table}.csv), {mwh(sums['energy_all_mwh'])} MWh; its highest interval "
        f"{_money(sums['peak_mw'], 3)} MW.",
        f"- Contract (private/{terms_table}.csv): contract_price USD/MWh {said(changes['contract_price'])}; "
        f"contract_share percent of the energy {said(changes['contract_share'])}"
        + (f"; contract_mw MW {said(changes[BLOCK])}" if changes[BLOCK] else "")
        + ". Each interval takes the terms in force at its start.",
    ]
    if unread:
        lines.append(f"- Not read from the terms: {', '.join(unread)}. The load's own intervals give its size.")
    lines += [
        f"- Market: {conf['what']} ({conf['table']}, {entity}).",
        f"- Average CO2 rate: {ac['what']} ({ac['table']}, {ac['entity']}).",
        f"- Marginal CO2 rate: {mc['what']} ({mc['table']}, {mc['entity']}); {mar_hours:,} hours read, {CELLS} of "
        f"{CELLS} months and hours held.",
        f"- Compared: {sums['compared']} of {sums['intervals']} intervals ({sums['priced']} with every hub price "
        f"inside, {sums['on_terms']} on the contract's terms).",
    ]
    if not_compared:
        lines.append("- Not compared, counted and left out of the money sums below: "
                     + "; ".join(f"{m['intervals'] - m['compared']} in {m['month']}" for m in not_compared)
                     + ". Nothing is estimated in their place.")
    lines.append(f"- With both carbon rates: {sums['carbon_intervals']} of {sums['intervals']} intervals.")
    if no_carbon:
        lines.append("- Without the hour's average rate, counted and left out of the CO2 sums below: "
                     + "; ".join(f"{m['intervals'] - m['carbon_intervals']} in {m['month']}" for m in no_carbon)
                     + ".")
    lines += [
        "",
        "The contract over the compared intervals",
        f"- Energy: {mwh(sums['energy_mwh'])} MWh.",
        f"- At the hub's price, interval by interval: USD {_money(sums['at_hub_usd'])}, USD "
        f"{_money(sums['load_usd_per_mwh'])} per MWh (the load's own energy-weighted price). The hub's plain mean "
        f"over the same intervals: USD {_money(sums['hub_mean_usd_per_mwh'])} per MWh.",
        f"- On the contract: the contract's share at its price USD {_money(sums['contracted_usd'])}; the rest at the "
        f"hub's price USD {_money(sums['rest_at_hub_usd'])}; together USD {_money(sums['on_contract_usd'])}, USD "
        f"{_money(sums['on_contract_usd_per_mwh'])} per MWh.",
        f"- The contract less the hub: USD {_money(sums['contract_less_hub_usd'])} (USD "
        f"{_money(sums['contract_less_hub_usd_per_mwh'])} per MWh).",
        f"- The contract's price was above the hub's price in {sums['intervals_contract_above_hub']} of the "
        f"{sums['compared']} intervals.",
        "",
    ]
    if sums["block_compared"]:
        lines += [
            "The contract as a fixed block, over the intervals with the block, its price and the hub's price",
            f"- {sums['block_compared']} of {sums['intervals']} intervals. The load's energy "
            f"{mwh(sums['block_energy_mwh'])} MWh; the block's {mwh(sums['block_contract_mwh'])} MWh (contract_mw "
            "for each interval's length).",
            "- On the block: the block's energy at the contract's price, and the load's energy above the block "
            "bought, or below it sold, at the hub's price in the same interval: USD "
            f"{_money(sums['on_block_usd'])}, USD {_money(sums['on_block_usd_per_mwh'])} per MWh of the load.",
            f"- The block less the hub: USD {_money(sums['block_less_hub_usd'])} (USD "
            f"{_money(sums['block_less_hub_usd_per_mwh'])} per MWh).",
            f"- Bought at the hub above the block: {mwh(sums['block_bought_mwh'])} MWh; sold at the hub below it: "
            f"{mwh(sums['block_sold_mwh'])} MWh, in {sums['intervals_load_below_block']} of the "
            f"{sums['block_compared']} intervals.",
            "",
        ]
    else:
        lines += ["- The terms hold no contract_mw in force with a price, so the contract is not figured as a fixed "
                  "block.", ""]
    lines += [
        "CO2 over the intervals with both rates",
        f"- Energy: {mwh(sums['energy_carbon_mwh'])} MWh.",
        f"- At the hour's average rate: {tco2(sums['average_t'])} t CO2, {_money(sums['average_kg_per_mwh'], 1)} kg "
        f"per MWh (the load's own energy-weighted rate; the plain mean over the same intervals "
        f"{_money(sums['average_mean_kg_per_mwh'], 1)}).",
        f"- At the marginal rate: {tco2(sums['marginal_t'])} t CO2, {_money(sums['marginal_kg_per_mwh'], 1)} kg per "
        f"MWh (the plain mean over the same intervals {_money(sums['marginal_mean_kg_per_mwh'], 1)}).",
        f"- The marginal less the average: {tco2(sums['marginal_less_average_t'])} t CO2.",
        "",
        "The wait to connect on the same grid (public rows as written, not the reader's)",
        f"- {dc['what']}. For those that began operating in {year}: median {wait('durations', 'median_months')} months "
        f"(25th percentile {wait('durations', 'p25_months')}, 75th {wait('durations', 'p75_months')}), "
        f"{wait('durations', 'projects', '{:,.0f}')} projects; over the five years to {year}: median "
        f"{wait('durations', 'median_months_5y')} months, {wait('durations', 'projects_5y', '{:,.0f}')} projects. "
        "These are generation and storage projects that asked to connect, not a load.",
    ]
    status_said = [f"{v} {wait('status', v, '{:,.0f}')} {by[('status', v)].get('unit', '')}".rstrip()
                   for v in sc["variables"] if ("status", v) in by]
    lines += [
        f"- {sc['what']}, the report of {day}: " + "; ".join(status_said) + ". These are the whole system's totals, "
        "not a wait.",
        "- No public table holds a large load's measured wait in Texas: ERCOT's reports name no request, so none can be "
        "followed from report to report (docs/methods/datacenter_cost.md, \"How long a large load waits\").",
        "",
        f"By month, on the grid's clock ({conf['tz']})",
        "month | intervals | compared | MWh compared | at the hub USD | on the contract USD | contract less hub USD | "
        "on the block USD | block less hub USD | t CO2 average | t CO2 marginal",
    ]
    for m in months:
        lines.append(f"{m['month']} | {m['intervals']} | {m['compared']} | {mwh(m['energy_mwh'])} | "
                     f"{_money(m['at_hub_usd'])} | {_money(m['on_contract_usd'])} | "
                     f"{_money(m['contract_less_hub_usd'])} | {_money(m['on_block_usd'])} | "
                     f"{_money(m['block_less_hub_usd'])} | {tco2(m['average_t'])} | {tco2(m['marginal_t'])}")
    lines += [
        "",
        "What the figures are not",
        "- They are the wholesale energy at a hub and nothing else: no delivery, no ancillary service or uplift "
        "charges, no capacity charge, no retailer's margin, no taxes. They are not a bill.",
        "- They are the Datacenters page's contract arithmetic taken interval by interval: a share of each interval's "
        "energy at the typed price, the rest at the hub's price in the same interval. A real contract has a shape, a "
        "settlement point, collateral and a term that are not here.",
        "- The fixed block is a volume at the contract's price settled against the hub: the same as the load bought "
        "at the hub's price plus the block's difference between the contract's price and the hub's. A block's shape "
        "by hour, its delivery point and a cap on the energy sold back are not here.",
        "- The price is a trading hub's, not a load zone's and not the load's own point on the grid.",
        "- The average rate is the grid's mix in the hour, not the energy the load bought. The marginal rate is 2023's "
        "fossil fleet, a short-run rate, by month and hour of the day rather than hour by hour; AVERT models fossil "
        "units only, so an hour with curtailed solar or wind on the margin still gets a fossil rate. The two can run "
        "in opposite directions (docs/methods/avert_marginal.md).",
        "- The waits are the public record's for the grid, not this load's.",
        "- They are intervals that have passed. They say nothing of the months to come, and a difference between two "
        "figures is a difference, not a gain or a loss the reader would have had.",
        "",
        "Sources",
        f"- private/{meter_table}.csv and private/{terms_table}.csv: the reader's own rows. License: private.",
    ]
    for fa in facts:
        lines.append(f"- public/{fa['table']}.csv. License: {fa['license']} Version: {fa['version']} Cite: {fa['cite']}")
    lines += [
        "",
        "To reproduce: python replicate.py (or, in Stata, do replicate.do) in this folder. Both read only the CSV "
        "files beside them.",
        SEALED_LINE,
    ]
    answer = _text(folder / "answer.txt", lines)
    ws.log("run", meter_table, "series", len(rows),
           "a large load's intervals on its contract, beside the hub's price, two carbon rates and the waits")
    return {"folder": str(folder), "answer": answer, "rows": rows, "months": months, "sums": sums, "waits": waits}


# ------------------------------------------------------------------------------------- the replication files

LARGE_PY = r'''
#!/usr/bin/env python3
"""ERW private run, a large load's own intervals on its own contract beside the hub's price, the grid's two carbon
rates and the waits to connect: the replication.

PRIVATE. The files beside this one hold the reader's own figures. License: private.

It reads the files beside it (inputs_private_meter.csv, inputs_private_terms.csv, inputs_public.csv,
large_intervals.csv, large_months.csv, large_figures.csv, large_waits.csv, run.json). It makes every interval's figures
again from the private and the public rows: the hub's price, the terms in force at the interval's start, the hour's
average rate and the marginal profile by month and local standard hour. It sums again by month and over all, chooses
the waits' rows again, and compares each figure with the one the run wrote. The month of an interval on the grid's
clock is read from large_intervals.csv (local_start), and checked to be the same moment as the interval's UTC start.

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
COUNTS = ["intervals", "priced", "on_terms", "compared", "intervals_contract_above_hub", "carbon_intervals",
          "block_compared", "intervals_load_below_block"]
FIGURES = ["energy_all_mwh", "peak_mw", "energy_mwh", "at_hub_usd", "load_usd_per_mwh", "hub_mean_usd_per_mwh",
           "contracted_usd", "rest_at_hub_usd", "on_contract_usd", "on_contract_usd_per_mwh", "contract_less_hub_usd",
           "contract_less_hub_usd_per_mwh", "energy_carbon_mwh", "average_t", "average_kg_per_mwh",
           "average_mean_kg_per_mwh", "marginal_t", "marginal_kg_per_mwh", "marginal_mean_kg_per_mwh",
           "marginal_less_average_t", "block_energy_mwh", "block_contract_mwh", "block_at_hub_usd", "on_block_usd",
           "on_block_usd_per_mwh", "block_less_hub_usd", "block_less_hub_usd_per_mwh", "block_bought_mwh",
           "block_sold_mwh"]
EACH = ["energy_mwh", "mw", "hub_usd_per_mwh", "at_hub_usd", "contract_usd_per_mwh", "contract_share_pct",
        "contracted_usd", "rest_at_hub_usd", "on_contract_usd", "average_kg_per_mwh", "average_t",
        "marginal_kg_per_mwh", "marginal_t", "contract_mw", "block_mwh", "on_block_usd"]


def rows_of(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def close(got, said):
    if got is None or said is None:
        return got is None and said is None
    return abs(got - said) <= TOLERANCE * max(1.0, abs(said))


def number(text):
    return None if text == "" else float(text)


def held(text):
    """A public value as a number, or None when the row holds none."""
    try:
        v = float(text)
    except ValueError:
        return None
    return None if v != v else v


def in_force(changes, t):
    value = None
    for since, v in changes:
        if since <= t:
            value = v
        else:
            break
    return value


def sums(rows):
    compared = [r for r in rows if r["contracted_usd"] is not None]
    carbon = [r for r in rows if r["average_t"] is not None and r["marginal_t"] is not None]
    energy = sum(r["energy_mwh"] for r in compared)
    at_hub = sum(r["at_hub_usd"] for r in compared) if compared else None
    contracted = sum(r["contracted_usd"] for r in compared) if compared else None
    rest = sum(r["rest_at_hub_usd"] for r in compared) if compared else None
    total = contracted + rest if compared else None
    less = None if total is None else total - at_hub

    def per(v):
        return None if v is None or energy <= 0 else v / energy

    e_c = sum(r["energy_mwh"] for r in carbon)
    avg_t = sum(r["average_t"] for r in carbon) if carbon else None
    mar_t = sum(r["marginal_t"] for r in carbon) if carbon else None
    blocked = [r for r in rows if r["on_block_usd"] is not None]
    e_b = sum(r["energy_mwh"] for r in blocked)
    b_hub = sum(r["at_hub_usd"] for r in blocked) if blocked else None
    on_block = sum(r["on_block_usd"] for r in blocked) if blocked else None
    b_less = None if on_block is None else on_block - b_hub
    return {
        "intervals": float(len(rows)), "energy_all_mwh": sum(r["energy_mwh"] for r in rows),
        "peak_mw": max(r["mw"] for r in rows) if rows else None,
        "priced": float(sum(1 for r in rows if r["hub_usd_per_mwh"] is not None)),
        "on_terms": float(sum(1 for r in rows if r["contract_usd_per_mwh"] is not None)),
        "compared": float(len(compared)), "energy_mwh": energy, "at_hub_usd": at_hub, "load_usd_per_mwh": per(at_hub),
        "hub_mean_usd_per_mwh": (sum(r["hub_usd_per_mwh"] for r in compared) / len(compared)) if compared else None,
        "contracted_usd": contracted, "rest_at_hub_usd": rest, "on_contract_usd": total,
        "on_contract_usd_per_mwh": per(total), "contract_less_hub_usd": less,
        "contract_less_hub_usd_per_mwh": per(less),
        "intervals_contract_above_hub": float(sum(1 for r in compared
                                                  if r["contract_usd_per_mwh"] > r["hub_usd_per_mwh"])),
        "carbon_intervals": float(len(carbon)), "energy_carbon_mwh": e_c,
        "average_t": avg_t, "average_kg_per_mwh": None if not carbon or e_c <= 0 else avg_t * 1000.0 / e_c,
        "average_mean_kg_per_mwh": (sum(r["average_kg_per_mwh"] for r in carbon) / len(carbon)) if carbon else None,
        "marginal_t": mar_t, "marginal_kg_per_mwh": None if not carbon or e_c <= 0 else mar_t * 1000.0 / e_c,
        "marginal_mean_kg_per_mwh": (sum(r["marginal_kg_per_mwh"] for r in carbon) / len(carbon)) if carbon else None,
        "marginal_less_average_t": None if not carbon else mar_t - avg_t,
        "block_compared": float(len(blocked)), "block_energy_mwh": e_b,
        "block_contract_mwh": sum(r["block_mwh"] for r in blocked), "block_at_hub_usd": b_hub,
        "on_block_usd": on_block, "on_block_usd_per_mwh": None if not blocked or e_b <= 0 else on_block / e_b,
        "block_less_hub_usd": b_less,
        "block_less_hub_usd_per_mwh": None if b_less is None or e_b <= 0 else b_less / e_b,
        "block_bought_mwh": sum(max(0.0, r["energy_mwh"] - r["block_mwh"]) for r in blocked),
        "block_sold_mwh": sum(max(0.0, r["block_mwh"] - r["energy_mwh"]) for r in blocked),
        "intervals_load_below_block": float(sum(1 for r in blocked if r["energy_mwh"] < r["block_mwh"])),
    }


def main():
    try:
        with open(os.path.join(HERE, "run.json"), encoding="utf-8") as f:
            run = json.load(f)
        meter = rows_of("inputs_private_meter.csv")
        terms = rows_of("inputs_private_terms.csv")
        public = rows_of("inputs_public.csv")
        shown = {r["ts_utc"]: r for r in rows_of("large_intervals.csv")}
        shown_months = {r["month"]: r for r in rows_of("large_months.csv")}
        shown_sums = {r["key"]: number(r["value"]) for r in rows_of("large_figures.csv")}
        shown_waits = rows_of("large_waits.csv")
        minutes = int(run["wholesale"]["minutes"])
        standard = int(run["marginal"]["standard_utc"])
        step = STEP[meter[0]["freq"]]
        prices, average, cells = {}, {}, {}
        for r in public:
            v = held(r["value"])
            if v is None:
                continue
            if r["role"] == "wholesale_interval":
                prices[r["ts_utc"]] = v
            elif r["role"] == "carbon_average":
                average[r["ts_utc"]] = v
            elif r["role"] == "carbon_marginal":
                local = datetime.strptime(r["ts_utc"], TS) + timedelta(hours=standard)
                cells.setdefault((local.month, local.hour), []).append(v)
        profile = {k: sum(v) / len(v) for k, v in cells.items()}
        changes = {}
        for name in run["terms_read"] + [run["block_term"]]:
            changes[name] = sorted((datetime.strptime(r["ts_utc"], TS), float(r["value"]))
                                   for r in terms if r["variable"] == name)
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
        hub = sum(got) / len(got) if whole else None
        at_hub = None if hub is None else hub * energy
        price = in_force(changes.get("contract_price", []), start)
        share = in_force(changes.get("contract_share", []), start)
        on = price is not None and share is not None
        contracted = rest = total = None
        if on and hub is not None:
            contracted = share / 100.0 * energy * price
            rest = (1.0 - share / 100.0) * at_hub
            total = contracted + rest
        a = average.get(start.replace(minute=0, second=0).strftime(TS))
        local_std = start + timedelta(hours=standard)
        m = profile.get((local_std.month, local_std.hour))
        mine = {"energy_mwh": energy, "mw": energy * 60.0 / step, "hub_usd_per_mwh": hub, "at_hub_usd": at_hub,
                "contract_usd_per_mwh": price if on else None, "contract_share_pct": share if on else None,
                "contracted_usd": contracted, "rest_at_hub_usd": rest, "on_contract_usd": total,
                "average_kg_per_mwh": a, "average_t": None if a is None else a * energy / 1000.0,
                "marginal_kg_per_mwh": m, "marginal_t": None if m is None else m * energy / 1000.0}
        # the fixed block: its MW for the interval's length at the contract's price, the rest at the hub's price
        block = in_force(changes.get(run["block_term"], []), start)
        held_b = block is not None and price is not None
        mine["contract_mw"] = block if held_b else None
        mine["block_mwh"] = block * step / 60.0 if held_b else None
        mine["on_block_usd"] = (mine["block_mwh"] * price + (energy - mine["block_mwh"]) * hub
                                if held_b and hub is not None else None)
        said = shown.get(r["ts_utc"])
        if said is None:
            print("%s is not in large_intervals.csv" % r["ts_utc"])
            return 1
        for name in EACH:
            checked += 1
            if not close(mine[name], number(said[name])):
                bad += 1
                print("%s | %s | %r | %r | NO" % (r["ts_utc"], name, mine[name], said[name]))
        local = datetime.fromisoformat(said["local_start"])
        checked += 1
        if not (local.astimezone(timezone.utc).replace(tzinfo=None) == start
                and said["month"] == said["local_start"][:7]):
            bad += 1
            print("%s | local_start and month | NO" % r["ts_utc"])
        rows.append(dict(mine, month=said["month"]))
    if len(shown) != len(meter):
        print("large_intervals.csv holds %d intervals, the meter %d" % (len(shown), len(meter)))
        return 1
    print("%d interval figures made again (%d figures an interval, and the local start): %d outside the tolerance"
          % (checked, len(EACH), bad))
    months = sorted({r["month"] for r in rows})
    if months != sorted(shown_months):
        print("the months of the intervals are not the months of large_months.csv")
        return 1
    print("where | figure | replication | the run | inside the tolerance")
    for where, mine, theirs in ([(mo, sums([r for r in rows if r["month"] == mo]),
                                  {k: number(shown_months[mo][k]) for k in COUNTS + FIGURES}) for mo in months]
                                + [("all intervals", sums(rows), shown_sums)]):
        for k in COUNTS + FIGURES:
            checked += 1
            ok = close(mine[k], theirs[k])
            bad += not ok
            print("%s | %s | %s | %s | %s" % (where, k, "" if mine[k] is None else "%.6f" % mine[k],
                                              "" if theirs[k] is None else "%.6f" % theirs[k], "yes" if ok else "NO"))
    # the waits: of the durations, every listed variable of the newest year that holds a median; of the status
    # reports, every listed variable of the newest report
    chosen = []
    for what, role, conf in (("durations", "wait_durations", run["durations"]),
                             ("status", "wait_status", run["status"])):
        mine = [r for r in public if r["role"] == role and r["entity"] == conf["entity"]
                and r["variable"] in conf["variables"] and held(r["value"]) is not None]
        pick = [r["ts_utc"] for r in mine if what == "status" or r["variable"] == "median_months"]
        if pick:
            when = max(pick)
            chosen += [(what, r["variable"], r["ts_utc"], float(r["value"])) for r in mine if r["ts_utc"] == when]
    theirs = [(r["what"], r["variable"], r["ts_utc"], float(r["value"])) for r in shown_waits]
    checked += 1
    same = sorted(chosen) == sorted(theirs)
    bad += not same
    print("the waits' rows chosen again: %d, as the run wrote them: %s" % (len(chosen), "yes" if same else "NO"))
    print("%d of %d figures inside the tolerance" % (checked - bad, checked))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
'''

LARGE_DO = r'''
* ERW private run, a large load's own intervals on its own contract beside the hub's price and the grid's two carbon
* rates: the replication in Stata.
* PRIVATE. The files beside this one hold the reader's own figures. License: private.
*
* Not run: Stata is not on the machine that wrote this file (chain 906, 14 December 2026). Its Python mirror,
* replicate.py in this folder, is run by the package's tests and prints N of N figures inside the tolerance; it also
* chooses the waits' rows again, which this file does not.
*
* It reads inputs_private_meter.csv, inputs_private_terms.csv, inputs_public.csv, large_intervals.csv and
* large_months.csv beside it, and nothing else. Run it from this folder:  do replicate.do
* Method: docs/methods/private_data.md, section 5, in the ERW repository.

clear all
version 16
* the marginal profile's local standard offset in hours, and the length of a price interval in minutes (run.json)
local standard = @STANDARD_UTC@
local minutes = @PRICE_MINUTES@

* the load: the start of each interval as a Stata time, and its energy in MWh
import delimited using "inputs_private_meter.csv", clear varnames(1) stringcols(_all)
local freq = freq[1]
local step = cond("`freq'" == "PT15M", 15, cond("`freq'" == "PT30M", 30, 60))
local kind = variable[1]
destring value, replace
gen double start = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
gen double my_energy = cond("`kind'" == "energy_use", value, value * `step' / 60)
keep ts_utc start my_energy
tempfile work
save `work'

* the hub's prices put on the interval each lies in. An interval is priced only when every price inside it is held;
* its price is their plain mean.
import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
keep if role == "wholesale_interval"
destring value, replace
drop if missing(value)
gen double t = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
gen double start = floor(t / (`step' * 60000)) * (`step' * 60000)
collapse (mean) my_hub = value (count) held = value, by(start)
keep if held == `step' / `minutes'
keep start my_hub
merge 1:1 start using `work', keep(using match) nogenerate
save `work', replace

* the contract's terms in force at each interval's start: the newest row of each term on or before it
foreach term in contract_price contract_share contract_power {
    import delimited using "inputs_private_terms.csv", clear varnames(1) stringcols(_all)
    keep if variable == "`term'"
    destring value, replace
    gen double start = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
    keep start value
    rename value my_`term'
    gen byte is_term = 1
    append using `work'
    replace is_term = 0 if missing(is_term)
    gsort start -is_term
    replace my_`term' = my_`term'[_n-1] if missing(my_`term') & _n > 1
    keep if is_term == 0
    drop is_term
    save `work', replace
}
* terms without a block leave contract_power empty: make it a number, all missing, so the block's lines below hold
capture confirm numeric variable my_contract_power
if _rc {
    destring my_contract_power, replace force
}

* the contract: the share at the contract's price, the rest at the hub's price, in each interval priced and on terms
gen byte on_terms = !missing(my_contract_price) & !missing(my_contract_share)
gen double my_at_hub = my_hub * my_energy
gen double my_contracted = my_contract_share / 100 * my_energy * my_contract_price if on_terms & !missing(my_hub)
gen double my_rest = (1 - my_contract_share / 100) * my_at_hub if on_terms & !missing(my_hub)
gen double my_on_contract = my_contracted + my_rest
* the fixed block, when the terms hold contract_mw (typed as contract_power): its MW for the interval's length at the
* contract's price, the load's energy above or below it at the hub's price
gen double my_block_mwh = my_contract_power * `step' / 60 if !missing(my_contract_price)
gen double my_on_block = my_block_mwh * my_contract_price + (my_energy - my_block_mwh) * my_hub ///
    if !missing(my_block_mwh) & !missing(my_hub)

* the hour's average rate: the hour the interval starts in
gen double hour = floor(start / 3600000) * 3600000
save `work', replace
import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
keep if role == "carbon_average"
destring value, replace
drop if missing(value)
gen double hour = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
keep hour value
rename value my_average
merge 1:m hour using `work', keep(using match) nogenerate
save `work', replace

* the marginal rate: the mean of 2023's hours with the interval's month and local standard hour
import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
keep if role == "carbon_marginal"
destring value, replace
drop if missing(value)
gen double t = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms") + `standard' * 3600000
gen m = month(dofc(t))
gen h = hh(t)
collapse (mean) my_marginal = value, by(m h)
assert _N == 288
tempfile profile
save `profile'
use `work', clear
gen double local = start + `standard' * 3600000
gen m = month(dofc(local))
gen h = hh(local)
merge m:1 m h using `profile', keep(master match) nogenerate
gen double my_average_t = my_average * my_energy / 1000
gen double my_marginal_t = my_marginal * my_energy / 1000
save `work', replace

* beside the intervals the run wrote
import delimited using "large_intervals.csv", clear varnames(1) asdouble stringcols(1 2 3)
merge 1:1 ts_utc using `work', assert(match) nogenerate
assert reldif(my_energy, energy_mwh) < 0.000001
assert missing(my_hub) == missing(hub_usd_per_mwh)
assert reldif(my_hub, hub_usd_per_mwh) < 0.000001 if !missing(my_hub)
assert missing(my_contracted) == missing(contracted_usd)
assert reldif(my_contracted, contracted_usd) < 0.000001 if !missing(my_contracted)
assert reldif(my_on_contract, on_contract_usd) < 0.000001 if !missing(my_contracted)
assert missing(my_average) == missing(average_kg_per_mwh)
assert reldif(my_average_t, average_t) < 0.000001 if !missing(my_average)
assert missing(my_marginal) == missing(marginal_kg_per_mwh)
assert reldif(my_marginal_t, marginal_t) < 0.000001 if !missing(my_marginal)
assert missing(my_on_block) == missing(on_block_usd)
assert reldif(my_on_block, on_block_usd) < 0.000001 if !missing(my_on_block)

* by month on the grid's clock (the month the run wrote beside each interval)
gen byte one = 1
gen byte is_compared = !missing(my_contracted)
gen byte is_carbon = !missing(my_average) & !missing(my_marginal)
gen double e_compared = my_energy * is_compared
gen double hub_compared = cond(is_compared, my_at_hub, 0)
gen double on_compared = cond(is_compared, my_on_contract, 0)
gen double hub_price_compared = cond(is_compared, my_hub, .)
gen double e_carbon = my_energy * is_carbon
gen double avg_carbon = cond(is_carbon, my_average_t, 0)
gen double mar_carbon = cond(is_carbon, my_marginal_t, 0)
gen byte is_block = !missing(my_on_block)
gen double on_block = cond(is_block, my_on_block, 0)
collapse (sum) n = one n_compared = is_compared e_all = my_energy e_compared hub_compared on_compared ///
    n_carbon = is_carbon e_carbon avg_carbon mar_carbon n_block = is_block on_block ///
    (mean) hub_mean = hub_price_compared, by(month)
list, noobs
tempfile months
save `months'

import delimited using "large_months.csv", clear varnames(1) asdouble stringcols(1)
merge 1:1 month using `months', assert(match) nogenerate
assert intervals == n
assert compared == n_compared
assert carbon_intervals == n_carbon
assert reldif(e_all, energy_all_mwh) < 0.000001
assert reldif(e_compared, energy_mwh) < 0.000001
assert reldif(hub_compared, at_hub_usd) < 0.000001 if compared > 0
assert reldif(on_compared, on_contract_usd) < 0.000001 if compared > 0
assert reldif(hub_mean, hub_mean_usd_per_mwh) < 0.000001 if compared > 0
assert reldif(e_carbon, energy_carbon_mwh) < 0.000001
assert reldif(avg_carbon, average_t) < 0.000001 if carbon_intervals > 0
assert reldif(mar_carbon, marginal_t) < 0.000001 if carbon_intervals > 0
assert block_compared == n_block
assert reldif(on_block, on_block_usd) < 0.000001 if block_compared > 0
display "every interval and every monthly figure of the run was made again from the rows beside it"
'''
