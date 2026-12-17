"""Whether a weekly page file of the forecast is due (chain 900, session 21037, Samuel's word of 17 December 2026).

The longer backtests (site/data/predict/long_backtest.json and long_price.json) are built on Sundays (UTC) only, as a
year's score moves only as new days come in. Their Sunday build reaches main only with that day's page files. When the
push guard refuses them (wip/red-dm-YYYY-MM-DD), the next run starts again from main's older copy, the daily place files
move on, and tests/test_predict.py's rule (the place files within a week of the weekly file) fails on every later run
until a Sunday passes: from 13 to 16 December 2026 main's copy was built on 30 November, and the gap grew to 16 days.
So the weekly file is also built on any day the copy on disk was built more than 7 days ago, or carries no build time,
or cannot be read. On a day it is not due, nothing changes.

Usage: python warehouse/predict/weekly_due.py FILE [WEEKDAY]   (WEEKDAY is `date -u +%u`, 7 for Sunday)
Exit 0: due (build it); exit 1: not due. Prints the reason in one line.
"""
import datetime as dt
import json
import sys

MAX_DAYS = 7


def due(path, weekday, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    if str(weekday) == "7":
        return True, "Sunday (UTC), the weekly build"
    try:
        with open(path, encoding="utf-8") as f:
            built = json.load(f).get("built")
    except (OSError, ValueError) as exc:
        return True, f"{path} cannot be read ({type(exc).__name__}): built today"
    if not built:
        return True, f"{path} carries no build time: built today"
    try:
        when = dt.datetime.fromisoformat(str(built).replace("Z", "+00:00"))
    except ValueError:
        return True, f"{path} has a build time that is not a time ({built}): built today"
    if when.tzinfo is None:
        when = when.replace(tzinfo=dt.timezone.utc)
    age = (now - when).total_seconds() / 86400
    if age > MAX_DAYS:
        return True, f"{path} was built {built}, {age:.1f} days ago (more than {MAX_DAYS}): built today"
    return False, f"{path} was built {built}, {age:.1f} days ago: not due until Sunday"


if __name__ == "__main__":
    ok, why = due(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else dt.datetime.now(dt.timezone.utc).isoweekday())
    print(f"weekly_due: {why}")
    sys.exit(0 if ok else 1)
