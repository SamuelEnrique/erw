"""Session 30104 (chain 970, 26 December 2026), row C1003-65: the mix views hold and draw no price of a grid that waits for a license.

The page files site/data/mixplus/<grid>.json are in a public repository. A grid whose own page asks for permission
(warehouse/metadata/license_status.csv) has no hub price in them, as PJM has none, and the drawing function asks the license
itself, so a file that held one again would still not be drawn. These tests print no price.
"""

import csv
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = os.path.join(ROOT, "site")
for sub in ("warehouse", os.path.join("warehouse", "connectors"), os.path.join("warehouse", "derived")):
    sys.path.insert(0, os.path.join(ROOT, sub))
import mix_views as mv  # noqa: E402

GRIDS = {"ISO-NE": "isone", "MISO": "miso", "NYISO": "nyiso", "PJM": "pjm", "SPP": "spp", "CAISO": "caiso", "ERCOT": "ercot"}


def held_grids():
    with open(os.path.join(ROOT, "warehouse", "metadata", "license_status.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
    return {GRIDS[p.strip()] for r in rows if r["status"] == "license needed" for p in r["publishers"].split(";") if p.strip() in GRIDS}


class NoHeldPriceInThePageFiles(unittest.TestCase):
    def test_the_builder_knows_every_grid_that_waits_for_a_license(self):
        held = held_grids()
        self.assertTrue(held)
        self.assertLessEqual(held, set(mv.NO_PRICE))
        self.assertFalse(set(mv.NO_PRICE) & set(mv.HUB))

    def test_their_files_hold_none(self):
        for g in sorted(set(mv.NO_PRICE) | held_grids()):
            with open(os.path.join(SITE, "data", "mixplus", g + ".json"), encoding="utf-8") as f:
                factors = json.load(f)["factors"]
            for k in ("price_da", "price_rt"):
                with self.subTest(grid=g, factor=k):
                    self.assertEqual((factors[k]["months"], factors[k]["years"]), ({}, {}), "a held price is in a public file")
                    self.assertTrue(factors[k]["status"] and factors[k]["note"])


@unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")), "the site's packages are not installed here")
class TheDrawingAsksTheLicense(unittest.TestCase):
    def test_a_file_that_held_a_price_again_would_not_be_drawn(self):
        js = """
const React = (await import('react')).default; const { renderToStaticMarkup } = await import('react-dom/server');
const { PLUS, MIX } = await import('./lib/mixdata.ts'); const { DayView } = await import('./components/mix/views.tsx');
const out = {}; const day = Array(24).fill(1);
for (const g of ['nyiso', 'isone', 'ercot']) {
  const period = MIX[g].upto, was = PLUS[g].factors;
  const held = { unit: 'USD/MWh', hub: 'made up', months: { [period]: day }, years: { [period.slice(0, 4)]: day } };
  const draw = () => renderToStaticMarkup(React.createElement(DayView, { c: { view: 'day', grids: [g], factor: 'price', norm: 'mw', period } }));
  const asIs = draw(); PLUS[g].factors = { ...was, price_da: held, price_rt: held }; const again = draw(); PLUS[g].factors = was;
  out[g] = [asIs, again].map((h) => [h.includes('Price, day-ahead'), h.includes('licensed source needed')]);
}
process.stdout.write(JSON.stringify(out));"""
        p = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", js], cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=180)
        self.assertEqual(p.returncode, 0, p.stderr[-1500:])
        got = json.loads(p.stdout)
        for g in ("nyiso", "isone"):
            self.assertEqual(got[g], [[False, True], [False, True]], g)
        self.assertEqual(got["ercot"][1], [True, False], "a public grid's price is drawn")


if __name__ == "__main__":
    unittest.main()
