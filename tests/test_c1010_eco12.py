"""Chain 1010, Part 2, item ECO-12: both ends of a tie report it to EIA, and the pages say how far apart they stood.

Energy Research Warehouse (ERW). The event pages' table "Power between regions, pair by pair" and the network's
stories draw one report of each tie. Over Winter Storm Uri PJM reported sending MISO about twice what MISO reported
taking. Now, under the pair table of each event page and in the note of each network story:

    "Both ends of a tie report it to EIA. Over these days PJM reported 8,807 MW to MISO and MISO reported 4,643."

(Uri's figures; each event's own are drawn on its page.) Nothing is typed: site/data/tie_two_reports.json holds each
side's mean over each event's Eastern days, written by warehouse/derived/tie_two_reports.py from the yearly tables of
hourly interchange, and site/lib/tiereports.ts writes the sentence from the file. With ERW_AUDIT_TABLES set to the
folder of the tables, the last class works the file out again.

    python -m unittest tests.test_c1010_eco12 -v
"""

import datetime as dt
import html as htmllib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
TABLES = os.environ.get("ERW_AUDIT_TABLES", "")
URI = "Both ends of a tie report it to EIA. Over these days PJM reported 8,807 MW to MISO and MISO reported 4,643."
PAGES = {"uri-2021": "uri_2021", "east-heat-2025": "east_heat_2025", "cold-2026": "cold_2026"}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def the_file():
    return json.loads(src("site", "data", "tie_two_reports.json"))


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def sentence(e):
    """The sentence from the file's own figures, as the item writes it (both reports run from PJM to MISO)."""
    return (f"Both ends of a tie report it to EIA. Over these days PJM reported {round(e['a_reports_to_b_mw']):,} MW to MISO "
            f"and MISO reported {round(e['b_reports_from_a_mw']):,}.")


def builder():
    spec = importlib.util.spec_from_file_location("tie_two_reports", os.path.join(ROOT, "warehouse", "derived", "tie_two_reports.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TheFile(unittest.TestCase):
    def test_it_holds_the_nine_events_over_their_eastern_days(self):
        f = the_file()
        self.assertEqual((f["tie"], f["clock"]), ({"a": "PJM", "b": "MISO"}, "America/New_York"))
        self.assertEqual(len(f["events"]), 9)
        for name, e in f["events"].items():
            ev = json.loads(src("site", "data", "regions", "events", name + ".json"))
            self.assertEqual((e["first_day"], e["last_day"]), (ev["start"], ev["end"]), name)
            days = (dt.date.fromisoformat(e["last_day"]) - dt.date.fromisoformat(e["first_day"])).days + 1
            self.assertIn(e["hours"], (24 * days - 1, 24 * days, 24 * days + 1), name)  # a window over a clock change is an hour off
            self.assertEqual(e["hours"], (dt.datetime.fromisoformat(e["end"][:-1]) - dt.datetime.fromisoformat(e["start"][:-1])).total_seconds() / 3600, name)
            for side in ("a_hours", "b_hours"):  # each mean is over the hours that side reported (PJM left 23 hours of spring 2020 empty)
                self.assertLessEqual(e[side], e["hours"], name)
                self.assertGreater(e[side], 0.98 * e["hours"], name)
            self.assertGreater(e["a_reports_to_b_mw"], 0, name)
            self.assertGreater(e["b_reports_from_a_mw"], 0, name)

    def test_uris_figures(self):
        e = the_file()["events"]["uri_2021"]
        self.assertEqual((e["start"], e["end"], e["hours"], e["a_hours"], e["b_hours"]), ("2021-02-07T05:00:00Z", "2021-02-25T05:00:00Z", 432, 432, 432))
        self.assertEqual((e["a_reports_to_b_mw"], e["b_reports_from_a_mw"]), (8807.3, 4643.3))
        self.assertEqual(sentence(e), URI)

    def test_the_file_is_the_scripts_own_document(self):
        f = the_file()
        m = builder()
        self.assertEqual(f, m.document({k: f[k] for k in ("tie", "clock", "events")}))
        self.assertEqual((m.A, m.B, m.CLOCK), ("PJM", "MISO", "America/New_York"))


class ThePages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "pages.json")
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-events-draw.mjs", out] + list(PAGES),
                                   cwd=SITE, capture_output=True, text=True, timeout=1200, encoding="utf-8")
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError((r.stdout + r.stderr)[-1500:])
            with open(out, encoding="utf-8") as f:
                cls.pages = json.load(f)
        for slug, page in cls.pages.items():
            if "error" in page:
                raise AssertionError(slug + ": " + page["error"])

    def test_the_sentence_is_drawn_on_each_event_page_from_the_file(self):
        events = the_file()["events"]
        for slug, name in PAGES.items():
            words = text(self.pages[slug]["html"])
            self.assertIn(sentence(events[name]), words, slug)
            self.assertEqual(words.count("Both ends of a tie report it to EIA."), 1, slug)
        self.assertIn(URI, text(self.pages["uri-2021"]["html"]))

    def test_it_stands_in_the_open_under_the_pair_table(self):
        for slug, name in PAGES.items():
            h = self.pages[slug]["html"]
            at = h.index(f'data-wc-two-reports="{name}"')
            before = h[:at]
            self.assertEqual(before.count("<details"), before.count("</details>"), slug)
            heads = [m.start() for m in re.finditer(r"<h3", before)]
            self.assertIn("Power between regions, pair by pair", text(before[heads[-1]:]), slug)
            # the pair table is between the heading and the sentence, and the next heading comes after it
            self.assertIn("</table>", before[heads[-1]:], slug)
            self.assertIn("A region hour by hour", text(h[at:h.index("<h3", at) + 200]), slug)

    def test_the_hover_says_which_days_and_hours(self):
        h = self.pages["uri-2021"]["html"]
        at = h.index('data-wc-two-reports="uri_2021"')
        tip = htmllib.unescape(re.search(r'title="([^"]+)"', h[at:at + 1500]).group(1))
        for words in ("the Eastern days 2021-02-07 to 2021-02-24 (432 hours; PJM reported 432 of them, MISO 432)", "Nothing is netted or made to agree",
                      "Source: EIA Form EIA-930"):
            self.assertIn(words, tip)


class TheNetworkStory(unittest.TestCase):
    def node(self, code):
        if not shutil.which("node") or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or the site's packages are not on this machine")
        lib = Path(SITE, "lib", "tiereports.ts").as_uri()
        r = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", f'const T = await import("{lib}"); {code}'],
                           capture_output=True, text=True, encoding="utf-8", cwd=SITE, timeout=120)
        if r.returncode and "Cannot find package" in r.stderr:
            self.skipTest("the site's packages are not installed")
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        return json.loads(r.stdout)

    def test_the_storys_note_holds_the_sentence(self):
        s = src("site", "app", "network", "Network.tsx")
        note = re.search(r"^\s*note: `\$\{s\.missing\.link_hours.*$", s, re.M).group(0)
        self.assertIn('.join(", ") || "none"}.${tieStoryNote(event, s.window)}`', note)
        self.assertIn('import { tieStoryNote } from "@/lib/tiereports";', s)

    def test_the_words_of_both_stories(self):
        events = the_file()["events"]
        stories = {}
        for name in ("uri_2021", "east_heat_2025"):
            story = json.loads(src("site", "public", "network", f"story_{name}.json"))
            stories[name] = story["window"]
        got = self.node("const w = " + json.dumps(stories) + "; process.stdout.write(JSON.stringify({notes: Object.fromEntries(Object.entries(w).map(([k, v]) => "
                        "[k, T.tieStoryNote(k, v)])), other: T.tieStoryNote('uri_2021', ['2021-02-08', '2021-02-24']), none: T.tieStoryNote('no_such', ['a', 'b']), "
                        "back: T.tieWords('x', {tie: {a: 'PJM', b: 'MISO'}, clock: '', events: {x: {a_reports_to_b_mw: -10.4, b_reports_from_a_mw: -20.6}}}), "
                        "apart: T.tieWords('x', {tie: {a: 'PJM', b: 'MISO'}, clock: '', events: {x: {a_reports_to_b_mw: 10.4, b_reports_from_a_mw: -20.6}}})}));")
        self.assertTrue(got["notes"]["uri_2021"].startswith(" " + URI + " Each is that side's own mean over the Eastern days 2021-02-07 to 2021-02-24;"))
        self.assertTrue(got["notes"]["east_heat_2025"].startswith(" " + sentence(events["east_heat_2025"])))
        # a story whose days are not the file's, or an event it does not hold, says nothing
        self.assertEqual((got["other"], got["none"]), ("", ""))
        self.assertEqual(got["back"], "Both ends of a tie report it to EIA. Over these days MISO reported 21 MW to PJM and PJM reported 10.")
        self.assertEqual(got["apart"], "Both ends of a tie report it to EIA. Over these days PJM reported 10 MW to MISO and MISO reported 21 MW the other way.")


class TheSource(unittest.TestCase):
    def test_nothing_is_typed_and_the_note_says_it(self):
        for p in (("site", "lib", "tiereports.ts"), ("site", "app", "events", "WholeCountry.tsx"), ("site", "app", "network", "Network.tsx")):
            code = re.sub(r"^\s*//.*$", "", src(*p), flags=re.M)
            for typed in ("8,807", "8807", "4,643", "4643"):
                self.assertNotIn(typed, code, (p, typed))
        note = " ".join(src("docs", "methods", "interchange_pairs.md").split())
        self.assertIn(URI, note)
        self.assertIn("(chain 1010, 29 December 2026)", note)
        for p in (("docs", "methods", "interchange_pairs.md"), ("site", "lib", "tiereports.ts"), ("warehouse", "derived", "tie_two_reports.py"), ("site", "data", "tie_two_reports.json")):
            self.assertNotIn(EM, src(*p), p)


@unittest.skipUnless(TABLES and os.path.exists(os.path.join(TABLES, "eia930_ba_interchange_hourly_2021.csv")),
                     "the ERW's tables are not held here (set ERW_AUDIT_TABLES to their folder)")
class TheFileFromTheTables(unittest.TestCase):
    def test_the_file_is_what_the_script_makes_of_the_tables(self):
        f = the_file()
        self.assertEqual(builder().work(TABLES, SITE), {k: f[k] for k in ("tie", "clock", "events")})


if __name__ == "__main__":
    unittest.main()
