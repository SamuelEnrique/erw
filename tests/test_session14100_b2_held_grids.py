"""Chain 800, session 14100, ruling B2 (Samuel, 6 December 2026, the reviewer view): the All grids view of /cost-of-power
draws each grid whose prices are held as ONE row reading "license needed", not one row a hub or zone; the priced rows
come first, in the order the reader's sort gives, and the held grids' rows after them whatever the sort. A held row
draws no figure. Read from the library (lib/siting.ts: heldGridRows, tableRows, shownRows) and from the drawn tab
(AllGridsView rendered to HTML without a build). No request, no model call."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
SORTS = ["name", "energy", "carbon", "connect", "allin", "utility"]


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


LIB = """
const F = await import('./scripts/siting-files.mjs');
const S = await import('./lib/siting.ts');
const d = await F.dc(); const f = F.files();
const hubs = S.hubRows(f.index);
const out = { blankGrids: [...new Set(hubs.filter((r) => r.blank).map((r) => r.grid))], hubs: hubs.length,
  table: S.tableRows(hubs).map((r) => [r.id, !!r.blank, r.blank ? r.blank.words : null]), stat: S.sitingStat(f, 'allgrids|rows|table', d), sorts: {} };
for (const sort of SORTS) for (const dir of ['asc', 'desc']) {
  const x = S.sitingInputs({ view: 'allgrids', sort, dir });
  out.sorts[sort + '|' + dir] = { shown: S.shownRows(d, f, hubs, x).map((r) => [r.id, !!r.blank]), open: S.screen(d, f, hubs.filter((r) => !r.blank), x).map((r) => r.id) };
}
out.nyiso = S.shownRows(d, f, hubs, S.sitingInputs({ view: 'allgrids', grid: 'nyiso' })).map((r) => r.id);
out.zones = S.shownRows(d, f, hubs, S.sitingInputs({ view: 'allgrids', kind: 'zone' })).filter((r) => r.blank).length;
process.stdout.write(JSON.stringify(out));
""".replace("SORTS", json.dumps(SORTS))

DRAWN = """
import { createElement as h } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
const { AllGridsView } = await import('./app/cost-of-power/AllGridsView.tsx');
const out = {};
for (const q of ['view=allgrids', 'view=allgrids&sort=carbon', 'view=allgrids&sort=allin&dir=asc']) {
  const html = renderToStaticMarkup(h(AllGridsView, { q: Object.fromEntries(new URLSearchParams(q)) }));
  const rows = [...html.matchAll(/<tr[^>]*data-allgrids-row="([^"]+)"([^>]*)>([\\s\\S]*?)<\\/tr>/g)].map((m) => ({ id: m[1], held: /data-allgrids-heldgrid=/.test(m[2]),
    cells: [...m[3].matchAll(/<td[^>]*data-cell="([^"]+)"/g)].map((c) => c[1]), checks: (m[3].match(/data-check=/g) || []).length,
    text: m[3].replace(/<span role="tooltip"[\\s\\S]*?<\\/span>/g, '').replace(/<[^>]+>/g, ' ').replace(/\\s+/g, ' ').trim() }));
  const count = (html.match(/data-check="allgrids\\|rows\\|table" data-raw="([^"]+)"/) || [])[1];
  out[q] = { rows, count: count === undefined ? null : Number(count) };
}
// the A and B lists: the options of the form's row lists, by default and with a held hub set as B
const opts = (q) => [...renderToStaticMarkup(h(AllGridsView, { q: Object.fromEntries(new URLSearchParams(q)) })).matchAll(/<option value="([a-z]+:[^"]+)"/g)].map((m) => m[1]);
const lists = { plain: opts('view=allgrids'), setB: opts('view=allgrids&b=nyiso:N.Y.C.') };
process.stdout.write(JSON.stringify({ tabs: out, lists }));
"""


def node(script, tsx=False):
    if not NODE:
        raise unittest.SkipTest("node is not on this machine")
    args = [NODE] + (["--import", "./scripts/tsx-register.mjs"] if tsx else []) + ["--input-type=module", "-e", script]
    r = subprocess.run(args, cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
    if r.returncode != 0 and "Unknown file extension" in r.stderr:
        raise unittest.SkipTest("this node does not read TypeScript files")
    if r.returncode != 0:
        raise AssertionError(r.stderr[-3000:])
    return json.loads(r.stdout)


class TheLibrary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = node(LIB)

    def test_each_held_grid_is_one_row_reading_license_needed(self):
        held = [t for t in self.o["table"] if t[1]]
        self.assertTrue(self.o["blankGrids"], "the index names held grids")
        self.assertEqual(sorted(t[0] for t in held), sorted(f"{g}:grid" for g in self.o["blankGrids"]))
        self.assertTrue(all(t[2] == "license needed" for t in held), held)
        self.assertEqual(self.o["stat"], len(self.o["table"]))
        self.assertLess(len(self.o["table"]), self.o["hubs"], "the held hubs are folded into their grids' rows")

    def test_priced_rows_precede_the_held_rows_whatever_the_sort(self):
        for key, v in self.o["sorts"].items():
            flags = [b for _, b in v["shown"]]
            self.assertEqual(flags, sorted(flags), f"{key}: a held row stands above a priced one")
            self.assertEqual(sum(flags), len(self.o["blankGrids"]), key)
            self.assertEqual([i for i, b in v["shown"] if not b], v["open"], f"{key}: the priced rows keep the sort's order")

    def test_the_filters_keep_a_held_grid_only_where_they_name_it(self):
        self.assertEqual(self.o["nyiso"], ["nyiso:grid"])
        self.assertEqual(self.o["zones"], 0)


@unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
class TheDrawnTab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = node(DRAWN, tsx=True)

    def test_held_rows_follow_the_priced_and_draw_no_figure(self):
        for q, v in self.o["tabs"].items():
            rows = v["rows"]
            flags = [r["held"] for r in rows]
            self.assertTrue(any(flags), q)
            self.assertEqual(flags, sorted(flags), f"{q}: a held row above a priced one")
            self.assertEqual(v["count"], len(rows), f"{q}: the rows in all are the rows drawn")
            for r in (r for r in rows if r["held"]):
                self.assertEqual(r["cells"], ["held"], r["id"])
                self.assertEqual(r["checks"], 0, f"{r['id']}: a held row draws a figure")
                self.assertTrue(r["text"].endswith("license needed"), r)
                self.assertFalse(re.search(r"\d", r["text"]), f"{r['id']}: a digit in a held row: {r['text']}")

    def test_the_a_and_b_lists_hold_no_held_hub_unless_one_is_set(self):
        held = ("nyiso:", "isone:", "miso:", "pjm:")
        plain, set_b = self.o["lists"]["plain"], self.o["lists"]["setB"]
        self.assertTrue(plain and any(i.startswith("ercot:") for i in plain))
        self.assertFalse([i for i in plain if i.startswith(held)], "a held hub in the A and B lists")
        self.assertIn("nyiso:N.Y.C.", set_b, "a held hub set as B stays in the lists, so Show keeps it")
        self.assertEqual([i for i in set_b if i.startswith(held)], ["nyiso:N.Y.C."] * set_b.count("nyiso:N.Y.C."))


class TheSource(unittest.TestCase):
    def test_no_em_dash(self):
        for parts in (("site", "lib", "siting.ts"), ("site", "app", "cost-of-power", "AllGridsView.tsx"), ("tests", "test_session14100_b2_held_grids.py")):
            self.assertNotIn(chr(0x2014), src(*parts), parts)


if __name__ == "__main__":
    unittest.main()
