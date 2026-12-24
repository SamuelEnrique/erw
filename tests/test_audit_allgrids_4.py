"""Session 11415 (chain 770, part D), finding 4 of docs/reviews/allgrids-model-audit-2026-11-28.md: a trend's hover
sets its first month beside its last, two different months of the year.

On the All grids tab (https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions) an opened place's small trend
says "3,733 in Nov 2024, 6,539 in Oct 2026" (Salt River Project's peak, +75.2 percent): November against October, a
season apart. The same file's October 2025 is 6,263: over the same month a year before, +4.4 percent. On the files of
28 November, in 61 of the 132 trends whose two ends and whose October 2025 are held, the gap between the hover's two
months is at least 10 percent and at least twice the change over the same month a year before; in 18 the two run
opposite ways. The words fix says the two months hold the season; naming the same month a year before beside the last
would put a new figure in the hover, for Samuel's ruling.

    python -m pytest tests/test_audit_allgrids_4.py
"""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DIR = os.path.join(SITE, "data", "siting", "regions")
NODE = shutil.which("node")
REACT = os.path.isdir(os.path.join(SITE, "node_modules", "react"))


def trends(o):
    if isinstance(o, dict):
        if isinstance(o.get("trend"), dict):
            yield o["trend"]
        for k, v in o.items():
            if k not in ("trend", "years"):
                yield from trends(v)
    elif isinstance(o, list):
        for v in o:
            yield from trends(v)


class ATrendsTwoMonthsHoldTheSeason(unittest.TestCase):
    def test_measured_on_the_files(self):
        with open(os.path.join(DIR, "index.json"), encoding="utf-8") as fh:
            idx = json.load(fh)
        if idx.get("example"):
            self.skipTest("the files are the contract's examples")
        n = big = opposite = 0
        for p in idx["places"]:
            with open(os.path.join(DIR, p["file"]), encoding="utf-8") as fh:
                f = json.load(fh)
            for t in trends(f["sections"]):
                v = t["v"]
                if len([x for x in v if x is not None]) < 13 or None in (v[0], v[11], v[-1]) or 0 in (v[0], v[11]):
                    continue
                self.assertNotEqual(t["months"][0][5:7], t["months"][-1][5:7], "the two months differ")
                n += 1
                ft, yoy = (v[-1] / v[0] - 1) * 100, (v[-1] / v[11] - 1) * 100
                if abs(ft) >= 10 and abs(ft) >= 2 * max(abs(yoy), 1):
                    big += 1
                if (ft > 0) != (yoy > 0) and abs(ft) >= 1 and abs(yoy) >= 1:
                    opposite += 1
        # on the files of 28 November 2026: 132, 61 and 18; of 23 December: 163, 66 and 48. The files roll one month forward each
        # month (session 30094 publishes them each night), so the test holds what the counts showed: the season is in many trends,
        # and some turn round when the same month a year before is read
        self.assertGreaterEqual(n, 100)
        self.assertGreater(big, n // 10)
        self.assertGreater(opposite, 0)
        with open(os.path.join(DIR, "ba-srp.json"), encoding="utf-8") as fh:
            pk = json.load(fh)["sections"]["tightness"]["peak_mw"]["trend"]
        m = dict(zip(pk["months"], pk["v"]))
        for month, mw in (("2024-11", 3733.0), ("2025-10", 6263.0), ("2026-10", 6539.0)):   # while the window holds the month
            self.assertEqual(m.get(month, mw), mw, month)

    @unittest.skipUnless(NODE and REACT, "node or the site's packages are not installed")
    def test_the_hover_says_so(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-audit-allgrids-4.mjs"],
                           capture_output=True, text=True, encoding="utf-8", cwd=SITE, timeout=900)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:] + r.stderr[-1000:])
        self.assertRegex(r.stdout, r"ok: \d+ checks of finding 4")


if __name__ == "__main__":
    unittest.main()
