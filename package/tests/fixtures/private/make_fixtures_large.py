"""Writes the fixtures of the large-load run's tests (chain 906, session 22105). Every value is made up by the rules
below; none is a real load, a real contract, a real rate or a real wait.

    python package/tests/fixtures/private/make_fixtures_large.py

The files are FIXTURES: invented numbers for the tests of erw.private (package/tests/test_private_large.py), not data.
No figure in them is quoted anywhere as a real figure. The rules are fixed (no random number), so a second run writes
the same bytes. The hub's prices beside them are make_fixtures.py's (fixture_public_ercot_all_hub_prices_history.csv).

fixture_large_load.csv      start, kw: 15-minute intervals of local time, 1 to 3 July 2026. 50,000 kW, but 60,000
                            from 12:00 to 17:45 on day 2 and 20,000 from 18:00 to 18:45 on day 3.
fixture_contract_large.csv  contract_price 40 USD/MWh and contract_share 50 pct from 1 July 2026, contract_price 60
                            from 3 July 2026 (00:00 UTC, so 19:00 of 2 July on the local clock), contract_mw 60 MW
                            (a term the large-load run does not read).
fixture_public_carbon_intensity_hourly.csv
                            eia930:ERCO intensity_demand for each UTC hour of the load's three local days: 300 + 10 x
                            the local hour (UTC-5 in July). The hour of 03:00 on day 2 is left out. Rows of another
                            variable and another balancing authority, all 9999, are there to be passed over.
fixture_public_epa_avert_marginal_co2_hourly.csv
                            avert:texas co2_rate_marginal for the first day of each month of 2023, every local standard
                            hour (UTC-6): 400 + the hour + the month; July holds its second day too, 20 higher, so that
                            July's mean is 10 above its first day. Rows of avert:california, all 9999, are passed over.
fixture_public_interconnection_durations_summary.csv
                            lbnl_durations:ercot for 2024 and 2025, and a 2026 row of projects only (no median, so not
                            the newest year with a median). Rows of lbnl_durations:pjm, all 9999, are passed over.
fixture_public_ercot_large_load_status.csv
                            ercot:large_load from two reports, 21 May and 19 June 2026, and a variable the run does
                            not read (9999).
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTE = "# FIXTURE made up for the tests of erw.private (package/tests): invented numbers, not data.\n"


def head(table: str) -> str:
    return (f"# FIXTURE made up for the tests of erw.private (package/tests): invented numbers in the shape of the ERW "
            f"table {table}. Not its rows, not data.\n")


def load_kw(day: int, hour: int) -> int:
    if day == 2 and 12 <= hour <= 17:
        return 60000
    if day == 3 and hour == 18:
        return 20000
    return 50000


def utc(day: int, hour: int, offset: int):
    """(day, hour) of July 2026 on a clock offset hours from UTC, as (UTC day, UTC hour)."""
    h = hour - offset
    return (day + 1, h - 24) if h >= 24 else ((day - 1, h + 24) if h < 0 else (day, h))


def main():
    rows = [NOTE, "start,kw\n"]
    for day in (1, 2, 3):
        for hour in range(24):
            for q in range(4):
                rows.append(f"2026-07-{day:02d} {hour:02d}:{15 * q:02d},{load_kw(day, hour)}\n")
    (HERE / "fixture_large_load.csv").write_text("".join(rows), encoding="utf-8", newline="\n")

    terms = [NOTE.replace("not data.", "not data, not a real contract."), "term,value,unit,from\n",
             "contract_price,40,USD/MWh,2026-07-01\n", "contract_share,50,pct,2026-07-01\n",
             "contract_mw,60,MW,2026-07-01\n", "contract_price,60,USD/MWh,2026-07-03\n"]
    (HERE / "fixture_contract_large.csv").write_text("".join(terms), encoding="utf-8", newline="\n")

    table = "carbon_intensity_hourly"
    out = [head(table), "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,"
                        "vintage,ba\n"]
    for day in (1, 2, 3):
        for hour in range(24):
            d, h = utc(day, hour, -5)
            ts = f"2026-07-{d:02d}T{h:02d}:00:00Z"
            if (day, hour) != (2, 3):
                out.append(f"eia930:ERCO,intensity_demand,{ts},{300 + 10 * hour}.0,kgCO2/MWh,PT1H,US-TX,,,"
                           f"fixture:made_up,,2026-12-14T00:00:00Z,,erco\n")
            out.append(f"eia930:ERCO,intensity_generation,{ts},9999.0,kgCO2/MWh,PT1H,US-TX,,,fixture:made_up,,"
                       f"2026-12-14T00:00:00Z,,erco\n")
            out.append(f"eia930:CISO,intensity_demand,{ts},9999.0,kgCO2/MWh,PT1H,US-CA,,,fixture:made_up,,"
                       f"2026-12-14T00:00:00Z,,ciso\n")
    (HERE / f"fixture_public_{table}.csv").write_text("".join(out), encoding="utf-8", newline="\n")

    table = "epa_avert_marginal_co2_hourly"
    out = [head(table), "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,"
                        "vintage\n"]
    days_in = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def stamp(month, day, hour, offset):
        h = hour - offset   # local standard to UTC
        if h >= 24:
            h -= 24
            day += 1
            if day > days_in[month - 1]:
                day, month = 1, month + 1
        return f"2023-{month:02d}-{day:02d}T{h:02d}:00:00Z" if month <= 12 else f"2024-01-{day:02d}T{h:02d}:00:00Z"

    for month in range(1, 13):
        for day in ((1, 2) if month == 7 else (1,)):
            for hour in range(24):
                value = 400 + hour + month + (20 if day == 2 else 0)
                out.append(f"avert:texas,co2_rate_marginal,{stamp(month, day, hour, -6)},{value}.0,kgCO2/MWh,PT1H,,,"
                           f"\"Texas AVERT region, 2023 fleet\",fixture:made_up,,2026-12-14T00:00:00Z,\n")
    for hour in range(24):
        out.append(f"avert:california,co2_rate_marginal,{stamp(1, 1, hour, -8)},9999.0,kgCO2/MWh,PT1H,,,"
                   f"\"California AVERT region, 2023 fleet\",fixture:made_up,,2026-12-14T00:00:00Z,\n")
    (HERE / f"fixture_public_{table}.csv").write_text("".join(out), encoding="utf-8", newline="\n")

    table = "interconnection_durations_summary"
    out = [head(table), "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,"
                        "vintage\n"]
    years = {2024: [("median_months", 30.0, "month"), ("p25_months", 20.0, "month"), ("p75_months", 45.0, "month"),
                    ("projects", 100.0, "count"), ("median_months_5y", 33.0, "month"), ("projects_5y", 400.0, "count")],
             2025: [("median_months", 36.5, "month"), ("p25_months", 24.0, "month"), ("p75_months", 50.25, "month"),
                    ("projects", 120.0, "count"), ("median_months_5y", 34.0, "month"),
                    ("projects_5y", 450.0, "count")],
             2026: [("projects", 7.0, "count")]}
    for year, cells in years.items():
        for variable, value, unit in cells:
            out.append(f"lbnl_durations:ercot,{variable},{year}-01-01T00:00:00Z,{value},{unit},P1Y,US,,ERCOT,"
                       "fixture:made_up,,2026-12-14T00:00:00Z,\n")
    out.append("lbnl_durations:pjm,median_months,2025-01-01T00:00:00Z,9999.0,month,P1Y,US,,PJM,fixture:made_up,,"
               "2026-12-14T00:00:00Z,\n")
    (HERE / f"fixture_public_{table}.csv").write_text("".join(out), encoding="utf-8", newline="\n")

    table = "ercot_large_load_status"
    out = [head(table), "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,"
                        "vintage,x_month_as_written,x_document\n"]
    reports = {"2026-05-21": [("approved_to_energize_mw", 7000.0, "MW"), ("observed_simultaneous_peak_mw", 3500.0, "MW")],
               "2026-06-19": [("approved_to_energize_mw", 7500.0, "MW"),
                              ("observed_nonsimultaneous_peak_mw", 5000.0, "MW"),
                              ("observed_simultaneous_peak_mw", 3600.0, "MW"), ("new_submissions_count", 40.0, "count"),
                              ("not_read_by_the_run_mw", 9999.0, "MW")]}
    for day, cells in reports.items():
        for variable, value, unit in cells:
            out.append(f"ercot:large_load,{variable},{day}T00:00:00Z,{value},{unit},P1M,US-TX,,,fixture:made_up,,"
                       f"2026-12-14T00:00:00Z,,{day[:7]},fixture.pdf\n")
    (HERE / f"fixture_public_{table}.csv").write_text("".join(out), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
