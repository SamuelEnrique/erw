"""Chain 1010, item TAX-04 (the words part): the board's Japan LNG spreads say what Japan's price is, and that it is not JKM.

Energy Research Warehouse (ERW). The board's monthly gas spreads set the World Bank's "Liquefied natural gas, Japan"
against its United States and Europe prices, and called the first "the JKM-to-Henry Hub spread, by the month". The
World Bank's Japan price is the average price of the LNG Japan imports, a customs average, mostly of oil-linked
contracts. It is not the JKM spot price, which is licensed and not held. The owner's list (chain 1010, TAX-04): the
labels "Japan's average LNG import price less Henry Hub" and "Japan's average LNG import price less Europe (TTF)", each
with "a customs average, mostly oil-linked contracts, not the JKM spot price"; the method note too. Its test: no Japan
row holds JKM without "not the JKM".

  1. the builder's three spreads: the two of Japan carry the list's labels and words; Europe less the United States is
     as it was; no row's id moves;
  2. the rows the builder makes from made-up monthly prices (used only to test the labels, written nowhere);
  3. the list's test on the builder's own source and on the method note: every line that names Japan and JKM says
     "not the JKM";
  4. where the board file has been built again (it holds the new label), the same test on its rows; until then the
     file is as the last build left it and the row is marked "needs rebuild".

    python -m unittest tests.test_c1010_tax04 -v
"""

import datetime as dt
import json
import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
EM = chr(0x2014)
WORDS = "a customs average, mostly oil-linked contracts, not the JKM spot price"
LABELS = {"erw:wb:liquefied_natural_gas_japan|less|natural_gas_us": "Japan's average LNG import price less Henry Hub",
          "erw:wb:liquefied_natural_gas_japan|less|natural_gas_europe": "Japan's average LNG import price less Europe (TTF)"}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Rows:
    """Stands in for the builder's row list: keeps what b.add and b.grey are given."""
    def __init__(self):
        self.rows = []

    def add(self, group, key, label, unit, freq, series, at=None, **more):
        self.rows.append(dict(group=group, key=key, label=label, unit=unit, freq=freq, series=series, at=at, **more))

    def grey(self, group, key, label, status, note, **more):
        self.rows.append(dict(group=group, key=key, label=label, status=status, note=note, **more))


class TheBuildersSpreads(unittest.TestCase):
    def test_the_three_spreads(self):
        import board_page as bp
        by = {f"erw:wb:{a}|less|{z}": (label, at) for a, z, label, at in bp.GAS_SPREADS}
        self.assertEqual(sorted(by), sorted(list(LABELS) + ["erw:wb:natural_gas_europe|less|natural_gas_us"]))
        for key, label in LABELS.items():
            self.assertEqual(by[key], (label, WORDS), key)
        self.assertEqual(by["erw:wb:natural_gas_europe|less|natural_gas_us"],
                         ("Natural gas, Europe less United States", "the TTF-to-Henry Hub spread, by the month"))
        self.assertEqual(bp.JAPAN_LNG_WORDS, WORDS)

    def test_the_rows_as_built(self):
        import board_page as bp
        months = [dt.date(2026, 9, 1), dt.date(2026, 10, 1)]
        made_up = {("wb_pink:liquefied_natural_gas_japan", "price"): dict(zip(months, (12.0, 13.0))),      # made-up prices, used only to test the labels
                   ("wb_pink:natural_gas_us", "price"): dict(zip(months, (3.0, 3.5))),
                   ("wb_pink:natural_gas_europe", "price"): dict(zip(months, (11.0, 11.5)))}
        keep = (bp.here, bp.table_daily)
        bp.here, bp.table_daily = (lambda name: True), (lambda name, since=None: (made_up, {}))
        try:
            b = Rows()
            bp.build_fuel_spreads(b, {}, lambda s: None)
        finally:
            bp.here, bp.table_daily = keep
        rows = {r["key"]: r for r in b.rows if r["group"] == "gasspreads" and "series" in r}
        for key, label in LABELS.items():
            self.assertEqual(rows[key]["label"], label)
            self.assertEqual(rows[key]["at"], f"{WORDS}, monthly")
            self.assertIn("Japan's average LNG import price", rows[key]["extra"]["basis"])
            self.assertIn("not the JKM spot price", rows[key]["extra"]["basis"])
        self.assertEqual(rows["erw:wb:liquefied_natural_gas_japan|less|natural_gas_us"]["series"], {months[0]: 9.0, months[1]: 9.5})
        self.assertEqual(rows["erw:wb:natural_gas_europe|less|natural_gas_us"]["label"], "Natural gas, Europe less United States")
        for r in b.rows:                      # the list's test, on every row the group builds
            text = json.dumps({k: v for k, v in r.items() if k != "series"})
            if "Japan" in text and "JKM" in text:
                self.assertIn("not the JKM", text, r["key"])


class NoJapanRowHoldsJkmAlone(unittest.TestCase):
    def lines(self, *p):
        return [x for x in src(*p).splitlines() if re.search(r"Japan", x) and "JKM" in x]

    def test_the_builder(self):
        hits = self.lines("warehouse", "derived", "board_page.py")
        self.assertTrue(hits)
        for line in hits:
            self.assertIn("not the JKM", line, line[:160])
        self.assertNotIn("JKM-to-Henry Hub", src("warehouse", "derived", "board_page.py"))

    def test_the_method_note(self):
        hits = self.lines("docs", "methods", "price_board.md")
        self.assertTrue(hits)
        for line in hits:
            self.assertIn("not the JKM", line, line[:160])
        n = src("docs", "methods", "price_board.md")
        self.assertNotIn("JKM-to-Henry Hub", n)
        for label in LABELS.values():
            self.assertIn(label, n)
        self.assertIn(WORDS, n)

    def test_the_board_file_once_built_again(self):
        d = json.loads(src("site", "data", "board.json"))
        rows = d["rows"]
        if not any(r.get("label") in LABELS.values() for r in rows):
            raise unittest.SkipTest("the board file is from before this change: needs rebuild")
        for r in rows:
            text = json.dumps(r)
            if "Japan" in text and "JKM" in text:
                self.assertIn("not the JKM", text, r.get("id"))

    def test_no_em_dash(self):
        for p in (("warehouse", "derived", "board_page.py"), ("docs", "methods", "price_board.md"), ("tests", "test_c1010_tax04.py")):
            self.assertNotIn(EM, src(*p), "/".join(p))


if __name__ == "__main__":
    unittest.main()
