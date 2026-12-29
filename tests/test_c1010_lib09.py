"""Chain 1010, Part 2, item LIB-09: why PJM's sources and its total part, in the register of known data faults.

Energy Research Warehouse (ERW). The register said PJM's sources and its total part by 5 to 15 percent in 2,689
hours, cause unknown. The cause, measured on EIA's six-month files: "PJM's generation by fuel sits one hour early to
11 February 2025, each Eastern day turned within itself. EIA's total was mended on 18 August 2020." Between those two
days the total is on time and the sources are not, so they part wherever generation moves fast. The looser test
(15 percent for PJM) is left as it is, by the owner's word.

The register's entry says so with its figures, the entry on PJM's hour gains the same measure, the site's copy says
what the register says, and the method note of the energy mix says it too. With ERW_AUDIT_TABLES set to the folder
of the tables, the last class works every figure out again (about two minutes: three large tables are read).

    python -m unittest tests.test_c1010_lib09 -v
"""

import collections
import datetime as dt
import json
import os
import statistics
import sys
import unittest
import zoneinfo

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import data_faults as df  # noqa: E402

ID, HOUR_ID = "eia930_pjm_sources_and_total_part", "eia930_pjm_fuel_hours_one_hour_early"
EM = chr(0x2014)
TABLES = os.environ.get("ERW_AUDIT_TABLES", "")
SAID = ("PJM's generation by fuel sits one hour early to 11 February 2025, each Eastern day turned within itself. "
        "EIA's total was mended on 18 August 2020.")
NY = zoneinfo.ZoneInfo("America/New_York")
# the spans, as local Eastern days (the last is the last whole day the tables held when they were read, 28 December 2026)
BOTH_EARLY = ("2019-01-01", "2020-08-18")     # the sources and the total turned alike (2019 on: the region is PJM alone)
APART = ("2020-08-18", "2025-02-12")          # the total on time, the sources an hour early
ON_TIME = ("2025-02-12", "2026-12-27")
WIND_EARLY = ("2018-07-01", "2025-02-12")


def flat(v):
    return " ".join(str(v or "").split())


def stamp(day, hour):
    return dt.datetime.combine(day, dt.time(hour), tzinfo=NY).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def days(span):
    d = dt.date.fromisoformat(span[0])
    while d < dt.date.fromisoformat(span[1]):
        yield d
        d += dt.timedelta(days=1)


def rows(folder, table, prefix):
    with open(os.path.join(folder, table + ".csv"), encoding="utf-8") as f:
        for line in f:
            if line.startswith(prefix):
                yield line.rstrip("\n").split(",")


def figures(folder):
    """Every figure the register's entry gives, from the tables: EIA's total and wind for PJM, and the sum of the
    Mid-Atlantic region's sources in the hours the region is PJM alone."""
    total = {r[2]: float(r[3]) for r in rows(folder, "eia930_ba_supply_hourly", "eia930:PJM,net_generation_mw,") if r[3] != ""}
    wind = {r[2]: float(r[3]) for r in rows(folder, "eia930_ba_wind_solar_hourly", "eia930:PJM,net_generation_wind_mw,") if r[3] != ""}
    parts = collections.defaultdict(float)
    for r in rows(folder, "eia930_region_fuel_hourly", "eia930:MIDA,"):
        if r[3] != "" and r[8] == "1":
            parts[r[2]] += float(r[3])
    out = {}

    def edge(span):
        """Wind at the local day's edge: the median of |hour 23 less hour 22| and of |hour 23 less the day's own hour 0|, percent of hour 23."""
        back, own = [], []
        for d in days(span):
            a, b, c = wind.get(stamp(d, 22)), wind.get(stamp(d, 23)), wind.get(stamp(d, 0))
            if None not in (a, b, c) and b > 0:
                back.append(abs(b - a) / b)
                own.append(abs(b - c) / b)
        return round(100 * statistics.median(back), 1), round(100 * statistics.median(own), 1)

    def fit(span):
        """The sources against the total: the median gap at the same stamp and one hour on within the local day (percent), and the
        hours that part by 5 to 15 percent as stamped and with the sources' day turned back by the hour."""
        same, on, part, turned, by = [], [], 0, 0, collections.Counter()
        for d in days(span):
            for h in range(24):
                t0, s = total.get(stamp(d, h)), parts.get(stamp(d, h))
                if t0 is None or t0 <= 0 or s is None:
                    continue
                t1, back = total.get(stamp(d, (h + 1) % 24)), parts.get(stamp(d, (h - 1) % 24))
                same.append(abs(s - t0) / t0)
                if t1 is not None:
                    on.append(abs(s - t1) / t0)
                if 0.05 < abs(s - t0) / t0 <= 0.15:
                    part += 1
                    by[h] += 1
                if back is not None:
                    turned += 0.05 < abs(back - t0) / t0 <= 0.15
        return {"same": round(100 * statistics.median(same), 1), "on": round(100 * statistics.median(on), 1), "part": part, "turned": turned, "hours": len(same),
                "top": [list(x) for x in by.most_common(2)]}

    out["wind_early"], out["wind_on_time"] = edge(WIND_EARLY), edge(ON_TIME)
    out["both_early"], out["apart"], out["on_time"] = fit(BOTH_EARLY), fit(APART), fit(ON_TIME)
    out["years_2020_2024"] = fit(("2020-01-01", "2025-01-01"))["part"]
    # the first local day the total fits the sources one hour on, and the first day they fit at the same stamp again
    def first_day(span, want_on):
        for d in days(span):
            s = [(parts.get(stamp(d, h)), total.get(stamp(d, h)), total.get(stamp(d, (h + 1) % 24))) for h in range(24)]
            s = [x for x in s if None not in x and x[1] > 0]
            if len(s) >= 12 and (statistics.mean(abs(a - c) / b for a, b, c in s) < statistics.mean(abs(a - b) / b for a, b, c in s)) == want_on:
                return d.isoformat()
        return None
    out["total_mended"] = first_day(("2020-07-01", "2020-10-01"), True)
    out["sources_on_time"] = first_day(("2025-01-01", "2025-04-01"), False)
    return out


def said_of(f):
    """The figures as the register's entry prints them."""
    return [
        f"to 17 August 2020 the sources add up to the total at the same hour (median gap {f['both_early']['same']:.1f} percent; {f['both_early']['part']} hours part by 5 to 15 percent from January 2019)",
        f"from 18 August 2020 to 11 February 2025 they fit the total one hour on within the same Eastern day (median gap {f['apart']['on']:.1f} percent, against {f['apart']['same']:.1f} at the same hour)",
        f"from 12 February 2025 the same hour again ({f['on_time']['same']:.1f} percent)",
        f"{f['apart']['part']:,} hours part by 5 to 15 percent from 18 August 2020 to 11 February 2025; with the sources' day turned back by the hour, {f['apart']['turned']}",
        f"the hours of the day with the most are the last of the Eastern day ({dict(map(tuple, f['apart']['top']))[23]}) and 5 in the morning ({dict(map(tuple, f['apart']['top']))[5]})",
        f"{f['on_time']['part']} from 12 February 2025 to 26 December 2026",
        f"{f['years_2020_2024']:,} over 2020 to 2024 on the files as read on 28 December 2026",
        f"the wind at the last hour of the Eastern day stands {f['wind_early'][0]:.1f} percent from the hour before it and {f['wind_early'][1]:.1f} percent from the day's own first hour "
        f"to 11 February 2025, and {f['wind_on_time'][0]:.1f} and {f['wind_on_time'][1]:.1f} percent from 12 February 2025",
    ]


class TheRegister(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.faults = df.read_register()
        cls.entry = next(f for f in cls.faults if f["id"] == ID)
        cls.hour = next(f for f in cls.faults if f["id"] == HOUR_ID)

    def test_the_entry_says_the_cause(self):
        self.assertIn(SAID, flat(self.entry["evidence"]))
        self.assertNotIn("unexplained", flat(self.entry["evidence"]))
        self.assertEqual((self.entry["first"], self.entry["last"]), ("2020-08-18", "2025-02-11"))
        note = flat(self.entry["dates_note"])
        for part in ("18 August 2020", "11 February 2025", "2020 to 2024"):
            self.assertIn(part, note)

    def test_the_looser_test_is_left(self):
        code = open(os.path.join(ROOT, "warehouse", "derived", "mix_profile.py"), encoding="utf-8").read()
        self.assertIn('LOOSE = {"pjm": 0.15}', code)
        self.assertIn("looser test, 15 percent", flat(self.entry["erw_does"]))
        reason = flat(self.entry["resolution_reason"])
        self.assertIn("The looser test is left as it is", reason)
        self.assertIn("rebuild", reason)
        self.assertEqual(self.entry["resolution"], "open")
        self.assertNotIn("waits for a person's ruling", reason)

    def test_the_entry_on_pjms_hour_says_how_the_day_is_turned(self):
        self.assertIn("each Eastern day turned within itself", flat(self.hour["evidence"]))
        self.assertNotIn("cannot be clocked against the sun", flat(self.hour["open"]))
        self.assertEqual((self.hour["first"], self.hour["last"]), ("2018-07-01", "2025-02-11"))

    def test_the_register_is_sound(self):
        tables = set(pd.read_csv(df.COVERAGE, dtype=str, keep_default_na=False)["table"])
        sources = set(pd.read_csv(df.SOURCES, dtype=str, keep_default_na=False)["source"])
        self.assertEqual(df.check(self.faults, tables, sources), [])
        with open(df.REGISTER, encoding="utf-8") as f:
            self.assertNotIn(EM, f.read())


class TheSitesCopy(unittest.TestCase):
    def test_it_says_what_the_register_says(self):
        faults = df.read_register()
        t = df.rows_of(faults, "2026-12-29T00:00:00Z", "2026-12-29")
        self.assertTrue(df.same_as_site(t), "site/data/data_faults.json does not say what the register says")
        with open(df.SITE_FILE, encoding="utf-8") as f:
            site = json.load(f)
        row = next(r for r in site["rows"] if r["id"] == ID)
        self.assertIn(SAID, row["evidence"])
        self.assertEqual((row["first"], row["last"], row["resolution"]), ("2020-08-18", "2025-02-11", "open"))


class TheMethodNote(unittest.TestCase):
    def test_the_note_of_the_energy_mix_says_it_too(self):
        with open(os.path.join(ROOT, "docs", "methods", "generation_mix_hourly.md"), encoding="utf-8") as f:
            note = " ".join(f.read().split())
        self.assertIn(SAID, note)
        self.assertIn("(chain 1010, 29 December 2026)", note)
        self.assertIn("The looser test is left as it is", note)


@unittest.skipUnless(TABLES and all(os.path.exists(os.path.join(TABLES, n + ".csv")) for n in ("eia930_ba_supply_hourly", "eia930_ba_wind_solar_hourly", "eia930_region_fuel_hourly")),
                     "the ERW's tables are not held here (set ERW_AUDIT_TABLES to their folder)")
class TheFiguresFromTheTables(unittest.TestCase):
    def test_every_figure_of_the_entry(self):
        f = figures(TABLES)
        self.assertEqual((f["total_mended"], f["sources_on_time"]), ("2020-08-18", "2025-02-12"))
        entry = next(x for x in df.read_register() if x["id"] == ID)
        words = flat(entry["evidence"]) + " " + flat(entry["dates_note"])
        for part in said_of(f):
            self.assertIn(part, words)
        # the turn explains nearly every hour that parts
        self.assertLess(f["apart"]["turned"], 0.05 * f["apart"]["part"])
        self.assertGreater(f["wind_early"][0], 5 * f["wind_early"][1])
        self.assertGreater(f["wind_on_time"][1], 5 * f["wind_on_time"][0])


if __name__ == "__main__":
    unittest.main()
