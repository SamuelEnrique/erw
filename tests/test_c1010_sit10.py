"""Chain 1010, item SIT-10 (lane "sit", session 49101): California's and SPP's capacity is "bought by contract", not zero.

Energy Research Warehouse (ERW). The All grids tab of /cost-of-power printed "no capacity market" for California and
for SPP as it does for ERCOT, counted their capacity as zero in the all-in figure and sorted them, at 0, ahead of every
grid with a capacity market. ERCOT's zero is true: it is an energy-only market. California's and SPP's is not: a load
there pays for capacity, which its supplier buys by contract (resource adequacy in California, each load-serving
entity's own planning reserve in SPP). No public price of those contracts is held, so the cell now prints "bought by
contract", has no value, sorts as missing, and the row's all-in figure is not drawn as if the cost were nothing.

The owner's list gives the test: the California value is null.

The list also asks for a hover figure, "about USD 13.85 per MWh for a flat load at California's 2026 benchmark". That
benchmark is a publisher's number. None is held and this chain read none, so none is typed: the place for it
(CONTRACT_BENCHMARK in lib/siting.ts) holds null, and this test proves the hover's arithmetic with a made figure.

    python -m unittest tests.test_c1010_sit10 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
WORDS = "bought by contract"
SCRIPT = """
const F = await import('./scripts/siting-files.mjs');
const S = await import('./lib/siting.ts');
const d = await F.dc(); const f = F.files();
const x = { ...S.sitingInputs({}), profile: 'datacenter' };
const rows = S.hubRows(f.index);
const one = (r) => { const c = S.capacityCell(f, r, x), a = S.allInCell(d, f, r, x);
  return { id: r.id, grid: r.grid, cell: c, value: S.columnValue(d, f, r, x, 'capacity'), words: S.columnWords(d, f, r, x, 'capacity'), allIn: 'v' in a ? a.v : a.words, allInWhy: 'v' in a ? null : a.missing }; };
const sorted = S.screen(d, f, rows, { ...x, sort: 'capacity', dir: 'asc' }).map((r) => r.grid);
const made = typeof S.contractWords === 'function' ? S.contractWords('caiso', { year: 2026, usd_per_kw_month: 10, name: 'a made benchmark', url: 'https://example.invalid/benchmark' }) : null;
process.stdout.write(JSON.stringify({ rows: rows.map(one), sorted, typed: S.CONTRACT_BENCHMARK ?? 'absent', made,
  plain: typeof S.contractWords === 'function' ? { caiso: S.contractWords('caiso', null), spp: S.contractWords('spp', null) } : null,
  none: Object.keys(S.NO_CAPACITY_MARKET) }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "needs node and site/node_modules")
class BoughtByContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", SCRIPT], cwd=SITE, capture_output=True, text=True, timeout=600, encoding="utf-8")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-3000:])
        cls.d = json.loads(r.stdout)

    def of(self, grid):
        rows = [r for r in self.d["rows"] if r["grid"] == grid]
        self.assertTrue(rows, grid)
        return rows

    def test_the_california_value_is_null(self):
        for r in self.of("caiso"):
            self.assertIsNone(r["value"], r["id"])
            self.assertEqual(r["words"], WORDS, r["id"])
            self.assertEqual(r["cell"]["words"], WORDS)
            self.assertNotIn("zero", r["cell"])

    def test_spp_is_the_same(self):
        for r in self.of("spp"):
            self.assertIsNone(r["value"], r["id"])
            self.assertEqual(r["words"], WORDS, r["id"])

    def test_ercot_is_still_zero_by_market_design(self):
        for r in self.of("ercot"):
            self.assertEqual(r["value"], 0, r["id"])
            self.assertEqual(r["words"], "no capacity market", r["id"])
        self.assertEqual(self.d["none"], ["ercot"])

    def test_the_all_in_figure_does_not_count_the_contract_as_nothing(self):
        for g in ("caiso", "spp"):
            for r in self.of(g):
                self.assertIsInstance(r["allIn"], str, r["id"])
                self.assertIn("capacity", r["allInWhy"], r["id"])

    def test_they_sort_as_missing(self):
        s = self.d["sorted"]
        first_missing = min(i for i, g in enumerate(s) if g != "ercot")
        self.assertTrue(all(g == "ercot" for g in s[:first_missing]))
        self.assertTrue(all(g != "ercot" for g in s[first_missing:]), "every row with no value comes after the rows at zero")
        self.assertIn("caiso", s[first_missing:])
        self.assertIn("spp", s[first_missing:])

    def test_the_hover_says_it_is_a_cost_and_types_no_figure_that_was_not_read(self):
        d = self.d
        self.assertEqual(d["typed"], {"caiso": None, "spp": None})
        for g in ("caiso", "spp"):
            cell = self.of(g)[0]["cell"]
            self.assertEqual(cell["why"], d["plain"][g])
            self.assertIn("not zero", cell["why"])
            self.assertNotIn("USD", cell["why"], "no price is typed until a benchmark is read")
        self.assertIn("resource adequacy", d["plain"]["caiso"])
        self.assertIn("planning reserve", d["plain"]["spp"])

    def test_the_hover_s_arithmetic_with_a_made_benchmark(self):
        # USD per kW-month x 12,000 is USD per MW a year (the page's own rule); a flat load runs 8,760 hours
        want = 10 * 12000 / 8760
        self.assertIn(f"about USD {want:.2f} per MWh for a flat load at California's 2026 benchmark", self.d["made"])
        self.assertIn("https://example.invalid/benchmark", self.d["made"])
        self.assertEqual(f"{want:.2f}", "13.70")


class TheWords(unittest.TestCase):
    def test_the_method_note(self):
        note = src("docs", "methods", "siting.md")
        self.assertIn(WORDS, note)
        self.assertNotIn(chr(0x2014), note)

    def test_the_page_draws_the_cell_s_own_words(self):
        view = src("site", "app", "cost-of-power", "AllGridsView.tsx")
        self.assertIn('if ("why" in c) return <Words words={c.words} why={c.why} />;', view)


if __name__ == "__main__":
    unittest.main()
