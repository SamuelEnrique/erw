"""Chain 1010, item SIT-01, an OWNER item (lane "sit", session 49101): Texas's wires charge for a large new load.

Energy Research Warehouse (ERW). The All grids tab of /cost-of-power charges an ERCOT load for transmission on its
demand in the four summer peak intervals, so a load that is off in those intervals pays nothing ("off 0.00"). The
owner's list says Texas adopted a rule under which a new load of 75 MW or more pays its wires company on at least 85
percent of its contracted peak, and asks for the charge of such a load to be the rate over its hours times the
greater of 1 and 0.85 over the load factor, with no "off" figure, and for the four load zones of a city-owned or
cooperative utility to print "set by the city or cooperative utility".

What this commit holds:
  1. the four zones (LZ_AEN, LZ_CPS, LZ_LCRA, LZ_RAYBN) print "set by the city or cooperative utility" and have no
     all-in figure;
  2. the rule's arithmetic and its note, in lib/siting.ts, read from one hand-typed file (data/siting/
     tx_wires_rule.json). The rule's figures (the day adopted, the day in effect, 75 MW, 85 percent) are the
     Commission's: they are typed there with the order's address by whoever has read the order. This chain read no
     document that states them, so the file holds none and the page applies no rule until it does;
  3. with the list's figures put in (in this test only), the list's case comes out: LZ_NORTH, flexible, load factor
     0.9, 100 MW gives 8.64 and 41.95 on the page's files of 26 December 2026.

    python -m unittest tests.test_c1010_sit01 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
ZONES = ["LZ_AEN", "LZ_CPS", "LZ_LCRA", "LZ_RAYBN"]
WORDS = "set by the city or cooperative utility"
NOTE = ("Texas adopted this rule on 17 December 2026 (Project 58000), effective 6 January 2027. "
        "A new load of 75 MW or more pays its wires company on at least 85 percent of its contracted peak.")
SCRIPT = """
const F = await import('./scripts/siting-files.mjs');
const S = await import('./lib/siting.ts');
const d = await F.dc(); const f = F.files();
const listed = { ...f, txRule: { ...f.txRule, adopted: '2026-12-17', effective: '2027-01-06', min_mw: 75, floor_share: 0.85, url: 'https://example.invalid/the-order' } };
const none = { ...f, txRule: { ...f.txRule, adopted: null, effective: null, min_mw: null, floor_share: null, url: null } };
const one = (files, prof, lf, mw, id) => {
  const x = { profile: prof, lf, strike: S.PROFILES[prof].strike, mw }, r = S.rowOf(files, id);
  const c = S.cpCharge(d, files, r, x), a = S.allInCell(d, files, r, x), e = S.profileCell(d, files, r, x, files.cp);
  return { c: 'why' in c ? { words: c.words, why: c.why } : { own: c.own, firm: c.firm, curtailing: c.curtailing, hours: c.hours, rate: c.rate.value, rule: c.rule ?? null },
    a: 'v' in a ? a.v : { words: a.words, missing: a.missing }, energy: 'why' in e ? null : e.per };
};
process.stdout.write(JSON.stringify({
  built: f.index.built, typed: f.txRule, on: S.txRuleOn(f), noteTyped: S.txRuleNote(f), noteListed: S.txRuleNote(listed), words: S.UTILITY_SET_WORDS,
  list: one(listed, 'flexible', 0.9, 100, 'ercot:LZ_NORTH'), before: one(none, 'flexible', 0.9, 100, 'ercot:LZ_NORTH'),
  small: one(listed, 'flexible', 0.9, 74, 'ercot:LZ_NORTH'), at75: one(listed, 'flexible', 0.9, 75, 'ercot:LZ_NORTH'),
  industry: one(listed, 'industry', 0.8, 100, 'ercot:LZ_NORTH'), industryBefore: one(none, 'industry', 0.8, 100, 'ercot:LZ_NORTH'),
  electrolyzer: one(listed, 'electrolyzer', 0.55, 100, 'ercot:LZ_NORTH'),
  hub: one(listed, 'flexible', 0.9, 100, 'ercot:HB_HUBAVG'), pjm: one(listed, 'flexible', 0.9, 100, 'pjm:grid'),
  zones: Object.fromEntries(%s.map((z) => [z, { typed: one(f, 'datacenter', 0.9, 100, 'ercot:' + z), none: one(none, 'datacenter', 0.9, 100, 'ercot:' + z) }])),
  north: one(f, 'datacenter', 0.9, 100, 'ercot:LZ_NORTH'),
}));
""" % json.dumps(ZONES)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        exe = shutil.which("node")
        if not exe:
            raise unittest.SkipTest("node is not on this machine")
        r = subprocess.run([exe, "--no-warnings", "--input-type=module", "-e", SCRIPT], cwd=SITE, capture_output=True, text=True, timeout=600, encoding="utf-8")
        if r.returncode != 0 and "Unknown file extension" in r.stderr:
            raise unittest.SkipTest("this node does not read TypeScript files")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-3000:])
        cls.o = json.loads(r.stdout)

    def test_the_file_types_the_rule_whole_or_not_at_all(self):
        t = self.o["typed"]
        figures = [t.get(k) for k in ("adopted", "effective", "min_mw", "floor_share")]
        if any(v is not None for v in figures):
            self.assertTrue(all(v is not None for v in figures), "the rule's four figures are typed together")
            self.assertTrue(str(t.get("url") or "").startswith("https://"), "a publisher's figure is typed with its address")
            self.assertIsNotNone(self.o["on"])
        else:
            self.assertIsNone(self.o["on"])
            self.assertIsNone(self.o["noteTyped"])
            self.assertTrue(t.get("not_read"))
        self.assertEqual(sorted(t["utility_set"]), ZONES)

    def test_the_lists_case(self):
        c, before = self.o["list"]["c"], self.o["before"]["c"]
        firm = c["rate"] * 1000 / c["hours"]
        self.assertAlmostEqual(before["firm"], firm, places=9)
        self.assertAlmostEqual(c["own"], firm * max(1, 0.85 / 0.9), places=9)   # the greater is 1: the rate over the hours it runs
        self.assertAlmostEqual(c["firm"], c["own"], places=9)
        self.assertIsNone(c["curtailing"], "no \"off\" figure")
        self.assertAlmostEqual(self.o["list"]["a"], self.o["list"]["energy"] + c["own"], places=9)
        self.assertEqual(before["own"], 0)             # until the rule: off in the four intervals, nothing paid
        if self.o["built"] == "2026-12-26T15:39:23Z":   # the page's files as this chain met them
            self.assertEqual((f"{c['own']:.2f}", f"{self.o['list']['a']:.2f}"), ("8.64", "41.95"))

    def test_under_75_mw_nothing_moves(self):
        self.assertEqual(self.o["small"]["c"]["own"], self.o["before"]["c"]["own"])
        self.assertEqual(self.o["small"]["c"]["curtailing"], self.o["before"]["c"]["curtailing"])
        self.assertIsNone(self.o["small"]["c"]["rule"])
        self.assertIsNone(self.o["at75"]["c"]["curtailing"])   # 75 MW itself is "75 MW or more"

    def test_a_load_factor_under_85_percent_pays_on_85(self):
        c, b = self.o["industry"]["c"], self.o["industryBefore"]["c"]
        self.assertAlmostEqual(c["own"], b["firm"] * 0.85 / 0.8, places=9)
        self.assertAlmostEqual(c["rule"]["factor"], 0.85 / 0.8, places=9)

    def test_a_load_that_draws_its_whole_size_while_running_pays_on_that(self):
        c = self.o["electrolyzer"]["c"]
        self.assertAlmostEqual(c["rule"]["factor"], 1.0, places=9)
        self.assertAlmostEqual(c["own"], c["rate"] * 1000 / c["hours"], places=9)

    def test_the_hub_follows_and_another_grid_does_not(self):
        self.assertIsNone(self.o["hub"]["c"]["curtailing"])
        self.assertIn("words", self.o["pjm"]["c"])

    def test_the_note_is_the_lists(self):
        self.assertEqual(self.o["noteListed"], NOTE)
        self.assertEqual(self.o["list"]["c"]["rule"]["note"], NOTE)

    def test_the_four_zones(self):
        self.assertEqual(self.o["words"], WORDS)
        for z, both in self.o["zones"].items():
            for name, one in both.items():
                self.assertEqual(one["c"].get("words"), WORDS, (z, name))
                self.assertIn(z, one["c"]["why"], (z, name))
                self.assertIsInstance(one["a"], dict, f"{z}: no all-in figure without the charge")
        self.assertIn("own", self.o["north"]["c"])
        self.assertIsInstance(self.o["north"]["a"], float)


class ThePages(unittest.TestCase):
    def test_the_transmission_cell_draws_the_rule(self):
        v = src("site", "app", "cost-of-power", "AllGridsView.tsx")
        self.assertIn("data-tx-rule=", v)
        self.assertIn("c.rule", v)

    def test_your_load_says_the_note_in_its_three_places(self):
        p = src("site", "app", "cost-of-power", "page.tsx")
        self.assertEqual(p.count("<TxRuleNote "), 3)
        n = src("site", "app", "cost-of-power", "TxRuleNote.tsx")
        self.assertIn("txRuleNote(", n)
        self.assertIn("data-tx-rule-note", n)

    def test_the_second_reader_hands_the_file(self):
        self.assertIn('txRule: read("siting", "tx_wires_rule.json")', src("site", "scripts", "siting-files.mjs"))
        self.assertIn("tx_wires_rule.json", src("site", "lib", "sitingdata.ts"))

    def test_the_method_note(self):
        note = src("docs", "methods", "siting.md") if os.path.isfile(os.path.join(ROOT, "docs", "methods", "siting.md")) else ""
        notes = note + "".join(src("docs", "methods", n) for n in os.listdir(os.path.join(ROOT, "docs", "methods")) if n.startswith("cost_of_power") or n.startswith("datacenter_siting"))
        self.assertIn(WORDS, notes)


if __name__ == "__main__":
    unittest.main()
