"""Research: the marginal CO2 rate of an hour, read the one way the ERW reads it (chain 910, session 23027).

Energy Research Warehouse (ERW). Three written answers give tons of CO2 at two rates, the grid's average rate in the hour
(carbon_intensity_hourly, EIA-930) and a marginal rate, so the reader of the marginal rate lives here once.

The table is epa_avert_marginal_co2_hourly (warehouse/connectors/epa_avert.py, docs/methods/avert_marginal.md): the
marginal rate of each hour of 2023, by AVERT's own displacement, for AVERT's Texas and California regions, kg CO2 per
MWh of fossil generation displaced. An hour of any other year is given the mean of 2023's hours with the same month and
the same local standard hour (UTC-6 in Texas, UTC-8 in California): the decision record's own rule
(docs/methods/battery_carbon.md, section 7; warehouse/derived/battery_carbon_marginal.py profile), 288 values a region,
each the mean of 28 to 31 hours. Nothing is filled: a region whose 288 cells are not all held is NoData.

What the rate is not, and every card that uses it says so: it is the 2023 fossil fleet's rate (AVERT models fossil
units only, so an hour in which curtailed wind or solar, or hydro, would answer a change in load is still given a fossil
unit's rate); it is by hour of day and month, not hour by hour; it is short-run. EPA: for quick estimates, "not a tool
for emissions accounting". Only ERCOT (avert:texas) and CAISO (avert:california) are held: any other grid is NoData by
name.
"""

import re

import pandas as pd

from research_common import NoData, read_table

TABLE = "epa_avert_marginal_co2_hourly"
VARIABLE = "co2_rate_marginal"
REGION = {"ERCOT": "avert:texas", "CAISO": "avert:california"}
STANDARD_UTC = {"avert:texas": -6, "avert:california": -8}      # the regional data file's hours are local standard time
CELLS = 288                                                     # 12 months x 24 local standard hours
WORDS = ("EPA AVERT's marginal rate for the hour's month and local standard hour (the 2023 fossil fleet; "
         "epa_avert_marginal_co2_hourly, co2_rate_marginal)")
CAVEAT = ("The marginal rate is EPA AVERT's for the 2023 fossil fleet, by hour of day and month, not hour by hour; AVERT models fossil units "
          "only, so an hour in which curtailed wind or solar would answer a change in load is still given a fossil unit's rate. EPA calls "
          "its rates quick estimates, not emissions accounting.")
_cache = {}


def asked(question):
    """True when the question asks for a marginal rate (the word, or "both rates")."""
    w = " " + " ".join(re.sub(r"[^a-z0-9]+", " ", (question or "").lower()).split()) + " "
    return " marginal" in w or " both rates " in w or " two rates " in w or " each rate " in w


def not_held(grid):
    return (f"no marginal CO2 rate is held for {grid}: EPA AVERT's hourly table ({TABLE}) holds Texas (ERCOT) and California (CAISO) only, "
            "and no other marginal rate is in the warehouse")


def profile(grid, in_dir=None):
    """({(month, local standard hour): mean kg CO2 per MWh of 2023's hours}, the newest read of the rows, the fewest and the most hours
    behind a cell) for ERCOT or CAISO. NoData for any other grid, for a table not on the machine, and for a region without all 288 cells."""
    if grid not in REGION:
        raise NoData(not_held(grid))
    key = (grid, in_dir)
    if key in _cache:
        return _cache[key]
    entity = REGION[grid]
    try:
        d = read_table(TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                       keep=lambda c: (c["entity"] == entity) & (c["variable"] == VARIABLE) & (c["value"] != ""))
    except NoData:      # the table's file is not in the folder: said as what it means for the question, and without the folder's path
        raise NoData(f"the marginal rate is read from EPA AVERT's hourly table ({TABLE}), and that table is not on this machine; "
                     "the same figure at the grid's average rate can be asked for without it") from None
    d = d.drop_duplicates("ts_utc", keep="last")
    if d.empty:
        raise NoData(f"{TABLE} holds no row of {entity} ({VARIABLE})")
    t = pd.to_datetime(d["ts_utc"], utc=True) + pd.Timedelta(hours=STANDARD_UTC[entity])
    g = d.assign(m=t.dt.month.values, h=t.dt.hour.values, v=d["value"].astype(float)).groupby(["m", "h"])["v"].agg(["mean", "size"])
    if len(g) != CELLS:
        raise NoData(f"{TABLE} holds {len(g)} of the {CELLS} months and local hours of {entity}; no marginal rate is given from a part of the year")
    out = ({k: float(v) for k, v in g["mean"].items()}, d["retrieved_at"].max(), int(g["size"].min()), int(g["size"].max()))
    _cache[key] = out
    return out


def rates(grid, hours, in_dir=None):
    """(a Series of the marginal rate, kg CO2 per MWh, indexed by the UTC hours given as 'YYYY-MM-DDTHH:00:00Z' strings; the newest read
    of the table's rows). Every hour given gets a rate: the profile holds every month and local hour, or profile() has refused."""
    cells, read, _lo, _hi = profile(grid, in_dir)
    hours = list(hours)
    local = pd.to_datetime(pd.Series(hours), utc=True) + pd.Timedelta(hours=STANDARD_UTC[REGION[grid]])
    vals = [cells[(m, h)] for m, h in zip(local.dt.month.values, local.dt.hour.values)]
    return pd.Series(vals, index=hours, dtype=float), read
