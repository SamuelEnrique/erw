"""Writes the two meter fixtures of this folder (chain 915, session 24001). Every value is made up by the rule below.

    python package/tests/fixtures/private/make_fixtures.py

The files are FIXTURES: invented numbers for the tests of erw.private, not data, not a real home, not a real bill.
No figure in them is quoted anywhere as a real figure. The rule is fixed (no random number), so a second run writes
the same bytes.

fixture_meter.csv           start, kwh: three days of hours in local time, 1 to 3 July 2026
fixture_meter_export.csv    the same hours of the first day in the layout of a utility's export (the Green Button
                            CSV layout: lines of the account above the header row, then TYPE, DATE, START TIME,
                            END TIME, USAGE, UNITS, COST, NOTES). The account lines are invented and say so.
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


def main():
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
