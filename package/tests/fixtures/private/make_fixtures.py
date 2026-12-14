"""Writes the two meter fixtures of this folder (chain 915, session 24001) and, since session 24006, the made-up
interval prices set beside them. Every value is made up by the rules below.

    python package/tests/fixtures/private/make_fixtures.py

The files are FIXTURES: invented numbers for the tests of erw.private, not data, not a real home, not a real bill.
No figure in them is quoted anywhere as a real figure. The rule is fixed (no random number), so a second run writes
the same bytes.

fixture_meter.csv           start, kwh: three days of hours in local time, 1 to 3 July 2026
fixture_meter_export.csv    the same hours of the first day in the layout of a utility's export (the Green Button
                            CSV layout: lines of the account above the header row, then TYPE, DATE, START TIME,
                            END TIME, USAGE, UNITS, COST, NOTES). The account lines are invented and say so.
fixture_public_ercot_all_hub_prices_history.csv
                            invented prices in the shape of the ERW table ercot_all_hub_prices_history, by quarter
                            hour, for the meter fixture's three days (local days 1 to 3 July 2026, UTC-5). The rule:
                            20 + the local hour, the same in each quarter, but in the hour of 18:00 the four quarters
                            are 80, 100, 120, 140. The last quarter of day 3 (23:45) is left out, so that one meter
                            hour cannot be priced. A second hub (HB_NORTH) holds day 1 only, one more than the first.
                            Two day-ahead rows of 9999 are there to be passed over.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTE = "# FIXTURE made up for the tests of erw.private (package/tests): invented numbers, not data.\n"


def kwh(day: int, hour: int) -> float:
    """A made-up home: 0.6 kWh an hour at night, 1.1 by day, and an evening rise to 3.4 at 18:00 (3.6 on day 2)."""
    if 16 <= hour <= 20:
        top = 3.6 if day == 2 else 3.4
        return round(top - 0.5 * abs(hour - 18), 2)
    return 1.1 if 7 <= hour <= 15 else 0.6


def price(hour: int, quarter: int) -> float:
    """A made-up hub: 20 + the local hour in every quarter, but 80, 100, 120, 140 across the hour of 18:00."""
    return float(80 + 20 * quarter) if hour == 18 else float(20 + hour)


def prices():
    head = ("# FIXTURE made up for the tests of erw.private (package/tests): invented numbers in the shape of the ERW "
            "table ercot_all_hub_prices_history. Not ERCOT's prices, not data. The last quarter hour of 3 July (local) "
            "is left out on purpose.\n")
    cols = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,retrieved_at,year\n"
    out = [head, cols]

    def row(hub, variable, day, hour, minute, value, freq, market):
        utc_day, utc_hour = (day, hour + 5) if hour + 5 < 24 else (day + 1, hour + 5 - 24)   # local is UTC-5 in July
        ts = f"2026-07-{utc_day:02d}T{utc_hour:02d}:{minute:02d}:00Z"
        out.append(f"ercot:{hub},{variable},{ts},{value},USD/MWh,{freq},US-TX,{market},{hub},fixture:made_up,"
                   "2026-12-14T00:00:00Z,2026\n")

    for day in (1, 2, 3):
        for hour in range(24):
            for quarter in range(4):
                if (day, hour, quarter) == (3, 23, 3):
                    continue
                row("HB_HUBAVG", "spp_rtm", day, hour, 15 * quarter, price(hour, quarter), "PT15M", "ercot_rtm")
    for hour in range(24):
        for quarter in range(4):
            row("HB_NORTH", "spp_rtm", 1, hour, 15 * quarter, price(hour, quarter) + 1.0, "PT15M", "ercot_rtm")
    for hour in (0, 1):
        row("HB_HUBAVG", "spp_dam", 1, hour, 0, 9999.0, "PT1H", "ercot_dam")
    (HERE / "fixture_public_ercot_all_hub_prices_history.csv").write_text("".join(out), encoding="utf-8", newline="\n")


def main():
    prices()
    rows = [NOTE, "start,kwh\n"]
    for day in (1, 2, 3):
        for hour in range(24):
            rows.append(f"2026-07-{day:02d} {hour:02d}:00,{kwh(day, hour)}\n")
    (HERE / "fixture_meter.csv").write_text("".join(rows), encoding="utf-8", newline="\n")
    out = ["Name,FIXTURE PERSON (INVENTED)\n", "Address,1 FIXTURE STREET (INVENTED)\n",
           "Account Number,0000000000\n", "Service,Service 1\n", "\n",
           "TYPE,DATE,START TIME,END TIME,USAGE,UNITS,COST,NOTES\n"]
    for hour in range(24):
        out.append(f"Electric usage,2026-07-01,{hour:02d}:00,{hour:02d}:59,{kwh(1, hour)},kWh,$0.00,\n")
    out.append("Natural gas usage,2026-07-01,00:00,23:59,1.00,therms,$0.00,\n")
    (HERE / "fixture_meter_export.csv").write_text("".join(out), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
