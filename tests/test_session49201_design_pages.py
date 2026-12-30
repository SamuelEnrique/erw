"""Session 49201 (chain 1011): the three design pages' data files are rebuilt by the data machine's daily run.

warehouse/derived/design_pages.py and its two steps in warehouse/run_data_machine.sh (dm_design_board, dm_design_week):
the week it chooses, its refusals (nothing is written on a missing or held input, and never an older week), no held
grid's price in any file, and the steps' place in the run after their inputs. No test here reads the clock or the
network; the one that reads a table skips where warehouse/output is absent.
"""
import datetime as dt
import hashlib
import importlib.util
import json
import os
import pathlib
import re
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SH = ROOT / "warehouse" / "run_data_machine.sh"
PY = ROOT / "warehouse" / "derived" / "design_pages.py"
_spec = importlib.util.spec_from_file_location("design_pages_49201", PY)
dp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dp)
D = dt.date
UTC = dt.timezone.utc


def at(text):
    return dt.datetime.strptime(text, "%Y-%m-%dT%H").replace(tzinfo=UTC)


def digest(paths):
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


class TheWeek(unittest.TestCase):
    def test_the_newest_sunday_to_saturday_before_the_run(self):
        self.assertEqual(dp.calendar_week(D(2026, 12, 30)), (D(2026, 12, 20), D(2026, 12, 26)))   # a Wednesday
        self.assertEqual(dp.calendar_week(D(2026, 12, 27)), (D(2026, 12, 20), D(2026, 12, 26)))   # the Sunday after
        self.assertEqual(dp.calendar_week(D(2026, 12, 26)), (D(2026, 12, 13), D(2026, 12, 19)))   # the Saturday itself is not over
        self.assertEqual(dp.calendar_week(D(2027, 1, 3)), (D(2026, 12, 27), D(2027, 1, 2)))       # across the year's end
        for day in range(1, 29):
            first, last = dp.calendar_week(D(2026, 2, day))
            self.assertEqual((first.weekday(), last.weekday(), (last - first).days), (6, 5, 6))
            self.assertLess(last, D(2026, 2, day))

    def test_the_weeks_hours_are_eastern_days(self):
        h = dp.eastern_hours(D(2026, 12, 20), D(2026, 12, 26))
        self.assertEqual((len(h), h[0], h[-1]), (168, "2026-12-20T05:00:00Z", "2026-12-27T04:00:00Z"))
        self.assertEqual(len(dp.eastern_hours(D(2026, 3, 8), D(2026, 3, 14))), 167)     # the clocks go forward
        self.assertEqual(len(dp.eastern_hours(D(2026, 11, 1), D(2026, 11, 7))), 169)    # and back

    def test_a_week_is_whole_only_to_its_last_eastern_hour(self):
        run = D(2026, 12, 30)
        self.assertEqual(dp.last_whole_week(run, at("2026-12-27T04")), (D(2026, 12, 20), D(2026, 12, 26)))
        self.assertEqual(dp.last_whole_week(run, at("2026-12-27T03")), (D(2026, 12, 13), D(2026, 12, 19)))
        self.assertEqual(dp.last_whole_week(run, at("2026-12-24T05")), (D(2026, 12, 13), D(2026, 12, 19)))
        with self.assertRaises(dp.Refuse):
            dp.last_whole_week(run, at("2024-01-01T00"))

    def test_the_week_chosen(self):
        new, old = (D(2026, 12, 20), D(2026, 12, 26)), (D(2026, 12, 13), D(2026, 12, 19))
        self.assertEqual(dp.choose_week(D(2026, 12, 30), at("2026-12-27T23"), D(2026, 12, 19)), (new, new, None))
        # in the three days after the Saturday the week before may still be the newest held: built again, and said
        whole, newest, note = dp.choose_week(D(2026, 12, 28), at("2026-12-26T07"), D(2026, 12, 19))
        self.assertEqual((whole, newest), (old, new))
        self.assertIn("not whole yet", note)
        self.assertEqual(dp.choose_week(D(2026, 12, 29), at("2026-12-26T07"), D(2026, 12, 19))[0], old)
        # after that it is a failure, and the old files stay
        with self.assertRaises(dp.Refuse) as e:
            dp.choose_week(D(2026, 12, 30), at("2026-12-24T05"), D(2026, 12, 19))
        self.assertIn("2026-12-20 to 2026-12-26 is not held whole 4 days after its end", str(e.exception))

    def test_an_older_week_is_never_put_in_place_of_the_one_shown(self):
        with self.assertRaises(dp.Refuse) as e:
            dp.choose_week(D(2026, 12, 28), at("2026-12-24T05"), D(2026, 12, 26))
        self.assertIn("never drawn as new", str(e.exception))
        with self.assertRaises(dp.Refuse):
            dp.choose_week(D(2027, 1, 20), at("2026-12-24T05"), D(2026, 12, 26))


class TheTies(unittest.TestCase):
    REGION = {"AAA": "CAL", "BBB": "NW", "CCC": "NW", "DDD": "CAL"}
    H = ["2026-12-20T05:00:00Z", "2026-12-20T06:00:00Z", "2026-12-20T07:00:00Z"]

    def test_a_tie_once_from_the_first_code_else_the_other_side_turned_and_never_a_zero_for_no_report(self):
        rep = {("AAA", "BBB"): {self.H[0]: 100.0}, ("BBB", "AAA"): {self.H[0]: -90.0, self.H[1]: -70.0},
               ("AAA", "CCC"): {self.H[0]: 10.4, self.H[1]: 2.5}, ("AAA", "DDD"): {self.H[0]: 999.0}}
        out = dp.region_links(rep, self.H, self.REGION)
        self.assertEqual(list(out), ["CAL-NW"])                      # a tie inside one region is no exchange
        self.assertEqual(out["CAL-NW"]["members"], 2)
        self.assertEqual(out["CAL-NW"]["mw"], [110, 73, None])        # 100 + 10.4; 70 + 2.5, a half up; no report, no figure

    def test_an_authority_without_a_region_stops_the_build(self):
        with self.assertRaises(dp.Refuse):
            dp.region_links({("AAA", "ZZZ"): {self.H[0]: 1.0}}, self.H, self.REGION)

    def test_a_tie_abroad_the_map_has_not_drawn_is_refused(self):
        old = {"flows": {"links": [{"a": "CAL", "b": "NW", "abroad": False, "from": [1, 2], "to": [3, 4]}]}, "regions": [{"id": "CAL", "x": 1, "y": 2}, {"id": "NW", "x": 3, "y": 4}, {"id": "SW", "x": 5, "y": 6}]}
        link = lambda a, b: {f"{a}-{b}": {"a": a, "b": b, "mw": [1], "members": 1}}   # noqa: E731
        self.assertEqual(dp.placed(link("CAL", "NW"), old)[0]["to"], [3, 4])
        self.assertEqual(dp.placed(link("CAL", "SW"), old)[0]["to"], [5, 6])
        with self.assertRaises(dp.Refuse):
            dp.placed(link("CAN", "SW"), old)


class TheYardstick(unittest.TestCase):
    def rows(self, skip=None):
        flow, load = [], []
        for year in (2024, 2025, 2026):
            for d in range(20, 27):
                day = f"{year}-12-{d}"
                load.append((day, "AAA", 1000.0))
                if day != skip:
                    flow.append((day, "AAA", "BBB", -100.0))
        return flow, load

    def test_a_whole_week_is_counted(self):
        flow, load = self.rows()
        doc, gap = dp.yardstick(flow, load, {"AAA"}, {"AAA": "CAL", "BBB": "NW"}, D(2026, 12, 20), D(2026, 12, 26))
        self.assertIsNone(gap)
        self.assertEqual(doc["this_week"]["to"], "2026-12-26")
        self.assertEqual(doc["this_week"]["share"], 10.0)
        self.assertEqual(sorted(doc["same_week"]), ["2024", "2025"])

    def test_a_week_with_a_day_missing_is_not_counted_at_all(self):
        flow, load = self.rows(skip="2026-12-23")
        doc, gap = dp.yardstick(flow, load, {"AAA"}, {"AAA": "CAL", "BBB": "NW"}, D(2026, 12, 20), D(2026, 12, 26))
        self.assertNotIn("this_week", doc)
        self.assertIn("not whole", gap)

    def test_a_border_is_given_only_where_both_sides_hold_all_seven_days(self):
        days = [f"2026-12-{d}" for d in range(20, 27)]
        rows = [(d, "eia930:AAA-BBB", "AAA", "BBB", 168000.0) for d in days] + [(d, "eia930:BBB-AAA", "BBB", "AAA", -168000.0) for d in days]
        region = {"AAA": "CAL", "BBB": "NW"}
        self.assertEqual(dp.both_sides(rows, region, D(2026, 12, 20), D(2026, 12, 26))["pairs"], {"CAL-NW": [7.0, 7.0]})
        with self.assertRaises(dp.Refuse):
            dp.both_sides(rows[:-1], region, D(2026, 12, 20), D(2026, 12, 26))


class NothingIsWrittenOnAFault(unittest.TestCase):
    SETS = [dp.DATA / rel for rel in dp.WEEK_SET + dp.BOARD_SET]

    def test_a_missing_page_file_or_table_is_refused_by_name(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(dp.Refuse) as e:
                dp.Files(t).read("regions/mix/cal.json")
            self.assertIn("missing input", str(e.exception))
            with self.assertRaises(dp.Refuse) as e:
                dp.table(t, "eia930_all_interchange")
            self.assertIn("eia930_all_interchange", str(e.exception))

    def test_a_held_series_is_refused(self):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            for c in dp.CODES:
                for rel, doc in ((f"regions/mix/{c.lower()}.json", {"hourly": {"hours": {"start": "2026-12-01T05:00:00Z", "n": 2}, "demand": [1, 2]}}),
                                 (f"predict/region-{c.lower()}.json", {"series": {"demand": {"held": "license needed" if c == "NY" else None, "history_columns": ["ts_utc", "actual"], "history": [["2026-12-01T05:00:00Z", 1]]}}})):
                    (t / rel).parent.mkdir(parents=True, exist_ok=True)
                    (t / rel).write_text(json.dumps(doc), encoding="utf-8")
            with self.assertRaises(dp.Refuse) as e:
                dp.page_ends(dp.Files(t))
            self.assertIn("NY: demand is held", str(e.exception))

    def test_the_run_without_its_tables_exits_one_and_leaves_every_file(self):
        before = digest(self.SETS)
        with tempfile.TemporaryDirectory() as t:
            rc = dp.main(["--only", "week", "--today", "2026-12-30", "--tables", os.path.join(t, "none"), "--stage", os.path.join(t, "stage")])
        self.assertEqual(rc, 1)
        self.assertEqual(digest(self.SETS), before)

    def test_a_set_with_a_file_not_built_replaces_nothing(self):
        with tempfile.TemporaryDirectory() as t:
            stage, data = pathlib.Path(t) / "stage", pathlib.Path(t) / "data"
            for root, text in ((stage, "new"), (data, "old")):
                for rel in ("a/one.json", "a/two.json"):
                    (root / rel).parent.mkdir(parents=True, exist_ok=True)
                    (root / rel).write_text(text, encoding="utf-8")
            (stage / "a/two.json").unlink()
            with self.assertRaises(dp.Refuse):
                dp.replace(stage, ["a/one.json", "a/two.json"], data=data)
            self.assertEqual([(data / r).read_text(encoding="utf-8") for r in ("a/one.json", "a/two.json")], ["old", "old"])
            (stage / "a/two.json").write_text("new", encoding="utf-8")
            dp.replace(stage, ["a/one.json", "a/two.json"], data=data)
            self.assertEqual([(data / r).read_text(encoding="utf-8") for r in ("a/one.json", "a/two.json")], ["new", "new"])

    def test_a_file_that_cannot_be_put_in_place_takes_the_others_out_again(self):
        with tempfile.TemporaryDirectory() as t:
            stage, data = pathlib.Path(t) / "stage", pathlib.Path(t) / "data"
            for rel in ("a/one.json", "a/two.json"):
                (stage / rel).parent.mkdir(parents=True, exist_ok=True)
                (stage / rel).write_text("new", encoding="utf-8")
            (data / "a").mkdir(parents=True)
            (data / "a/one.json").write_text("old", encoding="utf-8")
            (data / "a/two.json").mkdir()                              # a folder stands where the second file goes
            with self.assertRaises(dp.Refuse) as e:
                dp.replace(stage, ["a/one.json", "a/two.json"], data=data)
            self.assertIn("put back", str(e.exception))
            self.assertEqual((data / "a/one.json").read_text(encoding="utf-8"), "old")

    def test_a_board_row_missing_or_held_stops_the_fourteen(self):
        row = lambda i, **k: {"id": i, "status": "ok", "label": i, "at": "", "unit": "$", "freq": "D", "last": {"t": "2026-12-22", "v": 1}, "moves": {}, "range": {}, "spark": {"t0": "2026-12-21", "d": [0, 1], "v": [1, 1]}, "source": 0, **k}   # noqa: E731
        board = {"built": "2026-12-29T16:12:48Z", "sources": ["EIA"], "rows": [row(i) for i, _, _ in dp.WANT]}
        self.assertEqual(len(dp.board_fourteen(board)["rows"]), 14)
        board["rows"][3]["status"] = "stale"
        with self.assertRaises(dp.Refuse):
            dp.board_fourteen(board)
        board["rows"][3] = row(dp.WANT[3][0], tags={"grid": "PJM"})
        with self.assertRaises(dp.Refuse):
            dp.board_fourteen(board)


class NoHeldGridsPrice(unittest.TestCase):
    def test_a_held_grids_row_is_known_by_its_tag_its_id_its_name_or_its_place(self):
        base = {"id": "ercot-hb-north-da", "label": "North hub", "at": "ERCOT", "tags": {"grid": "ERCOT"}}
        self.assertIsNone(dp.held_row(base))
        self.assertEqual(dp.held_row({**base, "tags": {"grid": "NYISO"}}), "NYISO")
        self.assertEqual(dp.held_row({**base, "id": "pjm-western-hub-da"}), "PJM")
        self.assertEqual(dp.held_row({**base, "label": "ISO-NE internal hub"}), "ISO-NE")
        self.assertEqual(dp.held_row({**base, "at": "MISO Indiana hub"}), "MISO")
        self.assertIsNone(dp.held_row({**base, "id": "eia-misc-fuel"}))

    def test_a_held_name_in_a_price_file_is_a_find(self):
        clean = {"design1001/board_all.json": {"rows": [{"id": "ercot-hb-north-da", "l": "North hub", "a": "ERCOT"}], "years": {"eia-brent-spot": []}, "watch": ["eia-brent-spot"]},
                 "design1001/board_open.json": {"rows": {"ercot-hb-north-da": {"l": "North hub", "a": "ERCOT"}}},
                 "design985/home.json": {"years": {"ercot": {}, "caiso": {}, "spp": {}}},
                 "design1001/front.json": {"index": {"/board": {"what": "prices", "file": "site/data/board.json", "figure": "1"}}, "before": {"ercot": []}}}
        self.assertEqual(dp.held_price_finds(clean), [])
        for name, doc in (("design1001/board_all.json", {"rows": [{"id": "nyiso-zone-j-da", "l": "Zone J", "a": ""}]}),
                          ("design1001/board_open.json", {"rows": {"x": {"l": "PJM West", "a": ""}}}),
                          ("design1001/board.json", {"rows": [{"id": "x", "name": "Power, New England", "where": "ISO-NE hub"}]}),
                          ("design985/home.json", {"years": {"ercot": {}, "pjm": {}}}),
                          ("design1001/front.json", {"index": {"/x": {"what": "a MWh at MISO's hub", "file": "f", "figure": "1"}}, "before": {}})):
            self.assertEqual(len(dp.held_price_finds({name: doc})), 1, name)


class TheFilesInPlace(unittest.TestCase):
    """The files as committed: what the daily run's two groups hold each set to after its step."""

    def read(self, rel):
        return json.loads((dp.DATA / rel).read_text(encoding="utf-8"))

    def test_the_board_set(self):
        docs = {rel: self.read(rel) for rel in dp.BOARD_SET}
        self.assertEqual(dp.held_price_finds(docs), [])
        whole, opened = docs["design1001/board_all.json"], docs["design1001/board_open.json"]
        self.assertEqual(whole["built"], opened["built"])
        self.assertEqual({r["id"] for r in whole["rows"]}, set(opened["rows"]))
        self.assertGreater(len(whole["rows"]), 500)
        self.assertEqual(set(whole["grids"]) - set(dp.HELD), set())
        for r in whole["rows"]:
            self.assertIsNone(dp.HELD_WORD.search(r["id"] + " " + r["l"] + " " + r["a"]), r["id"])

    def test_the_week_set(self):
        docs = {rel: self.read(rel) for rel in dp.WEEK_SET}
        self.assertEqual(dp.held_price_finds(docs), [])
        home, wk, front, yard, grid, both = (docs[dp.HOME], *(docs[f"design1001/{n}.json"] for n in ("week", "front", "yardstick", "grid", "both")))
        first, last = D.fromisoformat(wk["days"]["from"]), D.fromisoformat(wk["days"]["to"])
        self.assertEqual((first.weekday(), last.weekday(), (last - first).days), (6, 5, 6))         # Sunday to Saturday
        self.assertEqual(wk["hours"], dp.eastern_hours(first, last))
        self.assertEqual(home["flows"]["hours"][0], f"{first}T00:00:00Z")
        self.assertEqual(home["flows"]["hours"][-1], f"{last}T23:00:00Z")
        self.assertEqual(front["week"], {"from": wk["hours"][0], "to": wk["hours"][-1]})             # the front page's own check
        self.assertEqual(grid["days"], wk["days"])
        self.assertEqual((both["from"], both["to"]), (wk["days"]["from"], wk["days"]["to"]))
        self.assertNotIn(None, wk["us_demand"])
        for link in wk["links"]:
            self.assertEqual(len(link["mw"]), len(wk["hours"]))
        self.assertEqual(sorted(front["demand"]), sorted(dp.CODES))
        for c in dp.CODES:
            self.assertEqual(len(front["demand"][c]), len(wk["hours"]), c)
        self.assertEqual(sorted(grid["regions"]), sorted(dp.CODES))
        self.assertEqual(set(home["years"]), dp.OPEN_GRIDS)
        # the count of the week by California's own reports is this week's, or an earlier one under its own dates: never a later
        self.assertLessEqual(yard["this_week"]["to"], wk["days"]["to"])
        self.assertTrue(all(w["to"][5:] == wk["days"]["to"][5:] for w in yard["same_week"].values()))
        self.assertEqual(len(docs["design1001/board.json"]["rows"]), 14)


class TheDailyRun(unittest.TestCase):
    sh = SH.read_text(encoding="utf-8")

    def test_the_steps_come_after_their_inputs_and_before_the_commit(self):
        board, week = self.sh.index('soft_step dm_design_board "$PYTHON" warehouse/derived/design_pages.py --only board --held-check'), self.sh.index('soft_step dm_design_week "$PYTHON" warehouse/derived/design_pages.py --only week --held-check')
        for earlier in ("soft_step dm_sync", "soft_step dm_regions_tables", "soft_step dm_region_files", "soft_step dm_interchange_pairs", "soft_step dm_predict ", "soft_step dm_conditions_page", "soft_step dm_congestion_page",
                        "soft_step dm_storage_places", "soft_step dm_queue_places", "soft_step dm_data_faults", "soft_step dm_datacenter_page", "soft_step dm_capture_price", "soft_step dm_board_page", "soft_step dm_states_page",
                        "soft_step dm_industry_page", "soft_step dm_project_map", "soft_step dm_findings_recompute", "group dm_test_board", "group dm_test_regions", "group dm_test_replication", "group dm_test_conditions",
                        "group dm_test_storage_places"):
            self.assertLess(self.sh.index(earlier), min(board, week), earlier)
        commit = self.sh.index("# ---- 4. the commit")
        for name in ("dm_design_board", "dm_design_week"):
            test = self.sh.index(f"group dm_test_{name[3:]} \"{name}\"")
            self.assertLess(self.sh.index(f"soft_step {name} "), test)
            self.assertLess(test, self.sh.index("soft_step dm_predict_rt_price"))
            self.assertLess(test, commit)
        self.assertEqual(self.sh.count("soft_step dm_design_"), 2)

    def test_every_file_is_committed_and_tested_by_name(self):
        lists = " ".join(re.findall(r"^PAGE_PATHS\+?=\(([^)]*)\)", self.sh, re.M))
        for rels, name in ((dp.BOARD_SET, "dm_test_design_board"), (dp.WEEK_SET, "dm_test_design_week")):
            line = next(x for x in self.sh.splitlines() if x.startswith(f"group {name} "))
            self.assertEqual(line.split(" -- ")[1].split(), [f"site/data/{r}" for r in rels])
            for rel in rels:
                self.assertIn(f"site/data/{rel}", lists.split())
        self.assertIn("tests.test_session49201_design_pages.TheFilesInPlace.test_the_board_set", self.sh)
        self.assertIn("tests.test_session49201_design_pages.TheFilesInPlace.test_the_week_set", self.sh)

    def test_the_github_run_does_not_carry_it(self):
        # the runner holds neither the regions' tables nor the forecast's files: the step is the data machine's
        self.assertNotIn("design_pages", (ROOT / "warehouse" / "run_daily.sh").read_text(encoding="utf-8"))

    def test_the_builder_asks_no_network_and_no_model_and_writes_no_table(self):
        code = PY.read_text(encoding="utf-8")
        body = code[code.index('"""', 3) + 3:]
        for word in ("requests", "urllib", "http.client", "socket", "anthropic", "supabase", "redivis", "write_csv", "lock.py"):
            self.assertNotIn(word, body, word)
        self.assertEqual(re.findall(r"open\([^)]*[\"'][wa]b?[\"']", body), [])          # every write goes through put() or replace()
        for name in ("design_pages_front.mjs", "design_pages_count.mjs"):
            js = (PY.parent / name).read_text(encoding="utf-8")
            for word in ("fetch(", "process.exit", "http://", "https://", "/c/", "C:"):
                self.assertNotIn(word, js, f"{name}: {word}")
        for text in (code, self.sh):
            self.assertNotIn(chr(0x2014), text)

    def test_the_earlier_tools_stay_where_they_were(self):
        for name in ("front_data.mjs", "week_eastern.mjs", "yardstick.py", "yardstick_now.py", "count_now.mjs", "grid_data.py", "board_all.py", "board_data.py", "both_sides.py", "from_main.sh"):
            self.assertTrue((ROOT / "docs" / "state" / "c1001" / "tools" / name).exists(), name)


@unittest.skipUnless((ROOT / "warehouse" / "output" / "eia930_all_demand.csv").exists(), "the tables are not on this machine")
class TheTablesHere(unittest.TestCase):
    def test_the_lower_48s_demand_is_read_by_the_hour(self):
        got = dp.scan_series(dp.table(ROOT / "warehouse" / "output", "eia930_all_demand"), "eia930:US48", "2026-01-01T00:00:00Z").get("demand_mw", {})
        self.assertTrue(got)
        for hour, value in list(got.items())[:48]:
            self.assertRegex(hour, r"^\d{4}-\d\d-\d\dT\d\d:00:00Z$")
            self.assertGreater(value, 100000)


if __name__ == "__main__":
    unittest.main()
