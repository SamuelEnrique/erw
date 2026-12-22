"""Chain 975 (session 31001): the checked store in a run (store_run.py) and the run with a session standing in for the
model (standin.py). No network, no model."""
import importlib.util
import json
import os
import re
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
T = os.path.join(ROOT, "warehouse", "thesis")


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(T, file))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


SR = load("t31001_store_run", "store_run.py")
SI = load("t31001_standin", "standin.py")
OK = {"by": "reader", "day": "2026-12-21"}


def corp_keys(name):
    parts = [re.sub(r"\(.*?\)", " ", name)] + re.findall(r"\((.*?)\)", name)
    drop = {"inc", "llc", "lp", "corporation", "company", "co", "ltd"}
    return {" ".join(w for w in re.sub(r"[^\w]+", " ", p.casefold()).split() if w not in drop) for p in parts} - {""}


def cell(value, url="https://a.example/x", **more):
    return dict({"value": value, "pages": [url], "said": f"said: {value}", "publisher": "A", "read": "2026-12-21", "checked": OK}, **more)


class R:
    def __init__(self):
        self.sources = {}

    def source(self, url, title="", age="", cited=None):
        s = self.sources.setdefault(url, {"id": f"S{len(self.sources) + 1}", "url": url, "cited": [], "retrieved": ""})
        if cited and cited not in s["cited"]:
            s["cited"].append(cited)
        return s["id"]


LIST = {"key": "x", "niche": "US LNG export terminals", "companies": [
    {"name": "Alpha Terminal LLC", "role": cell("Runs one terminal", as_of="2026-11"), "status": cell("Private"),
     "owner": cell("Beta (60%) and Gamma (40%)", as_="owner"), "round": {"applies": False, "why": "joint venture"}},
    {"name": "Delta Energy", "role": cell("Builds two plants"), "status": cell("Public", ticker="NYSE: DLT"), "owner": {"applies": False, "why": "listed"},
     "round": {"applies": False, "why": "listed"}},
    {"name": "Epsilon", "role": cell("Makes pumps"), "status": cell("Private"), "owner": cell("Fund One and Fund Two", **{"as": "investors"}),
     "round": cell("", kind="Series B", amount="USD 60 million", date="2026-03-04", investors="led by Fund One")},
    {"name": "Unchecked", "role": dict(cell("Nothing"), checked=None), "status": dict(cell("Private"), checked=None)}],
    "plants": [{"plant": "Alpha One", "owner": cell("Alpha Terminal LLC", role="owner")}]}


def player(name, **more):
    return dict({"name": name, "kind": "Operator", "status": "Not stated", "ticker": "", "metric": "Role in the niche", "value": "Runs a terminal.",
                 "as_of": "2025", "sources": ["S9"], "latest_round": "", "latest_round_sources": []}, **more)


class TheStoreInARun(unittest.TestCase):
    def setUp(self):
        self.r, self.log = R(), []
        self.block, self.rows = SR.notes(self.r, LIST)

    def test_only_checked_cells_reach_the_writer_and_each_cites_its_page(self):
        self.assertEqual([x["name"] for x in self.rows], ["Alpha Terminal LLC", "Delta Energy", "Epsilon"])
        self.assertNotIn("Unchecked", self.block)
        for line in self.block.split("\n")[1:]:
            self.assertRegex(line, r"\[S\d+(?:, S\d+)*\]$")
        self.assertIn("said: Beta (60%) and Gamma (40%)", self.r.sources["https://a.example/x"]["cited"])
        self.assertIn("no round applies (a joint venture)", self.block)
        self.assertIn("- plant: Alpha One | owner: Alpha Terminal LLC", self.block)

    def test_the_round_is_in_the_reports_own_form(self):
        self.assertEqual(self.rows[2]["round"], "Series B, USD 60 million, March 2026, led by Fund One")
        self.assertEqual(SR.round_words({"kind": "Seed", "amount": "not disclosed", "date": "2026", "investors": "Fund"}), "Seed, amount not disclosed, 2026, from Fund")

    def test_a_company_the_writer_left_out_gets_its_row_and_no_company_gets_two(self):
        m2 = {"incumbents": {"players": [player("Alpha Terminal"), player("ALPHA TERMINAL LLC"), player("Other")]}}
        got = SR.join(m2, self.rows, corp_keys, self.log.append)["incumbents"]["players"]
        self.assertEqual([p["name"] for p in got], ["Alpha Terminal LLC", "Other", "Delta Energy", "Epsilon"])
        self.assertEqual(got[0]["status"], "Private")
        self.assertIn("Owned by Beta (60%) and Gamma (40%).", got[0]["value"])
        self.assertEqual(got[1], player("Other"))
        self.assertEqual(got[3]["latest_round"], "Series B, USD 60 million, March 2026, led by Fund One")

    def test_what_the_assembly_did_to_a_checked_cell_is_put_back(self):
        done = [{"name": "Epsilon", "status": "Public", "ticker": "EPS", "value": {"missing": "not_confirmed"}, "round": {"missing": "not_disclosed"}, "sources": ["S1"]},
                {"name": "Other", "status": "Private", "value": "x", "sources": ["S2"]}]
        got = {p["name"]: p for p in SR.stand(done, self.rows, corp_keys, self.log.append)}
        self.assertEqual((got["Epsilon"]["status"], got["Epsilon"]["ticker"]), ("Private", ""))
        self.assertEqual(got["Epsilon"]["value"], "Makes pumps. Backed by Fund One and Fund Two.")
        self.assertEqual(got["Alpha Terminal LLC"]["round"], "no round applies (a joint venture)")
        self.assertEqual(got["Delta Energy"]["ticker"], "DLT")
        self.assertNotIn("round", got["Delta Energy"])
        self.assertEqual(got["Other"], done[1])

    def test_a_run_with_no_store_is_as_it_was(self):
        m2 = {"incumbents": {"players": [player("Other")]}}
        self.assertIs(SR.join(m2, [], corp_keys, print), m2)
        rows = [{"name": "Other"}]
        self.assertIs(SR.stand(rows, None, corp_keys, print), rows)

    def test_two_rows_that_could_be_it_decide_nothing(self):
        rows = [{"name": "Port Arthur LNG Phase I"}, {"name": "Port Arthur LNG Phase II"}]
        self.assertIsNone(SR.match("Port Arthur LNG", rows, corp_keys))
        self.assertEqual(SR.match("Port Arthur LNG Phase II, LLC", rows, corp_keys), rows[1])

    def test_the_store_is_found_by_the_niches_words(self):
        with tempfile.TemporaryDirectory() as d:
            for k in ("companies", "events"):
                os.makedirs(os.path.join(d, k))
                with open(os.path.join(d, k, "x.json"), "w", encoding="utf-8") as f:
                    json.dump(LIST, f)
            self.assertEqual(SR.find("LNG export terminals in the United States", d)[0]["key"], "x")
            self.assertTrue(SR.find("us lng export terminals", d)[1].endswith("x.json"))
            self.assertEqual(SR.find("US wood pellets", d), (None, None))
            os.environ["THESIS_STORE"] = "off"
            try:
                self.assertEqual(SR.find("US LNG export terminals", d), (None, None))
            finally:
                del os.environ["THESIS_STORE"]


SCHEMA = {"type": "object", "properties": {"a": {"type": "string"}, "b": {"type": "array", "items": {"type": "integer"}}}, "required": ["a", "b"]}


class TheDesk(unittest.TestCase):
    def test_a_call_waits_is_answered_and_is_asked_again_when_its_words_change(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SI.Waiting) as w:
                SI.Desk(d, log=lambda *_: None).answer("write: facts", "sys", "msg", SCHEMA)
            self.assertIn("01_write-facts.json", str(w.exception))
            path = os.path.join(d, "01_write-facts.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"a": "x", "b": [1]}, f)
            self.assertEqual(SI.Desk(d, log=lambda *_: None).answer("write: facts", "sys", "msg", SCHEMA), {"a": "x", "b": [1]})
            with self.assertRaises(SI.Waiting):
                SI.Desk(d, log=lambda *_: None).answer("write: facts", "sys", "other words", SCHEMA)
            self.assertTrue(os.path.exists(os.path.join(d, "01_write-facts.old")))
            self.assertFalse(os.path.exists(path))

    def test_an_answer_out_of_its_schema_is_refused(self):
        self.assertIn("b is missing", SI.misfit({"a": "x"}, SCHEMA))
        self.assertIn("integer", SI.misfit({"a": "x", "b": ["1"]}, SCHEMA))
        self.assertIn("not a field", SI.misfit({"a": "x", "b": [], "c": 1}, SCHEMA))
        self.assertEqual(SI.misfit({"a": "x", "b": [1, 2]}, SCHEMA), "")

    def test_no_client_can_send_anything(self):
        with self.assertRaises(RuntimeError):
            SI.NoClient().create()
        src = open(os.path.join(T, "standin.py"), encoding="utf-8").read()
        self.assertNotRegex(src, r"import (?:anthropic|llm|requests|urllib)")


if __name__ == "__main__":
    unittest.main()
