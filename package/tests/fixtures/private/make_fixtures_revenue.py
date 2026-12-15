"""Writes the fixtures of the battery revenue run's tests (chain 906, session 22112). Every value is made up by the
rules below; none is a real battery, a real statement, a real price or a real rate.

    python package/tests/fixtures/private/make_fixtures_revenue.py

The files are FIXTURES: invented numbers for the tests of erw.private (package/tests/test_private_revenue.py), not
data. No figure in them is quoted anywhere as a real figure. The rules are fixed (no random number), so a second run
writes the same bytes. The two carbon rates beside them are make_fixtures_large.py's
(fixture_public_carbon_intensity_hourly.csv and fixture_public_epa_avert_marginal_co2_hourly.csv).

fixture_statements.csv      start, discharged_mwh, charged_mwh, energy_usd, as_usd, regup_mw: 15-minute intervals of
                            local time, 1 to 3 July 2026, a made-up battery of 10 MW. Each day it charges 10 MW from
                            02:00 to 03:45 (2.5 MWh an interval) and discharges 8.6 MW from 18:00 to 19:45 (2.15 MWh);
                            every other interval is idle. energy_usd is the net energy at the point's rule price
                            below, plus 0.5 in each interval that moves energy. On days 1 and 3 it holds 5 MW of
                            Regulation Up from 10:00 to 13:45, and as_usd is 5 MW at the rule's clearing price for a
                            quarter of an hour, plus 0.1; as_usd is empty in every other interval.
fixture_public_ercot_rtm_node_prices.csv
                            spp_rtm by 15-minute interval of the three local days: ercot:FIX_RN 20 + 2 x the local hour +
                            the quarter (0 to 3), ercot:HB_HUBAVG 25 + 2 x the local hour. FIX_RN's 19:30 of day 3 is
                            left out. Rows of ercot:OTHER_RN and ercot:HB_NORTH, all 9999, are there to be passed over.
fixture_public_ercot_as_prices.csv
                            mcpc_dam by hour of the three local days: ercot:REGUP 10 + the local hour, with 12:00 of day
                            3 left out; ercot:RRS, all 9999, is passed over.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTE = "# FIXTURE made up for the tests of erw.private (package/tests): invented numbers, not data.\n"
OFFSET = -5     # July's daylight time on the grid's clock


def head(table: str) -> str:
    return (f"# FIXTURE made up for the tests of erw.private (package/tests): invented numbers in the shape of the ERW "
            f"table {table}. Not its rows, not data.\n")


def utc(day: int, hour: int):
    """(day, hour) of July 2026 on the grid's clock, as (UTC day, UTC hour)."""
    h = hour - OFFSET
    return (day + 1, h - 24) if h >= 24 else (day, h)


def stamp(day: int, hour: int, minute: int = 0) -> str:
    d, h = utc(day, hour)
    return f"2026-07-{d:02d}T{h:02d}:{minute:02d}:00Z"


def flows(hour: int):
    """(discharged MWh, charged MWh) of a quarter hour."""
    if hour in (2, 3):
        return 0.0, 2.5
    if hour in (18, 19):
        return 2.15, 0.0
    return 0.0, 0.0


def node_price(hour: int, quarter: int) -> float:
    return 20.0 + 2 * hour + quarter


def regup_price(hour: int) -> float:
    return 10.0 + hour


def plain(x: float) -> str:
    text = f"{x:.6f}".rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


def main():
    rows = [NOTE.replace("not data.", "not data, not a real battery's statements."),
            "start,discharged_mwh,charged_mwh,energy_usd,as_usd,regup_mw\n"]
    for day in (1, 2, 3):
        for hour in range(24):
            for q in range(4):
                d, c = flows(hour)
                energy = (d - c) * node_price(hour, q) + (0.5 if d or c else 0.0)
                held = day in (1, 3) and 10 <= hour <= 13
                as_usd = plain(5 * regup_price(hour) * 0.25 + 0.1) if held else ""
                rows.append(f"2026-07-{day:02d} {hour:02d}:{15 * q:02d},{plain(d)},{plain(c)},{plain(energy)},"
                            f"{as_usd},{'5' if held else ''}\n")
    (HERE / "fixture_statements.csv").write_text("".join(rows), encoding="utf-8", newline="\n")

    table = "ercot_rtm_node_prices"
    out = [head(table), "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,"
                        "vintage,x_point_type\n"]
    for day in (1, 2, 3):
        for hour in range(24):
            for q in range(4):
                ts = stamp(day, hour, 15 * q)
                cells = [("FIX_RN", node_price(hour, q), "RN"), ("HB_HUBAVG", 25.0 + 2 * hour, "HU"),
                         ("OTHER_RN", 9999.0, "RN"), ("HB_NORTH", 9999.0, "HU")]
                for point, value, kind in cells:
                    if (point, day, hour, q) == ("FIX_RN", 3, 19, 2):
                        continue
                    out.append(f"ercot:{point},spp_rtm,{ts},{value},USD/MWh,PT15M,US-TX,ercot_rtm,{point},"
                               f"fixture:made_up,,2026-12-15T00:00:00Z,,{kind}\n")
    (HERE / f"fixture_public_{table}.csv").write_text("".join(out), encoding="utf-8", newline="\n")

    table = "ercot_as_prices"
    out = [head(table), "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,"
                        "vintage\n"]
    for day in (1, 2, 3):
        for hour in range(24):
            ts = stamp(day, hour)
            if (day, hour) != (3, 12):
                out.append(f"ercot:REGUP,mcpc_dam,{ts},{regup_price(hour)},USD/MW-hour,PT1H,US-TX,ercot_dam,REGUP,"
                           "fixture:made_up,,2026-12-15T00:00:00Z,\n")
            out.append(f"ercot:RRS,mcpc_dam,{ts},9999.0,USD/MW-hour,PT1H,US-TX,ercot_dam,RRS,fixture:made_up,,"
                       "2026-12-15T00:00:00Z,\n")
    (HERE / f"fixture_public_{table}.csv").write_text("".join(out), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
