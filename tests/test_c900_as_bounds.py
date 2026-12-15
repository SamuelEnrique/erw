"""Chain 900, part C (sessions 21010 and 21011): the battery's ancillary income between two bounds.

The snapshot the page reads (site/data/battery_as_bounds.json) is the builder's output on the warehouse's two tables;
the replication script prints the snapshot's sums from the CSV; the method note's table is the snapshot's; the page
draws the block in the internal view only.
"""

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
SNAP = os.path.join(SITE, "data", "battery_as_bounds.json")
CSV = os.path.join(SITE, "public", "battery", "erw_2026_battery_as_bounds.csv")
MIRROR = os.path.join(SITE, "public", "battery", "erw_2026_battery_as_bounds_replication.py")
DOFILE = os.path.join(SITE, "public", "battery", "erw_2026_battery_as_bounds_replication.do")
BUILDER = os.path.join(ROOT, "warehouse", "derived", "battery_as_bounds.py")
OUT = os.path.join(ROOT, "warehouse", "output")
PAGE = os.path.join(SITE, "app", "cost-of-power", "battery", "page.tsx")
BLOCK = os.path.join(SITE, "app", "cost-of-power", "battery", "AncillaryBounds.tsx")
LIB = os.path.join(SITE, "lib", "battery", "asbounds.ts")
METHOD = os.path.join(ROOT, "docs", "methods", "battery_stack.md")
AWARDS_BESIDE = os.path.join(SITE, "data", "battery_awards_beside.json")


def load_builder():
    spec = importlib.util.spec_from_file_location("battery_as_bounds_c900", BUILDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def snap():
    with open(SNAP, encoding="utf-8") as f:
        return json.load(f)


class Snapshot(unittest.TestCase):
    def test_cases_and_sums(self):
        d = snap()
        self.assertEqual(set(d["cases"]), {f"{s}|{h}" for s in ("foresight", "dayahead") for h in (2, 4, 8)})
        for key, c in d["cases"].items():
            whole = [r for r in c["months"] if r["whole"]]
            self.assertEqual([r["month"] for r in whole], c["whole_months"], key)
            for r in whole:
                self.assertEqual(r["model_days"][0], r["model_days"][1], key)
                self.assertEqual(r["awards_days"][0], r["awards_days"][1], key)
            for side in ("upper", "fleet"):
                parts = sum(c["sums"][side][s] for s in ("regup", "regdn", "rrs", "ecrs", "nspin"))
                self.assertAlmostEqual(parts, c["sums"][side]["ancillary"], delta=0.5, msg=f"{key} {side}: the services sum to the total")
                self.assertAlmostEqual(sum(r[side]["ancillary"] for r in whole), c["sums"][side]["ancillary"], places=2)
            self.assertLessEqual(c["sums"]["fleet"]["ancillary"], c["sums"]["upper"]["ancillary"], key)

    def test_agrees_with_the_awards_line(self):
        """The line under the income table (session 178) holds the same two figures per kW a month over the same months."""
        d, b = snap(), json.load(open(AWARDS_BESIDE, encoding="utf-8"))
        for key, c in d["cases"].items():
            s, h = key.split("|")
            line = b["cases"].get(f"{s}_{h}h")
            if not line or (line["first"], line["last"]) != (c["whole_months"][0], c["whole_months"][-1]):
                continue
            n = len(c["whole_months"])
            self.assertAlmostEqual(c["sums"]["upper"]["ancillary"] / 1000 / n, line["model"], delta=0.0005, msg=key)
            self.assertAlmostEqual(c["sums"]["fleet"]["ancillary"] / 1000 / n, line["fleet"], delta=0.0005, msg=key)

    @unittest.skipUnless(os.path.exists(os.path.join(OUT, "battery_stack_monthly.csv")) and os.path.exists(os.path.join(OUT, "ercot_storage_dam_awards_monthly.csv")),
                         "the two warehouse tables are not on this machine")
    def test_rebuilds_from_the_tables(self):
        cases, _ = load_builder().build(OUT)
        d = snap()
        for key, c in d["cases"].items():
            if cases[key]["whole_months"] != c["whole_months"]:
                self.skipTest(f"the tables on this machine hold other months than the snapshot ({key})")
            for side in ("upper", "fleet"):
                for s, v in c["sums"][side].items():
                    self.assertAlmostEqual(cases[key]["sums"][side][s], v, places=2, msg=f"{key} {side} {s}")


class Replication(unittest.TestCase):
    def test_mirror_prints_the_snapshot(self):
        d = snap()
        c = d["cases"]["foresight|4"]
        out = subprocess.run([sys.executable, MIRROR, CSV], capture_output=True, text=True, check=True).stdout
        line = next(l for l in out.splitlines() if l.strip().startswith("ancillary"))
        up, lo = (float(x) for x in line.split()[1:3])
        self.assertAlmostEqual(up, c["sums"]["upper"]["ancillary"] / 1000, places=2)
        self.assertAlmostEqual(lo, c["sums"]["fleet"]["ancillary"] / 1000, places=2)
        self.assertIn(f"{len(c['whole_months'])}, {c['whole_months'][0]} to {c['whole_months'][-1]}", out)

    def test_csv_header_lines(self):
        with open(CSV, encoding="utf-8") as f:
            lines = f.read().splitlines()
        self.assertTrue(all(l.startswith("#") for l in lines[:4]))
        self.assertTrue(lines[4].startswith("strategy,hours,month,whole,service"))
        dofile = open(DOFILE, encoding="utf-8").read()
        self.assertIn("varnames(5) rowrange(6)", dofile)

    def test_dofile_states_what_the_mirror_printed(self):
        c = snap()["cases"]["foresight|4"]
        dofile = open(DOFILE, encoding="utf-8").read()
        self.assertIn(f"upper (model) {c['sums']['upper']['ancillary'] / 1000:.2f}, lower (fleet) {c['sums']['fleet']['ancillary'] / 1000:.2f}", dofile)


class Page(unittest.TestCase):
    def test_internal_view_only(self):
        page = open(PAGE, encoding="utf-8").read()
        self.assertIn("const asView = internal ? asBounds(", page)
        self.assertIn("{internal && asView ? <AncillaryBounds", page)
        self.assertIn('if (grid !== "ercot"', open(LIB, encoding="utf-8").read())

    def test_method_table_is_the_snapshots(self):
        c = snap()["cases"]["foresight|4"]
        note = open(METHOD, encoding="utf-8").read()
        sec = note[note.index("## Ancillary income between two bounds"):note.index("## The daily run")]
        for s, name in (("regup", "Regulation up"), ("regdn", "Regulation down"), ("rrs", "Responsive Reserve"), ("ecrs", "ECRS"), ("nspin", "Non-Spin"), ("ancillary", "All ancillary services")):
            u, l = c["sums"]["upper"][s] / 1000, c["sums"]["fleet"][s] / 1000
            self.assertIn(f"| {name} | {u:.2f} | {l:.2f} | {100 * l / u:.1f}% |", sec)

    def test_no_em_dash(self):
        for p in (BUILDER, MIRROR, DOFILE, BLOCK, LIB, METHOD, __file__):
            self.assertNotIn(chr(0x2014), open(p, encoding="utf-8").read(), p)


if __name__ == "__main__":
    unittest.main()
