"""Chain 1010, items IMP-08 and IMP-14 (lane "sit", session 49101): /impact's list of planned projects holds only plants
the model fits.

Energy Research Warehouse (ERW). The list of planned projects in the left box is EIA-860M's planned generators grouped
by plant. It offered offshore wind plants under a model of a wind plant on land (Coastal Virginia Offshore Wind, 2,640
MW, among them), and every planned gas plant, peakers and engines too, under JEDI's natural gas model, which is a
combined cycle plant. A plant whose county EIA leaves blank read ", County".

  1. the rule, on rows made up for this test (no plant's figures): an offshore wind row is left out; a gas plant is kept,
     whole, only when one of its generators is combined cycle; the plants left out are counted;
  2. the page: the read asks for each generator's technology; the gas choice is labelled "Natural gas, combined cycle";
     the count left out is printed beside the list; no "County" is written for a blank county (drawn by node, without a
     build; skipped where node or the site's packages are absent);
  3. on the table, where energy_projects is on the machine (warehouse/output, or the folder ERW_TABLES_DIR names): on the
     rows of EIA-860M's November 2026 edition 37 gas plants are listed and Coastal Virginia is not.

    python -m unittest tests.test_c1010_imp08 -v
"""

import csv
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
PACKAGES = NODE and os.path.isdir(os.path.join(SITE, "node_modules"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
TABLE = os.path.join(TABLES, "energy_projects.csv")
URL = "file:///" + os.path.join(SITE, "lib", "forecast.ts").replace("\\", "/")
JS = """
const F = await import(process.argv[1]);
const fs = await import("node:fs");
const rows = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));
console.log(JSON.stringify({ list: F.groupPlanned(rows), left: F.plannedLeftOut(rows) }));
"""
CC, CT, OFF, ON = "Natural Gas Fired Combined Cycle", "Natural Gas Fired Combustion Turbine", "Offshore Wind Turbine", "Onshore Wind Turbine"


def row(plant, unit, name, mw, tech, technology, state="TX", county="Test", date="2028-06-01"):
    return {"entity_id": f"eia860:{plant}:{unit}", "name": name, "capacity_mw": mw, "tech": tech, "state": state, "county": county, "date": date, "technology": technology}


# rows made up for this test: no plant's own figures
ROWS = [
    row(1, "W1", "Test offshore plant", 800, "wind", OFF, state="VA", county=""),
    row(2, "W1", "Test wind plant on land", 150, "wind", ON),
    row(3, "CC1", "Test combined cycle plant", 400, "natural_gas", CC),
    row(3, "CT1", "Test combined cycle plant", 100, "natural_gas", CT),
    row(4, "CT1", "Test peaker", 90, "natural_gas", CT),
    row(4, "CT2", "Test peaker", 90, "natural_gas", CT),
    row(5, "IC1", "Test engine plant", 18, "natural_gas", "Natural Gas Internal Combustion Engine"),
    row(6, "PV1", "Test solar plant", 120, "solar", "Solar Photovoltaic", county=""),
]


def grouped(rows):
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "rows.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(rows, f)
        p = subprocess.run(["node", "--input-type=module", "-e", JS, URL, path], capture_output=True, text=True, encoding="utf-8", timeout=300)
    if p.returncode != 0:
        raise AssertionError(p.stderr[-2000:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def draw(query, rows):
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "rows.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(rows, f)
        p = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-impact-draw.mjs", query, "a", path],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
    if p.returncode != 0:
        raise AssertionError(p.stderr[-2000:])
    return json.loads(p.stdout)["html"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(NODE, "node is not on this machine")
class TheRule(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = grouped(ROWS)

    def test_what_is_listed(self):
        names = sorted(p["name"] for p in self.g["list"])
        self.assertEqual(names, ["Test combined cycle plant", "Test solar plant", "Test wind plant on land"])

    def test_a_kept_gas_plant_is_whole(self):
        cc = next(p for p in self.g["list"] if p["name"] == "Test combined cycle plant")
        self.assertEqual(cc["mw"], 500)

    def test_the_plants_left_out_are_counted(self):
        left = self.g["left"]
        self.assertEqual(sorted((p["tech"], p["state"], p["name"]) for p in left),
                         [("land_based_wind", "va", "Test offshore plant"), ("natural_gas", "tx", "Test engine plant"), ("natural_gas", "tx", "Test peaker")])

    def test_a_generator_with_no_technology_is_not_taken_for_combined_cycle(self):
        g = grouped([{k: v for k, v in row(9, "G1", "Test gas plant, technology not given", 300, "natural_gas", CC).items() if k != "technology"}])
        self.assertEqual(g["list"], [])
        self.assertEqual(len(g["left"]), 1)


class ThePage(unittest.TestCase):
    def test_the_read_asks_for_the_technology(self):
        self.assertIn("technology:extra->>technology,", src("site", "app", "impact", "page.tsx"))

    def test_the_gas_choice_is_labelled(self):
        self.assertIn('key: "natural_gas", label: "Natural gas, combined cycle"', src("site", "lib", "impact.ts"))

    @unittest.skipUnless(PACKAGES, "node or the site's packages are not on this machine")
    def test_as_drawn(self):
        gas = draw("tech=natural_gas&state=tx", ROWS)
        box = re.search(r'data-field="proj".*?</div>\s*</div>|data-field="proj".*?</p>', gas, re.S).group(0)
        self.assertIn("Test combined cycle plant", box)
        self.assertNotIn("Test peaker", box)
        self.assertNotIn("Test engine plant", box)
        left = re.search(r'<span data-left-out-plants="([0-9]+)"[^>]*>(.*?)</span>', gas, re.S)
        self.assertIsNotNone(left)
        self.assertEqual(left.group(1), "2")
        self.assertIn("2 planned gas plants in this state have no combined cycle generator and are left out", re.sub(r"<[^>]+>", "", left.group(2)))
        self.assertIn(">Natural gas, combined cycle</option>", gas)
        wind = draw("tech=land_based_wind&state=va", ROWS)
        self.assertNotIn("Test offshore plant", wind)
        left = re.search(r'<span data-left-out-plants="([0-9]+)"[^>]*>(.*?)</span>', wind, re.S)
        self.assertEqual(left.group(1), "1")
        self.assertIn("1 planned offshore wind plant in this state is left out", re.sub(r"<[^>]+>", "", left.group(2)))
        # a state with nothing left out says nothing
        self.assertNotIn("data-left-out-plants", draw("tech=land_based_wind&state=tx", ROWS))

    @unittest.skipUnless(PACKAGES, "node or the site's packages are not on this machine")
    def test_no_county_word_for_a_blank_county(self):
        html = draw("tech=utility_pv&state=tx&proj=6-utility_pv", ROWS)
        self.assertIn("Test solar plant", html)
        self.assertNotIn(" County. Sets the size", html)
        self.assertNotIn("Test solar plant, </span>", html)
        self.assertNotIn(",  County", html)
        self.assertNotRegex(html, r'data-project="6-utility_pv">[^<]*County')
        self.assertIn("Sets the size and the first construction year.", html)
        # a county that is given is still written
        html = draw("tech=land_based_wind&state=tx&proj=2-land_based_wind", ROWS)
        self.assertIn("Test County. Sets the size and the first construction year.", html)
        self.assertRegex(html, r'data-project="2-land_based_wind">Test wind plant on land, Test County<')


@unittest.skipUnless(NODE and os.path.exists(TABLE), "energy_projects.csv is not on this machine")
class OnTheTable(unittest.TestCase):
    def test_november_2026(self):
        with open(TABLE, encoding="utf-8", newline="") as f:
            body = [line for line in f if not line.startswith("#")]
        rows = [{"entity_id": r["entity_id"], "name": r["name"], "capacity_mw": r["capacity_mw"], "tech": r["technology_group"], "state": r["state"],
                 "county": r["county"], "date": r["date"], "technology": r["technology"], "vintage": r["vintage"]}
                for r in csv.DictReader(body) if r["kind"] == "planned" and r["technology_group"] in ("wind", "solar", "natural_gas", "geothermal")]
        g = grouped(rows)
        self.assertFalse([p["name"] for p in g["list"] if "Coastal Virginia" in p["name"]])
        self.assertFalse([p["name"] for p in g["list"] if "Offshore" in p["name"]])
        if {r["vintage"] for r in rows} == {"2026-11"}:
            self.assertEqual(sum(1 for p in g["list"] if p["tech"] == "natural_gas"), 37)
            self.assertEqual(sum(1 for p in g["left"] if p["tech"] == "natural_gas"), 74)
            self.assertEqual(sum(1 for p in g["left"] if p["tech"] == "land_based_wind"), 3)


if __name__ == "__main__":
    unittest.main()
