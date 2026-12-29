"""Chain 1010, item TAX-14 (lane "sit", session 49101): the Texas low-producing tests average the three months before
the report month over the days the wells produced.

Energy Research Warehouse (ERW). The lease tool tested an oil lease on the month itself and the two before it, over
calendar days, and a gas well over calendar days. The Comptroller measures "by dividing the sum of lease production
during the three-month period by the sum of the number of well-days, where a well-day is one well producing for one
day", and the three months are those before the report month (its pages of low-producing oil leases and gas wells, and
its worked example, read on 29 December 2026). Now: the three months before the month, when the file holds production
in each of them (else the month itself, as session 57 chose for gas, so a short file still tests); days_produced where
the file gives it, the calendar days where it is blank.

The list's test: the Comptroller's nine rows give 2,250 barrels over 198 well days, or 11.36 a day.

    December   180 bbl 20 days, 100 bbl 10 days, 220 bbl 30 days
    January    480 bbl 28 days,   0 bbl  0 days, 520 bbl 31 days
    February   250 bbl 28 days, 200 bbl 20 days, 300 bbl 31 days   (31 is the Comptroller's own figure for February)

The lease file's reader refuses 31 producing days in a February, so the nine rows are given to the function itself;
through a file the same lease, with that row's days left blank, is 2,250 over 195, or 11.54.

    python -m unittest tests.test_c1010_tax14 -v
"""

import json
import os
import subprocess
import unittest

from tests.c1010_sev import NEEDS_NODE, draw, lease_file, src

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
URL = lambda *p: "file:///" + os.path.join(ROOT, *p).replace("\\", "/")  # noqa: E731
NINE = [("2025-12", 1, 180, 20), ("2025-12", 2, 100, 10), ("2025-12", 3, 220, 30),
        ("2026-01", 1, 480, 28), ("2026-01", 2, 0, 0), ("2026-01", 3, 520, 31),
        ("2026-02", 1, 250, 28), ("2026-02", 2, 200, 20), ("2026-02", 3, 300, 31)]
JS = """
const L = await import(process.argv[1]);
const nine = JSON.parse(process.argv[2]);
const row = (m, k, oil, days) => ({ state: "TX", well: "W" + k, key: "TX|W" + k, month: m, line: 0, vol: { oil }, price: {}, facts: days === null ? {} : { days } });
const rows = [...nine.map(([m, k, oil, days]) => row(m, k, oil, days)), ...[1, 2, 3].map((k) => row("2026-03", k, 300, null))];
const gas = (m, v, days) => ({ state: "TX", well: "G", key: "TX|G", month: m, line: 0, vol: { gas: v }, price: {}, facts: days === null ? {} : { days } });
const well = new Map([gas("2026-03", 1500, 10), gas("2026-04", 1500, null), gas("2026-05", 1500, 20), gas("2026-06", 3000, null)].map((r) => [r.month, r]));
console.log(JSON.stringify({ march: L.txOilLease(rows, "2026-03"), december: L.txOilLease(rows, "2025-12"), gas: L.txGasAverage(well, "2026-06"), gasShort: L.txGasAverage(well, "2026-05") }));
"""


class TheWords(unittest.TestCase):
    def test_the_method_and_the_screen_say_it(self):
        note = src("docs", "methods", "severance.md")
        self.assertIn("2,250 barrels over 198 well days", note)
        self.assertIn("11.36", note)
        self.assertNotIn("over the months of the 90 days ending with the month", note)
        screen = src("warehouse", "derived", "severance_screen.py")
        self.assertIn("prior = [k for k in (t - 3, t - 2, t - 1) if k >= 0 and filed[k] and oil[k] > 0]", screen)
        self.assertNotIn("held = [k for k in (t - 2, t - 1, t) if k >= 0 and oil[k] > 0]", screen)
        self.assertNotIn("over the months of the 90 days ending with the month (the months it produced oil)", screen)
        rep = src("replication", "severance", "replicate.py")
        self.assertNotIn('for m in (shift(r["month"], -2), shift(r["month"], -1), r["month"]):', rep)
        for p in (("docs", "methods", "severance.md"), ("warehouse", "derived", "severance_screen.py"), ("site", "lib", "lease.ts"),
                  ("replication", "severance", "replicate.py")):
            self.assertNotIn(chr(0x2014), src(*p), p[-1])


@NEEDS_NODE
class TheComptrollersNineRows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run(["node", "--input-type=module", "-e", JS, URL("site", "lib", "lease.ts"), json.dumps(NINE)],
                             capture_output=True, text=True, timeout=120)
        if out.returncode != 0:
            raise RuntimeError(out.stderr[-1500:])
        cls.o = json.loads(out.stdout.strip().splitlines()[-1])

    def test_2250_barrels_over_198_well_days(self):
        m = self.o["march"]
        self.assertEqual(m["months"], ["2025-12", "2026-01", "2026-02"])
        self.assertEqual((m["barrels"], m["wellDays"], m["wells"]), (2250, 198, 3))
        self.assertEqual(round(m["perWellDay"], 2), 11.36)
        self.assertTrue(m["prior"])

    def test_a_month_with_no_three_before_it_is_tested_on_itself(self):
        d = self.o["december"]
        self.assertEqual(d["months"], ["2025-12"])
        self.assertEqual((d["barrels"], d["wellDays"]), (500, 60))
        self.assertFalse(d["prior"])

    def test_gas_over_the_days_produced(self):
        g = self.o["gas"]                                           # March 10 days, April blank (30), May 20 days: 4,500 Mcf over 60 days
        self.assertEqual(g["months"], ["2026-03", "2026-04", "2026-05"])
        self.assertEqual((g["days"], round(g["perDay"], 2)), (60, 75.0))
        s = self.o["gasShort"]                                      # two months before only: May itself, over its 20 days
        self.assertEqual((s["months"], s["days"], s["perDay"]), (["2026-05"], 20, 75.0))


@NEEDS_NODE
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = [dict(state="TX", well_id=f"W{k}", month=m, oil_bbl=oil, oil_price=70, well_type="oil",
                     **({} if (m, k) == ("2026-02", 3) else {"days_produced": days})) for m, k, oil, days in NINE]
        rows += [dict(state="TX", well_id=f"W{k}", month="2026-03", oil_bbl=300, oil_price=70, well_type="oil") for k in (1, 2, 3)]
        cls.o = draw({"analyze": {"nine": lease_file(rows)}, "lease": {"nine": lease_file(rows)}})

    def test_no_error(self):
        self.assertEqual(self.o["errors"], {})
        self.assertEqual(self.o["analyze"]["nine"]["errors"], [])

    def test_march_is_tested_on_the_three_months_before(self):
        line = next(l for l in self.o["analyze"]["nine"]["lines"] if l["month"] == "2026-03" and l["well"] == "W1")
        flag = next(f for f in line["flags"] if f["id"] == "tx_lp_oil")
        self.assertIn("the lease averages 11.54 bbl per well per day over 2025-12, 2026-01, 2026-02", flag["test"])
        self.assertIn("2,250 bbl over 195 well days", flag["test"])
        self.assertIn("under 15", flag["test"])

    def test_the_lease_tool_draws_it(self):
        w = self.o["lease"]["nine"]["words"]
        self.assertIn("2,250 bbl over 195 well days", w)


if __name__ == "__main__":
    unittest.main()
