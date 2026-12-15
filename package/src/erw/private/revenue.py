"""The private battery revenue run: a battery owner's own statement lines, interval by interval, beside the public
prices of its own settlement point and of the hub, the ancillary services' clearing prices, and the grid's two carbon
rates (chain 906, session 22112).

    from erw.private import Workspace, run_revenue
    ws = Workspace.open()
    run_revenue(ws, "bess1", node="ADL_RN")     # the statements typed under the label bess1, with their state

    python -m erw.private add statements.csv --label bess1 --kind statements --tz America/Chicago --state TX
    python -m erw.private pull ercot_rtm_node_prices --start 2026-10-01
    python -m erw.private pull ercot_as_prices --start 2026-10-01
    python -m erw.private pull carbon_intensity_hourly --start 2026-10-01
    python -m erw.private pull epa_avert_marginal_co2_hourly
    python -m erw.private revenue --label bess1 --node ADL_RN

The third of the decisions the ERW answers in dollars and tons (docs/architecture/three-phases.md: which site, which
battery or which contract), on the reader's own rows: what a battery owner's statements say it was paid, interval by
interval, set beside what the public record holds for the same intervals at the same place:

- the energy: the statement's energy amount beside the same net energy (discharged less charged) at the real-time
  price of the battery's own settlement point, and at the hub's. The difference between the statement and the node's
  price is what the real-time price at the node does not explain (the day-ahead market's settlement, charges,
  adjustments): the run states it and does not split it. The node's price weighted by the energy discharged and by the
  energy charged, and their difference, say what spread the node's prices gave the battery's own timing;
- the ancillary services: the megawatts the statements say were held in each service, at the day-ahead clearing
  price of capacity (MCPC) of the hour, beside the statement's ancillary service amount;
- the CO2 the battery moved: the energy discharged less the energy charged, at the grid's average rate of the hour
  (EIA-930) and at the marginal rate EPA's AVERT gives the hour's month and local standard hour (2023's fleet), as the
  battery tab counts it (docs/methods/battery_carbon.md): positive is CO2 avoided, negative CO2 added.

Every figure is arithmetic on rows a table gave. An interval is in the energy sums only when the copy holds every
15-minute price of the node and of the hub inside it; in the ancillary sums only when every service it held has its
hour's clearing price. A local day is in the CO2 sums only when every interval of it that moved energy has the hour's
average rate (the battery tab's rule: no day counts a charge without its discharge); an idle interval needs no rate.
Every other interval or day is counted, named and left out of those sums. Nothing is estimated or filled.

One place on 15 December 2026: Texas (NODES below). For another place the run is refused with the reason.

The run states and compares. It gives no advice. Sealed: no connection, no other program, no write outside the
workspace (erw/private/seal.py). The method: docs/methods/private_data.md, section 5, "The battery revenue run".
"""

from __future__ import annotations

import json
import re
from datetime import timedelta
from typing import Dict, List, Optional, Tuple

from .. import ownfile
from .intake import STATEMENT_LINES
from .large import CELLS, PLACES, _hour, _num, _numbers, marginal_profile
from .meter import price_intervals
from .public import read_public_rows
from .run import (PRIVATE_LINE, PUBLIC_COLUMNS, SEALED_LINE, STEP_HOURS, PrivateRunRefused, _made_up_lines, _money,
                  _private, _text, _write_csv)
from .seal import sealed
from .workspace import LICENSE, PrivateWorkspaceRefused, Workspace, now_utc

__all__ = ["run_revenue", "revenue_rows", "revenue_figures", "carbon_days", "NODES", "SERVICES"]

# the public tables a battery revenue run reads, by place. Each is public by erw.license on 15 December 2026. A new
# place is one entry here once tables under a public license hold its nodes' interval prices and its services' prices.
NODES = {
    "US-TX": {
        "table": "ercot_rtm_node_prices", "variable": "spp_rtm", "unit": "USD/MWh", "minutes": 15,
        "tz": "America/Chicago", "prefix": "ercot:", "hub": "ercot:HB_HUBAVG",
        "hubs": ["ercot:HB_HUBAVG", "ercot:HB_BUSAVG", "ercot:HB_NORTH", "ercot:HB_SOUTH", "ercot:HB_WEST",
                 "ercot:HB_HOUSTON", "ercot:HB_PAN"],
        "what": "ERCOT's real-time settlement point price, by 15-minute interval (ERCOT lists seven days of it; the "
                "ERW keeps what it read from 28 September 2026)",
        "services": {
            "table": "ercot_as_prices", "variable": "mcpc_dam", "unit": "USD/MW-hour",
            "entities": {"regup": "ercot:REGUP", "regdn": "ercot:REGDN", "rrs": "ercot:RRS", "ecrs": "ercot:ECRS",
                         "nonspin": "ercot:NSPIN"},
            "what": "ERCOT's day-ahead market clearing price for capacity (MCPC) of each ancillary service, by hour",
        },
    },
}
SERVICES = ["regup", "regdn", "rrs", "ecrs", "nonspin"]
SERVICE_WORDS = {"regup": "Regulation Up", "regdn": "Regulation Down", "rrs": "Responsive Reserve",
                 "ecrs": "ERCOT Contingency Reserve Service", "nonspin": "Non-Spinning Reserve"}
NODE_RE = re.compile(r"^[A-Z0-9_]{2,40}$")

INTERVAL_COLUMNS = (["ts_utc", "local_start", "month", "day", "discharged_mwh", "charged_mwh", "net_mwh",
                     "node_usd_per_mwh", "hub_usd_per_mwh", "at_node_usd", "at_hub_usd", "energy_amount_usd",
                     "energy_less_node_usd", "as_amount_usd"]
                    + [f"{s}_{k}" for s in SERVICES for k in ("mw", "mcpc")]
                    + ["as_at_mcpc_usd", "as_less_mcpc_usd", "average_kg_per_mwh", "marginal_kg_per_mwh",
                       "average_avoided_t", "marginal_avoided_t", "day_kept"])
COUNT_KEYS = ("intervals", "priced", "as_priced", "as_compared", "days", "carbon_days", "carbon_intervals")
SUM_KEYS = (["intervals", "discharged_all_mwh", "charged_all_mwh", "round_trip_pct", "peak_discharge_mw",
             "peak_charge_mw", "energy_amount_all_usd", "as_amount_all_usd",
             "priced", "discharged_mwh", "charged_mwh", "energy_amount_usd", "at_node_usd", "energy_less_node_usd",
             "discharge_node_usd_per_mwh", "charge_node_usd_per_mwh", "node_spread_usd_per_mwh",
             "node_mean_usd_per_mwh", "at_hub_usd", "node_less_hub_usd", "hub_mean_usd_per_mwh",
             "as_priced", "as_at_mcpc_usd"]
            + [f"{s}_{k}" for s in SERVICES for k in ("mw_hours", "at_mcpc_usd")]
            + ["as_compared", "as_amount_usd", "as_at_mcpc_compared_usd", "as_less_mcpc_usd",
               "days", "carbon_days", "carbon_intervals", "discharged_carbon_mwh", "charged_carbon_mwh",
               "discharge_average_t", "charge_average_t", "average_avoided_t", "discharge_average_kg_per_mwh",
               "charge_average_kg_per_mwh", "discharge_marginal_t", "charge_marginal_t", "marginal_avoided_t",
               "discharge_marginal_kg_per_mwh", "charge_marginal_kg_per_mwh"])


def _unit(k: str) -> str:
    if k in COUNT_KEYS:
        return "count"
    if k.endswith("_usd_per_mwh"):
        return "USD/MWh"
    if k.endswith("_kg_per_mwh"):
        return "kgCO2/MWh"
    if k.endswith("_usd"):
        return "USD"
    if k.endswith("_mwh"):
        return "MWh"
    if k.endswith("_mw_hours"):
        return "MW-hour"
    if k.endswith("_mw"):
        return "MW"
    if k.endswith("_t"):
        return "tCO2"
    if k.endswith("_pct"):
        return "pct"
    raise KeyError(k)


SUM_UNITS = {k: _unit(k) for k in SUM_KEYS}
MONTH_COLUMNS = ["month"] + SUM_KEYS


def revenue_rows(intervals: List[Dict], node_prices: Dict[str, float], hub_prices: Dict[str, float], minutes: int,
                 mcpc: Dict[str, Dict[str, float]], average: Dict[str, float],
                 profile: Dict[Tuple[int, int], float], standard_utc: int) -> List[Dict]:
    """Each interval's figures. intervals: [{ts (a UTC time), minutes, discharged, charged, energy_amount, as_amount
    (None when the statement gives none), held: {service: MW}}]; node_prices, hub_prices: {the start of a price
    interval as the table writes it: USD/MWh}; minutes: a price interval's length; mcpc: {service: {the start of an
    hour as the table writes it: USD/MW-hour}}; average: {the start of an hour: kgCO2/MWh}; profile: {(month, local
    standard hour): kgCO2/MWh}; standard_utc: the profile's local standard offset in hours.

    The node's and the hub's price of an interval are meter.price_intervals': the plain mean of the price intervals
    inside it, only when every one is held. An interval is priced when both are. A service held in an interval is
    valued at the clearing price of the hour the interval starts in, for the interval's length; the interval's
    ancillary figure is held only when every service it held (more than 0 MW) has that price. The CO2 avoided at a
    rate is the net energy (discharged less charged) at the rate, in tonnes; an idle interval avoids 0 at any rate."""
    flows = [{"ts": iv["ts"], "minutes": iv["minutes"], "energy_mwh": iv["discharged"] - iv["charged"]}
             for iv in intervals]
    at_node = price_intervals(flows, node_prices, minutes)
    at_hub = price_intervals(flows, hub_prices, minutes)
    rows = []
    for iv, n, h in zip(intervals, at_node, at_hub):
        ts, hours = iv["ts"], iv["minutes"] / 60.0
        d, c = iv["discharged"], iv["charged"]
        priced = n["hub_usd_per_mwh"] is not None and h["hub_usd_per_mwh"] is not None
        r = {"ts_utc": n["ts_utc"], "minutes": iv["minutes"], "discharged_mwh": d, "charged_mwh": c, "net_mwh": d - c,
             "node_usd_per_mwh": n["hub_usd_per_mwh"] if priced else None,
             "hub_usd_per_mwh": h["hub_usd_per_mwh"] if priced else None,
             "at_node_usd": n["cost_usd"] if priced else None, "at_hub_usd": h["cost_usd"] if priced else None,
             "energy_amount_usd": iv["energy_amount"], "as_amount_usd": iv["as_amount"]}
        r["energy_less_node_usd"] = iv["energy_amount"] - n["cost_usd"] if priced else None
        hour = _hour(ts).strftime(ownfile.TS_FMT)
        whole, total = True, 0.0
        for s in SERVICES:
            held = iv["held"].get(s, 0.0)
            price = mcpc.get(s, {}).get(hour)
            r[f"{s}_mw"], r[f"{s}_mcpc"] = held, price
            if held > 0:
                if price is None:
                    whole = False
                else:
                    total += held * price * hours
        r["as_at_mcpc_usd"] = total if whole else None
        r["as_less_mcpc_usd"] = (iv["as_amount"] - total) if whole and iv["as_amount"] is not None else None
        a = average.get(hour)
        local = ts + timedelta(hours=standard_utc)
        m = profile.get((local.month, local.hour))
        idle = d == 0 and c == 0
        r["average_kg_per_mwh"], r["marginal_kg_per_mwh"] = a, m
        r["average_avoided_t"] = 0.0 if idle else (None if a is None else a * (d - c) / 1000.0)
        r["marginal_avoided_t"] = 0.0 if idle else (None if m is None else m * (d - c) / 1000.0)
        rows.append(r)
    return rows


def carbon_days(rows: List[Dict]) -> Tuple[List[str], List[str]]:
    """(the local days kept in the CO2 sums, the days left out), each sorted. A day is left out when an interval of it
    that moved energy lacks a rate: no day counts a charge without its discharge. rows: each with its day."""
    days = sorted({r["day"] for r in rows})
    out = sorted({r["day"] for r in rows if r["average_avoided_t"] is None or r["marginal_avoided_t"] is None})
    return [d for d in days if d not in out], out


def _sums(rows: List[Dict]) -> Dict:
    def tot(key, rs):
        return sum(r[key] for r in rs)

    def per(num, den):
        return None if den <= 0 else num / den

    d_all, c_all = tot("discharged_mwh", rows), tot("charged_mwh", rows)
    priced = [r for r in rows if r["at_node_usd"] is not None]
    d, c = tot("discharged_mwh", priced), tot("charged_mwh", priced)
    at_node = tot("at_node_usd", priced) if priced else None
    at_hub = tot("at_hub_usd", priced) if priced else None
    amount = tot("energy_amount_usd", priced) if priced else None
    dis_p = per(sum(r["discharged_mwh"] * r["node_usd_per_mwh"] for r in priced), d) if priced else None
    chg_p = per(sum(r["charged_mwh"] * r["node_usd_per_mwh"] for r in priced), c) if priced else None
    as_priced = [r for r in rows if r["as_at_mcpc_usd"] is not None]
    as_compared = [r for r in as_priced if r["as_amount_usd"] is not None]
    as_given = [r for r in rows if r["as_amount_usd"] is not None]
    kept = [r for r in rows if r["day_kept"]]
    out = {
        "intervals": len(rows), "discharged_all_mwh": d_all, "charged_all_mwh": c_all,
        "round_trip_pct": None if c_all <= 0 else 100.0 * d_all / c_all,
        "peak_discharge_mw": max(r["discharged_mwh"] * 60.0 / r["minutes"] for r in rows) if rows else None,
        "peak_charge_mw": max(r["charged_mwh"] * 60.0 / r["minutes"] for r in rows) if rows else None,
        "energy_amount_all_usd": tot("energy_amount_usd", rows),
        "as_amount_all_usd": tot("as_amount_usd", as_given) if as_given else None,
        "priced": len(priced), "discharged_mwh": d, "charged_mwh": c, "energy_amount_usd": amount,
        "at_node_usd": at_node, "energy_less_node_usd": None if not priced else amount - at_node,
        "discharge_node_usd_per_mwh": dis_p, "charge_node_usd_per_mwh": chg_p,
        "node_spread_usd_per_mwh": None if dis_p is None or chg_p is None else dis_p - chg_p,
        "node_mean_usd_per_mwh": per(tot("node_usd_per_mwh", priced), len(priced)) if priced else None,
        "at_hub_usd": at_hub, "node_less_hub_usd": None if not priced else at_node - at_hub,
        "hub_mean_usd_per_mwh": per(tot("hub_usd_per_mwh", priced), len(priced)) if priced else None,
        "as_priced": len(as_priced), "as_at_mcpc_usd": tot("as_at_mcpc_usd", as_priced) if as_priced else None,
        "as_compared": len(as_compared),
        "as_amount_usd": tot("as_amount_usd", as_compared) if as_compared else None,
        "as_at_mcpc_compared_usd": tot("as_at_mcpc_usd", as_compared) if as_compared else None,
        "as_less_mcpc_usd": tot("as_less_mcpc_usd", as_compared) if as_compared else None,
        "days": len({r["day"] for r in rows}), "carbon_days": len({r["day"] for r in kept}),
        "carbon_intervals": len(kept),
    }
    for s in SERVICES:
        out[f"{s}_mw_hours"] = sum(r[f"{s}_mw"] * r["minutes"] / 60.0 for r in as_priced) if as_priced else None
        out[f"{s}_at_mcpc_usd"] = (sum(r[f"{s}_mw"] * r[f"{s}_mcpc"] * r["minutes"] / 60.0
                                       for r in as_priced if r[f"{s}_mw"] > 0) if as_priced else None)
    dk, ck = tot("discharged_mwh", kept), tot("charged_mwh", kept)
    out["discharged_carbon_mwh"], out["charged_carbon_mwh"] = dk, ck
    for rate in ("average", "marginal"):
        moving_d = [r for r in kept if r["discharged_mwh"] > 0]
        moving_c = [r for r in kept if r["charged_mwh"] > 0]
        dt = sum(r["discharged_mwh"] * r[f"{rate}_kg_per_mwh"] for r in moving_d) / 1000.0 if kept else None
        ct = sum(r["charged_mwh"] * r[f"{rate}_kg_per_mwh"] for r in moving_c) / 1000.0 if kept else None
        out[f"discharge_{rate}_t"], out[f"charge_{rate}_t"] = dt, ct
        out[f"{rate}_avoided_t"] = tot(f"{rate}_avoided_t", kept) if kept else None
        out[f"discharge_{rate}_kg_per_mwh"] = None if dt is None or dk <= 0 else dt * 1000.0 / dk
        out[f"charge_{rate}_kg_per_mwh"] = None if ct is None or ck <= 0 else ct * 1000.0 / ck
    return out


def revenue_figures(rows: List[Dict]) -> Dict:
    """The sums by month and over every interval. rows: revenue_rows' rows, each with its month, day and day_kept.
    Returns {months: [one row a month, oldest first], sums}."""
    months = sorted({r["month"] for r in rows})
    return {"months": [dict(_sums([r for r in rows if r["month"] == m]), month=m) for m in months],
            "sums": _sums(rows)}


def run_revenue(ws: Workspace, label: str, node: Optional[str] = None, hub: Optional[str] = None) -> dict:
    """A battery owner's own statement lines beside its settlement point's and the hub's real-time prices, the
    ancillary services' clearing prices and the grid's two carbon rates.

    Reads private_<label>_statements (typed with the state, --state TX) and the public copies of the place's tables
    (NODES, and large.PLACES for the two rates). node: the battery's settlement point as ERCOT writes it (ADL_RN);
    hub: another of the place's hubs than the ERW's main one. Returns {folder, answer, rows, months, sums}. Sealed.
    """
    with sealed(ws.root):
        return _run_revenue(ws, label, node, hub)


def _statement_intervals(st, table: str) -> Tuple[List[Dict], int, List[str]]:
    """The statements' rows as one record an interval, the interval's minutes, and the lines given."""
    variables = set(st["variable"])
    known = {v for v, _u, _w in STATEMENT_LINES.values()}
    if not variables <= known or not {"discharged", "charged", "energy_amount"} <= variables or "freq" not in st:
        raise PrivateRunRefused(f"private/{table}.csv is not a statements table typed by erw.private (kind "
                                "statements).")
    hours = STEP_HOURS.get(st["freq"].iloc[0])
    if hours is None or st["freq"].nunique() != 1:
        raise PrivateRunRefused(f"the statements' intervals are {sorted(set(st['freq']))}: one of PT15M, PT30M, PT1H.")
    step = int(round(hours * 60))
    by: Dict[object, Dict[str, float]] = {}
    for t, v, x in zip(st["ts_utc"], st["variable"], st["value"]):
        by.setdefault(t, {})[v] = float(x)
    out = []
    for t in sorted(by):
        lines = by[t]
        missing = [v for v in ("discharged", "charged", "energy_amount") if v not in lines]
        if missing:
            raise PrivateRunRefused(f"the statement of {t:%Y-%m-%d %H:%M} UTC gives no {' and no '.join(missing)}. "
                                    "Each interval gives discharged_mwh, charged_mwh and energy_usd.")
        out.append({"ts": t, "minutes": step, "discharged": lines["discharged"], "charged": lines["charged"],
                    "energy_amount": lines["energy_amount"], "as_amount": lines.get("as_amount"),
                    "held": {s: lines.get(f"held_{s}", 0.0) for s in SERVICES}})
    given = [c for c, (v, _u, _w) in STATEMENT_LINES.items() if v in variables]
    return out, step, given


def _run_revenue(ws: Workspace, label: str, node: Optional[str], hub: Optional[str]) -> dict:
    table = f"private_{label}_statements"
    st = _private(ws, table)
    intervals, step, given = _statement_intervals(st, table)
    geos = sorted(set(st["geo"])) if "geo" in st.columns else []
    if len(geos) != 1 or not geos[0]:
        raise PrivateRunRefused(f"the statements of {table} name no state, so no grid can be set beside them. Type "
                                f"them again with the state: python -m erw.private add FILE --label {label} --kind "
                                "statements --tz ZONE --state TX --replace")
    geo = geos[0]
    conf, place = NODES.get(geo), PLACES.get(geo)
    if conf is None or place is None:
        raise PrivateRunRefused(f"the ERW holds no settlement point prices, service prices and carbon rates under a "
                                f"public license for {geo} (15 December 2026), so there is nothing to set beside the "
                                "statements. No figure is borrowed from another place.")
    if not node or not NODE_RE.match(node):
        raise PrivateRunRefused(f"node is the battery's settlement point as ERCOT writes it, capital letters, digits "
                                f"and underscores (ADL_RN); got {node!r}. Its name is read on this machine only.")
    node_entity = conf["prefix"] + node
    hub_entity = hub or conf["hub"]
    if hub_entity not in conf["hubs"]:
        raise PrivateRunRefused(f"hub is one of {', '.join(conf['hubs'])}; got {hub!r}.")
    if node_entity == hub_entity:
        raise PrivateRunRefused(f"the node and the hub are both {node}: name the battery's own settlement point.")

    first, last = intervals[0]["ts"], intervals[-1]["ts"]
    since = f"{first:%Y-%m-%d}"

    def copy(t, read, how):
        try:
            return read()
        except PrivateWorkspaceRefused as exc:
            raise PrivateRunRefused(f"{exc} The battery revenue run reads it beside the statements. Copy it first: "
                                    f"{how}")

    last_price = last + timedelta(minutes=step - conf["minutes"])
    prices_df, price_facts = copy(conf["table"], lambda: read_public_rows(
        ws, conf["table"], [node_entity, hub_entity], conf["variable"], first.strftime(ownfile.TS_FMT),
        last_price.strftime(ownfile.TS_FMT)), f"python -m erw.private pull {conf['table']} --start {since}")
    node_prices = _numbers(prices_df[prices_df["entity"] == node_entity], conf["table"],
                           f"{conf['variable']} of {node_entity}", conf["unit"])
    hub_prices = _numbers(prices_df[prices_df["entity"] == hub_entity], conf["table"],
                          f"{conf['variable']} of {hub_entity}", conf["unit"])
    if not node_prices:
        raise PrivateRunRefused(f"public/{conf['table']}.csv holds no price of {node_entity} from "
                                f"{first:%Y-%m-%d %H:%M} to {last_price:%Y-%m-%d %H:%M} UTC, the statements' span. "
                                f"Check the node's name as ERCOT writes it, and copy those days: python -m erw.private "
                                f"pull {conf['table']} --start {since}")
    if not hub_prices:
        raise PrivateRunRefused(f"public/{conf['table']}.csv holds no price of {hub_entity} in the statements' span. "
                                f"Copy those days: python -m erw.private pull {conf['table']} --start {since}")
    sc = conf["services"]
    held_any = [s for s in SERVICES if any(iv["held"][s] > 0 for iv in intervals)]
    mcpc: Dict[str, Dict[str, float]] = {}
    as_df, as_facts = None, None
    if held_any:
        as_df, as_facts = copy(sc["table"], lambda: read_public_rows(
            ws, sc["table"], [sc["entities"][s] for s in held_any], sc["variable"],
            _hour(first).strftime(ownfile.TS_FMT), _hour(last + timedelta(minutes=step - 1)).strftime(ownfile.TS_FMT)),
            f"python -m erw.private pull {sc['table']} --start {since}")
        for s in held_any:
            mcpc[s] = _numbers(as_df[as_df["entity"] == sc["entities"][s]], sc["table"],
                               f"{sc['variable']} of {sc['entities'][s]}", sc["unit"])
    ac, mc = place["average"], place["marginal"]
    avg_rows, avg_facts = copy(ac["table"], lambda: read_public_rows(
        ws, ac["table"], ac["entity"], ac["variable"], _hour(first).strftime(ownfile.TS_FMT),
        _hour(last + timedelta(minutes=step - 1)).strftime(ownfile.TS_FMT)),
        f"python -m erw.private pull {ac['table']} --start {since}")
    average = _numbers(avg_rows, ac["table"], f"{ac['variable']} of {ac['entity']}", ac["unit"])
    mar_rows, mar_facts = copy(mc["table"], lambda: read_public_rows(
        ws, mc["table"], mc["entity"], mc["variable"], "0", "9999"), f"python -m erw.private pull {mc['table']}")
    _numbers(mar_rows, mc["table"], f"{mc['variable']} of {mc['entity']}", mc["unit"])
    profile, mar_hours = marginal_profile(mar_rows.to_dict("records"), mc["standard_utc"])
    if len(profile) != CELLS:
        raise PrivateRunRefused(f"public/{mc['table']}.csv holds {len(profile)} of the {CELLS} months and local "
                                f"standard hours of {mc['entity']}; the run uses the profile only whole. Copy the "
                                f"whole table: python -m erw.private pull {mc['table']}")

    rows = revenue_rows(intervals, node_prices, hub_prices, conf["minutes"], mcpc, average, profile,
                        mc["standard_utc"])
    for r, iv in zip(rows, intervals):
        local = iv["ts"].tz_convert(conf["tz"])
        r["local_start"], r["month"], r["day"] = local.isoformat(), f"{local:%Y-%m}", f"{local:%Y-%m-%d}"
    kept_days, out_days = carbon_days(rows)
    for r in rows:
        r["day_kept"] = r["day"] not in out_days
    f = revenue_figures(rows)
    months, sums = f["months"], f["sums"]
    if sums["priced"] == 0:
        raise PrivateRunRefused(
            f"none of the statements' {len(rows)} intervals has every {conf['minutes']}-minute price of "
            f"{node_entity} and of {hub_entity} inside it. ERCOT lists seven days of these prices and the ERW keeps "
            f"what it read from 28 September 2026; copy the statements' days: python -m erw.private pull "
            f"{conf['table']} --start {since}")
    if sums["carbon_days"] == 0:
        raise PrivateRunRefused(f"no local day of the statements has the grid's average rate for every interval that "
                                f"moved energy (public/{ac['table']}.csv, {len(average)} hours held in the span). "
                                f"Copy the statements' days: python -m erw.private pull {ac['table']} --start {since}")
    not_priced = [m for m in months if m["priced"] < m["intervals"]]
    facts = [price_facts, avg_facts, mar_facts] + ([as_facts] if as_facts else [])

    folder = ws.new_run(f"revenue_{label}")
    made = now_utc()

    def cell(r, k):
        if k in ("ts_utc", "local_start", "month", "day"):
            return r[k]
        if k == "day_kept":
            return int(r[k])
        return _num(r[k])

    _write_csv(folder / "revenue_intervals.csv", INTERVAL_COLUMNS,
               [{k: cell(r, k) for k in INTERVAL_COLUMNS} for r in rows])
    _write_csv(folder / "revenue_months.csv", MONTH_COLUMNS,
               [dict({k: (m[k] if k in COUNT_KEYS else _num(m[k])) for k in SUM_KEYS}, month=m["month"])
                for m in months])
    _write_csv(folder / "revenue_figures.csv", ["key", "value", "unit"],
               [{"key": k, "value": _num(sums[k]), "unit": SUM_UNITS[k]} for k in SUM_KEYS])
    _write_csv(folder / "revenue_days_left_out.csv", ["day", "reason"],
               [{"day": d, "reason": "an interval that moved energy has no average rate for its hour"}
                for d in out_days])
    own = st.copy()
    own["ts_utc"] = own["ts_utc"].dt.strftime(ownfile.TS_FMT)
    own["value"] = own["value"].map(repr)
    own.to_csv(folder / "inputs_private_statements.csv", index=False, lineterminator="\n")
    public_rows = [dict(r, role="node_interval" if r["entity"] == node_entity else "hub_interval",
                        table=conf["table"], license="public") for r in prices_df.to_dict("records")]
    if as_df is not None:
        public_rows += [dict(r, role="service_price", table=sc["table"], license="public")
                        for r in as_df.to_dict("records")]
    public_rows += [dict(r, role="carbon_average", table=ac["table"], license="public")
                    for r in avg_rows.to_dict("records")]
    public_rows += [dict(r, role="carbon_marginal", table=mc["table"], license="public")
                    for r in mar_rows.to_dict("records")]
    _write_csv(folder / "inputs_public.csv", PUBLIC_COLUMNS, public_rows)
    made_up = _made_up_lines(ws, [table], facts)
    manifest = {
        "run": "revenue", "made": made, "label": label, "geo": geo, "license": LICENSE,
        "private_tables": [table], "made_up": bool(made_up),
        "prices": {"table": conf["table"], "node": node_entity, "hub": hub_entity, "variable": conf["variable"],
                   "minutes": conf["minutes"], "tz": conf["tz"], "what": conf["what"]},
        "services": {"table": sc["table"], "variable": sc["variable"], "unit": sc["unit"],
                     "entities": sc["entities"], "held": held_any, "what": sc["what"]},
        "average": {k: ac[k] for k in ("table", "entity", "variable", "unit", "what")},
        "marginal": {k: mc[k] for k in ("table", "entity", "variable", "unit", "standard_utc", "what")},
        "statement_lines": given, "statement_minutes": step, "months": [m["month"] for m in months],
        "days_left_out": out_days, "tables": facts,
        "method": "docs/methods/private_data.md, section 5, \"The battery revenue run\"",
        "sealed": True,
    }
    with open(folder / "run.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, indent=1)
        fh.write("\n")
    _text(folder / "replicate.py", [REVENUE_PY.strip("\n")])
    _text(folder / "replicate.do", [REVENUE_DO.strip("\n").replace("@STANDARD_UTC@", str(int(mc["standard_utc"])))
                                    .replace("@PRICE_MINUTES@", str(int(conf["minutes"])))])

    def mwh(v) -> str:
        return "" if v is None else f"{v:,.4f}"

    def tco2(v) -> str:
        return "" if v is None else f"{v:,.3f}"

    lines = [
        "ERW private run: a battery owner's own statements beside its settlement point's prices, the ancillary "
        "services' prices and the grid's two carbon rates",
        PRIVATE_LINE, *made_up,
        f"Made {made}. Label {label}; place {geo}; settlement point {node}.",
        "",
        "The numbers, and where each came from",
        f"- Statements: {len(rows)} intervals of {step} minutes, {first:%Y-%m-%d %H:%M} to {last:%Y-%m-%d %H:%M} UTC "
        f"(private/{table}.csv), lines given: {', '.join(given)}. Discharged {mwh(sums['discharged_all_mwh'])} MWh, "
        f"charged {mwh(sums['charged_all_mwh'])} MWh"
        + ("" if sums["round_trip_pct"] is None else f" (discharged over charged {_money(sums['round_trip_pct'], 1)} "
                                                     "percent, over the statements' span, not an efficiency test)")
        + f"; the highest interval {_money(sums['peak_discharge_mw'], 3)} MW out and "
          f"{_money(sums['peak_charge_mw'], 3)} MW in.",
        f"- The statements' energy amount over every interval: USD {_money(sums['energy_amount_all_usd'])}"
        + ("" if sums["as_amount_all_usd"] is None else
           "; their ancillary service amount over the intervals that give one: USD "
           f"{_money(sums['as_amount_all_usd'])}")
        + ".",
        f"- Prices: {conf['what']} ({conf['table']}): the battery's own point {node_entity} and the hub {hub_entity}.",
        f"- Priced: {sums['priced']} of {sums['intervals']} intervals (every 15-minute price of the point and of the "
        "hub inside).",
    ]
    if not_priced:
        lines.append("- Not priced, counted and left out of the energy sums below: "
                     + "; ".join(f"{m['intervals'] - m['priced']} in {m['month']}" for m in not_priced)
                     + ". Nothing is estimated in their place.")
    if held_any:
        lines.append(f"- Ancillary services: {sc['what']} ({sc['table']}), for the services held: "
                     f"{', '.join(SERVICE_WORDS[s] for s in held_any)}. {sums['as_priced']} of {sums['intervals']} "
                     "intervals have the price of every service they held.")
    lines += [
        f"- Average CO2 rate: {ac['what']} ({ac['table']}, {ac['entity']}).",
        f"- Marginal CO2 rate: {mc['what']} ({mc['table']}, {mc['entity']}); {mar_hours:,} hours read, {CELLS} of "
        f"{CELLS} months and hours held.",
        f"- Local days in the CO2 sums: {sums['carbon_days']} of {sums['days']}"
        + ("." if not out_days else ". Left out whole, because an interval of the day that moved energy has no average "
           f"rate for its hour: {', '.join(out_days)}."),
        "",
        "The energy over the priced intervals",
        f"- Discharged {mwh(sums['discharged_mwh'])} MWh and charged {mwh(sums['charged_mwh'])} MWh.",
        f"- The statements' energy amount: USD {_money(sums['energy_amount_usd'])}.",
        "- The same net energy at the point's real-time price, interval by interval: USD "
        f"{_money(sums['at_node_usd'])}.",
        f"- The statements less the point's real-time price: USD {_money(sums['energy_less_node_usd'])}. This is what "
        "the real-time price at the point does not explain: the day-ahead market's settlement, charges and "
        "adjustments, which the statements' lines do not separate and the run does not split.",
        f"- The point's price weighted by the energy discharged: USD {_money(sums['discharge_node_usd_per_mwh'])} per "
        f"MWh; by the energy charged: USD {_money(sums['charge_node_usd_per_mwh'])} per MWh; the difference USD "
        f"{_money(sums['node_spread_usd_per_mwh'])} per MWh. The point's plain mean over the same intervals: USD "
        f"{_money(sums['node_mean_usd_per_mwh'])} per MWh.",
        f"- The same net energy at the hub's price: USD {_money(sums['at_hub_usd'])}; the point less the hub: USD "
        f"{_money(sums['node_less_hub_usd'])} (the hub's plain mean USD {_money(sums['hub_mean_usd_per_mwh'])} per "
        "MWh).",
        "",
    ]
    if held_any or sums["as_amount_all_usd"] is not None:
        lines.append("The ancillary services over the intervals with every price they need")
        for s in held_any:
            lines.append(f"- {SERVICE_WORDS[s]}: {mwh(sums[f'{s}_mw_hours'])} MW-hours held, USD "
                         f"{_money(sums[f'{s}_at_mcpc_usd'])} at the day-ahead clearing price of each hour.")
        lines.append(f"- Together at the clearing prices: USD {_money(sums['as_at_mcpc_usd'])}, over "
                     f"{sums['as_priced']} intervals.")
        if sums["as_compared"]:
            lines.append(f"- Over the {sums['as_compared']} of them whose statement gives an ancillary amount: the "
                         f"statements USD {_money(sums['as_amount_usd'])}, the held megawatts at the clearing prices "
                         f"USD {_money(sums['as_at_mcpc_compared_usd'])}, the statements less the prices USD "
                         f"{_money(sums['as_less_mcpc_usd'])}.")
        else:
            lines.append("- No interval's statement gives an ancillary amount, so nothing is compared.")
        lines.append("")
    lines += [
        "CO2 over the days kept (positive is avoided, negative added)",
        f"- Discharged {mwh(sums['discharged_carbon_mwh'])} MWh and charged {mwh(sums['charged_carbon_mwh'])} MWh.",
        f"- At the hour's average rate: discharging {tco2(sums['discharge_average_t'])} t, charging "
        f"{tco2(sums['charge_average_t'])} t, avoided {tco2(sums['average_avoided_t'])} t CO2 (the rate weighted by "
        f"discharge {_money(sums['discharge_average_kg_per_mwh'], 1)} kg per MWh, by charge "
        f"{_money(sums['charge_average_kg_per_mwh'], 1)}).",
        f"- At the marginal rate: discharging {tco2(sums['discharge_marginal_t'])} t, charging "
        f"{tco2(sums['charge_marginal_t'])} t, avoided {tco2(sums['marginal_avoided_t'])} t CO2 (weighted by "
        f"discharge {_money(sums['discharge_marginal_kg_per_mwh'], 1)} kg per MWh, by charge "
        f"{_money(sums['charge_marginal_kg_per_mwh'], 1)}).",
        "",
        f"By month, on the grid's clock ({conf['tz']})",
        "month | intervals | priced | statements' energy USD | at the point USD | statements less the point USD | "
        "point less hub USD | ancillary statements USD | ancillary at prices USD | t CO2 avoided average | "
        "t CO2 avoided marginal",
    ]
    for m in months:
        lines.append(f"{m['month']} | {m['intervals']} | {m['priced']} | {_money(m['energy_amount_usd'])} | "
                     f"{_money(m['at_node_usd'])} | {_money(m['energy_less_node_usd'])} | "
                     f"{_money(m['node_less_hub_usd'])} | {_money(m['as_amount_usd'])} | "
                     f"{_money(m['as_at_mcpc_usd'])} | {tco2(m['average_avoided_t'])} | "
                     f"{tco2(m['marginal_avoided_t'])}")
    lines += [
        "",
        "What the figures are not",
        "- The prices are real-time prices of energy at the point and the hub. A battery is also settled in the "
        "day-ahead market, and its statements carry charges, uplift and adjustments that no public price gives: the "
        "difference above holds all of them together.",
        "- The ancillary figure is the held megawatts at the day-ahead clearing price. Since 5 December 2025 ERCOT "
        "also prices the services in real time, and those prices are not in the table; a service's deployment energy "
        "is in the energy lines, not here.",
        "- The average rate is the grid's mix in the hour, not the energy the battery took. The marginal rate is "
        "2023's fossil fleet, a short-run rate, by month and hour of the day rather than hour by hour; AVERT models "
        "fossil units only, so an hour with curtailed solar or wind on the margin still gets a fossil rate. The two "
        "can run in opposite directions (docs/methods/avert_marginal.md).",
        "- They are intervals that have passed. They say nothing of the months to come, and a difference between two "
        "figures is a difference, not a gain or a loss the owner would have had.",
        "",
        "Sources",
        f"- private/{table}.csv: the owner's own statement lines. License: private.",
    ]
    for fa in facts:
        lines.append(f"- public/{fa['table']}.csv. License: {fa['license']} Version: {fa['version']} Cite: "
                     f"{fa['cite']}")
    lines += [
        "",
        "To reproduce: python replicate.py (or, in Stata, do replicate.do) in this folder. Both read only the CSV "
        "files beside them.",
        SEALED_LINE,
    ]
    answer = _text(folder / "answer.txt", lines)
    ws.log("run", table, "series", len(rows),
           "a battery's statements beside its point's and the hub's prices, the services' prices and two carbon rates")
    return {"folder": str(folder), "answer": answer, "rows": rows, "months": months, "sums": sums,
            "days_left_out": out_days}


# ------------------------------------------------------------------------------------- the replication files

REVENUE_PY = r'''
#!/usr/bin/env python3
"""ERW private run, a battery owner's own statements beside its settlement point's prices, the ancillary services'
prices and the grid's two carbon rates: the replication.

PRIVATE. The files beside this one hold the reader's own figures. License: private.

It reads the files beside it (inputs_private_statements.csv, inputs_public.csv, revenue_intervals.csv,
revenue_months.csv, revenue_figures.csv, revenue_days_left_out.csv, run.json). It makes every interval's figures again
from the private and the public rows: the point's and the hub's price, the services' clearing prices of the hour, the
hour's average rate and the marginal profile by month and local standard hour. It chooses the days kept in the CO2 sums
again, sums again by month and over all, and compares each figure with the one the run wrote. The month and the day of
an interval on the grid's clock are read from revenue_intervals.csv (local_start), and checked to be the same moment as
the interval's UTC start.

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
SERVICES = ["regup", "regdn", "rrs", "ecrs", "nonspin"]
COUNTS = ["intervals", "priced", "as_priced", "as_compared", "days", "carbon_days", "carbon_intervals"]
EACH = (["discharged_mwh", "charged_mwh", "net_mwh", "node_usd_per_mwh", "hub_usd_per_mwh", "at_node_usd",
         "at_hub_usd", "energy_amount_usd", "energy_less_node_usd", "as_amount_usd"]
        + ["%s_%s" % (s, k) for s in SERVICES for k in ("mw", "mcpc")]
        + ["as_at_mcpc_usd", "as_less_mcpc_usd", "average_kg_per_mwh", "marginal_kg_per_mwh", "average_avoided_t",
           "marginal_avoided_t", "day_kept"])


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


def mean_inside(prices, start, step, minutes):
    """The plain mean of the price intervals inside an interval, only when every one is held."""
    n, rest = divmod(step, minutes)
    got = [prices.get((start + timedelta(minutes=minutes * j)).strftime(TS)) for j in range(n)]
    if n < 1 or rest or any(p is None for p in got):
        return None
    return sum(got) / n


def sums(rows):
    def tot(k, rs):
        return sum(r[k] for r in rs)

    def per(a, b):
        return None if b <= 0 else a / b

    d_all, c_all = tot("discharged_mwh", rows), tot("charged_mwh", rows)
    priced = [r for r in rows if r["at_node_usd"] is not None]
    d, c = tot("discharged_mwh", priced), tot("charged_mwh", priced)
    at_node = tot("at_node_usd", priced) if priced else None
    at_hub = tot("at_hub_usd", priced) if priced else None
    amount = tot("energy_amount_usd", priced) if priced else None
    dis_p = per(sum(r["discharged_mwh"] * r["node_usd_per_mwh"] for r in priced), d) if priced else None
    chg_p = per(sum(r["charged_mwh"] * r["node_usd_per_mwh"] for r in priced), c) if priced else None
    as_priced = [r for r in rows if r["as_at_mcpc_usd"] is not None]
    as_compared = [r for r in as_priced if r["as_amount_usd"] is not None]
    as_given = [r for r in rows if r["as_amount_usd"] is not None]
    kept = [r for r in rows if r["day_kept"]]
    out = {
        "intervals": float(len(rows)), "discharged_all_mwh": d_all, "charged_all_mwh": c_all,
        "round_trip_pct": None if c_all <= 0 else 100.0 * d_all / c_all,
        "peak_discharge_mw": max(r["discharged_mwh"] * 60.0 / r["minutes"] for r in rows),
        "peak_charge_mw": max(r["charged_mwh"] * 60.0 / r["minutes"] for r in rows),
        "energy_amount_all_usd": tot("energy_amount_usd", rows),
        "as_amount_all_usd": tot("as_amount_usd", as_given) if as_given else None,
        "priced": float(len(priced)), "discharged_mwh": d, "charged_mwh": c, "energy_amount_usd": amount,
        "at_node_usd": at_node, "energy_less_node_usd": None if not priced else amount - at_node,
        "discharge_node_usd_per_mwh": dis_p, "charge_node_usd_per_mwh": chg_p,
        "node_spread_usd_per_mwh": None if dis_p is None or chg_p is None else dis_p - chg_p,
        "node_mean_usd_per_mwh": tot("node_usd_per_mwh", priced) / len(priced) if priced else None,
        "at_hub_usd": at_hub, "node_less_hub_usd": None if not priced else at_node - at_hub,
        "hub_mean_usd_per_mwh": tot("hub_usd_per_mwh", priced) / len(priced) if priced else None,
        "as_priced": float(len(as_priced)), "as_at_mcpc_usd": tot("as_at_mcpc_usd", as_priced) if as_priced else None,
        "as_compared": float(len(as_compared)),
        "as_amount_usd": tot("as_amount_usd", as_compared) if as_compared else None,
        "as_at_mcpc_compared_usd": tot("as_at_mcpc_usd", as_compared) if as_compared else None,
        "as_less_mcpc_usd": tot("as_less_mcpc_usd", as_compared) if as_compared else None,
        "days": float(len({r["day"] for r in rows})), "carbon_days": float(len({r["day"] for r in kept})),
        "carbon_intervals": float(len(kept)),
    }
    for s in SERVICES:
        out[s + "_mw_hours"] = sum(r[s + "_mw"] * r["minutes"] / 60.0 for r in as_priced) if as_priced else None
        out[s + "_at_mcpc_usd"] = (sum(r[s + "_mw"] * r[s + "_mcpc"] * r["minutes"] / 60.0 for r in as_priced
                                       if r[s + "_mw"] > 0) if as_priced else None)
    dk, ck = tot("discharged_mwh", kept), tot("charged_mwh", kept)
    out["discharged_carbon_mwh"], out["charged_carbon_mwh"] = dk, ck
    for rate in ("average", "marginal"):
        dt = sum(r["discharged_mwh"] * r[rate + "_kg_per_mwh"] for r in kept if r["discharged_mwh"] > 0) / 1000.0 \
            if kept else None
        ct = sum(r["charged_mwh"] * r[rate + "_kg_per_mwh"] for r in kept if r["charged_mwh"] > 0) / 1000.0 \
            if kept else None
        out["discharge_%s_t" % rate], out["charge_%s_t" % rate] = dt, ct
        out[rate + "_avoided_t"] = tot(rate + "_avoided_t", kept) if kept else None
        out["discharge_%s_kg_per_mwh" % rate] = None if dt is None or dk <= 0 else dt * 1000.0 / dk
        out["charge_%s_kg_per_mwh" % rate] = None if ct is None or ck <= 0 else ct * 1000.0 / ck
    return out


def main():
    try:
        with open(os.path.join(HERE, "run.json"), encoding="utf-8") as f:
            run = json.load(f)
        statements = rows_of("inputs_private_statements.csv")
        public = rows_of("inputs_public.csv")
        shown = {r["ts_utc"]: r for r in rows_of("revenue_intervals.csv")}
        shown_months = {r["month"]: r for r in rows_of("revenue_months.csv")}
        shown_sums = {r["key"]: number(r["value"]) for r in rows_of("revenue_figures.csv")}
        shown_out = sorted(r["day"] for r in rows_of("revenue_days_left_out.csv"))
        minutes = int(run["prices"]["minutes"])
        standard = int(run["marginal"]["standard_utc"])
        step = STEP[statements[0]["freq"]]
        service_of = {e: s for s, e in run["services"]["entities"].items()}
        node, hub, average, cells = {}, {}, {}, {}
        mcpc = {s: {} for s in SERVICES}
        for r in public:
            v = held(r["value"])
            if v is None:
                continue
            if r["role"] == "node_interval":
                node[r["ts_utc"]] = v
            elif r["role"] == "hub_interval":
                hub[r["ts_utc"]] = v
            elif r["role"] == "service_price":
                mcpc[service_of[r["entity"]]][r["ts_utc"]] = v
            elif r["role"] == "carbon_average":
                average[r["ts_utc"]] = v
            elif r["role"] == "carbon_marginal":
                local = datetime.strptime(r["ts_utc"], TS) + timedelta(hours=standard)
                cells.setdefault((local.month, local.hour), []).append(v)
        profile = {k: sum(v) / len(v) for k, v in cells.items()}
        lines = {}
        for r in statements:
            lines.setdefault(r["ts_utc"], {})[r["variable"]] = float(r["value"])
    except (OSError, ValueError, KeyError, IndexError) as exc:
        print("a file beside this one could not be read: %s" % exc)
        return 2
    bad, checked, rows = 0, 0, []
    for t in sorted(lines):
        g = lines[t]
        start = datetime.strptime(t, TS)
        d, c = g["discharged"], g["charged"]
        net = d - c
        p_node, p_hub = mean_inside(node, start, step, minutes), mean_inside(hub, start, step, minutes)
        priced = p_node is not None and p_hub is not None
        hour = start.replace(minute=0, second=0).strftime(TS)
        mine = {"ts_utc": t, "minutes": step, "discharged_mwh": d, "charged_mwh": c, "net_mwh": net,
                "node_usd_per_mwh": p_node if priced else None, "hub_usd_per_mwh": p_hub if priced else None,
                "at_node_usd": net * p_node if priced else None, "at_hub_usd": net * p_hub if priced else None,
                "energy_amount_usd": g["energy_amount"], "as_amount_usd": g.get("as_amount")}
        mine["energy_less_node_usd"] = g["energy_amount"] - net * p_node if priced else None
        whole, total = True, 0.0
        for s in SERVICES:
            mw = g.get("held_" + s, 0.0)
            price = mcpc[s].get(hour)
            mine[s + "_mw"], mine[s + "_mcpc"] = mw, price
            if mw > 0:
                if price is None:
                    whole = False
                else:
                    total += mw * price * step / 60.0
        mine["as_at_mcpc_usd"] = total if whole else None
        mine["as_less_mcpc_usd"] = g["as_amount"] - total if whole and g.get("as_amount") is not None else None
        a = average.get(hour)
        local_std = start + timedelta(hours=standard)
        m = profile.get((local_std.month, local_std.hour))
        idle = d == 0 and c == 0
        mine["average_kg_per_mwh"], mine["marginal_kg_per_mwh"] = a, m
        mine["average_avoided_t"] = 0.0 if idle else (None if a is None else a * net / 1000.0)
        mine["marginal_avoided_t"] = 0.0 if idle else (None if m is None else m * net / 1000.0)
        said = shown.get(t)
        if said is None:
            print("%s is not in revenue_intervals.csv" % t)
            return 1
        local = datetime.fromisoformat(said["local_start"])
        checked += 1
        if not (local.astimezone(timezone.utc).replace(tzinfo=None) == start
                and said["month"] == said["local_start"][:7] and said["day"] == said["local_start"][:10]):
            bad += 1
            print("%s | local_start, month and day | NO" % t)
        mine["month"], mine["day"] = said["month"], said["day"]
        rows.append(mine)
    if len(shown) != len(lines):
        print("revenue_intervals.csv holds %d intervals, the statements %d" % (len(shown), len(lines)))
        return 1
    out_days = sorted({r["day"] for r in rows if r["average_avoided_t"] is None or r["marginal_avoided_t"] is None})
    for r in rows:
        r["day_kept"] = 0.0 if r["day"] in out_days else 1.0
    checked += 1
    if out_days != shown_out:
        bad += 1
        print("the days left out of the CO2 sums: %s, the run wrote %s | NO" % (out_days, shown_out))
    for r in rows:
        said = shown[r["ts_utc"]]
        for name in EACH:
            checked += 1
            if not close(r[name], number(said[name])):
                bad += 1
                print("%s | %s | %r | %r | NO" % (said["ts_utc"], name, r[name], said[name]))
    print("%d interval figures made again (%d figures an interval, the local start and the days left out): %d outside "
          "the tolerance" % (checked, len(EACH), bad))
    months = sorted({r["month"] for r in rows})
    if months != sorted(shown_months):
        print("the months of the intervals are not the months of revenue_months.csv")
        return 1
    keys = [k for k in shown_sums]
    print("where | figure | replication | the run | inside the tolerance")
    for where, mine, theirs in ([(mo, sums([r for r in rows if r["month"] == mo]),
                                  {k: number(shown_months[mo][k]) for k in keys}) for mo in months]
                                + [("all intervals", sums(rows), shown_sums)]):
        for k in keys:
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

REVENUE_DO = r'''
* ERW private run, a battery owner's own statements beside its settlement point's prices, the ancillary services'
* prices and the grid's two carbon rates: the replication in Stata.
* PRIVATE. The files beside this one hold the reader's own figures. License: private.
*
* Not run: Stata is not on the machine that wrote this file (chain 906, 15 December 2026). Its Python mirror,
* replicate.py in this folder, is run by the package's tests and prints N of N figures inside the tolerance.
*
* It reads inputs_private_statements.csv, inputs_public.csv, revenue_intervals.csv and revenue_months.csv beside it,
* and nothing else. Run it from this folder:  do replicate.do
* Method: docs/methods/private_data.md, section 5, in the ERW repository.

clear all
version 16
* the marginal profile's local standard offset in hours, and the length of a price interval in minutes (run.json)
local standard = @STANDARD_UTC@
local minutes = @PRICE_MINUTES@

* the statements: one row an interval, a column a line; a service not held is 0 MW
import delimited using "inputs_private_statements.csv", clear varnames(1) stringcols(_all)
local freq = freq[1]
local step = cond("`freq'" == "PT15M", 15, cond("`freq'" == "PT30M", 30, 60))
keep ts_utc variable value
destring value, replace
reshape wide value, i(ts_utc) j(variable) string
rename value* s_*
foreach line in as_amount held_regup held_regdn held_rrs held_ecrs held_nonspin {
    capture confirm variable s_`line'
    if _rc gen double s_`line' = .
}
foreach s in regup regdn rrs ecrs nonspin {
    replace s_held_`s' = 0 if missing(s_held_`s')
}
gen double start = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
gen double hour = floor(start / 3600000) * 3600000
gen double my_net = s_discharged - s_charged
tempfile work
save `work'

* the point's and the hub's prices put on the interval each lies in: priced only when every price inside is held
foreach role in node hub {
    import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
    keep if role == "`role'_interval"
    destring value, replace
    drop if missing(value)
    gen double t = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
    gen double start = floor(t / (`step' * 60000)) * (`step' * 60000)
    collapse (mean) my_`role' = value (count) held = value, by(start)
    keep if held == `step' / `minutes'
    keep start my_`role'
    merge 1:1 start using `work', keep(using match) nogenerate
    save `work', replace
}
gen byte priced = !missing(my_node) & !missing(my_hub)
gen double my_at_node = my_net * my_node if priced
gen double my_at_hub = my_net * my_hub if priced
gen double my_energy_less = s_energy_amount - my_at_node if priced
save `work', replace

* the services' clearing prices of the hour the interval starts in
import delimited using "inputs_public.csv", clear varnames(1) stringcols(_all)
keep if role == "service_price"
if _N > 0 {
    destring value, replace
    drop if missing(value)
    gen service = lower(subinstr(entity, "ercot:", "", 1))
    replace service = "nonspin" if service == "nspin"
    gen double hour = clock(substr(ts_utc, 1, 10) + " " + substr(ts_utc, 12, 8), "YMDhms")
    keep hour service value
    reshape wide value, i(hour) j(service) string
    rename value* mcpc_*
    merge 1:m hour using `work', keep(using match) nogenerate
}
else {
    use `work', clear
}
gen double my_as = 0
gen byte whole = 1
foreach s in regup regdn rrs ecrs nonspin {
    capture confirm variable mcpc_`s'
    if _rc gen double mcpc_`s' = .
    replace whole = 0 if s_held_`s' > 0 & missing(mcpc_`s')
    replace my_as = my_as + s_held_`s' * mcpc_`s' * `step' / 60 if s_held_`s' > 0 & !missing(mcpc_`s')
}
replace my_as = . if !whole
gen double my_as_less = s_as_amount - my_as
save `work', replace

* the hour's average rate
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
gen byte idle = s_discharged == 0 & s_charged == 0
gen double my_avg_avoided = cond(idle, 0, my_average * my_net / 1000)
gen double my_mar_avoided = cond(idle, 0, my_marginal * my_net / 1000)
save `work', replace

* beside the intervals the run wrote
import delimited using "revenue_intervals.csv", clear varnames(1) asdouble stringcols(1 2 3 4)
merge 1:1 ts_utc using `work', assert(match) nogenerate
assert reldif(my_net, net_mwh) < 0.000001
assert missing(my_at_node) == missing(at_node_usd)
assert reldif(my_at_node, at_node_usd) < 0.000001 if !missing(my_at_node)
assert reldif(my_at_hub, at_hub_usd) < 0.000001 if !missing(my_at_hub)
assert reldif(my_energy_less, energy_less_node_usd) < 0.000001 if !missing(my_energy_less)
assert missing(my_as) == missing(as_at_mcpc_usd)
assert reldif(my_as, as_at_mcpc_usd) < 0.000001 if !missing(my_as)
assert reldif(my_as_less, as_less_mcpc_usd) < 0.000001 if !missing(my_as_less)
assert missing(my_avg_avoided) == missing(average_avoided_t)
assert reldif(my_avg_avoided, average_avoided_t) < 0.000001 if !missing(my_avg_avoided)
assert reldif(my_mar_avoided, marginal_avoided_t) < 0.000001 if !missing(my_mar_avoided)

* the days kept: a day is left out when an interval of it that moved energy lacks a rate
gen byte lacks = missing(my_avg_avoided) | missing(my_mar_avoided)
bysort day: egen byte day_out = max(lacks)
assert day_out == !day_kept

* by month on the grid's clock (the month the run wrote beside each interval)
gen byte one = 1
gen double d_priced = cond(priced, s_discharged, 0)
gen double c_priced = cond(priced, s_charged, 0)
gen double amount_priced = cond(priced, s_energy_amount, 0)
gen double node_priced = cond(priced, my_at_node, 0)
gen double hub_priced = cond(priced, my_at_hub, 0)
gen byte is_as = !missing(my_as)
gen double as_priced_usd = cond(is_as, my_as, 0)
gen byte kept = !day_out
gen double avg_kept = cond(kept, my_avg_avoided, 0)
gen double mar_kept = cond(kept, my_mar_avoided, 0)
collapse (sum) n = one n_priced = priced n_as = is_as d_all = s_discharged c_all = s_charged ///
    amount_all = s_energy_amount d_priced c_priced amount_priced node_priced hub_priced as_priced_usd ///
    n_kept = kept avg_kept mar_kept, by(month)
list, noobs
tempfile months
save `months'

import delimited using "revenue_months.csv", clear varnames(1) asdouble stringcols(1)
merge 1:1 month using `months', assert(match) nogenerate
assert intervals == n
assert priced == n_priced
assert as_priced == n_as
assert carbon_intervals == n_kept
assert reldif(d_all, discharged_all_mwh) < 0.000001
assert reldif(c_all, charged_all_mwh) < 0.000001
assert reldif(amount_all, energy_amount_all_usd) < 0.000001
assert reldif(d_priced, discharged_mwh) < 0.000001
assert reldif(amount_priced, energy_amount_usd) < 0.000001 if priced > 0
assert reldif(node_priced, at_node_usd) < 0.000001 if priced > 0
assert reldif(hub_priced, at_hub_usd) < 0.000001 if priced > 0
assert reldif(as_priced_usd, as_at_mcpc_usd) < 0.000001 if as_priced > 0
assert reldif(avg_kept, average_avoided_t) < 0.000001 if carbon_intervals > 0
assert reldif(mar_kept, marginal_avoided_t) < 0.000001 if carbon_intervals > 0
display "every interval and every monthly figure of the run was made again from the rows beside it"
'''
