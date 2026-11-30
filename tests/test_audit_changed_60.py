"""What changed since the audits, gate 3 of 28 November (session 11417, docs/reviews/changed-since-audit-2026-11-28.md,
finding 60): docs/methods/predict.md section 30 said "Four places begin scoring later in 2016" (GVL, the Northwest,
Florida, the Mid-Atlantic). The file it describes, site/data/predict/long_ahead.json, has seven places whose
first_scored_day is after 1 July 2016 at one horizon or more: the four, and the Southwest (17 to 25 July), TEPC (5 to 8
July at three to six days ahead) and HST (2 July at seven days ahead). No page reads long_ahead.json; the note is the
method note of /forecast.

1. The measured fact, on the file. Passes on main and on this branch (skipped on a file built at another time).
2. The fix on this branch, words only: the section names all seven. Fails on main. No figure moves."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "site", "data", "predict", "long_ahead.json")
NOTE = os.path.join(ROOT, "docs", "methods", "predict.md")
BUILT = "2026-11-28T13:09:48Z"
NAMES = {"ba-gvl": "GVL", "region-nw": "the Northwest", "region-fla": "Florida", "region-mida": "the Mid-Atlantic",
         "region-sw": "the Southwest", "ba-tepc": "TEPC", "ba-hst": "HST"}


def late_places():
    with open(FILE, encoding="utf-8") as f:
        la = json.load(f)
    if la.get("built") != BUILT:
        return None
    return {p["place"]: min(h["first_scored_day"] for h in p["horizons"])
            for p in la["places"] if any(h["first_scored_day"] > p["first_target"] for h in p["horizons"])}


def section_30():
    with open(NOTE, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"## 30\..*?(?=\n## |\Z)", text, re.S)
    return re.sub(r"\s+", " ", m.group(0))


class LateStarts(unittest.TestCase):
    def test_the_file_has_seven_places_that_start_late(self):
        late = late_places()
        if late is None:
            self.skipTest(f"the measured file was built {BUILT}")
        self.assertEqual(set(late), set(NAMES))
        self.assertEqual(late["region-sw"], "2016-07-17")
        self.assertEqual(late["ba-tepc"], "2016-07-01")    # seven days ahead starts on time; three to six do not
        self.assertEqual(late["ba-hst"], "2016-07-01")     # only seven days ahead starts late, on 2 July
        self.assertEqual(late["region-fla"], "2016-09-23")

    def test_section_30_names_every_late_place(self):
        s = section_30()
        self.assertNotIn("Four places begin scoring later", s)
        self.assertIn("Seven places begin scoring after 1 July 2016", s)
        for name in NAMES.values():
            self.assertIn(name, s, name)


if __name__ == "__main__":
    unittest.main()
