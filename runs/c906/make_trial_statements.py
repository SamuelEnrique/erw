"""Chain 906: writes a MADE-UP battery's statements for the battery revenue run's trial on the real public tables.

    python runs/c906/make_trial_statements.py OUT.csv

1 to 3 October 2026, local time (America/Chicago), 15-minute intervals: a made-up 10 MW battery charges 10 MW from
02:00 to 03:45 and discharges 8.6 MW from 18:00 to 19:45 each day, and holds 5 MW of Regulation Up from 10:00 to
13:45. Its energy amount is a made-up 80 USD per MWh discharged and 20 USD per MWh charged, and its ancillary amount a
made-up 25 USD per interval held. Not a real battery's statements: the answer says so in its third line.
"""
import sys

rows = ["# MADE UP by runs/c906/make_trial_statements.py for a trial of the form: invented numbers, not data.",
        "start,discharged_mwh,charged_mwh,energy_usd,as_usd,regup_mw"]
for day in (1, 2, 3):
    for hour in range(24):
        for q in range(4):
            d, c = (0.0, 2.5) if hour in (2, 3) else ((2.15, 0.0) if hour in (18, 19) else (0.0, 0.0))
            amount = round(80 * d - 20 * c, 6)
            held = 10 <= hour <= 13
            rows.append(f"2026-10-{day:02d} {hour:02d}:{15 * q:02d},{d:g},{c:g},{amount:g},"
                        f"{'25' if held else ''},{'5' if held else ''}")
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(rows) + "\n")
