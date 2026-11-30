"""Session 11419 (chain 770, part E, docs/reviews/changed-since-audit-2026-11-28.md, section "Gate 4 of 28 November",
finding 71, words only; the desk's files).

Gate 4 (`4b009a27a`) lets eia930_emissions.py pull, once a week, the CO2 workbooks of 17 more authorities and EIA's 13
regions into eia930_all_emissions. Three sentences then say something the code no longer does:
- the authority panel's carbon line (warehouse/derived/authority_facts.py, shown on 78 authority files as "Carbon
  intensity not held: ..."): "EIA's hourly CO2 estimates held by the ERW ... cover the seven ISOs and the Lower 48 only";
- the table's own header, first line: "the seven ISO balancing authorities and the Lower 48";
- the method note's list of the workbooks read (docs/methods/emissions.md), the seven and the Lower 48.
No figure moves: authority_facts.py gives a carbon figure only to EMISSIONS_BAS, which is unchanged.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as fh:
        return fh.read()


class Finding71(unittest.TestCase):
    def test_the_code_reads_more_than_the_seven(self):
        """Passes on main: the connector's weekly list, and the panel's own set of seven."""
        src = read("warehouse", "connectors", "eia930_emissions.py")
        self.assertIn("MORE_BAS = [", src)
        self.assertIn('"TVA"', src)
        self.assertIn("--more", read("warehouse", "run_data_machine.sh"))
        af = read("warehouse", "derived", "authority_facts.py")
        self.assertIn('EMISSIONS_BAS = {"CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"}', af)

    def test_the_panel_says_it_reads_the_seven(self):
        af = read("warehouse", "derived", "authority_facts.py")
        self.assertNotIn("cover the seven ISOs and the Lower 48 only", af)
        self.assertIn("this panel gives one for the seven ISOs only", af)

    def test_the_header_names_the_weekly_pull(self):
        src = read("warehouse", "connectors", "eia930_emissions.py")
        first = " ".join(re.findall(r'"([^"]+)"', src[src.index("header = ["):src.index('"Shape: series')]))
        self.assertIn("17 authorities and EIA's 13 regions", first)        # session 11808: the --more table's own header

    def test_the_note_names_the_weekly_workbooks(self):
        note = read("docs", "methods", "emissions.md")
        self.assertIn("eia930_emissions.py --more --days 10", note)
        self.assertIn("SOCO, SRP, TVA", note)
        self.assertIn("would build the history from its first Sunday forward; with the history held it does not", note)

    def test_no_em_dash(self):
        for p in [("warehouse", "derived", "authority_facts.py"), ("warehouse", "connectors", "eia930_emissions.py"),
                  ("docs", "methods", "emissions.md")]:
            self.assertNotIn(chr(0x2014), read(*p), p)


if __name__ == "__main__":
    unittest.main()
