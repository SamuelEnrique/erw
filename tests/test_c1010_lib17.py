"""Chain 1010, item LIB-17 (the words part): under the California and the Mid-Atlantic region views the Grid tool says
that the hours are as EIA stamps them, and which of them stand an hour off.

Energy Research Warehouse (ERW). The region files move no hour. California's demand stands an hour late from June 2022
and its generation from November 2023, both to 2 December 2025 (the register's entry, measured for item LIB-01). PJM's
generation by fuel stands an hour early to 11 February 2025: measured here on solar against the Carolinas', and seen
again in the site's own region files (the Mid-Atlantic's July solar is centred an hour earlier in every year to 2024
than in 2025 and 2026, the Carolinas' does not move). The register gains the entry for PJM; the days on the page are
the site's copies of the register's, and this test fails when they part.

Setting the hours right in the region files (warehouse/derived/region_files.py) needs a rebuild. When that is done the
files no longer hold the stamped hours and test_the_sites_own_region_files_show_it fails: the sentence under the views
is then to say what was set right, in the same commit as the files.

    python -m unittest tests.test_c1010_lib17 -v
"""

import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import data_faults as df  # noqa: E402

EM = chr(0x2014)
CAL = "Hours are as EIA stamps them. California's demand stands an hour late from June 2022 and its generation from November 2023, both to 2 December 2025."
MIDA = "Hours are as EIA stamps them. PJM's generation by fuel stands an hour early to 11 February 2025."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def flat(v):
    return " ".join(str(v or "").split())


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError((r.stdout + r.stderr)[-1500:])
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def july_centre(code):
    """{year: the centre of July's average day of solar, in hours of the local clock} from a region's page file."""
    f = json.loads(src("site", "data", "regions", "mix", f"{code}.json"))
    out = {}
    for m, p in f["months"].items():
        s = (p.get("avg") or {}).get("solar")
        if m.endswith("-07") and s and sum(v or 0 for v in s) > 0:
            out[m[:4]] = sum((h + 0.5) * (v or 0) for h, v in enumerate(s)) / sum(v or 0 for v in s)
    return out


class TheRegister(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.faults = {f["id"]: f for f in df.read_register()}

    def test_pjms_early_hours_are_an_entry(self):
        e = self.faults["eia930_pjm_fuel_hours_one_hour_early"]
        self.assertEqual((e["last"], e["status"], e["resolution"]), ("2025-02-11", "held_as_published", "open"))
        ev = flat(e["evidence"])
        for part in ("Duke Energy Carolinas", "11 February 2025", "12 February", "Measured on solar"):
            self.assertIn(part, ev)
        self.assertIn("rebuild", flat(e["resolution_reason"]))

    def test_the_register_is_sound_and_the_sites_copy_says_what_it_says(self):
        import pandas as pd
        faults = df.read_register()
        tables = set(pd.read_csv(df.COVERAGE, dtype=str, keep_default_na=False)["table"])
        sources = set(pd.read_csv(df.SOURCES, dtype=str, keep_default_na=False)["source"])
        self.assertEqual(df.check(faults, tables, sources), [])
        self.assertTrue(df.same_as_site(df.rows_of(faults, "2026-12-29T00:00:00Z", "2026-12-29")), "site/data/data_faults.json does not say what the register says")
        with open(df.REGISTER, encoding="utf-8") as f:
            self.assertNotIn(EM, f.read())


class TheDays(unittest.TestCase):
    def test_the_sites_days_are_the_registers(self):
        faults = {f["id"]: f for f in df.read_register()}
        code = src("site", "lib", "stampedhours.ts")
        got = dict(re.findall(r'(\w+): "(\d{4}-\d\d-\d\d)"', code))
        cal, pjm = faults["eia930_ciso_hours_one_hour_late"], faults["eia930_pjm_fuel_hours_one_hour_early"]
        self.assertEqual((got["demandLateFrom"], got["lateTo"]), (cal["first"], cal["last"]))
        self.assertEqual(got["fuelEarlyTo"], pjm["last"])
        # generation: the register's note names the day, and the warehouse's correction starts in the hour before it (UTC)
        self.assertEqual(got["generationLateFrom"], "2023-11-01")
        self.assertIn("1 November 2023", flat(cal["dates_note"]))
        self.assertIn('LATE_FROM = "2023-10-31T23:00:00Z"', src("warehouse", "derived", "caiso_join.py"))
        self.assertNotIn(EM, code)

    def test_no_day_is_typed_in_the_words(self):
        for path in (("site", "components", "grid", "StampedHours.tsx"), ("site", "app", "grid", "RegionTool.tsx")):
            code = src(*path)
            for typed in ("June 2022", "November 2023", "2 December 2025", "11 February 2025"):
                self.assertNotIn(typed, code, (path, typed))


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got = draw([{"id": c, "component": "../components/grid/StampedHours.tsx", "name": "StampedHours", "props": {"code": c}} for c in ("CAL", "MIDA", "CAR", "TEX")])
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k}: {v}")

    def words(self, code):
        m = re.search(r'<p[^>]*data-stamped-hours="' + code + r'"[^>]*>([\s\S]*?)</p>', self.got[code])
        return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", m.group(1)))).strip() if m else None

    def test_california_and_the_mid_atlantic_say_it(self):
        self.assertEqual(self.words("CAL"), CAL)
        self.assertEqual(self.words("MIDA"), MIDA)

    def test_no_other_region_says_it(self):
        for code in ("CAR", "TEX"):
            self.assertIsNone(self.words(code), code)
            self.assertNotIn("as EIA stamps them", self.got[code])

    def test_the_region_tool_draws_it_under_its_views(self):
        page = src("site", "app", "grid", "RegionTool.tsx")
        at = page.index("<StampedHours code={code} />")
        self.assertGreater(at, page.index("<RegionTradeView region={region}"))
        self.assertLess(at, page.index("<RegionDecisions region={region} />"))
        self.assertIn('import { StampedHours } from "@/components/grid/StampedHours";', page)


class TheFiles(unittest.TestCase):
    def test_the_sites_own_region_files_show_it(self):
        why = "the region files no longer hold the hours as EIA stamps them: the sentence under the views is to change with them (LIB-17, the rebuild)"
        mida, car, cal = july_centre("mida"), july_centre("car"), july_centre("cal")
        early = [y for y in mida if y <= "2024"]
        self.assertGreaterEqual(len(early), 5)
        for y in early:
            self.assertGreater(min(mida["2025"], mida["2026"]) - mida[y], 0.8, f"{y}: {why}")
        self.assertLess(max(car.values()) - min(car.values()), 0.25)          # the neighbour's sun does not move
        # California: July of 2024 and 2025 an hour later than July 2026 and than 2022 and 2023
        for y in ("2024", "2025"):
            self.assertGreater(cal[y] - cal["2026"], 0.7, f"{y}: {why}")
            self.assertGreater(cal[y] - cal["2023"], 0.7, f"{y}: {why}")
        self.assertLess(abs(cal["2022"] - cal["2026"]), 0.2)


class TheMethodNote(unittest.TestCase):
    def test_the_note_says_which_hours_and_how_they_were_measured(self):
        note = " ".join(src("docs", "methods", "regions_pages.md").split())
        self.assertIn("## The hours are as EIA stamps them (chain 1010", note)
        self.assertIn(CAL.split(". ", 1)[1], note)
        self.assertIn(MIDA.split(". ", 1)[1], note)
        self.assertIn("waits for a rebuild", note)
        self.assertNotIn(EM, note)


if __name__ == "__main__":
    unittest.main()
