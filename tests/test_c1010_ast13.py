"""Chain 1010, Part 2, item AST-13: the two Daggett units and Waiawa in the register of source faults, EIA's MWh
beside the owner's, held as published, and one line in the build-out's fold.

Energy Research Warehouse (ERW). EIA-860M's inventory of November 2026 gives 4.6 MWh to each of Daggett 2 (131 MW),
Daggett 3 (149 MW) and Waiawa Solar Power Hybrid (36 MW). Their owner's release of 12 January 2023 gives Waiawa
"144 MWh of battery storage"; its release of 18 October 2023 gives Daggett's first two phases 280 MW of energy
storage together and prints no MWh for either unit, so the list's 524 and 596 MWh (four hours of each unit's MW) are
not in the register's evidence: they stand under what is open. The storage tables hold EIA's values.

The fold's line is made from site/data/storage_mwh_as_published.json, which
warehouse/derived/storage_mwh_as_published.py writes from storage_capacity (counted again here when ERW_AUDIT_TABLES
names the tables' folder). The fold is drawn by the page's own component: no request leaves the machine.

    python -m unittest tests.test_c1010_ast13 -v
"""

import csv
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
TABLES = os.environ.get("ERW_AUDIT_TABLES", "")
ID = "eia860m_battery_mwh_three_units"
EM = chr(0x2014)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def flat(v):
    return " ".join(str(v or "").split())


def entry():
    import yaml
    hit = [f for f in yaml.safe_load(src("warehouse", "faults", "faults.yaml"))["faults"] if f.get("id") == ID]
    if len(hit) != 1:
        raise AssertionError(f"the register holds {len(hit)} entries named {ID}")
    return hit[0]


def held():
    return json.loads(src("site", "data", "storage_mwh_as_published.json"))


def num(v):
    return f"{v:,.1f}".rstrip("0").rstrip(".")


def line():
    """The fold's line as the file makes it."""
    us = held()["units"]
    said = [f"{u['name']} ({num(u['mw'])} MW, {num(u['eia_mwh'])} MWh" + (f", where its owner says {num(u['owner_mwh'])} MWh" if u["owner_mwh"] else "") + ")" for u in us]
    return f"Held as EIA lists them: {', '.join(said[:-1])} and {said[-1]}. Each counts under 2 hours. The fault list has the detail."


def text(page):
    page = re.sub(r"</?(?:span|a|strong|em|b|i|code|abbr)(?:\s[^>]*)?>", "", page)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())


class TheRegister(unittest.TestCase):
    def test_the_entry_gives_eias_mwh_beside_the_owners_and_is_held_as_published(self):
        e = entry()
        self.assertEqual(flat(e["status"]), "held_as_published")
        self.assertEqual(flat(e["source"]), "eia:860m")
        ev = flat(e["evidence"])
        for said in ("Daggett 2", "Daggett 3", "Waiawa Solar Power Hybrid", "131 MW", "149 MW", "36 MW", "4.6 MWh", "144 MWh", "280 MW", "Clearway Energy Group",
                     "12 January 2023", "18 October 2023"):
            self.assertIn(said, ev, said)
        for t in ("eia860m_operating_generators", "storage_capacity", "storage_buildout_monthly"):
            self.assertIn(t, flat(e["tables"]))
        self.assertIn("never estimates", flat(e["erw_does"]))

    def test_the_two_figures_not_found_on_the_owners_pages_are_not_evidence(self):
        e = entry()
        for typed in ("524", "596"):
            self.assertNotIn(typed, flat(e["evidence"]))
            self.assertIn(typed, flat(e["open"]))
        self.assertIn("not found", flat(e["open"]))

    def test_the_register_is_sound_and_the_sites_copy_says_the_same(self):
        import data_faults as df
        import pandas as pd
        faults = df.read_register()
        tables = set(pd.read_csv(df.COVERAGE, dtype=str, keep_default_na=False)["table"])
        sources = set(pd.read_csv(df.SOURCES, dtype=str, keep_default_na=False)["source"])
        self.assertEqual(df.check(faults, tables, sources), [])
        self.assertTrue(df.same_as_site(df.rows_of(faults, "2026-12-29T00:00:00Z", "2026-12-29")))
        row = [r for r in json.loads(src("site", "data", "data_faults.json"))["rows"] if r["id"] == ID]
        self.assertEqual(len(row), 1)
        self.assertEqual(row[0]["status"], "held_as_published")
        self.assertNotIn(EM, src("warehouse", "faults", "faults.yaml"))


class TheFile(unittest.TestCase):
    def test_it_holds_the_three_units_as_the_list_gives_them(self):
        f = held()
        self.assertEqual(f["fault"], ID)
        self.assertEqual([(u["name"], u["mw"], u["eia_mwh"], u["owner_mwh"]) for u in f["units"]],
                         [("Daggett 2", 131.0, 4.6, None), ("Daggett 3", 149.0, 4.6, None), ("Waiawa Solar Power Hybrid", 36.0, 4.6, 144)])
        for u in f["units"]:
            self.assertEqual(u["hours"], round(u["eia_mwh"] / u["mw"], 2))
            self.assertLess(u["hours"], 2)
            if u["owner_mwh"]:
                self.assertTrue(u["owner_url"].startswith("https://www.clearwayenergygroup.com/press-releases/"))
        d = f["owner"]["daggett"]
        self.assertEqual(d["storage_mw_together"], sum(u["mw"] for u in f["units"] if u["entity_id"] in d["units"]))   # 280 = 131 + 149
        self.assertIsNone(d["mwh_together"])
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "storage_mwh_as_published.json")), 6_000)

    def test_the_builder_only_reads(self):
        code = src("warehouse", "derived", "storage_mwh_as_published.py")
        for banned in ("requests", "urllib", "anthropic", "import lock", "to_csv", "set_out_dir"):
            self.assertNotIn(banned, code.split('"""', 2)[2], banned)
        self.assertNotIn(EM, code)

    @unittest.skipUnless(TABLES and os.path.exists(os.path.join(TABLES, "storage_capacity.csv")), "ERW_AUDIT_TABLES does not name the tables' folder")
    def test_the_table_says_the_same(self):
        import storage_mwh_as_published as b
        got = b.build(TABLES)
        if got["inventory"] != held()["inventory"]:
            self.skipTest("the table is of another inventory than the file")
        self.assertEqual(got["units"], held()["units"])


class TheFold(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("site/node_modules is not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
            with open(sp, "w", encoding="utf-8") as f:
                json.dump({"draws": [{"id": "fold", "component": "../app/storage/buildout/parts.tsx", "name": "YearTable", "props": {"v": {"measure": "mw", "years": []}}}]}, f)
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                                   cwd=SITE, capture_output=True, text=True, timeout=600)
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError(f"the draw failed: {r.stderr[-1500:]}")
            with open(out, encoding="utf-8") as f:
                cls.fold = json.load(f)["fold"]
        if not isinstance(cls.fold, str):
            raise AssertionError(f"the fold was not drawn: {cls.fold}")

    def test_one_line_in_the_build_outs_fold(self):
        self.assertIn("The numbers behind both charts, year by year", self.fold)
        self.assertEqual(self.fold.count("data-mwh-as-published"), 1)
        inside = re.search(r"<details[^>]*>.*?</details>", self.fold, flags=re.S).group(0)
        self.assertIn("data-mwh-as-published", inside)
        self.assertIn(line(), text(inside))

    def test_the_line_is_the_lists(self):
        self.assertEqual(line(), "Held as EIA lists them: Daggett 2 (131 MW, 4.6 MWh), Daggett 3 (149 MW, 4.6 MWh) and Waiawa Solar Power Hybrid (36 MW, 4.6 MWh, "
                                 "where its owner says 144 MWh). Each counts under 2 hours. The fault list has the detail.")

    def test_it_links_the_owners_release_and_the_fault_list(self):
        at = self.fold.index("data-mwh-as-published")
        p = html.unescape(self.fold[at:self.fold.index("</p>", at)])
        self.assertIn(held()["units"][2]["owner_url"], p)
        self.assertIn(f'href="/data/faults#{ID}"', p)

    def test_no_figure_is_typed_in_the_page(self):
        for code in (src("site", "app", "storage", "buildout", "parts.tsx"), src("site", "lib", "storagefleet.ts")):
            for typed in ("4.6", "131", "149", "144", "Daggett", "Waiawa"):
                self.assertNotIn(typed, code, typed)


if __name__ == "__main__":
    unittest.main()
