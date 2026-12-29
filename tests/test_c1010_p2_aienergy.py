"""Chain 1010, Part 2, /ai-energy (lane "sit", session 49101): the sentences of items QRY-05, QRY-06 and QRY-07.

Energy Research Warehouse (ERW). The page draws each figure a publication printed, with its basis in the figure's
hover. Three things it said too little of:

  QRY-05  the paragraph over the table ended "No figure here gives AI's share of a fleet." No row does, but one
          publication of the page gives the share in its text, and the paragraph now says so, in the open:
          "Only one publication here gives AI's share of a fleet: Google's authors put machine learning at 10 to 15
          percent of the company's energy in one week of April in each of 2019, 2020 and 2021." The figures are the
          publication's, with its link (the address of its rows in the page's file).
  QRY-06  the basis of the BLOOM training run (433,196 kWh) was "the paper's Table 1". It now says what the figure
          holds: "GPU hours at the chip's rated 400 W; no processors, network, cooling or idle nodes. The paper adds
          256,646 kWh for those."
  QRY-07  the two Luccioni rows that are of text: the task's mean per 1,000 inferences now says "10 new tokens an
          answer, one request at a time", and the largest model's figure per inference "answers of 1 to 12 tokens".

The page's file and the connector's typed rows carry the same words, row for row. Where the ERW's saved copies of the
three publications are on the machine (the main checkout's raw folder, beside ERW_TABLES_DIR), every number of the
sentences is read again from them; elsewhere those checks are skipped and the others run.

    python -m unittest tests.test_c1010_p2_aienergy -v
"""

import csv
import glob
import html as _html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
KEPT = sorted(glob.glob(os.path.join(os.path.dirname(os.path.normpath(TABLES)), "raw", "ai_energy_published", "*")))
SHARE = ("Only one publication here gives AI's share of a fleet: Google's authors put machine learning at 10 to 15 percent of the company's energy in "
         "one week of April in each of 2019, 2020 and 2021.")
BLOOM = "GPU hours at the chip's rated 400 W; no processors, network, cooling or idle nodes. The paper adds 256,646 kWh for those"
TOKENS = "10 new tokens an answer, one request at a time"
LENGTHS = "answers of 1 to 12 tokens"
DRAWN = {}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def words(h):
    return " ".join(_html.unescape(re.sub(r"<[^>]+>", "", h)).split())


def rows():
    return {r["event_id"].split(":", 1)[1]: r for r in json.loads(src("site", "data", "ai_energy.json"))["rows"]}


def typed():
    with open(os.path.join(ROOT, "warehouse", "sources", "ai_energy_published", "rows.csv"), encoding="utf-8", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def kept(name):
    """The saved copy's text with every space taken out (the copies are PDF text, some pages without spaces)."""
    if not KEPT:
        raise unittest.SkipTest("the saved copies of the publications are not on this machine")
    p = os.path.join(KEPT[-1], name)
    if not os.path.exists(p):
        raise unittest.SkipTest(f"{name} is not on this machine")
    with open(p, encoding="utf-8", errors="replace") as f:
        raw = f.read()
    return raw, re.sub(r"\s+", "", raw)


def closed_fold_at(h, pos):
    stack = []
    for m in re.finditer(r"<details\b([^>]*)>|</details>", h[:pos]):
        if m.group(0).startswith("</"):
            stack.pop()
        else:
            stack.append(not re.search(r"\bopen\b", m.group(1)))
    return any(stack)


def setUpModule():
    if not READY:
        return
    d = tempfile.mkdtemp(prefix="c1010_p2ai_")
    try:
        with open(os.path.join(d, "spec.json"), "w", encoding="utf-8") as f:
            json.dump({"draws": [{"id": "ai", "page": "../app/ai-energy/page.tsx", "query": {}}]}, f)
        out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-cop-draw.mjs",
                              os.path.join(d, "spec.json"), os.path.join(d, "out.json")], capture_output=True, text=True, encoding="utf-8", timeout=900, cwd=SITE)
        if out.returncode != 0:
            raise AssertionError((out.stderr or out.stdout)[-3000:])
        with open(os.path.join(d, "out.json"), encoding="utf-8") as f:
            got = json.load(f)["ai"]
    finally:
        shutil.rmtree(d, ignore_errors=True)
    if not isinstance(got, str):
        raise AssertionError(got)
    DRAWN["ai"] = got


def hover(rid):
    m = re.search(rf'data-fig="v-ai_energy:{rid}" title="([^"]*)"', DRAWN["ai"])
    if not m:
        raise AssertionError(f"no figure of {rid} is drawn")
    return _html.unescape(m.group(1))


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TheShareOfAFleet(unittest.TestCase):
    """QRY-05."""

    def test_the_sentence_is_drawn_in_the_open_with_the_publications_link(self):
        h = DRAWN["ai"]
        ms = list(re.finditer(r'<span data-ai-fleet-share="([^"]+)">(.*?)</span>', h, re.S))
        self.assertEqual(len(ms), 1)
        self.assertEqual(words(ms[0].group(2)), SHARE)
        self.assertFalse(closed_fold_at(h, ms[0].start()))
        row = rows()[ms[0].group(1).split(":", 1)[1]]
        self.assertEqual(row["parties"], "Google and the University of California at Berkeley")
        link = re.search(r'<a href="([^"]+)"[^>]*>Google&#x27;s authors</a>', ms[0].group(2))
        self.assertIsNotNone(link)
        self.assertEqual(link.group(1), row["source_url"])
        # in the paragraph that says what a fleet's figure is, over the table
        note = h.rfind("data-ai-fleet-note", 0, ms[0].start())
        self.assertGreater(note, 0)
        self.assertNotIn("</p>", h[note:ms[0].start()])
        self.assertLess(ms[0].start(), h.index("<table"))

    def test_the_old_sentence_is_not_drawn(self):
        self.assertNotIn("No figure here gives AI's share of a fleet", words(DRAWN["ai"]))

    def test_still_no_row_is_a_share(self):
        for rid, r in rows().items():
            self.assertNotIn("share of", (r["x_measures"] + " " + r["x_subject"]).lower(), rid)


class TheShareAsThePublicationPrintsIt(unittest.TestCase):
    def test_the_saved_copy_says_it(self):
        raw, tight = kept("patterson_2022.txt")
        self.assertIn("basedondataforoneweekofAprilin2019,2020,and2021.EachtimetheMLportionwas10%to15%ofGoogle'stotalenergyconsumptionforthatweek",
                      tight.replace(chr(0x2019), "'"))

    def test_no_other_saved_copy_gives_a_share_of_a_fleets_energy(self):
        if not KEPT:
            raise unittest.SkipTest("the saved copies of the publications are not on this machine")
        names = {r["saved_as"] for r in typed().values()}
        # a search, not a proof: a percent of a company's energy said of ML or AI in one sentence, spaces taken out
        pat = re.compile(r"(ML|AI|[Mm]achinelearning)[^.]{0,80}?\d+%(to\d+%)?of(Google|Microsoft|Meta|thecompany|our|its)[^.]{0,30}(energy|electricity)")
        hits, read = [], 0
        for n in sorted(names):
            p = os.path.join(KEPT[-1], n)
            if not os.path.exists(p):
                continue
            read += 1
            with open(p, encoding="utf-8", errors="replace") as f:
                if pat.search(re.sub(r"\s+", "", f.read())):
                    hits.append(n)
        self.assertGreaterEqual(read, 9)
        self.assertEqual(hits, ["patterson_2022.txt"])


class TheBasisWords(unittest.TestCase):
    """QRY-06 and QRY-07 in the page's file and the typed rows."""

    def test_the_three_rows(self):
        r = rows()
        self.assertEqual(r["bloom_2022_1"]["x_basis"], "the paper's Table 1: " + BLOOM)
        self.assertEqual(r["luccioni_2024_1"]["x_basis"], "the mean over the study's models for the task, on its hardware; " + TOKENS)
        self.assertEqual(r["luccioni_2024_3"]["x_basis"], "the study's measurement; " + LENGTHS)
        # the image generation row of the same study is of no tokens, and says nothing of them
        self.assertNotIn("token", r["luccioni_2024_2"]["x_basis"])

    def test_the_file_and_the_typed_rows_say_the_same_of_every_row(self):
        r, t = rows(), typed()
        self.assertEqual(sorted(r), sorted(t))
        for rid in r:
            self.assertEqual(r[rid]["x_basis"], t[rid]["basis"], rid)

    def test_the_figures_themselves_did_not_move(self):
        r = rows()
        self.assertEqual((r["bloom_2022_1"]["x_value"], r["bloom_2022_1"]["x_unit"]), (433196.0, "kWh"))
        self.assertEqual((r["luccioni_2024_1"]["x_value"], r["luccioni_2024_1"]["x_unit"]), (0.047, "kWh"))
        self.assertEqual((r["luccioni_2024_3"]["x_value"], r["luccioni_2024_3"]["x_unit"]), (0.0001, "kWh"))


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TheHovers(unittest.TestCase):
    def test_bloom(self):
        self.assertIn(f"Basis: the paper's Table 1: {BLOOM}. Source: Estimating the Carbon Footprint of BLOOM", hover("bloom_2022_1"))

    def test_luccioni(self):
        self.assertIn(f"on its hardware; {TOKENS}. Source: Power Hungry Processing", hover("luccioni_2024_1"))
        self.assertIn(f"Basis: the study's measurement; {LENGTHS}. Source: Power Hungry Processing", hover("luccioni_2024_3"))
        self.assertNotIn("token", hover("luccioni_2024_2").split(" Source:")[0])


class BloomAsThePaperPrintsIt(unittest.TestCase):
    def test_gpu_hours_at_the_rated_power_are_the_figure(self):
        raw, tight = kept("bloom_2022.txt")
        hours = int(re.search(r"GPUhours([\d,]+)hours|([\d,]+)hoursGPUhours", tight).group(0).replace("GPUhours", "").replace("hours", "").replace(",", ""))
        self.assertIn("whichhaveaTDPof400W", tight)
        self.assertEqual(round(hours * 0.4), int(rows()["bloom_2022_1"]["x_value"]))
        self.assertIn("wedonotconsiderthepowerusageofCPUs", tight)

    def test_the_paper_adds_the_idle_power(self):
        raw, tight = kept("bloom_2022.txt")
        self.assertIn("thisaddsafurther256,646kWhofidlepowerconsumptionontopofthedynamicpowerusedfortrainingBLOOM", tight)
        # what that idle power is of: the network, storage, cooling and the nodes kept on
        self.assertIn("withthecomputingnodesturnedoffbutthenetwork,storageandcoolingturnedon", tight)
        self.assertIn("forkeepingthecomputingnodeson", tight)


class LuccioniAsThePaperPrintsIt(unittest.TestCase):
    def test_ten_new_tokens_one_request_at_a_time(self):
        raw, tight = kept("luccioni_2024.txt")
        self.assertIn("thetextgenerationtaskgenerates10newtokensforeachinputtext", tight)
        self.assertRegex(tight, r"Wesetuptheinferencessequentially.{1,3}i\.e\.,withoutbatching")

    def test_the_largest_models_answers_are_1_to_12_tokens(self):
        raw, tight = kept("luccioni_2024.txt")
        head = raw.index("560M 1B 3B 7B base large xl xxl")
        self.assertRegex(raw[raw.rfind("\n", 0, head - 1) + 1:head], r"^BLOOMz BLOOMz BLOOMz BLOOMz Flan-T5")
        table = raw[head:raw.index("Table4.", head)]
        lines = [[float(x) for x in re.findall(r"\d+\.\d+", ln)] for ln in table.split("\n")]
        lines = [ln for ln in lines if len(ln) == 9]            # input, then the eight models' output lengths
        self.assertEqual(len(lines), 9)                          # the nine datasets
        seven_b = [ln[4] for ln in lines]                        # the fourth model, BLOOMz-7B
        self.assertEqual((round(min(seven_b)), round(max(seven_b))), (1, 12))
        self.assertIn("to1.0×10−4kWhforthebiggestone,BLOOMz-7B", tight)


if __name__ == "__main__":
    unittest.main()
