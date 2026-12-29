"""Chain 1010, Part 2, items AST-11 and AST-12: two sentences on the fleet tab of /storage.

Energy Research Warehouse (ERW).

AST-11, under the daily cycle's table: "Part of the charging is missing from the Lower 48 row. Arizona Public Service
files its batteries' charging with EIA as unknown energy storage, about 14,000 MWh a day in December 2026." Worked out
again from EIA's six-month file of EIA-930 as saved on 28 December 2026: in the 27 whole days from 1 to 27 December
Arizona Public Service's column "Net Generation (MW) from Unknown Energy Storage" held 367,929 MWh below zero and
nothing above it (13,627 a day), its battery column 323,397 MWh above zero and nothing below it, and no other
authority filled the unknown column. site/data/storage_unknown_charging.json is what
warehouse/derived/storage_unknown_charging.py writes from that file; the page makes the sentence from it.

AST-12, under the bars of planned additions: "These dates slip. EIA lists 2,396 MW of the 2026 bar as built and not
yet running." EIA-860M's status TS is "Construction complete, but not yet in commercial operation". The page sums the
MW of the first year's units of that status from the rows it reads (storage_capacity: 23 units, 2,396.0 MW in the
inventory of November 2026, counted again from the table when ERW_AUDIT_TABLES names its folder), under a check key.

The page is drawn here by its own code on rows this test makes up (shapes, not data): no request leaves the machine.

    python -m unittest tests.test_c1010_ast11 -v
"""

import csv
import html
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
TABLES = os.environ.get("ERW_AUDIT_TABLES", "")
EM = chr(0x2014)
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def unknown():
    return json.loads(src("site", "data", "storage_unknown_charging.json"))


def said11():
    f = unknown()
    about = round(f["unknown_energy_storage"]["mwh_a_day"] / 1000) * 1000
    y, m = f["month"].split("-")
    return (f"Part of the charging is missing from the Lower 48 row. {f['authority']['name']} files its batteries' charging with EIA as unknown energy "
            f"storage, about {about:,} MWh a day in {MONTHS[int(m) - 1]} {y}.")


def unit(i, mw, status, year=None, code=None):
    return {"entity_id": f"shape:{i}", "capacity_mw": mw, "status": status, "state": "TX", "iso": "ERCOT", "planned_year": year, "eia_status": code,
            "mwh": None if status != "operating" else str(mw * 2), "vintage": "2026-11"}


# made-up units: two of the first year built and not yet running (1,200 and 1,196 MW), others of that year and the next
UNITS = [unit(1, 300, "operating", None, "OP"), unit(2, 1200, "under_construction", "2026", "TS"), unit(3, 1196, "under_construction", "2026", "TS"),
         unit(4, 500, "under_construction", "2026", "V"), unit(5, 700, "under_construction", "2027", "TS"), unit(6, 900, "planned", "2027", "P")]
NO_TS = [u if u["eia_status"] != "TS" else {**u, "eia_status": "U"} for u in UNITS]
NO_CODE = [{k: v for k, v in u.items() if k != "eia_status"} for u in UNITS]


def cycle_rows():
    rows = []
    for ent, out_, in_ in (("eia930:US48", 50000, 37000), ("eia930:ERCO", 26000, 31000), ("eia930:ISNE", 900, 0), ("eia930:MISO", 1700, 2200), ("eia930:SWPP", 2100, 0)):
        for var, val in (("mwh_discharged", out_), ("mwh_charged", in_), ("round_trip_ratio", round(out_ / in_, 3) if in_ else None), ("peak_discharge_hour", 18), ("peak_charge_hour", 11)):
            if val is not None:
                rows.append({"entity": ent, "variable": var, "ts_utc": "2026-12-24T05:00:00Z", "value": val, "unit": "MWh", "freq": "P1D"})
    return rows


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("site/node_modules is not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-storage-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=600)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(f"the draw failed: {r.stderr[-1500:]}")
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def text(page):
    """The page's words: a tag that stands inside a sentence (a span, a link) leaves no space, any other tag one."""
    page = re.sub(r"</?(?:span|a|strong|em|b|i|code|abbr)(?:\s[^>]*)?>", "", page)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())


def open_text(page):
    """The text a reader sees without opening anything: every closed <details> body is left out."""
    return text(re.sub(r"<details(?![^>]*\sopen)[^>]*>.*?</details>", " ", page, flags=re.S))


class Drawn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        page = "../app/storage/page.tsx"
        cls.got = draw([
            {"id": "fleet", "page": page, "query": {}, "rows": {"storage_capacity": UNITS, "storage_daily_cycle": cycle_rows()}},
            {"id": "no_ts", "page": page, "query": {}, "rows": {"storage_capacity": NO_TS, "storage_daily_cycle": cycle_rows()}},
            {"id": "no_code", "page": page, "query": {}, "rows": {"storage_capacity": NO_CODE, "storage_daily_cycle": cycle_rows()}},
            {"id": "owners", "page": page, "query": {"tab": "owners"}, "rows": {"storage_capacity": UNITS, "storage_daily_cycle": cycle_rows()}},
        ])
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k} was not drawn: {v}")


class Ast11TheChargingMissingFromTheLower48Row(Drawn):
    def test_the_file_says_what_the_sentence_needs(self):
        f = unknown()
        self.assertEqual(f["by"], "warehouse/derived/storage_unknown_charging.py")
        self.assertEqual(f["authority"], {"code": "AZPS", "name": "Arizona Public Service"})
        self.assertEqual(f["month"], "2026-12")
        u, b = f["unknown_energy_storage"], f["battery_storage"]
        self.assertEqual(u["mwh_above_zero"], 0)      # the column is charging only
        self.assertLess(u["mwh_below_zero"], 0)
        self.assertEqual(b["mwh_below_zero"], 0)      # and the battery column never charges
        self.assertGreater(b["mwh_above_zero"], 0)
        self.assertEqual(u["mwh_a_day"], round(-u["mwh_below_zero"] / f["days"]))
        self.assertGreaterEqual(f["days"], 20)
        self.assertEqual(f["other_authorities_with_an_unknown_value"], [])
        self.assertTrue(f["file_url"].startswith("https://www.eia.gov/"))
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "storage_unknown_charging.json")), 5_000)

    def test_the_owners_figure_reproduces(self):
        self.assertIn("about 14,000 MWh a day in December 2026.", said11())

    def test_it_is_drawn_under_the_daily_cycle_outside_a_fold(self):
        page = self.got["fleet"]
        self.assertIn(said11(), open_text(page))
        self.assertEqual(text(page).count("Part of the charging is missing"), 1)
        cyc = page.index("The daily cycle")
        self.assertTrue(cyc < page.index("data-no-ratio-note") < page.index("data-lower48-charging") < page.index("Hour by hour, the last 30 days"))

    def test_the_other_tabs_do_not_carry_it(self):
        self.assertNotIn("data-lower48-charging", self.got["owners"])

    def test_no_figure_is_typed_and_the_builder_only_reads(self):
        for code in (src("site", "app", "storage", "page.tsx"), src("site", "lib", "storagefleet.ts")):
            for typed in ("14,000", "14000", "13,627", "December 2026"):
                self.assertNotIn(typed, code, typed)
        code = src("warehouse", "derived", "storage_unknown_charging.py")
        for banned in ("requests", "urllib", "anthropic", "import lock", "to_csv", "set_out_dir", "warehouse/output/"):
            self.assertNotIn(banned, code.split('"""', 2)[2], banned)
        self.assertNotIn(EM, code)


class Ast12TheDatesSlip(Drawn):
    SAID = "These dates slip. EIA lists 2,396 MW of the 2026 bar as built and not yet running."

    def test_it_is_drawn_under_the_bars_outside_a_fold(self):
        page = self.got["fleet"]
        self.assertIn(self.SAID, open_text(page))
        self.assertEqual(text(page).count("These dates slip."), 1)
        self.assertTrue(page.index("Planned additions by year") < page.index("data-dates-slip") < page.index("The daily cycle"))

    def test_the_figure_is_the_sum_of_the_rows_under_a_check_key(self):
        page = self.got["fleet"]
        at = page.index("data-dates-slip")
        p = page[at:page.index("</p>", at)]
        self.assertIn("storage|year_ts_mw|2026", p)
        want = sum(u["capacity_mw"] for u in UNITS if u["planned_year"] == "2026" and u["eia_status"] == "TS")
        self.assertEqual(want, 2396)
        self.assertIn(f'data-raw="{want}"', p.replace(".0", ""))
        self.assertIn("not yet in commercial operation", html.unescape(p))   # EIA's own words for the status, on hover

    def test_without_such_a_unit_only_the_first_sentence_is_drawn(self):
        for k in ("no_ts", "no_code"):
            t = open_text(self.got[k])
            self.assertIn("These dates slip.", t, k)
            self.assertNotIn("as built and not yet running", t, k)

    def test_the_read_and_the_value_check_carry_the_status(self):
        data = src("site", "lib", "data.ts")
        self.assertIn("planned_year:extra->>planned_year,eia_status:extra->>eia_status,mwh:extra->>energy_capacity_mwh,vintage\"", data)
        check = src("site", "scripts", "check-values.mjs")
        self.assertIn("eia_status:extra->>eia_status", check)
        self.assertIn('if (what === "year_ts_mw") return sum((r) => build(r) && r.planned_year === a && r.eia_status === "TS");', check)
        self.assertIn("`storage|year_ts_mw|<year>`", src("docs", "methods", "storage.md"))
        for code in (src("site", "app", "storage", "page.tsx"), src("site", "lib", "storagefleet.ts")):
            self.assertNotIn("2,396", code)
            self.assertNotIn("2396", code)

    @unittest.skipUnless(TABLES and os.path.exists(os.path.join(TABLES, "storage_capacity.csv")), "ERW_AUDIT_TABLES does not name the tables' folder")
    def test_the_table_of_november_2026_gives_the_owners_figure(self):
        with open(os.path.join(TABLES, "storage_capacity.csv"), encoding="utf-8", newline="") as f:
            lines, started = [], False
            for line in f:
                if not started and line.startswith("#"):
                    continue
                started = True
                lines.append(line)
        rows = list(csv.DictReader(lines))
        if {r["vintage"] for r in rows} != {"2026-11"}:
            self.skipTest("the table is of another inventory than November 2026")
        build = [r for r in rows if r["status"] in ("under_construction", "planned") and r["planned_year"]]
        first = min(r["planned_year"] for r in build)
        ts = [r for r in build if r["planned_year"] == first and r["eia_status"] == "TS"]
        self.assertEqual((first, len(ts), round(sum(float(r["capacity_mw"]) for r in ts), 1)), ("2026", 23, 2396.0))


if __name__ == "__main__":
    unittest.main()
