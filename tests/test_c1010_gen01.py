"""Chain 1010, item GEN-01 (the words): under the ERCOT solar income table the generator tab says its energy per MW is
about a fifth too high, and sets EIA's plant reports beside its own figure.

Energy Research Warehouse (ERW). "What a generator earns" divides the grid's hourly solar output (EIA-930) by the
nameplate EIA-860M lists as operating that month. In Texas the output counts plants EIA does not yet list as operating
and the megawatts do not. The owner's list (chain 1010, GEN-01) asks for the shape to be scaled to the plants' own
EIA-923 output, and, if that cannot be built, for these words under the ERCOT solar income table: "Energy per MW is
about a fifth too high here. The fleet's output counts plants that EIA does not yet list as operating, and the megawatts
do not. EIA's plant reports give about 2,120 MWh per MW for these months, not 2,538." Its test: 2025 is within 3 percent
of 2,114. No builder is run in this chain, so the words are what is made, and no figure of them is typed.

  1. the page file (site/data/seller_fleet_check.json): 2025 within 3 percent of 2,114 MWh per MW; every run is twelve
     months; the year's output before listing;
  2. the script that writes it (warehouse/derived/seller_fleet_check.py) on a made-up set of tables: a plant listed
     late, a plant that misses a month and a retired plant are left out, and output before listing is counted;
     and, where the tables are on the machine (ERW_TABLES_DIR), the committed file is what the script writes today
     or holds fewer months (skipped otherwise);
  3. site/scripts/test-c1010-gen01.mjs (node, without a build; skipped where node or the site's packages are absent):
     the page drawn, each figure of the sentence worked out again from the two files;
  4. the words in the page's code, and the method note's figures against the file.

    python -m unittest tests.test_c1010_gen01 -v
"""

import csv
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
TABLES = os.environ.get("ERW_TABLES_DIR", "")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def builder():
    spec = importlib.util.spec_from_file_location("seller_fleet_check", os.path.join(ROOT, "warehouse", "derived", "seller_fleet_check.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def page_file():
    return json.loads(src("site", "data", "seller_fleet_check.json"))


class TheFile(unittest.TestCase):
    def test_2025_is_within_3_percent_of_2114(self):
        w = next(x for x in page_file()["cases"]["ercot"]["solar"]["windows"] if (x["from"], x["to"]) == ("2025-01", "2025-12"))
        self.assertLessEqual(abs(w["mwh"] / w["mw"] / 2114 - 1), 0.03, w)

    def test_every_run_is_twelve_months_with_plants_in_it(self):
        ws = page_file()["cases"]["ercot"]["solar"]["windows"]
        self.assertGreaterEqual(len(ws), 1)
        for w in ws:
            a, b = w["from"], w["to"]
            self.assertEqual((int(b[:4]) - int(a[:4])) * 12 + int(b[5:]) - int(a[5:]), 11, w)
            self.assertGreater(w["plants"], 0)
            self.assertGreater(w["mw"], 0)
            self.assertTrue(1000 < w["mwh"] / w["mw"] < 3500, w)

    def test_output_before_listing_is_a_real_share_of_the_fleets(self):
        y = page_file()["cases"]["ercot"]["solar"]["years"][-1]
        self.assertGreater(y["before_listing_mwh"] / y["fleet_mwh"], 0.05)
        self.assertGreater(y["before_listing_plants"], 0)

    def test_the_file_is_small_and_says_where_it_came_from(self):
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "seller_fleet_check.json")), 100_000)
        d = page_file()
        self.assertEqual(len(d["said"]), 3)
        self.assertTrue(all("Retrieved:" in s or "Months " in s for s in d["said"]), d["said"])
        self.assertNotIn(EM, json.dumps(d, ensure_ascii=False))


GEN_HEAD = ["entity", "variable", "ts_utc", "value", "unit", "x_ba_code"]
GENS_HEAD = ["plant_id", "balancing_authority", "energy_source", "nameplate_mw", "operating_year", "operating_month", "retirement_date"]


def write(folder, name, head, rows):
    with open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="") as f:
        f.write("# a made-up table for a test\n# Retrieved: 20260101T000000Z (UTC) by a test\n")
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)


class TheScript(unittest.TestCase):
    def made_up(self, folder):
        """Five solar plants in ERCO, 2024-12 to 2025-12 (thirteen months), 100 MWh a month each unless said.
        1: 100 MW, operating since 2020: counted in both runs.
        2: 50 MW, first operating month 2025-01: not before the run of 2025, so left out of it; output in 2024-12 is
           before its listing.
        3: 80 MW, operating since 2020, no row for 2025-06: left out.
        4: 70 MW, retired 2025-09: left out.
        5: never listed as operating, 30 MWh a month: its output is before listing.
        And plant 6, wind, and plant 7, solar in another balancing authority: not read."""
        months = ["2024-12"] + [f"2025-{k:02d}" for k in range(1, 13)]
        gen = []
        for m in months:
            gen.append([f"eia923m:1:PV:SUN:", "net_generation", f"{m}-01T00:00:00Z", 200.0, "MWh", "ERCO"])
            gen.append([f"eia923m:2:PV:SUN:", "net_generation", f"{m}-01T00:00:00Z", 100.0, "MWh", "ERCO"])
            if m != "2025-06":
                gen.append([f"eia923m:3:PV:SUN:", "net_generation", f"{m}-01T00:00:00Z", 100.0, "MWh", "ERCO"])
            gen.append([f"eia923m:4:PV:SUN:", "net_generation", f"{m}-01T00:00:00Z", 100.0, "MWh", "ERCO"])
            gen.append([f"eia923m:5:PV:SUN:", "net_generation", f"{m}-01T00:00:00Z", 30.0, "MWh", "ERCO"])
            gen.append([f"eia923m:6:WT:WND:", "net_generation", f"{m}-01T00:00:00Z", 999.0, "MWh", "ERCO"])
            gen.append([f"eia923m:7:PV:SUN:", "net_generation", f"{m}-01T00:00:00Z", 999.0, "MWh", "CISO"])
            gen.append([f"eia923m:1:PV:SUN:", "fuel_consumed", f"{m}-01T00:00:00Z", 5.0, "TBtu", "ERCO"])
        write(folder, "eia923_plant_fuel_monthly", GEN_HEAD, gen)
        write(folder, "eia860m_operating_generators", GENS_HEAD, [
            [1, "ERCO", "SUN", 100, 2020, 3, ""], [2, "ERCO", "SUN", 50, 2025, 1, ""], [3, "ERCO", "SUN", 80, 2020, 1, ""],
            [6, "ERCO", "WND", 300, 2015, 1, ""], [7, "CISO", "SUN", 90, 2015, 1, ""]])
        write(folder, "eia860m_retired_generators", GENS_HEAD, [[4, "ERCO", "SUN", 70, 2018, 1, "2025-09-01"]])

    def test_a_made_up_fleet(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.made_up(tmp)
            c = builder().build(tmp)["cases"]["ercot"]["solar"]
        self.assertEqual([(w["from"], w["to"]) for w in c["windows"]], [("2024-12", "2025-11"), ("2025-01", "2025-12")])
        for w in c["windows"]:
            # plant 1 alone: 100 MW, 200 MWh a month
            self.assertEqual((w["plants"], w["mw"], w["mwh"]), (1, 100.0, 2400.0), w)
        # 2025: plants 1 to 5, less plant 3's missing month; before listing: all of plant 5 (never listed); plant 2's
        # first operating month is January, so none of its 2025 output is before listing
        y = c["years"]
        self.assertEqual(len(y), 1)
        self.assertEqual(y[0]["year"], "2025")
        self.assertAlmostEqual(y[0]["fleet_mwh"], 12 * 200 + 12 * 100 + 11 * 100 + 12 * 100 + 12 * 30)
        self.assertAlmostEqual(y[0]["before_listing_mwh"], 12 * 30)
        self.assertEqual(y[0]["before_listing_plants"], 1)

    def test_a_missing_table_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "site", "data"))
            self.assertEqual(builder().main(["--in-dir", tmp, "--site-dir", os.path.join(tmp, "site")]), 1)
            self.assertEqual(os.listdir(os.path.join(tmp, "site", "data")), [])

    @unittest.skipUnless(TABLES and os.path.exists(os.path.join(TABLES, "eia923_plant_fuel_monthly.csv")), "the tables are not on this machine (ERW_TABLES_DIR)")
    def test_the_committed_file_is_what_the_tables_give(self):
        fresh = builder().build(TABLES)["cases"]["ercot"]["solar"]
        held = page_file()["cases"]["ercot"]["solar"]
        by = {(w["from"], w["to"]): w for w in fresh["windows"]}
        for w in held["windows"]:
            f = by.get((w["from"], w["to"]))
            self.assertIsNotNone(f, w)
            # EIA revises a month and adds late reporters: the same run stays within 2 percent
            self.assertLessEqual(abs((f["mwh"] / f["mw"]) / (w["mwh"] / w["mw"]) - 1), 0.02, (w, f))


class ThePage(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are not on this machine")
    def test_the_page_drawn(self):
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-gen01.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-1500:] + (r.stderr or "")[-3000:])
        self.assertIn("ok: ", r.stdout)

    def test_the_words_are_in_the_page_and_no_figure_of_them_is_typed(self):
        page = src("site", "app", "cost-of-power", "seller", "page.tsx")
        self.assertIn("too high here. The fleet&apos;s output counts plants that EIA does not yet list as operating, and the megawatts do not.", page)
        self.assertIn("MWh per MW for these months, not ", page)
        self.assertIn("fleetCheck(", page)
        block = page[page.index("{fleetGap ? ("):page.index("chain 795 (29 November 2026")]
        for typed in ("2,120", "2120", "2,538", "2538", "a fifth", "2,114"):
            self.assertNotIn(typed, block, typed)
        lib = src("site", "lib", "seller", "fleetcheck.ts")
        for typed in ("2,120", "2120", "2,538", "2538", "2,114", "2114"):
            self.assertNotIn(typed, lib, typed)
        # what the page had under the table stands
        self.assertIn("no capacity or ancillary payment is counted", page)  # chain 1010, GEN-12 replaced "nothing is curtailed" in this note
        self.assertIn('data-income-note="1"', page)
        self.assertIn('data-sells-below-zero="caiso"', page)

    def test_no_em_dash(self):
        for p in (("site", "lib", "seller", "fleetcheck.ts"), ("site", "scripts", "test-c1010-gen01.mjs"), ("warehouse", "derived", "seller_fleet_check.py"),
                  ("site", "app", "cost-of-power", "seller", "page.tsx")):
            self.assertNotIn(EM, src(*p), p)


class TheNote(unittest.TestCase):
    def test_the_notes_figures_are_the_files(self):
        note = src("docs", "methods", "generator_earns_algorithm.md")
        line = next(x for x in note.splitlines() if 'id="fleet-check"' in x)
        c = page_file()["cases"]["ercot"]["solar"]
        by = {(w["from"], w["to"]): w for w in c["windows"]}
        a, b = by[("2025-01", "2025-12")], by[("2025-11", "2026-10")]
        self.assertIn(f"For 2025 that is {a['mwh'] / a['mw']:,.0f} MWh per MW ({a['plants']} plants, {a['mw']:,.0f} MW)", line)
        self.assertIn(f"for November 2025 to October 2026, {b['mwh'] / b['mw']:,.0f} ({b['plants']} plants", line)
        y = next(x for x in c["years"] if x["year"] == "2025")
        self.assertIn(f"In 2025, {100 * y['before_listing_mwh'] / y['fleet_mwh']:.1f} percent of the solar output in EIA's plant reports (EIA-923, {y['fleet_mwh'] / 1e6:.1f} million MWh) was made by {y['before_listing_plants']} plants", line)
        self.assertIn("Energy per MW is about a fifth too high here. The fleet's output counts plants that EIA does not yet list as operating, and the megawatts do not. "
                      "EIA's plant reports give about 2,120 MWh per MW for these months, not 2,538.", line)
        self.assertNotIn(EM, line)

    def test_the_notes_page_figures_are_the_snapshots(self):
        # the page's own 2,597 (2025) and 2,538 (November 2025 to October 2026): the fleet's energy per MW by month in
        # the snapshot the page reads
        note = src("docs", "methods", "generator_earns_algorithm.md")
        line = next(x for x in note.splitlines() if 'id="fleet-check"' in x)
        snap = json.loads(src("site", "data", "merchant_snapshot.json"))
        months = snap["isos"]["ercot"]["months"]

        def total(ms):
            return sum(months[m]["solar"]["energy_per_mw"] for m in ms)
        y25 = total([f"2025-{k:02d}" for k in range(1, 13)])
        l12 = total(["2025-11", "2025-12"] + [f"2026-{k:02d}" for k in range(1, 11)])
        self.assertIn(f"where the page's fleet gives {y25:,.0f};", line)
        self.assertIn(f"where the page gives {l12:,.0f}.", line)


if __name__ == "__main__":
    unittest.main()
