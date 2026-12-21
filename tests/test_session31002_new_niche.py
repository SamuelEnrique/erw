"""Chain 975 (session 31002): the stage that builds both lists for a niche the tool has never seen. No network, no model."""
import datetime as dt
import importlib.util
import json
import os
import sys
import tempfile
import types
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
T = os.path.join(ROOT, "warehouse", "thesis")
sys.path.insert(0, T)


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(T, file))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


NN = load("t31002_new_niche", "new_niche.py")
FL, SI = NN.fl, NN.si
TODAY = dt.date(2026, 12, 21)
TEXT = ("Alpha Fuels runs the plant at Baytown. Alpha Fuels is a privately held company. Fund One owns Alpha Fuels. Alpha Fuels raised a Series B of "
        "$60 million on March 4, 2026, led by Fund One. On May 2, 2026 the agency approved the Baytown plant. The approval is final.")


def cat():
    return [{"id": f"erw:t|e:{v}|{v}", "source": "ERW", "table": "t", "entity": f"e:{v}", "variable": v, "title": f"{v}, US", "unit": "bbl", "freq": "P1M", "span": s, "n": 200}
            for v, s in (("exports", "2010-01-01 to 2026-09-01"), ("price", "2010-01-01 to 2026-09-01"), ("old", "2010-01-01 to 2019-01-01"), ("battery_mw", "2010-01-01 to 2026-09-01"))]


def frame(*ids):
    return {"question": "How much does the US export?", "names": ["exports"], "definition": "d", "out_of_scope": [], "near": [],
            "parts": [{"name": n, "who": "w"} for n in ("plants", "ports", "buyers")],
            "series": [{"id": f"erw:t|e:{v}|{v}", "title": f"US fuel {v} in the month (EIA)", "measure": v, "what": v} for v in ids],
            "companies_to_find": [], "events_to_find": [], "where_to_look": []}


def cell(value, said, **more):
    return dict({"value": value, "url": "https://alphafuels.com/news", "said": said, "publisher": "Alpha Fuels"}, **more)


def a_fill():
    return {"key": "zz", "niche": "x", "geography": "United States", "by": "filler", "day": "2026-12-21", "plants": [], "permission": [],
            "companies": [{"name": "Alpha Fuels", "role": cell("Runs the plant at Baytown.", "Alpha Fuels runs the plant at Baytown.", as_of="2026", part="plants"),
                           "status": cell("Private", "Alpha Fuels is a privately held company."),
                           "owner": cell("Fund One", "Fund One owns Alpha Fuels.", **{"as": "owner"}),
                           "round": {"date": "2026-03-04", "kind": "Series B", "amount": "USD 60 million", "investors": "led by Fund One", "url": "https://alphafuels.com/news",
                                     "said": "Alpha Fuels raised a Series B of $60 million on March 4, 2026, led by Fund One.", "publisher": "Alpha Fuels"}, "not_found": {}}],
            "events": [{"gap": "", "date": "2026-05-02", "what": "The agency approved the Baytown plant.", "kind": FL.yl.KINDS[5], "parties": "Alpha Fuels", "law": False, "rank": 1,
                        "url": "https://alphafuels.com/news", "title": "News", "said": "On May 2, 2026 the agency approved the Baytown plant.", "publisher": "Alpha Fuels",
                        "state": {"is": "final", "date": "2026-05-02", "what": "The approval is final.", "url": "https://alphafuels.com/news", "said": "The approval is final.", "publisher": "Alpha Fuels"}}]}


def read(url, *a, **k):
    return {"ok": True, "text": TEXT, "why": ""}


import fit as ft  # noqa: E402

SR = types.SimpleNamespace(narrow=lambda cat, text, n, primary: cat, is_us=lambda t: True)


class TheStage(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.put("frame/01_choose-the-tables.json", {"tables": ["t"]})
        self.a = types.SimpleNamespace(niche="US fuel exports", geo="United States", key="zz", work=self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, name, x):
        os.makedirs(os.path.dirname(os.path.join(self.tmp.name, name)), exist_ok=True)
        with open(os.path.join(self.tmp.name, name), "w", encoding="utf-8") as f:
            json.dump(x, f)

    def go(self):
        return NN.build(self.a, cat(), SR, ft, TODAY, log=lambda *_: None, read=read)

    def waits(self, words):
        with self.assertRaises(SI.Waiting) as w:
            self.go()
        self.assertIn(words, str(w.exception))

    def marks(self, by="reader", n=1, mark="right", **over):
        ids = [i for i, _, _ in FL.cells(a_fill())] + (["s1", "s2"] if n == 1 else [k for k in over if k.startswith("s")])
        return {"by": by, "day": "2026-12-21", "marks": {i: over.get(i.replace(".", "_"), {"mark": mark, "why": "w"}) for i in ids}}

    def test_a_niche_whose_question_no_series_measures_is_refused_before_a_page_is_read(self):
        self.put("frame/02_frame-the-niche.json", frame("exports", "old"))
        with self.assertRaises(NN.Refused) as e:
            self.go()
        self.assertIn("1 current series", str(e.exception))
        self.assertIn("its last value is for 2019", str(e.exception))

    def test_no_series_about_batteries_and_none_out_of_the_catalog(self):
        wrong, good = NN.frame_faults(dict(frame("exports", "price", "battery_mw", "made_up")), cat(), ft, TODAY)
        self.assertEqual([x["measure"] for x in good], ["exports", "price"])
        self.assertEqual(len(wrong), 2)

    def test_a_title_that_holds_a_code_is_sent_back(self):
        f = frame("exports", "price")
        f["series"][0]["title"] = "flow, WCREXUS2"
        self.assertIn("holds a code", " ".join(NN.frame_faults(f, cat(), ft, TODAY)[0]))

    def test_the_steps_follow_one_another_and_only_right_cells_are_kept(self):
        self.waits("02_frame-the-niche.json")
        self.put("frame/02_frame-the-niche.json", frame("exports", "price"))
        self.waits("fill1.json")
        self.assertTrue(os.path.exists(os.path.join(self.tmp.name, "fill1.md")))
        bad = a_fill()
        bad["companies"][0]["owner"]["said"] = "Fund Two owns Alpha Fuels."
        self.put("fill1.json", bad)
        self.waits("mend")
        self.put("fill1.json", a_fill())
        self.waits("a second reader")
        sheet = json.load(open(os.path.join(self.tmp.name, "sheet1.json"), encoding="utf-8"))
        self.assertEqual([x["id"] for x in sheet["series"]], ["s1", "s2"])
        self.put("marks1.json", self.marks(by="filler"))
        self.waits("the second reader is someone else")
        self.put("marks1.json", self.marks(c1_owner={"mark": "wrong", "why": "only a lender"}))
        self.waits("fill2.json")
        more = open(os.path.join(self.tmp.name, "fill2.md"), encoding="utf-8").read()
        self.assertIn("Alpha Fuels: no owner that a second reader found right", more)
        self.assertIn("no company stands for the part 'ports'", more)
        self.assertNotIn("no company stands for the part 'plants'", more)
        for n in (2, 3):
            self.put(f"fill{n}.json", a_fill())
            self.put(f"marks{n}.json", self.marks(n=n))
        comp, year, entry, missing, dropped = self.go()
        self.assertEqual(comp["companies"][0]["owner"]["value"], "Fund One")
        self.assertEqual(len(year["events"]), 1)
        self.assertEqual([(d["fill"], d["id"]) for d in dropped], [(1, "c1.owner")])
        self.assertTrue(any("companies stand" in m for m in missing))
        with tempfile.TemporaryDirectory() as d:
            NN.keep(comp, year, entry, d)
            self.assertEqual(ft.stored(os.path.join(d, "niches"))[0]["question"], "How much does the US export?")
            import series as sr
            self.assertEqual(sr.stored_titles(os.path.join(d, "niches"))["erw:t|e:price|price"], "US fuel price in the month (EIA)")

    def test_a_series_the_second_reader_finds_wrong_refuses_the_niche_when_too_few_are_left(self):
        self.put("frame/02_frame-the-niche.json", frame("exports", "price"))
        for n in (1, 2, 3):
            self.put(f"fill{n}.json", a_fill())
            self.put(f"marks{n}.json", self.marks(n=n, s2={"mark": "wrong", "why": "all fuels"}))      # asked again each round until its words change
        with self.assertRaises(NN.Refused) as e:
            self.go()
        self.assertIn("a second reader found 1 series", str(e.exception))

    def test_a_series_is_mended_and_a_company_dropped_by_a_later_fill(self):
        fr = frame("exports", "price")
        old = NN.said_of(fr["series"][1])
        got = NN.with_series(fr, {"series": [dict(fr["series"][1], title="US fuel price at the port (EIA)"), {"id": "erw:t|e:new|new", "title": "a new one here", "measure": "m", "what": "w"}]})
        self.assertEqual([x["title"] for x in got["series"]], ["US fuel exports in the month (EIA)", "US fuel price at the port (EIA)", "a new one here"])
        self.assertEqual(fr["series"][1]["title"], "US fuel price in the month (EIA)")
        # a mark holds for the words it was given for: the retitled series is asked again, the right one is not
        right = {("erw:t|e:exports|exports", NN.said_of(fr["series"][0])), ("erw:t|e:price|price", old)}
        self.assertEqual([x["id"] for x in NN.reader_sheet(a_fill(), got, right)["series"]], ["s2", "s3"])
        self.assertEqual(NN.reader_sheet(a_fill(), fr, right)["series"], [])


if __name__ == "__main__":
    unittest.main()
