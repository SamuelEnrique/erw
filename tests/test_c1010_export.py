"""Chain 1010 (session 49101): the problem sets' kept record, made again after the sets' fixes.

Energy Research Warehouse (ERW). replication/problem_sets keeps the reads the five live problem sets made of the live
set, the rows they gave and the figures the pages drew, so that anyone can work the figures out again. The record of
16 November 2026 no longer matched the pages: the sets' code had moved (chain 1010's fixes TEA-01 to TEA-24 and others
before it), and a replay of the kept reads stopped at a read the record lacked.

Now the record is of 29 December 2026 and this test holds it to four things: no row of a held grid's own market is
kept; the three files are one record of the five live sets; the Stata file's five asserted figures are what its own
steps give on the kept rows (worked out here in Python); and the sentences chain 1010 added to the sets are drawn
when the pages are built from the kept reads.

    python -m unittest tests.test_c1010_export -v
"""

import csv
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REP = os.path.join(ROOT, "replication", "problem_sets")
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
REACT = os.path.isdir(os.path.join(SITE, "node_modules", "react"))
LIVE = ["know-your-grid", "prices-and-your-bill", "when-the-grid-broke", "storage-and-taxes", "networks-and-money"]

# page file -> the sentences of chain 1010 it must draw (the item in brackets)
# chain 1015 (session 49402): three sentences are not in this list on this branch, because their items are not landed:
# TEA-13 and TEA-14 (when-the-grid-broke: "The two baseline days are 24 December 2021 and 25 December 2020, when offices
# and factories were shut." and "Each reached the cap of its day: 9,000 dollars in 2021, and 5,000 since 1 January
# 2022."), which wait with BAT-04, and TEA-11 (networks-and-money: "with perfect foresight of energy prices?"), which
# waits with BAT-14. Each comes back into the list with its item
DRAWN = {
    "networks-and-money": [
        "the average of the same dates in 2019 and 2020",                                                               # TEA-12
    ],
    "prices-and-your-bill": ["hubs outside California: ERCOT hub average, ERCOT Houston load zone, ERCOT North load zone, SPP North hub."],   # TEA-08
    "storage-and-taxes": ["Over the thirty latest days held ("],                                                        # TEA-01
    "who-trades-with-whom": [
        "Neighbours use a common meter, so a gap is a filing not yet checked or a transfer one side does not count.",   # TEA-10
        "Ontario's operator publishes the flow on each of its interties.",                                              # TEA-16
    ],
    "storm-across-the-country": ["only then do they add to its net imports."],                                           # TEA-15
    "under-the-ground-and-in-the-wind": [
        "It counts what is already built: more than 2,500 of the 9,057 MW were plants in use when this was made.",      # TEA-20
        "the map's box, which holds parts of Canada and Mexico",                                                        # TEA-21
    ],
    "your-own-balancing-authority": ["Demand growth since 2019 is where new load shows first."],                        # TEA-19
    "index": ["For Networks and money, and for four other questions, the data file still holds the answer: hand out the questions without the file."],   # TEA-17
}

# chain 1015 (session 49400), TEA-24: the page has two sentences about Palo Verde and a rule for which it draws
# (site/lib/problems.ts, srpWords): none unless the hour's biggest net exporter is Salt River Project; "Its exports are
# about the output of ..." while that net export is within a quarter of the plant's megawatts; the plain sentence
# otherwise. This list held the first sentence alone, which was true of the network's hour when chain 1010 wrote it and
# false of the hour main holds since (5,309 MW against the plant's 4,209.6 MW), so the test failed on every copy with
# the site's packages. The test now works the rule out from the answer the page draws and the plant's megawatts in the
# area's page file, and holds the page to the sentence the rule gives and to no other.
PALO_ABOUT = "Its exports are about the output of the Palo Verde nuclear plant, which stands in its area and belongs mostly to other utilities."
PALO_PLAIN = "The Palo Verde nuclear plant stands in its area and belongs mostly to other utilities."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def rows():
    with open(os.path.join(REP, "live_rows.csv"), encoding="utf-8", newline="") as f:
        next(f)
        out = list(csv.DictReader(f))
    for r in out:
        r["day"] = r["ts_utc"][:10]
        try:
            r["value"] = float(r["value"])
        except ValueError:
            r["value"] = None
    return out


class TheRecord(unittest.TestCase):
    def test_no_held_grids_own_row(self):
        for name in ("live_rows.csv", "live_reads.json", "page_figures.json"):
            text = src("replication", "problem_sets", name)
            self.assertIsNone(re.search(r"(?:isone|miso|nyiso|pjm):", text, re.I), name)
            self.assertNotIn(chr(0x2014), text, name)
        self.assertLessEqual({r["entity"].split(":")[0] for r in rows()}, {"eia930", "caiso", "ercot", "spp", "eia"})

    def test_one_record_of_the_five_live_sets(self):
        page = json.loads(src("replication", "problem_sets", "page_figures.json"))
        reads = json.loads(src("replication", "problem_sets", "live_reads.json"))
        self.assertEqual(list(page["sets"]), LIVE)
        self.assertEqual(page["now"], reads["now"])
        self.assertIn(f"at {page['now']} from the ERW live set", src("replication", "problem_sets", "live_rows.csv").splitlines()[0])
        self.assertGreaterEqual(page["now"], "2026-12-29")     # made after the fixes of chain 1010
        with open(os.path.join(REP, "live_rows.csv"), encoding="utf-8") as f:
            numbers = {ln.split(",", 1)[0] for ln in f.readlines()[2:]}
        self.assertEqual(numbers, {str(i) for i in range(len(reads["reads"]))} & numbers)
        self.assertGreater(len(numbers), 20)

    def test_the_stata_files_five_are_what_its_steps_give(self):
        do = src("replication", "problem_sets", "replicate.do")
        asserted = [float(x) for x in re.findall(r"assert abs\(.*? - ([0-9.]+)\) <= 0\.005", do)]
        self.assertEqual(len(asserted), 5)
        day = re.search(r'variable == "demand_mw" & day == "(\d{4}-\d\d-\d\d)"', do).group(1)
        other = re.search(r'summarize peak if entity == "(eia930:(?!ERCO)[A-Z]+)"', do).group(1)
        month = re.search(r'entity == "ercot:HB_HUBAVG" & day == "(\d{4}-\d\d-01)"', do).group(1)
        d_from, d_to = re.search(r'keep if day >= "(\d{4}-\d\d-\d\d)" & day <= "(\d{4}-\d\d-\d\d)"', do).groups()
        n_days = int(re.search(r"assert n == (\d+)\nquietly summarize mwh if variable == \"mwh_discharged\"", do.replace("\r\n", "\n")).group(1))
        R = rows()

        def kept(pred, key):
            seen, by = set(), {}
            for r in R:
                if pred(r) and (key(r), r["ts_utc"]) not in seen:
                    seen.add((key(r), r["ts_utc"]))
                    by.setdefault(key(r), []).append(r["value"])
            return by

        peak = kept(lambda r: r["variable"] == "demand_mw" and r["day"] == day, lambda r: r["entity"])
        self.assertTrue(all(len(v) == 24 for v in peak.values()), {k: len(v) for k, v in peak.items()})   # the file's "assert n == 24"
        one = max(peak["eia930:ERCO"]) / max(peak[other])
        gen = kept(lambda r: r["variable"] in ("net_generation_mw", "net_generation_natural_gas_mw") and r["entity"] == "eia930:ERCO" and r["day"] == day, lambda r: r["variable"])
        self.assertEqual({len(v) for v in gen.values()}, {24})
        two = 100 * sum(gen["net_generation_natural_gas_mw"]) / sum(gen["net_generation_mw"])
        hub = {}
        for r in R:
            if r["entity"] == "ercot:HB_HUBAVG" and r["day"] == month:
                hub.setdefault(r["variable"], set()).add(r["value"])
        for v in ("rt_load_weighted", "rt_simple_mean", "rt_hours", "hours_in_month"):
            self.assertEqual(len(hub[v]), 1, v)               # "duplicates drop variable" keeps one: every copy is the same
        lw, sm = next(iter(hub["rt_load_weighted"])), next(iter(hub["rt_simple_mean"]))
        self.assertEqual(hub["rt_hours"], hub["hours_in_month"])
        bill = 600 * 0.0907 + 1.48 + 2.58 + 600 * (0.036043 + 0.019046 + 0.001487 + 0.000086 + 0.001027 + 0.003633)   # the file's own line
        four = 100 * (600 * lw / 1000) / bill
        cyc = kept(lambda r: r["entity"] == "eia930:ERCO" and r["variable"] in ("mwh_discharged", "mwh_charged") and d_from <= r["day"] <= d_to, lambda r: r["variable"])
        self.assertEqual({len(v) for v in cyc.values()}, {n_days})
        self.assertEqual(n_days, 30)
        five = 100 * sum(cyc["mwh_discharged"]) / sum(cyc["mwh_charged"])
        for ours, theirs in zip((one, two, lw - sm, four, five), asserted):
            self.assertLessEqual(abs(ours - theirs), 0.005, (ours, theirs))

    def palo_verde(self, text):
        """TEA-24: the sentence the page's own rule gives for the hour it draws, and no other."""
        m = re.search(r"which balancing authority exported the most power, net, to its neighbors\?.*?Answer\. .*? \((\w+)\), a net export of ([\d,]+) MW", text)
        self.assertIsNotNone(m, "the page no longer draws the biggest net exporter's answer in these words")
        code, mw = m.group(1), float(m.group(2).replace(",", ""))
        plant = next(p for p in json.loads(src("site", "data", "regions", "authority", "srp.json"))["owns"]["largest_plants"] if p["plant_id"] == "6008")
        if code != "SRP":
            want = None
        elif abs(mw / plant["mw"] - 1) <= 0.25:
            want = PALO_ABOUT
        else:
            want = PALO_PLAIN
        for s in (PALO_ABOUT, PALO_PLAIN):
            if s == want:
                self.assertIn(s, text, (code, mw, plant["mw"]))
            else:
                self.assertNotIn(s, text, (code, mw, plant["mw"]))

    def test_the_rule_of_the_palo_verde_sentence(self):
        """The helper above holds a page to the rule: each of the three cases, on made-up pages."""
        head = "In the same hour, which balancing authority exported the most power, net, to its neighbors? Show answer Answer. "
        mw = next(p for p in json.loads(src("site", "data", "regions", "authority", "srp.json"))["owns"]["largest_plants"] if p["plant_id"] == "6008")["mw"]
        near, far = f"{round(mw):,}", f"{round(mw * 1.3):,}"
        self.palo_verde(head + f"Salt River Project (SRP), a net export of {near} MW . Why it matters: x. {PALO_ABOUT}")
        self.palo_verde(head + f"Salt River Project (SRP), a net export of {far} MW . Why it matters: x. {PALO_PLAIN}")
        self.palo_verde(head + f"Another Authority (ABC), a net export of {near} MW . Why it matters: x.")
        for page in (head + f"Salt River Project (SRP), a net export of {far} MW . Why it matters: x. {PALO_ABOUT}",
                     head + f"Salt River Project (SRP), a net export of {near} MW . Why it matters: x. {PALO_PLAIN}",
                     head + f"Salt River Project (SRP), a net export of {near} MW . Why it matters: x.",
                     head + f"Another Authority (ABC), a net export of {near} MW . Why it matters: x. {PALO_PLAIN}"):
            with self.assertRaises(AssertionError):
                self.palo_verde(page)

    @unittest.skipUnless(NODE and REACT, "node or the site's packages are not installed")
    def test_the_sentences_are_drawn_from_the_kept_reads(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([NODE, "--import", "./scripts/problem-sets-register.mjs", "scripts/problem-sets-figures.mjs", "replay", REP, os.path.join(tmp, "replay.json")],
                               capture_output=True, text=True, encoding="utf-8", cwd=SITE, timeout=600, env={**os.environ, "ERW_PROBLEMS_HTML": tmp})
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            for name, sentences in DRAWN.items():
                with open(os.path.join(tmp, f"{name}.html"), encoding="utf-8") as f:
                    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", f.read())))
                for s in sentences:
                    self.assertIn(s, text, name)
                if name == "networks-and-money":
                    self.palo_verde(text)
            with open(os.path.join(tmp, "your-own-balancing-authority.html"), encoding="utf-8") as f:
                b7 = f.read()
            self.assertNotIn("large loads in its queue", b7)       # TEA-19: the two counts are no longer asked


if __name__ == "__main__":
    unittest.main()
