"""Session 10212 (storage audit, finding 7): "MWh of batteries per MW of solar" is not hours the batteries "could carry" solar.

The build-out's chart "Storage against solar" said: "The ratio is the hours the grid's batteries could carry its whole
solar fleet at nameplate output". Battery MWh over solar MW is a ratio of energy; to carry the solar fleet's output the
batteries would need its power too. Measured on EIA-860M's September 2026 inventory
(docs/reviews/storage-model-audit-2026-11-26/measures.json, "battery_vs_solar"): battery MW over solar MW is 0.663 in
CAISO, 0.568 in ERCOT, 0.272 in ISO-NE, 0.047 in MISO, 0.089 in NYISO, 0.034 in PJM, 0.181 in SPP, 0.274 outside the
seven and 0.326 in the United States, so on no grid could the batteries take in or give back the solar fleet's
nameplate output; the chart's own US figure is 0.896 MWh per MW of solar.

Words only (site/app/storage/buildout/view.tsx, the chart's note; docs/methods/storage_buildout.md, the variable's row):
no figure moves.

Session c800 (4 December 2026): the test pinned the owners' snapshot to the September 2026 inventory and failed when
EIA's October 860M arrived. The view says "in EIA's newest inventory", so the test now follows the newest inventory
the repository holds: no committed file carries each grid's solar MW of the newest inventory (places.json and
storage_owners.json hold batteries only; the solar MW is in the derived table storage_buildout_monthly, kept in
warehouse/output on the data machine, not in git). Each grid's operating battery MW in storage_owners.json, of any
vintage from September 2026 on, is compared (1) with the September 2026 solar MW of measures.json, a floor while the
solar fleets do not shrink, and (2) where warehouse/output/storage_buildout_monthly.csv is of the same inventory as
the owners' snapshot, with that table's own solar_operating_mw of its newest month, the same-inventory figure.
Checked on the October 2026 inventory (ffcb6120c): CAISO 17,265.5 MW of batteries against 26,728.9 MW of solar,
ERCOT 19,604.9 against 33,880.1, every grid below.
"""
import csv
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# storage_owners.json's grid keys, measures.json's keys and storage_buildout_monthly's entities
GRIDS = {
    "caiso": ("caiso", "iso:caiso"), "ercot": ("ercot", "iso:ercot"), "isone": ("isone", "iso:isone"),
    "miso": ("miso", "iso:miso"), "nyiso": ("nyiso", "iso:nyiso"), "pjm": ("pjm", "iso:pjm"),
    "spp": ("spp", "iso:spp"), "outside_isos": ("outside", "us:outside_isos"), "us": ("us", "us:total"),
}


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def buildout_solar(vintage):
    """The newest month's operating solar MW by entity from the derived table on disk, if it is of this inventory."""
    path = os.path.join(ROOT, "warehouse", "output", "storage_buildout_monthly.csv")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    head = "\n".join(l for l in lines if l.startswith("#"))
    m = re.search(r"inventory month (\d{4}-\d{2})", head)
    if not m or m.group(1) != vintage:
        return None
    newest = {}
    for r in csv.DictReader(l for l in lines if not l.startswith("#")):
        if r["variable"] == "solar_operating_mw" and r["ts_utc"] >= newest.get(r["entity"], ("", 0))[0]:
            newest[r["entity"]] = (r["ts_utc"], float(r["value"]))
    return {e: v for e, (_, v) in newest.items()}


class EnergyNotPower(unittest.TestCase):
    def test_battery_power_is_below_solar_power_on_the_grids_held(self):
        # the owners' snapshot (EIA-860M, the newest inventory the ERW has read) gives each grid's operating battery MW
        o = json.loads(read("site", "data", "storage_owners.json"))
        vintage = o["counts"]["vintage"]
        self.assertRegex(vintage, r"^\d{4}-\d{2}$")
        self.assertGreaterEqual(vintage, "2026-09")
        # (1) the September 2026 inventory's solar MW (the audit's measures), a floor for any newer inventory
        sept = json.loads(read("docs", "reviews", "storage-model-audit-2026-11-26", "measures.json"))["battery_vs_solar"]
        self.assertEqual(sept["caiso"]["solar_mw"], 26034.5)
        self.assertEqual(sept["ercot"]["solar_mw"], 33779.7)
        for g, (k, _) in GRIDS.items():
            self.assertLess(o["grids"][g]["operating_mw"], sept[k]["solar_mw"], g)
        # (2) the same inventory's solar MW, where the derived table on disk is of the owners' vintage
        solar = buildout_solar(vintage)
        if solar is not None:
            for g, (_, e) in GRIDS.items():
                self.assertLess(o["grids"][g]["operating_mw"], solar[e], g)

    def test_the_note_says_energy_only(self):
        v = read("site", "app", "storage", "buildout", "view.tsx")
        self.assertNotIn("could carry its whole solar fleet", v)
        self.assertIn("The ratio is the batteries' energy counted in hours of the solar fleet's nameplate output", v)
        self.assertIn("It compares energy only: in EIA's newest inventory the batteries' power is below the solar fleet's on every grid", v)
        m = read("docs", "methods", "storage_buildout.md")
        self.assertNotIn("the hours the batteries could carry the solar fleet's nameplate |", m)
        for s in (v, m):
            self.assertNotIn(chr(0x2014), s)


if __name__ == "__main__":
    unittest.main()
