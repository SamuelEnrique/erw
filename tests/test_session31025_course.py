"""Chain 975 (session 31025): a report's course as one command, and the check of every figure and every sum. No network, no model."""
import argparse
import datetime as dt
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import course as co  # noqa: E402
import course_check as cc  # noqa: E402
import course_meter as cm  # noqa: E402
import course_store as cs  # noqa: E402
import tab  # noqa: E402

fl = co.fl
TODAY = dt.date(2026, 12, 22)
MARK = {"by": "second reader", "day": "2026-12-21"}
URL = "https://alphafuels.com/news"
TEXT = "Alpha Fuels runs the plant at Baytown. On May 2, 2026 the agency approved the Baytown plant, of 480 MW, at a cost of $600 million. The approval is final. On June 3, 2026 Alpha Fuels sold 120 MW."


def cell(value, said, **more):
    return dict({"value": value, "pages": [URL], "said": said, "publisher": "Alpha Fuels", "read": "2026-12-21", "checked": MARK}, **more)


def lists():
    comp = {"version": fl.cl.VERSION, "key": "zz", "niche": "Alpha power", "geography": "United States", "built": "2026-12-21", "built_from": ["x"], "plants": [], "gaps": [],
            "companies": [{"name": "Alpha Fuels", "role": cell("Runs the plant at Baytown.", "Alpha Fuels runs the plant at Baytown.", as_of="2026"), "status": cell("Public", "NYSE: AF", ticker="NYSE: AF"),
                           "owner": {"applies": False, "why": "listed"}, "round": {"applies": False, "why": "listed"}, "gaps": [], "leads": []}]}
    ev = {"date": "2026-05-02", "what": "The agency approved the Baytown plant, of 480 MW, at a cost of USD 600 million.", "kind": fl.yl.KINDS[5], "rank": 1, "parties": "Alpha Fuels", "lead": "", "day": "2026-12-21",
          "law": False, "read": "2026-12-21", "said": TEXT, "checked": MARK, "found_by": "chain 975",
          "sources": [{"url": URL, "title": "Alpha Fuels, news", "page_age": "", "passages": [TEXT], "read": "read_page.py", "retrieved": "2026-12-21", "primary": "primary page", "checked": MARK}],
          "state": {"is": "final", "date": "2026-05-02", "what": "The approval is final.", "pages": [URL], "said": "The approval is final.", "publisher": "Alpha Fuels", "read": "2026-12-21", "checked": MARK}}
    old = dict(ev, date="2024-01-05", what="Alpha Fuels applied for the Baytown plant with the agency.", state=None)
    loose = dict(ev, what="An unchecked line nobody read says something.", checked=None)
    return comp, {"version": fl.yl.VERSION, "key": "zz", "niche": "Alpha power", "geography": "United States", "built": "2026-12-21", "built_from": ["x"], "events": [ev, loose, old],
                  "leads": [], "left_out": [], "passes": [], "gaps": []}


def report(body="", refs=""):
    filler = " ".join(["The plant stands on the coast and sells its power to the city by contract."] * 340)
    return ("# Alpha power\nGeography United States | written 22 December 2026 | 2 sources cited | every figure is from a cited page\n\n## The market on one page\n\n"
            "1. **The plant cost USD 1,250 a kW [a].** It has 480 MW [S1].\n\n## What a unit costs\n\nUSD 600 million over 480 MW is USD 1,250 a kW [a] [S1]. Output was 18.5 GWh in 2025 [T1].\n\n"
            + body + "\n\n" + filler + "\n\n## References\n\nT1 | eia_x | output | https://www.eia.gov/x\nS1 | Alpha Fuels, news | " + URL + "\n" + refs)


FIG = {"tables": [{"name": "out", "t": "T1", "table": "eia_x", "entity": "us", "variable": "output", "by": "year", "how": "sum", "times": 0.001}],
       "sums": [{"name": "kw", "figure": "1,250", "what": "cost of one kW, USD", "how": "1000 * a / b", "in": {"a": [600, "S1"], "b": [480, "S1"]}}]}
VALUES = lambda spec: {"2025": 18.5}      # noqa: E731


class TheStoreAsText(unittest.TestCase):
    def test_checked_cells_only_whole_passages_and_numbers_that_stay(self):
        comp, year = lists()
        with tempfile.TemporaryDirectory() as d:
            ids = os.path.join(d, "ids.json")
            json.dump({"https://other.com/a": "S1"}, open(ids, "w"))
            t, src = cs.text("zz", comp, year, TODAY, ids, ["a series"], ["a table"], d)
            self.assertEqual(json.load(open(ids))[URL], "S2")      # a page numbered before keeps its number, a new one follows
        self.assertNotIn("unchecked line", t)
        self.assertIn(TEXT, t)
        self.assertIn("The year's events (1)", t)
        self.assertIn("From before the twelve months", t)
        self.assertIn("round: none applies (listed)", t)
        self.assertEqual(list(src), ["S2"])


class TheCheck(unittest.TestCase):
    def setUp(self):
        self.src = {"S1": {"url": URL, "said": [TEXT], "claims": []}}

    def faults(self, md, fig=FIG):
        return cc.check(md, fig, self.src, VALUES)[0]

    def test_a_sound_report_is_clean(self):
        self.assertEqual(self.faults(report()), [])

    def test_a_figure_nothing_gives(self):
        self.assertTrue(any(x.startswith("figure 733:") for x in self.faults(report("It sold 733 MW [S1]."))))

    def test_a_sum_that_does_not_come_out(self):
        bad = json.loads(json.dumps(FIG))
        bad["sums"][0]["figure"] = "1,350"
        self.assertTrue(any("is 1,250, not 1,350" in x for x in self.faults(report(), bad)))

    def test_an_input_its_source_does_not_hold(self):
        bad = json.loads(json.dumps(FIG))
        bad["sums"][0]["in"]["b"] = [470, "S1"]
        self.assertTrue(any("S1 does not hold 470" in x for x in self.faults(report(), bad)))

    def test_a_first_page_figure_no_section_carries(self):
        md = report().replace("It has 480 MW [S1].", "It sold 120 MW [S1].")
        self.assertTrue(any(x.startswith("first page: 120") for x in self.faults(md)))

    def test_ids_both_ways_and_the_address(self):
        got = self.faults(report("It is new [S4].", "S5 | nobody | https://x.com\n").replace(URL, "https://alphafuels.com/other"))
        for w in ("S4 is cited and not", "S5 is in the references and cited nowhere", "S1: its address"):
            self.assertTrue(any(w in x for x in got), w)

    def test_a_not_given_needs_its_test(self):
        md = report("The price is not given.")
        self.assertTrue(any("untested" in x for x in self.faults(md)))
        self.assertEqual(self.faults(md, dict(FIG, answers=[{"said": "The price is not given", "why": "S1's page read", "words": ["price of"]}])), [])

    def test_a_held_grid_beside_a_figure(self):
        self.assertTrue(any("names PJM beside a figure" in x for x in self.faults(report("PJM took 120 MW [S1]."))))
        self.assertTrue(any("may not be shown" in x for x in cc.work({"tables": [{"name": "p", "table": "t", "entity": "pjm:rto", "variable": "x"}]}, {}, VALUES)[3]))

    def test_its_own_workings_a_dash_and_a_storage_title(self):
        got = self.faults(report("The store has no price.\n\n### Storage grows\n\nA plant " + chr(0x2014) + " new."))
        for w in ("its own workings", "a title about batteries or storage", "an em dash"):
            self.assertTrue(any(w in x for x in got), w)

    def test_figures_in_other_units_dates_and_names_are_no_faults(self):
        self.assertEqual(self.faults(report("On 14 June 2026, under section 45Z, it paid USD 0.6 billion (Section 3) [S1].")), [])

    def test_only_plain_arithmetic(self):
        with self.assertRaises(cc.Bad):
            cc.reckon("__import__('os').getcwd()", {})
        self.assertAlmostEqual(cc.reckon("(a / b) ** (1 / 2) - 1", {"a": 4, "b": 1}), 1)

    def test_every_sum_is_printed(self):
        t = cc.annex(FIG, self.src, VALUES)
        self.assertIn("| 1,250 | cost of one kW, USD | 1000 x 600 [S1] / 480 [S1] |", t)


class ATable(unittest.TestCase):
    def test_by_year_and_the_waiting_folder_first(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": d, "THESIS_TABLES": d}):
            with open(os.path.join(d, "eia_x.csv"), "w") as f:
                f.write("# Company #2's table\nentity,variable,ts_utc,value\nus,output,2025-01-01T00:00:00Z,10\nus,output,2025-02-01T00:00:00Z,8.5\nus,other,2025-01-01T00:00:00Z,1\n")
            spec = {"table": "eia_x", "entity": "us", "variable": "output", "by": "year"}
            self.assertEqual(tab.values(dict(spec, how="sum")), {"2025": 18.5})
            with self.assertRaises(ValueError):      # two rows in the year: which?
                tab.values(spec)


class TheCourse(unittest.TestCase):
    """The whole way with the answers written by the test, as a session would write them."""

    def step(self, c):
        try:
            return c.go()
        except co.Waiting as exc:
            return exc.tasks

    def test_from_the_store_to_two_readers_and_a_second_version(self):
        comp, year = lists()
        year["events"] = [e for e in year["events"] if e["checked"]]
        year["events"][1]["state"] = {"is": "not known"}
        with tempfile.TemporaryDirectory() as d:
            store = os.path.join(d, "store")
            for sub, x in (("companies", comp), ("events", year)):
                os.makedirs(os.path.join(store, sub))
                json.dump(x, open(os.path.join(store, sub, "zz.json"), "w"))
            json.dump({"zz": [{"date": "2026-05-02", "event": "The agency approved the Baytown plant, of 480"}]}, open(os.path.join(store, "figures.json"), "w"))
            a = argparse.Namespace(niche="Alpha power", key="zz", geo="United States", work=os.path.join(d, "w"), in_dir=d, passes=4, bar=8)
            with mock.patch.multiple(fl, STORE=store, STORE_C=os.path.join(store, "companies"), STORE_E=os.path.join(store, "events")):
                c = co.Course(a, TODAY, read=lambda url, *x, **k: {"ok": True, "text": TEXT, "why": ""}, values=VALUES, log=lambda *_: None)
                c.desk = os.path.join(d, "desk")
                at = lambda n: os.path.join(d, "w", n)      # noqa: E731
                put = lambda p, x: co.put(p, x)      # noqa: E731
                self.assertIn("gather1.md", self.step(c)[0][0])
                fill = {"key": "zz", "niche": "x", "geography": "x", "by": "gatherer", "day": "2026-12-22", "companies": [], "events": [
                    {"gap": "The agency approved the Baytown", "date": "2026-05-02", "what": "On 2 May the agency approved the Baytown plant, of 480 MW, for USD 600 million.", "kind": fl.yl.KINDS[5], "rank": 1, "url": URL, "title": "n",
                     "said": "On May 2, 2026 the agency approved the Baytown plant, of 480 MW, at a cost of $600 million.", "publisher": "Alpha Fuels",
                     "state": {"is": "final", "date": "2026-05-02", "what": "The approval is final.", "url": URL, "said": "words that stand nowhere", "publisher": "Alpha Fuels"}}]}
                put(at("gather1.json"), fill)
                self.assertEqual(self.step(c)[0][0], "mend")      # its passage does not stand in the page
                fill["events"][0]["state"]["said"] = "The approval is final."
                put(at("gather1.json"), fill)
                self.assertIn("mark1.md", self.step(c)[0][0])
                put(at("gather1_marks.json"), {"by": "gatherer", "day": "2026-12-22", "marks": {}})
                self.assertIn("signed by the filler", self.step(c)[0][2])
                put(at("gather1_marks.json"), {"by": "second reader", "day": "2026-12-22", "marks": {"e1": {"mark": "right"}, "e1.state": {"mark": "right"}}})
                self.assertIn("write1.md", self.step(c)[0][0])
                self.assertTrue(json.load(open(os.path.join(store, "figures.json")))["zz"][0]["event"].startswith("On 2 May the agency"))      # the pointer follows the rewritten event
                put(at("zz_v1.md"), report("It sold 733 MW [S1]."))
                put(at("zz_v1_figures.json"), FIG)
                self.assertEqual(self.step(c)[0][0], "mend")
                put(at("zz_v1.md"), report())
                self.assertIn("proof1.md", self.step(c)[0][0])      # its claims against its own tables, before a stranger reads it
                put(at("zz_v1_proof.md"), "Looks fine.\n")
                self.assertEqual(self.step(c)[0][0], "mend")
                put(at("zz_v1_proof.md"), "1 TO MEND\n\n1. most of what\n")
                self.assertIn("answer1.md", self.step(c)[0][0])
                put(at("zz_v1.md"), report("It sold 733 MW [S1]."))
                put(at("zz_v1_proof_done.md"), "1. mended\n")
                self.assertEqual(self.step(c)[0][0], "mend")      # what the mend changed is checked again
                put(at("zz_v1.md"), report())
                two = self.step(c)
                self.assertEqual(len(two), 2)      # both readers at once, each with a copy that names no version
                self.assertNotIn("v1", open(os.path.join(co.ROOT, two[0][0]) if not os.path.isabs(two[0][0]) else two[0][0]).read())
                for t, score in zip(two, ("SHOW, 8 of 10", "SHOW, 7 of 10")):
                    put(t[1], f"{score}\n\nfaults\n")
                self.assertIn("look2.md", self.step(c)[0][0])
                again = json.loads(json.dumps(fill["events"][0]))
                again["gap"] = "On 2 May the agency approved the Baytown plant,"
                put(at("gather2.json"), dict(fill, by="editor", events=[again]))
                self.assertIn("mark2.md", self.step(c)[0][0])
                put(at("gather2_marks.json"), {"by": "second reader", "day": "2026-12-22", "marks": {"e1": {"mark": "right"}, "e1.state": {"mark": "wrong", "why": "it was appealed"}}})
                self.assertIn("right2b.md", self.step(c)[0][0])      # the refused cell goes back once, to be written right
                self.assertIn("gather2_merged.json", open(at("right2b.md"), encoding="utf-8").read())
                put(at("gather2b.json"), dict(fill, by="editor", events=[again]))
                self.assertIn("mark2b.md", self.step(c)[0][0])
                put(at("gather2b_marks.json"), {"by": "second reader", "day": "2026-12-22", "marks": {"e1": {"mark": "right"}, "e1.state": {"mark": "right"}}})
                self.assertIn("mend2.md", self.step(c)[0][0])
                put(at("zz_v2.md"), report("It sold 120 MW [S1]."))
                put(at("zz_v2_figures.json"), FIG)
                self.step(c)
                put(at("zz_v2_proof.md"), "1 TO MEND\n\n1. The cost is not given: its page says $600 million. NOT IN THE STORE\n")
                self.assertIn("more2p.md", self.step(c)[0][0])      # a fact the proof found on a cited page goes into the store first, by the same door
                late = json.loads(json.dumps(again))
                late["what"] = "On 2 May the agency approved the Baytown plant, of 480 MW, at a cost of USD 600 million."
                put(at("gather2p.json"), dict(fill, by="editor", events=[late]))
                self.assertIn("mark2p.md", self.step(c)[0][0])
                put(at("gather2p_marks.json"), {"by": "second reader", "day": "2026-12-22", "marks": {"e1": {"mark": "right"}, "e1.state": {"mark": "wrong", "why": "a later step"}}})
                self.assertIn("right2pb.md", self.step(c)[0][0])      # a refused one goes back once here too
                put(at("gather2pb.json"), dict(fill, by="editor", events=[dict(late, gap="On 2 May the agency approved the Baytown plant,")]))
                self.assertIn("mark2pb.md", self.step(c)[0][0])
                put(at("gather2pb_marks.json"), {"by": "second reader", "day": "2026-12-22", "marks": {"e1": {"mark": "right"}, "e1.state": {"mark": "right"}}})
                self.assertIn("answer2.md", self.step(c)[0][0])
                self.assertIn("at a cost of USD 600 million", open(at("store2.md"), encoding="utf-8").read())
                self.assertIn("gather2p.json", open(at("answer2.md"), encoding="utf-8").read())
                self.assertIn("answer2.md", self.step(c)[0][0])      # and once only
                put(at("zz_v2_proof_done.md"), "1. mended\n")
                for t in self.step(c):
                    put(t[1], "**SHOW, 8 of 10**\n")
                got = self.step(c)
                self.assertEqual([[s for s, _ in g] for g in got], [[8, 7], [8, 8]])
                with mock.patch.object(cm, "transcripts", lambda *x: []):
                    self.assertEqual(co.summary(c, got), 2)
                self.assertIn("not measured", open(at("summary.md")).read())


class TheMeter(unittest.TestCase):
    def test_a_transcript_is_shared_out_among_its_tasks(self):
        line = lambda kind, when, **m: json.dumps({"type": kind, "timestamp": f"2026-12-22T{when}:00.000Z", "message": m})      # noqa: E731
        use = lambda i, o: {"input_tokens": i, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": o}      # noqa: E731
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "agent-1.jsonl")
            with open(p, "w") as f:
                f.write("\n".join([line("user", "10:00", content="do a/b/zz/look2.md"), line("assistant", "10:10", id="m1", usage=use(100, 10), content=[]),
                                   line("assistant", "10:10", id="m1", usage=use(100, 20), content=[{"type": "tool_use", "name": "WebSearch", "id": "t1"}]),
                                   line("user", "11:00", content="now a\\b\\zz\\mend2.md"), line("assistant", "11:30", id="m2", usage=use(300, 5), content=[])]))
            got = cm.stages_of(p, ["b/zz/look2.md", "b/zz/mend2.md"])
        look, mend = cm.reckoned(got["b/zz/look2.md"]), cm.reckoned(got["b/zz/mend2.md"])
        self.assertEqual((look["at the end"], look["written"], look["searches"]), (120, 20, 1))      # one message told twice is counted once
        self.assertEqual((mend["at the end"], mend["hours"]), (305, 0.5))


class PointerTwice(unittest.TestCase):
    """Session 31027 (crude, 22 December): a new event of the day opened with a key figure's words, and the pointer named two."""
    def test_a_pointer_keeps_the_event_it_named(self):
        import tempfile
        old = {"date": "2026-12-11", "what": "Sending crude from the Gulf to China cost USD 15.33 a barrel."}
        new = {"date": "2026-12-11", "what": "Sending crude from the Gulf to Britain cost USD 19.81 a barrel."}
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "figures.json")
            with open(p, "w", encoding="utf-8") as fh:
                json.dump({"k": [{"date": "2026-12-11", "event": "Sending crude from the Gulf"}]}, fh)
            lost = co.repoint("k", {"events": []}, {"events": [old]}, {"events": [old, new]}, d)
            with open(p, encoding="utf-8") as fh:
                got = json.load(fh)["k"][0]
        self.assertEqual(lost, [])
        self.assertTrue(old["what"].startswith(got["event"]) and not new["what"].startswith(got["event"]))


class OldTables(unittest.TestCase):
    """Session 31031 (rng, version 2): a table read in October gave 2025 before EIA had finished it."""
    def test_a_table_read_long_ago_is_named(self):
        import datetime as dt
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            for name, day in (("old_one", "20261024T010033Z"), ("new_one", "20261221T235010Z")):
                with open(os.path.join(d, name + ".csv"), "w", encoding="utf-8") as fh:
                    fh.write(f"# A table\n# Retrieved: {day} (UTC) by a connector\nentity,value\na,1\n")
            c = co.Course(argparse.Namespace(niche="x", key="zz", work=d), dt.date(2026, 12, 22))
            with mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": d}):
                self.assertEqual(c.old_tables({"tables": [{"table": "old_one"}, {"table": "new_one"}, {"table": "no_such"}]}), [("old_one", "2026-10-24")])


class Withheld(unittest.TestCase):
    """Session 31029 (uranium, version 2): "no primary page could be read" and "is not used here" read as a number known and kept back."""
    def test_it_is_said_once(self):
        said = lambda md: " ".join(cc.check(md, {"tables": [], "sums": []}, {}, lambda s: [])[0])      # noqa: E731
        self.assertNotIn("once is enough", said("A round. No primary page of it could be read.\n"))
        self.assertIn("once is enough", said("A round. No primary page of it could be read.\n\nA sum is reported and is not used here.\n"))


class TwoThatOpenAlike(unittest.TestCase):
    """Session 31029 (crude, 22 December): the rewrite of April's loan took the place of October's raise, which opens with the same 66 characters."""
    def test_a_rewrite_takes_the_place_of_the_event_it_names(self):
        import fill as fl
        words = "The Japan Bank for International Cooperation, Japan's state bank, "
        raised, signed = {"date": "2026-10-20", "what": words + "raised the ceiling of its loan."}, {"date": "2026-04-17", "what": words + "signed a loan of USD 104 million."}
        year = {"events": [raised, signed]}
        self.assertIs(fl.pointed_at({"date": "2026-04-17", "gap": words + "signed a loan"}, year), signed)
        self.assertIs(fl.pointed_at({"date": "2026-04-17", "gap": words.strip()}, year), signed)      # as many words of each: the day tells
        self.assertIs(fl.pointed_at({"date": "2026-04-17", "gap": "2026-10-20 " + words.strip()}, year), raised)


class BoldClaim(unittest.TestCase):
    """Session 31027 (curt, version 1): a finding's bold claim is a title, and none is about batteries."""
    def test_a_finding_about_batteries_is_a_fault(self):
        said = lambda md: " ".join(cc.check(md, {"tables": [], "sums": []}, {}, lambda s: [])[0])      # noqa: E731
        self.assertIn("a finding whose claim is about batteries", said("## 1. The market\n\n1. **In spring the batteries ran short of hours.** Words.\n"))
        self.assertNotIn("whose claim is about batteries", said("## 1. The market\n\n1. **In spring the surplus outlasted its takers.** Batteries took part.\n- **Battery**: a term.\n"))


class RefusedStatus(unittest.TestCase):
    """Session 31027 (rng, 22 December): a joint venture's status was refused, and its "no round applies" stood without one."""
    def test_no_round_applies_goes_with_the_refused_status(self):
        import fill as fl
        cell = {"url": "https://www.example.com/a", "said": "Bright, a joint venture of A and B", "publisher": "A"}
        fill = {"key": "k", "niche": "n", "geography": "United States", "by": "filler", "day": "2026-12-22", "events": [], "companies": [
            {"name": "Bright", "role": dict(cell, value="Joint venture of A and B"), "status": dict(cell, value="Private"), "owner": dict(cell, value="A and B"),
             "round": {"applies": False, "why": "joint venture"}, "not_found": {}}]}
        for mark, held in (("wrong", None), ("right", {"applies": False, "why": "joint venture"})):
            marks = {"by": "reader", "day": "2026-12-22", "marks": {"c1.role": {"mark": "right"}, "c1.status": {"mark": mark, "why": "old"}, "c1.owner": {"mark": "right"}}}
            comp, _, _, _ = fl.merge(fill, marks, today="2026-12-22")
            self.assertEqual(comp["companies"][0]["round"], held)
            self.assertEqual([x for x in fl.cl.validate(comp) if "does not fit" in x], [])



class TermsHosts(unittest.TestCase):
    """Session 31033: a publisher whose terms bar automated reading and reuse is neither asked for a page nor cited by a cell."""

    def test_refused(self):
        import fill
        for u in ("https://www.kpler.com/blog/x", "https://kpler.com/", "https://www.prnewswire.com/news-releases/x.html", "https://a.substack.com/p/x"):
            self.assertEqual(fill.rp.pg.never(u), "not fetched: its terms need permission")
        for u in ("https://www.eia.gov/", "https://www.service.com/", "https://www.police.com/"):      # a host, not the end of a name
            self.assertEqual(fill.rp.pg.never(u), "")

    def test_a_rewritten_event_drops_the_closed_site(self):
        import fill
        old = {"sources": [{"url": u, "passages": ["words"]} for u in ("https://www.prnewswire.com/x", "https://www.eia.gov/a", "https://co.example/new")]}
        self.assertEqual([s["url"] for s in fill.older_sources(old, "https://co.example/new")], ["https://www.eia.gov/a"])

    def test_no_store_cell_rests_on_one(self):
        import glob
        import fill
        files = glob.glob(os.path.join(fill.STORE, "*", "*.json"))
        self.assertGreater(len(files), 10)
        for f in files:
            with open(f, encoding="utf-8") as h:
                text = h.read()
            self.assertNotIn("kpler.com", text, f)      # the other hosts' cells wait for Samuel (question 6 of 22 December 2026)



class AbsentIsSearched(unittest.TestCase):
    """Session 31033: "no owner says what a unit costs" is searched for in the whole saved page, not in the store's passage of it."""

    def setUp(self):
        import course_check as cc
        self.cc, self.sp = cc, cc.search_pages
        self.src = {"S1": {"url": "https://a.example/prospectus"}, "S2": {"url": "https://b.example/"}, "S3": {"url": "https://c.example/"}}
        self.sp._TEXT.update({"https://a.example/prospectus": "Costs are projected at about $16.87 per SWU for the plant.", "https://b.example/": "Nothing here.",
                              "https://c.example/": None})
        self.addCleanup(self.sp._TEXT.clear)

    def test_the_whole_page_is_searched(self):
        found, missing = self.sp.hits(self.src, ["per  SWU"])
        self.assertEqual((list(found), missing), (["S1"], ["S3"]))
        self.assertEqual(self.sp.hits(self.src, ["per SW"])[0], {})      # whole words

    def test_what_an_entry_owes(self):
        s = "No owner of a plant says what one SWU will cost to make."
        self.assertTrue(self.cc.ABSENT.search(s))
        self.assertIn("not searched for", self.cc.unsearched(s, {"why": "searched"}, self.src)[0])
        got = self.cc.unsearched(s, {"why": "searched", "words": ["per SWU"]}, self.src)
        self.assertEqual(len(got), 1)
        self.assertIn("S1 may give", got[0])
        self.assertEqual(self.cc.unsearched(s, {"why": "x", "words": ["per SWU"], "seen": {"S1": "a market price"}}, self.src), [])

    def test_the_only_is_not_searched(self):
        self.assertFalse(self.cc.ABSENT.search(self.cc.NOT_ABSENT.sub("", "It is the only one in the country.")))


if __name__ == "__main__":
    unittest.main()
