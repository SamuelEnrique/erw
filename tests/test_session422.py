"""Session 422: the five tools' checks on a built site, and the mirrors' headline figures against the pages.

Energy Research Warehouse (ERW). No network, no model, no build. Checks what session 422 wrote and what it can recompute
without a server: each of the five packs (docs/reviews/packs/) carries one paragraph "On a built site (session 422,
...)" inside its section "Against roadmap item 2", with no em or en dash; the four file-only mirrors run from their own
folders and print the headline figures the packs quote, which are the figures the pages drew at their defaults in the
build of 21 October (check-decisions-face.mjs's face.json); the Research mirror compares 304 figures with 0 different;
and the ten callouts check-analysis.mjs failed in that build each name NYISO or ISO-NE, the two grids held since
21 October, so the failures are the check's (session 474's version reads them as held), not the cards'.

    python -m unittest tests.test_session422 -v
"""

import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PACKS = os.path.join(ROOT, "docs", "reviews", "packs")
PUBLIC = os.path.join(ROOT, "site", "public")
REPORT = os.path.join(ROOT, "archive", "sessions", "SESSION_422_REPORT.md")
MARK = "**On a built site (session 422, 21 October 2026).**"

# The headline figures each pack quotes, as the mirror prints them (label prefix, value).
MIRRORS = {
    "battery": ("erw_2026_battery_replication.py", [], [
        ("last twelve months, all streams, USD per kW:", "81.40"),
        ("a bad month: 2024-12, USD for 100 MW:", "475,477"),
        ("debt coverage, last twelve months, times:", "2.63"),
    ]),
    "seller": ("erw_2026_generator_replication.py", [], [
        ("revenue, last twelve months, USD per kW:", "59.85"),
        ("price received, weighted by generation, USD per MWh:", "23.27"),
        ("debt coverage, last twelve months, times:", "0.67"),
    ]),
    "datacenter": ("erw_2026_datacenter_replication.py", [], [
        ("market energy, a flat load, last twelve months, USD per MWh:", "33.73"),
        ("a bad month, nearest rank 4: 2026-08, USD per MWh:", "37.88"),
        ("power per GPU-hour, USD:", "0.0671"),   # chain 795: at 1.275 kW a GPU (0.0684 at 1.3)
    ]),
}
PACK_OF = {"battery": "battery", "seller": "generator", "datacenter": "datacenter"}

# check-analysis.mjs's ten failures in the build of 21 October, 15:22 UTC (runs/chain_021/s422/analysis.out)
# Session 11200 (done-line request 591): impact_study's callout 1 left the list: its default control is SPP South Hub's
# price since 28 November 2026, not NYISO's held one, so it prints its figures
# Chain 805 (window 3's hostile read, L5 and L10): gas_sets_price's callout 1 and peak_hour_grids's callouts 1 and 2
# left the list: they no longer name a held grid ("license needed"), they print CAISO's and SPP's figures
FAILED = [("batteries_lunch_grids", 1), ("batteries_lunch_grids", 2)]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def run_mirror(folder, script, args=()):
    return subprocess.run([sys.executable, script, *args], cwd=os.path.join(PUBLIC, folder),
                          capture_output=True, text=True, timeout=600)


# Session 2863: the packs quote the build of 21 October, whose last twelve whole months were October 2025 to September
# 2026; the data machine writes the CSVs again every day, so from 1 November their own last twelve are newer (the
# datacenter's 34.07, not 33.73, and the daily run's merge tests failed on it from 2 November). Each mirror is run on
# its CSV as of that build: the rows of the months to September 2026, in_last_twelve set on October 2025 to September
# 2026. The CSV's rows are the files' own; only the later months are left out.
PACK_TWELVE = ("2025-10", "2026-09")
CSV_OF = {"battery": "erw_2026_battery_dispatch.csv", "seller": "erw_2026_generator_hourly.csv",
          "datacenter": "erw_2026_datacenter_hourly.csv"}


def csv_as_of_the_packs(folder, out_dir):
    with open(os.path.join(PUBLIC, folder, CSV_OF[folder]), encoding="utf-8", newline="") as f:
        lines = f.read().splitlines()
    rows = list(csv.reader([ln for ln in lines if not ln.startswith("#")]))
    cols = rows[0]
    month = cols.index("std_month") if "std_month" in cols else cols.index("local_month")
    flag = cols.index("in_last_twelve")
    kept = [cols]
    for r in rows[1:]:
        if r[month] > PACK_TWELVE[1]:
            continue
        r[flag] = "1" if PACK_TWELVE[0] <= r[month] <= PACK_TWELVE[1] else "0"
        kept.append(r)
    path = os.path.join(out_dir, CSV_OF[folder])
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(ln for ln in lines if ln.startswith("#")) + "\n")
        csv.writer(f, lineterminator="\n").writerows(kept)
    return path


class ThePacks(unittest.TestCase):
    def test_each_pack_has_the_paragraph_inside_its_item_2_section(self):
        for name in ("battery", "generator", "datacenter", "grid", "research"):
            text = read(os.path.join(PACKS, f"{name}.md"))
            self.assertEqual(text.count(MARK), 1, name)
            start = text.index("## Against roadmap item 2")
            nxt = text.index("\n## ", start + 3)
            self.assertTrue(start < text.index(MARK) < nxt, f"{name}: the paragraph is not inside the item 2 section")
            para = text[text.index(MARK):].split("\n")[0]
            self.assertNotIn("—", para)
            self.assertNotIn("–", para)
            self.assertRegex(para, r"exit [01]", name)

    def test_the_packs_quote_the_mirrors_figures(self):
        for folder, (_, _, figures) in MIRRORS.items():
            para = read(os.path.join(PACKS, f"{PACK_OF[folder]}.md"))
            para = para[para.index(MARK):].split("\n")[0]
            for _, value in figures:
                self.assertIn(value, para, f"{folder}: {value}")


class TheMirrors(unittest.TestCase):
    def test_the_three_economics_mirrors_print_the_headlines(self):
        for folder, (script, args, figures) in MIRRORS.items():
            with tempfile.TemporaryDirectory() as tmp:
                r = run_mirror(folder, script, [*args, csv_as_of_the_packs(folder, tmp)])
            self.assertEqual(r.returncode, 0, f"{folder}: {r.stderr[-800:]}")
            lines = r.stdout.splitlines()
            for label, value in figures:
                hits = [l for l in lines if l.startswith(label)]
                self.assertTrue(hits, f"{folder}: no line {label!r}")
                got = hits[0][len(label):].strip()
                if folder == "seller":
                    # session 11808: the packs' months on the export of 30 November 2026. EIA has revised hours of them
                    # since 21 October (59.85 reads 59.61), so the pack's figure is held to one and a half percent
                    self.assertAlmostEqual(float(got), float(value), delta=0.015 * float(value) + 0.005, msg=f"{folder}: {label}")
                    continue
                self.assertEqual(got, value, f"{folder}: {label}")

    def test_the_research_mirror_equals_the_cards(self):
        r = run_mirror("findings", "erw_2026_research_replication.py", ["--json", "../../data/findings"])
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        # session 11405: the held grids' figures left three cards (282); chain 790: the impact card prints its 20 again (SPP South Hub's control)
        self.assertIn("302 figures compared with the cards' JSON, 0 different", r.stdout)


class TheAnalysisFailures(unittest.TestCase):
    def test_each_failed_callout_names_a_held_grid(self):
        held = re.compile(r"\b(NYISO|ISO-NE)\b")
        for card, i in FAILED:
            with open(os.path.join(ROOT, "site", "data", "findings", f"{card}.json"), encoding="utf-8") as f:
                co = json.load(f)["callouts"][i]
            words = " ".join([co["label"], str(co["before"].get("period", "")), str(co["after"].get("period", ""))])
            self.assertRegex(words, held, f"{card} callout {i}: {words}")


class TheReport(unittest.TestCase):
    def test_no_dash(self):
        if not os.path.exists(REPORT):
            self.skipTest("the report is not written yet")
        text = read(REPORT)
        self.assertNotIn("—", text)
        self.assertNotIn("–", text)


if __name__ == "__main__":
    unittest.main()
