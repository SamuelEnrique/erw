"""Runs every script of this folder in the order they need, then draws the charts and checks the draft against the data. Stops at the first that fails.

    ERW_OUTPUT   must name the warehouse's output folder; the tables are read and never written

Energy Research Warehouse (ERW), chain 1004."""

import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["one_moment", "quietest_day", "one_grid_at_a_time", "by_place", "repair_season", "same_temperature", "shape", "floor_and_peak", "night_floor", "quietest_hour", "gas_night", "gas_fleet", "gas_room", "batteries",
         "bills", "rooftop_solar", "texas_zones", "texas_free_power", "texas_why", "forecasts_graded", "places", "bills_by_state", "texas_nights", "charts", "sums", "sums_pages"]

if __name__ == "__main__":
    for name in ORDER:
        t = time.time()
        r = subprocess.run([sys.executable, os.path.join(HERE, name + ".py")], capture_output=True, text=True, encoding="utf-8")
        print("%-20s exit %d, %.0f s; %s" % (name, r.returncode, time.time() - t, (r.stdout.strip().splitlines() or [""])[-1][:110]), flush=True)
        if r.returncode:
            print(r.stdout[-1500:], r.stderr[-1500:])
            sys.exit(r.returncode)
