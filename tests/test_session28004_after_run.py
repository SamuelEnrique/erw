"""Session 28004 (chain 950, portable-laptop): a finished report held against the niche's two lists
(warehouse/thesis/eval/after_run.py), the check that needs no ruling: no run reads the company lists or the year
lists yet, and this says after a run what the store held that the report does not tell.

Energy Research Warehouse (ERW). No model call, no network, nothing written outside a temporary folder. The stored
reports are chain 930's; the report of Testco is written for the test.
"""

import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
os.environ.setdefault("RESEARCH_GENERAL", "off")


def _load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


AR = _load("thesis_after_run_28004", "warehouse", "thesis", "eval", "after_run.py")
YB, YL, BL = AR.yb, AR.yl, AR.bl


def made(lines, players=(), actions=()):
    """A report in the tool's own shape: the twelve months' lines, each on its one page."""
    return {"niche": "written for the test", "incumbents": {"players": list(players)},
            "timing": {"changed": [{"date": d, "text": {"text": t, "sources": [f"S{i + 1}"]}} for i, (d, t, _) in enumerate(lines)]},
            "policy": {"fact": "", "fact_sources": [], "actions": list(actions)},
            "sources": [{"id": f"S{i + 1}", "kind": "web", "title": "a page", "url": u} for i, (_, _, u) in enumerate(lines)]}


class TheLastStoredTries(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {}
        for k in YB.KEYS:
            path, rep, text = BL.tries(k)[-1]
            cls.rows[k] = (path, AR.companies_of(k, rep)[0], AR.year(k, rep, path, text), YL.load(k))

    def test_the_companies_are_part_cs_count(self):
        absent = {k: len(c["absent"]) for k, (_, c, _, _) in self.rows.items()}
        self.assertEqual(absent, {"lng": 8, "queue": 2, "ev": 3, "rng": 8, "geo": 11, "pellets": 0, "uranium": 3, "tc": 11, "curt": 15})
        self.assertEqual(sum(len(c["blank"]) for _, c, _, _ in self.rows.values()), 4)
        self.assertEqual(sum(len(c["plants"]) for _, c, _, _ in self.rows.values()), 3)

    def test_every_event_is_told_or_not_told(self):
        for k, (path, _, y, lst) in self.rows.items():
            self.assertEqual(len(y["told"]) + len(y["not_told"]), len(lst["events"]), k)
            self.assertFalse({id(e) for e in y["told"]} & {id(e) for e in y["not_told"]}, k)

    def test_what_the_list_records_a_report_tells_is_told(self):
        for k, (path, _, y, lst) in self.rows.items():
            told = {(e["date"], e["what"]) for e in y["told"]}
            for e in lst["events"]:
                if path in e["told_in"]:
                    self.assertIn((e["date"], e["what"]), told, (k, e["what"][:50]))

    def test_the_counts(self):
        got = {k: (len(y["told"]), len(y["not_told"])) for k, (_, _, y, _) in self.rows.items()}
        self.assertEqual(got, {"lng": (21, 19), "queue": (6, 3), "ev": (10, 9), "rng": (9, 9), "geo": (9, 13), "pellets": (4, 0), "uranium": (11, 7), "tc": (12, 13),
                               "curt": (11, 21)})
        self.assertEqual(sum(n for _, n in got.values()), 94)

    def test_a_stored_try_has_no_line_the_list_does_not_account_for(self):
        """Every line of a report the list was built from is in the list, or was left out with a reason, or names a
        held grid beside a figure."""
        for k, (_, _, y, _) in self.rows.items():
            self.assertEqual(y["new"], [], k)

    def test_the_table(self):
        t = AR.table()
        self.assertEqual(len(t.splitlines()), 2 + 9 + 1)
        self.assertIn("| **All nine** | | **151** | **61** | **4** | **3** | **187** | **93** | **94** | **0** |", t)
        self.assertNotIn(chr(0x2014), t)


class AReportOfTheRun(unittest.TestCase):
    """A report that is not one the list was built from: the match is by rule."""

    def test_a_line_word_for_word_is_told_and_a_line_the_list_lacks_is_new(self):
        lst = YL.load("pellets")
        e = lst["events"][0]
        rep = made([(e["date"], e["what"], e["sources"][0]["url"]),
                    ("2026-12-12", "Testco opened a wood pellet plant in Mississippi with its first shipment to Europe.", "https://www.testco.example/news/plant")])
        y = AR.year("pellets", rep, "runs/new/pellets.json")
        self.assertEqual([x["what"] for x in y["told"]], [e["what"]])
        self.assertEqual(len(y["not_told"]), len(lst["events"]) - 1)
        self.assertEqual([x["what"] for x in y["new"]], ["Testco opened a wood pellet plant in Mississippi with its first shipment to Europe."])
        self.assertEqual((y["held_back"], y["left_out_again"]), (0, 0))

    def test_a_sentence_a_readers_pass_joined_tells_the_event_kept(self):
        lst = YL.load("ev")
        x = next(x for x in lst["by_hand"] if "same" in x)
        kept = YB.the_one(lst["events"], x["same"], "test")
        title = x["joined"][1] + " et al. v. U.S. Department of Transportation et al."
        y = AR.year("ev", made([(x["joined"][0], title, "https://www.courtlistener.com/docket/x")]), "runs/new/ev.json")
        self.assertIn(kept["what"], [e["what"] for e in y["told"]])
        self.assertEqual(y["new"], [])

    def test_a_line_tells_one_event(self):
        lst = YL.load("lng")
        e = lst["events"][0]
        y = AR.year("lng", made([(e["date"], e["what"], e["sources"][0]["url"])]), "runs/new/lng.json")
        self.assertEqual(len(y["told"]), 1)

    def test_a_held_grids_figure_is_counted_and_not_printed(self):
        line = ("2026-12-01", "PJM said its queue holds 4321 projects after the first cycle closed.", "https://www.ferc.gov/news/x")
        rep = made([line])
        y = AR.year("tc", rep, "runs/new/tc.json")
        self.assertEqual((y["held_back"], y["new"]), (1, []))
        text = AR.page("tc", rep, "runs/new/tc.json")
        self.assertIn("1 line(s) that name a held grid beside a figure: not printed", text)
        self.assertNotIn("4321", text)

    def test_the_page_names_the_gaps_a_report_touches(self):
        lst = YL.load("lng")
        e = next(e for e in lst["events"] if e["what"].startswith("QatarEnergy declared force majeure"))
        text = AR.page("lng", made([(e["date"], e["what"], e["sources"][0]["url"])], players=[{"name": "Cheniere Energy, Inc.", "status": "Public", "round": ""}]), "runs/new/lng.json")
        self.assertIn("The year: the list holds 40 events; the report tells 1 and does not tell 39.", text)
        self.assertIn("with no present state in the list (1)", text)
        self.assertIn("[open (force majeure)]", text)
        self.assertIn("Companies: the list holds 24; the report's table lacks 23", text)
        self.assertNotIn(chr(0x2014), text)


class TheCommand(unittest.TestCase):
    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        old = sys.argv
        sys.argv = ["after_run.py"] + list(argv)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = AR.main()
        finally:
            sys.argv = old
        return code, out.getvalue(), err.getvalue()

    def test_a_stored_report(self):
        code, out, _ = self.run_main("--key", "uranium", "--report", os.path.join(ROOT, "docs", "state", "c930", "reports", "uranium_try3.md"))
        self.assertEqual(code, 0)
        self.assertIn("uranium_try3.md against the store's two lists", out)
        self.assertIn("the report tells 11 and does not tell 7", out)

    def test_the_tools_own_json_alone_or_under_report(self):
        e = YL.load("pellets")["events"][0]
        rep = made([(e["date"], e["what"], e["sources"][0]["url"])])
        with tempfile.TemporaryDirectory() as d:
            for name, body in (("a.json", rep), ("b.json", {"report": rep, "state": {}})):
                p = os.path.join(d, name)
                json.dump(body, open(p, "w", encoding="utf-8"))
                code, out, _ = self.run_main("--key", "pellets", "--report", p)
                self.assertEqual(code, 0, name)
                self.assertIn("the report tells 1 and does not tell 3", out, name)

    def test_what_stops_it(self):
        self.assertEqual(self.run_main("--key", "lng")[0], 2)
        code, _, err = self.run_main("--key", "lng", "--report", os.path.join(ROOT, "docs", "state", "c930", "reports", "nowhere.md"))
        self.assertEqual(code, 2)
        self.assertIn("FileNotFoundError", err)
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.md")
            open(p, "w", encoding="utf-8").write("not a report\n")
            self.assertEqual(self.run_main("--key", "lng", "--report", p)[0], 2)

    def test_no_long_dash_in_what_this_session_wrote(self):
        for p in (AR.__file__, __file__):
            self.assertNotIn(chr(0x2014), open(p, encoding="utf-8").read(), p)


if __name__ == "__main__":
    unittest.main()
