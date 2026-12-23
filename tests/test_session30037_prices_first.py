"""Session 30037 (chain 970, rows C990-8, 9 and 12): the first price comes first, hubs have names, and a day-ahead cell
shows the newest hour held in place of "no data"."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheLicenseLines(unittest.TestCase):
    def test_both_pages_fold_them_as_the_grid_does(self):
        for path, lists in ((("site", "app", "board", "page.tsx"), ["TABLES"]), (("site", "app", "prices", "page.tsx"), ["ERCOT_TABLES", "NOW_TABLES"])):
            s = src(*path)
            for t in lists:
                self.assertIn('<Fold label="Tables and licenses" value={`${new Set(' + t + ').size} tables`}><TableLicenses tables={' + t + '} /></Fold>', s)
            self.assertEqual(s.count("<TableLicenses "), len(lists), "none stands outside a fold")


class TheHomeCells(unittest.TestCase):
    def test_every_main_hub_has_a_name(self):
        s = src("site", "app", "page.tsx")
        self.assertIn("sub={label({ entity: m.main, grid: m.iso, node: node(m.main) }).slice(m.iso.length + 2)}", s)
        names = src("site", "lib", "pricecompare.ts")
        for main in re.findall(r'"main":\s*"([^"]+)"', src("site", "data", "markets.json")):
            if main.split(":")[0] in ("ercot", "caiso"):
                self.assertIn(f'"{main}": "', names, main)


class TheDayAheadCell(unittest.TestCase):
    def test_the_newest_hour_is_drawn_and_marked(self):
        s = src("site", "app", "prices", "page.tsx")
        self.assertIn("const thisHour = daNow(mine, now), d = thisHour ?? daNewest(mine);", s)
        self.assertIn("{d && !thisHour ? <span data-da-older={e} title={daWhy(mine, m.da.table, since)}> (newest held)</span> : null}", s)
        self.assertNotIn(">Day-ahead this hour, USD/MWh</th>\n                      <th className=\"py-1 pr-3 font-normal\">Hour start", s)

    def test_the_newest_is_the_newest_whatever_the_order(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("no node here")
        s = src("site", "app", "prices", "page.tsx")
        body = s[s.index("function daNewest"):]
        body = body[:body.index("\n}\n") + 3].replace("rows: SeriesRow[]): SeriesRow | null", "rows)").replace("reduce<SeriesRow | null>", "reduce")
        rows = [{"ts_utc": "2026-12-22T03:00:00Z", "value": 1}, {"ts_utc": "2026-12-22T05:00:00Z", "value": 2}, {"ts_utc": "2026-12-22T04:00:00Z", "value": 3}]
        r = subprocess.run([node, "-e", body + f"console.log(JSON.stringify([daNewest({json.dumps(rows)}), daNewest([])]))"], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        self.assertEqual(json.loads(r.stdout), [rows[1], None])


if __name__ == "__main__":
    unittest.main()
