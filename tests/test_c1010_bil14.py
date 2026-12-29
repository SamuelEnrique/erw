"""Chain 1010, Part 2, item BIL-14 (session 49101): under each share, the same bill's share over twelve months.

Energy Research Warehouse (ERW). Each card of /learn/bill gave the wholesale share of its bill for one month. Under it
now stands "Over the last twelve months the same bill's share ran from <a> to <b> percent, <c> on average.": the same
default bill, at today's rates, against the load-weighted real-time price of each of the twelve complete months that
end with the card's month. The three numbers are computed (site/lib/bill.ts), never typed; this test recomputes them
from the kept rows by its own route.

    python -m unittest tests.test_c1010_bil14 -v
"""

import csv
import json
import os
import re
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c1010_bill_page import CAN_DRAW, ROOT, drawn, outside_a_fold, words  # noqa: E402

KEYS = ("CA", "SCE", "SDGE", "TX", "TXC")
RULES = json.load(open(os.path.join(ROOT, "site", "data", "bill_rules.json"), encoding="utf-8"))
SENTENCE = re.compile(r"Over the last twelve months the same bill's share ran from ([\d.]+) to ([\d.]+) percent, ([\d.]+) on average\. \((\w+ \d{4}) to (\w+ \d{4}):")


def kept_prices(entity):
    """Month to (the load-weighted real-time price, the hours of the month without a price), for the months that hold a
    price for at least nine tenths of their hours."""
    by = {}
    with open(os.path.join(ROOT, "replication", "bill", "source_rows.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["entity"] == entity:
                by.setdefault(r["ts_utc"][:7], {})[r["variable"]] = float(r["value"])
    out = {}
    for m, v in by.items():
        held = v.get("rt_load_hours", v.get("rt_hours"))
        if "rt_load_weighted" in v and held is not None and held >= 0.9 * v["hours_in_month"]:
            out[m] = (v["rt_load_weighted"], v["hours_in_month"] - held)
    return out


def cards(page):
    return [c.split("</div>")[0] for c in page.split('<div class="border border-rule bg-panel p-3 text-sm">')[1:]]


@unittest.skipUnless(CAN_DRAW, "node or site/node_modules is not on this copy")
class TheSentence(unittest.TestCase):
    def test_every_card_carries_it_under_its_share_outside_a_fold(self):
        page, code, log = drawn()
        self.assertEqual(code, 0, log)
        cs = cards(page)
        self.assertEqual(len(cs), 5)
        for k, c in zip(KEYS, cs):
            text = words(c)
            self.assertRegex(text, SENTENCE, k)
            self.assertLess(text.index("percent of the bill"), text.index("Over the last twelve months"), k)   # under the share
            self.assertTrue(outside_a_fold(page, page.index(f'data-bill-year="{k}"')), k)

    def test_the_three_numbers_are_the_rows(self):
        page, _, _ = drawn()
        names = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
        for k, c in zip(KEYS, cards(page)):
            text = words(c)
            low, high, mean, first, last = SENTENCE.search(text).groups()
            total, kwh = float(re.search(r"Total: ([\d,.]+) USD for (\d+) kWh", text).group(1).replace(",", "")), 600
            raw_total = float(re.search(rf'data-check="bill\|{k}\|total" data-raw="([^"]+)"', c).group(1))
            self.assertAlmostEqual(raw_total, total, delta=0.005)
            prices = kept_prices(RULES["bills"][k]["wholesale_entity"])
            end = re.search(r"USD/MWh \((\d{4}-\d{2})\)", text).group(1)             # the card's own month, complete
            y, m = int(end[:4]), int(end[5:])
            months = [f"{(y * 12 + m - 1 - i) // 12:04d}-{(y * 12 + m - 1 - i) % 12 + 1:02d}" for i in range(11, -1, -1)]
            shares = [kwh * prices[mo][0] / 1000 / raw_total * 100 for mo in months]  # a KeyError here: a month holds too few hours
            gaps = [prices[mo][1] for mo in months if prices[mo][1] > 0]
            lack = re.search(r"; (\d+) of the twelve months lacks? (?:up to )?(\d+) of (?:its|their) hours of prices\.\)", text)
            self.assertEqual((int(lack.group(1)), int(lack.group(2))) if lack else (0, 0), (len(gaps), int(max(gaps, default=0))), k)
            self.assertAlmostEqual(float(low), min(shares), delta=0.005, msg=k)
            self.assertAlmostEqual(float(high), max(shares), delta=0.005, msg=k)
            self.assertAlmostEqual(float(mean), sum(shares) / 12, delta=0.005, msg=k)
            self.assertEqual(first, f"{names[int(months[0][5:]) - 1]} {months[0][:4]}", k)
            self.assertEqual(last, f"{names[m - 1]} {y}", k)
            share_now = float(re.search(r"USD, ([\d.]+) percent of the bill", text).group(1))
            self.assertLessEqual(float(low) - 0.005, share_now, k)                   # the card's month is one of the twelve
            self.assertGreaterEqual(float(high) + 0.005, share_now, k)

    def test_the_numbers_are_keyed_and_kept(self):
        page, _, _ = drawn()
        for k in KEYS:
            for what in ("year_low", "year_high", "year_mean"):
                self.assertRegex(page, rf'data-check="bill\|{k}\|{what}\|[^"]+" data-raw="[\d.]+"', f"{k} {what}")
        figs = json.load(open(os.path.join(ROOT, "replication", "bill", "page_figures.json"), encoding="utf-8"))
        keys = {f["key"] for f in next(c for c in figs["cases"] if c["id"] == "page")["figures"]}
        for k in KEYS:
            for what in ("year_low", "year_high", "year_mean", "year_months"):
                self.assertIn(f"card|{k}|{what}", keys)

    def test_the_months_that_lack_hours_are_said(self):
        text = words(cards(drawn()[0])[0])                                           # PG&E, on the kept rows
        self.assertIn("this bill at today's rates, against each month's wholesale price; 6 of the twelve months lack up to 48 of their hours of prices.)", text)


class TheLibraryAndTheChecks(unittest.TestCase):
    def test_no_number_of_the_sentence_is_typed(self):
        page = open(os.path.join(ROOT, "site", "app", "learn", "bill", "page.tsx"), encoding="utf-8").read()
        line = re.search(r"Over the last twelve months the same bill&apos;s share ran from (.*?) on average\.", page, re.S).group(1)
        self.assertEqual(re.sub(r"<Num check=\{`bill\|\$\{s\}\|year_\w+\|\$\{w\.row\.ts_utc\}`\} raw=\{yr\.\w+\}>\{shown\(yr\.\w+\)\}</Num>", "N", line), "N to N percent, N")
        lib = open(os.path.join(ROOT, "site", "lib", "bill.ts"), encoding="utf-8").read()
        self.assertIn("export function shareYear(", lib)
        self.assertIn("export function twelveMonths(", lib)

    def test_the_replication_recomputes_them(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "replication", "bill", "replicate.py")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-1500:])
        rep = open(os.path.join(ROOT, "replication", "bill", "replicate.py"), encoding="utf-8").read()
        self.assertIn('card|{k}|year_low', rep)

    def test_the_value_check_has_the_rule(self):
        self.assertIn('what.startsWith("year_")', open(os.path.join(ROOT, "site", "scripts", "check-values.mjs"), encoding="utf-8").read())

    def test_the_method_note_says_it(self):
        note = " ".join(open(os.path.join(ROOT, "docs", "methods", "bill.md"), encoding="utf-8").read().split())
        self.assertIn("Over the last twelve months the same bill's share ran from a to b percent, c on average.", note)
        self.assertIn("The rates are not the rates of those months", note)


if __name__ == "__main__":
    unittest.main()
