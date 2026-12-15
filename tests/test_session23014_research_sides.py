"""Chain 910 (session 23014): Research, side by side.

A question that sets one hub, grid, state or fuel against another is asked once a side and given one card
(warehouse/analysis/research/engine.py: sides, sides_named, side_by_side; the answers that declare SIDES and SIDE_NUMBER).
Pinned here: how the six comparison questions of the thirty are split into one-side questions, the wordings that must
not be split (they take the path they took before), the one number each answer is compared on, and, on a small made-up
curtailment table written into a temporary folder, a two-side card: its numbers are the two single answers' numbers
under their prefixes, its one Python file reprints them, its CSV carries the side column, and a side whose year is not
held refuses the whole, by name. No table of the warehouse, no network and no model is used: RESEARCH_GENERAL is set to
off for each test and put back after it.
"""
import os
import sys
import tempfile
import types
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_capacity  # noqa: E402
import q_battery_states  # noqa: E402
import q_curtailment_year  # noqa: E402
import q_ercot_hub_price  # noqa: E402
import q_premium_years  # noqa: E402
import q_queue_mw  # noqa: E402
import q_retail_power  # noqa: E402
import q_spp_hub_year  # noqa: E402

V02 = "How many MW of battery storage are active in ERCOT's interconnection queue, against solar and against gas?"
V04 = "In how many hours of 2025 was the real-time price at ERCOT's West hub below zero, against the North hub?"
V05 = "How many MWh of wind and solar did SPP curtail in 2025, against CAISO?"
V06 = "How many MW of battery storage began operating in Texas in 2025, against California?"
V07 = "What was the average day-ahead price at SPP's South hub in 2025, against its North hub?"
B04 = "What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona and against Ohio?"

HEADER = ["Energy Research Warehouse (ERW): Wind and solar curtailment by ISO, monthly, MWh (a made-up copy for a test)",
          "Shape: series (docs/datastandard.md v0). freq P1M: ts_utc is the first of the month, 00:00:00Z.",
          "Retrieved: 20261213T152541Z (UTC) by a test",
          "Source: erw:iso_curtailment_monthly (made up)"]
COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
# made-up MWh a month, the same every month of a year, so a year's sum is known by eye: (solar, wind)
MADE_UP = {("caiso:ISO", 2023): (50.0, 5.0), ("caiso:ISO", 2024): (100.0, 10.0),      # 660 and 1,320 MWh a year
           ("spp:SPP", 2023): (2.0, 150.0), ("spp:SPP", 2024): (1.0, 200.0)}            # 2023 lacks July: not whole; 2024 is 2,412 MWh


def write_table(folder):
    with open(os.path.join(folder, "iso_curtailment_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in HEADER:
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")
        for (entity, year), (solar, wind) in MADE_UP.items():
            for month in range(1, 13):
                if (entity, year, month) == ("spp:SPP", 2023, 7):
                    continue
                for fuel, value in (("solar", solar), ("wind", wind)):
                    r = dict.fromkeys(COLUMNS, "")
                    r.update({"entity": entity, "variable": f"curtailed_{fuel}_mwh", "ts_utc": f"{year}-{month:02d}-01T00:00:00Z", "value": str(value),
                              "unit": "MWh", "freq": "P1M", "source": "made-up", "retrieved_at": "2026-09-29T01:09:38Z"})
                    f.write(",".join(r[c] for c in COLUMNS) + "\n")


def quiet(*_):
    return None


class Split(unittest.TestCase):
    """engine.sides: the one-side questions, or None. No table is opened."""

    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def test_the_six_questions_of_the_thirty(self):
        for q, mod, want in (
                (V02, q_queue_mw, [("battery storage", "How many MW of battery storage are active in ERCOT's interconnection queue?"),
                                   ("solar", "How many MW of solar are active in ERCOT's interconnection queue?"),
                                   ("gas", "How many MW of gas are active in ERCOT's interconnection queue?")]),
                (V04, q_ercot_hub_price, [("West", "In how many hours of 2025 was the real-time price at ERCOT's West hub below zero?"),
                                          ("North", "In how many hours of 2025 was the real-time price at ERCOT's North hub below zero?")]),
                (V05, q_curtailment_year, [("SPP", "How many MWh of wind and solar did SPP curtail in 2025?"),
                                           ("CAISO", "How many MWh of wind and solar did CAISO curtail in 2025?")]),
                (V06, q_battery_capacity, [("Texas", "How many MW of battery storage began operating in Texas in 2025?"),
                                           ("California", "How many MW of battery storage began operating in California in 2025?")]),
                (V07, q_spp_hub_year, [("South", "What was the average day-ahead price at SPP's South hub in 2025?"),
                                       ("North", "What was the average day-ahead price at SPP's North hub in 2025?")]),
                (B04, q_retail_power, [("Texas", "What did industrial customers pay per kWh for electricity in Texas over the last twelve months?"),
                                       ("Arizona", "What did industrial customers pay per kWh for electricity in Arizona over the last twelve months?"),
                                       ("Ohio", "What did industrial customers pay per kWh for electricity in Ohio over the last twelve months?")])):
            picked, why = engine.pick(q)
            self.assertIsNotNone(picked, (q, why))
            self.assertEqual(picked.NAME, mod.NAME, q)
            self.assertEqual(engine.sides_named(q, mod), want, q)
            self.assertEqual(engine.sides(q, mod), [one for _, one in want], q)
            for _, one in want:      # each side, asked alone, is the same answer's question
                self.assertEqual(engine.pick(one)[0].NAME, mod.NAME, one)

    def test_other_comparison_words_and_an_entity_by_either_name(self):
        self.assertEqual(engine.sides("How much wind did the Southwest Power Pool curtail in 2025 versus California?", q_curtailment_year),
                         ["How much wind did the Southwest Power Pool curtail in 2025?", "How much wind did the California curtail in 2025?"])
        self.assertEqual(engine.sides("Mean day-ahead price at SPP's North hub in 2025 vs. the South hub", q_spp_hub_year),
                         ["Mean day-ahead price at SPP's North hub in 2025?", "Mean day-ahead price at SPP's South hub in 2025?"])
        self.assertEqual(engine.sides("How many MW of batteries were operating in West Virginia compared with Virginia and compared to New Mexico?", q_battery_capacity),
                         ["How many MW of batteries were operating in West Virginia?", "How many MW of batteries were operating in Virginia?",
                          "How many MW of batteries were operating in New Mexico?"])

    def test_wordings_that_are_not_split(self):
        for q, mod, why in (
                ("How many MWh of wind and solar did SPP curtail in 2025?", q_curtailment_year, "no comparison word"),
                ("How much wind and solar did CAISO curtail in 2025, in MWh, against the year before?", q_curtailment_year, "no second side"),
                # session 23059: "in 2025, against 2024" is now split by year for the yearly curtailment answer (YEAR_SIDES); pinned in that
                # session's test, and taken out of this list
                # session 23059: "SPP and CAISO ... in 2025, against 2024" is split by year now (each year side names both grids, and the
                # answer refuses two grids by name when asked); taken out of this list
                ("How many MWh did SPP and California curtail in 2025, against CAISO?", q_curtailment_year, "two entities before the comparison word"),
                ("How many MW of batteries were operating in Texas, against California and against Arizona and against Nevada?", q_battery_capacity, "four sides"),
                ("What was the average day-ahead price at SPP's South hub in 2025, against its North hub in 2024?", q_spp_hub_year, "a later side with a year of its own"),
                ("What was the average day-ahead price at SPP's South hub in 2025, against its North hub on weekdays?", q_spp_hub_year, "a later side with a condition"),
                ("What was the average day-ahead price at SPP's South hub in 2025, against the South hub?", q_spp_hub_year, "the first side named again"),
                ("What was the average day-ahead price in 2025, against SPP's North hub?", q_spp_hub_year, "no entity before the comparison word"),
                ("How many MW of batteries were operating in Texas against Washington?", q_battery_capacity, "Washington is not a side"),
                (V06, q_battery_states, "an answer with no SIDES"),
                (V04, q_premium_years, "an answer with no SIDES"),
                ("", q_spp_hub_year, "no question")):
            self.assertIsNone(engine.sides(q, mod), (q, why))
            self.assertIsNone(engine.sides_named(q, mod), (q, why))

    def test_only_the_checked_answers_declare_sides(self):
        declared = sorted(m for m in engine.MODULES if getattr(engine.load(m), "SIDES", None))
        self.assertEqual(declared, ["q_battery_capacity", "q_battery_fleet_years", "q_battery_year_revenue", "q_capacity_by_technology", "q_curtailment_days", "q_curtailment_year", "q_ercot_hub_price", "q_hub_price_year", "q_queue_mw", "q_retail_power", "q_spot_price",
                                    "q_spp_hub_year"])      # sessions 23019 and 23020 added three; session 23055 the days answer, session 23063 the battery's year, session 23107 the two crudes (each checked in its own test)
        self.assertEqual(len(declared), 12)      # session 23063: the battery's year; session 23107: the crudes
        for m in declared:
            self.assertTrue(hasattr(engine.load(m), "SIDE_NUMBER"), m)

    def test_the_one_number_each_answer_is_compared_on(self):
        hub = {"label": "2025", "lead": "rtm", "negative": True, "above": None}
        self.assertEqual(q_ercot_hub_price.SIDE_NUMBER("", hub, {})[0], "rtm_hours_mean_negative")
        self.assertEqual(q_ercot_hub_price.SIDE_NUMBER("", {**hub, "lead": "dam"}, {})[0], "dam_hours_negative")
        self.assertEqual(q_ercot_hub_price.SIDE_NUMBER("", {**hub, "negative": False, "above": 1000.0}, {})[0], "rtm_hours_mean_above")
        self.assertEqual(q_ercot_hub_price.SIDE_NUMBER("", {**hub, "negative": False, "lead": "gap"}, {})[0], "gap_usd")
        self.assertEqual(q_ercot_hub_price.SIDE_NUMBER("", {**hub, "negative": False, "lead": "dam"}, {})[:3],
                         ("dam_mean_usd", "Mean day-ahead price over 2025", "USD {} per MWh"))
        with self.assertRaises(q_ercot_hub_price.NoData):      # neither market named: no one figure
            q_ercot_hub_price.SIDE_NUMBER("", {**hub, "negative": False, "lead": "both"}, {})
        self.assertEqual(q_spp_hub_year.SIDE_NUMBER("What was the average day-ahead price at SPP's South hub in 2025?", {"year": "2025"}, {})[0], "mean_usd")
        self.assertEqual(q_spp_hub_year.SIDE_NUMBER("In how many hours of 2025 was the day-ahead price at SPP's South hub below zero?", {"year": "2025"}, {})[0],
                         "negative_hours")
        self.assertEqual(q_spp_hub_year.SIDE_NUMBER("What was the day-ahead price at SPP's South hub in 2025?", {"year": "2025"}, {})[0], "mean_usd")
        with self.assertRaises(q_spp_hub_year.NoData):
            q_spp_hub_year.SIDE_NUMBER("What was the highest and the lowest day-ahead price at SPP's South hub in 2025?", {"year": "2025"}, {})
        self.assertEqual(q_curtailment_year.SIDE_NUMBER("", {"what": "solar and wind", "year": "2025"}, {}), ("mwh", "Solar and wind curtailed in 2025", "MWh", 0))
        bat = {"added": "2025", "label": "October 2026"}
        self.assertEqual(q_battery_capacity.SIDE_NUMBER("How many MW of battery storage began operating in Texas in 2025?", bat, {})[0], "nameplate_mw")
        self.assertEqual(q_battery_capacity.SIDE_NUMBER("How many MWh of battery storage were operating in Texas?", bat, {"with_energy": 3, "generators": 3})[0],
                         "energy_mwh")
        with self.assertRaises(q_battery_capacity.NoData):      # a partial MWh is not set against another
            q_battery_capacity.SIDE_NUMBER("How many MWh of battery storage were operating in Texas?", bat, {"with_energy": 2, "generators": 3})
        ret = {"sector": "IND", "label": "2025", "measure": "price"}
        self.assertEqual(q_retail_power.SIDE_NUMBER("", ret, {"months": 12})[0], "price_cents_kwh")
        self.assertEqual(q_retail_power.SIDE_NUMBER("", {**ret, "measure": "sales"}, {"months": 12})[0], "sales_mwh")
        que = {"status": "active", "words": "ERCOT", "report": "ERCOT's own queue report, the latest read"}
        self.assertEqual(q_queue_mw.SIDE_NUMBER("How many MW of solar are active in ERCOT's interconnection queue?", que, {})[0], "mw")
        self.assertEqual(q_queue_mw.SIDE_NUMBER("How many solar projects are active in ERCOT's interconnection queue?", que, {})[0], "projects")
        with self.assertRaises(q_queue_mw.NoData):
            q_queue_mw.SIDE_NUMBER("How many solar projects, and how many MW, are active in ERCOT's interconnection queue?", que, {})

    def test_retail_power_does_not_give_the_latest_month_to_a_span_of_months(self):
        """The thirty's b04: "over the last twelve months" was given the latest month alone. Session 23014 refused it by name;
        session 23016 reads it (tests/test_session23016_research_retail_months_back.py). Here: it is a span of twelve, never
        the one month, and a span beside a year is still refused."""
        self.assertEqual(q_retail_power.months_back("What did industrial customers pay per kWh for electricity in Texas over the last twelve months?"), 12)
        with self.assertRaises(q_retail_power.NoData) as e:
            q_retail_power.read_question("What did industrial customers pay per kWh for electricity in Texas over the last twelve months of 2024?")
        self.assertIn("a span of months ending now and a year", str(e.exception))
        for q in ("What did industrial customers pay per kWh for electricity in Texas in 2025?",
                  "What did residential customers in Ohio pay for electricity in the latest month?",
                  "What did electricity cost residential customers in California in September 2026?"):
            q_retail_power.read_question(q)      # read as before


class OnAMadeUpTable(unittest.TestCase):
    """engine.answer on a made-up monthly curtailment table: CAISO 1,320 MWh and SPP 2,412 MWh in 2024; SPP's 2023 lacks July."""

    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d = d.name
        write_table(self.d)

    def ask(self, q, name, checks=True):
        return engine.answer(q, in_dir=self.d, out_dir=os.path.join(self.d, name), checks=checks, log=quiet)

    def test_a_two_side_card_is_the_two_single_answers(self):
        one = {"caiso": self.ask("How many MWh of wind and solar did CAISO curtail in 2024?", "caiso"),
               "spp": self.ask("How many MWh of wind and solar did SPP curtail in 2024?", "spp")}
        card = self.ask("How many MWh of wind and solar did CAISO curtail in 2024, against SPP?", "both")
        self.assertEqual(card["id"], "curtailment_year", card.get("refusal"))
        self.assertEqual(card["card_id"], "curtailment_year")
        self.assertEqual(card["sides"], ["CAISO", "SPP"])
        self.assertEqual(card["title"], q_curtailment_year.TITLE + ", SIDE BY SIDE")
        n = card["numbers"]
        want = {f"{slug}_{k}": v for slug, c in one.items() for k, v in c["numbers"].items()}
        self.assertEqual({k: v for k, v in n.items() if k != "sides_apart"}, want)      # every side's numbers, under its prefix, and nothing else
        self.assertAlmostEqual(n["caiso_mwh"], 1320.0)
        self.assertAlmostEqual(n["spp_mwh"], 2412.0)
        self.assertIsNone(n["spp_mwh_year_before"])      # SPP's 2023 is not whole: not filled, on the side-by-side card as on its own
        self.assertAlmostEqual(n["caiso_mwh_year_before"], 660.0)
        self.assertAlmostEqual(n["sides_apart"], 1092.0)
        # the one Python file reprints every number each single answer's file reprints, and the difference
        rep = card["reproduced"]
        self.assertTrue(rep["python_all_matched"], rep["python"])
        printed = {x["key"] for x in rep["python"]}
        singles = {f"{slug}_{x['key']}" for slug, c in one.items() for x in c["reproduced"]["python"]}
        self.assertEqual(printed, singles | {"sides_apart"})
        self.assertIn("caiso_mwh", printed)
        self.assertIn("not run here", rep["stata"])
        # one CSV: the engine's header lines, one naming the sides, then every side's rows behind a first column `side`
        text = card["csv_text"]
        head = [ln for ln in text.split("\n") if ln.startswith("#")]
        self.assertEqual(head, ["# " + ln for ln in card["csv_header"]])
        self.assertTrue(head[0].endswith("side by side"))
        self.assertTrue(head[-1].startswith("# Sides: CAISO (48 rows, asked as: How many MWh of wind and solar did CAISO curtail in 2024?); SPP (24 rows"), head[-1])
        body = [ln for ln in text.split("\n") if ln and not ln.startswith("#")]
        self.assertEqual(body[0], "side,role,grid,month,fuel,mwh,table,read")
        self.assertEqual(sum(1 for ln in body[1:] if ln.startswith("CAISO,")), 48)
        self.assertEqual(sum(1 for ln in body[1:] if ln.startswith("SPP,")), 24)
        self.assertEqual(card["rows_count"], 72)
        self.assertEqual(set(r["side"] for r in card["rows"]), {"CAISO", "SPP"})
        self.assertEqual(list(card["rows"][0])[0], "side")
        for slug, lab in (("caiso", "CAISO"), ("spp", "SPP")):      # a side's rows are its own answer's rows, to the letter
            own = one[slug]["csv_text"].split("\n", len(one[slug]["csv_header"]))[len(one[slug]["csv_header"])].split("\n")[1:]
            self.assertEqual([ln[len(lab) + 1:] for ln in body[1:] if ln.startswith(lab + ",")], [ln for ln in own if ln])
        with open(os.path.join(self.d, "both", q_curtailment_year.CSV_NAME), encoding="utf-8", newline="") as f:
            self.assertEqual(f.read(), text)
        # the words: the sides' sentences, the difference first in the paragraph, each side under its name, no word of advice
        self.assertEqual(card["subtitle"], one["caiso"]["subtitle"] + "; " + one["spp"]["subtitle"])
        self.assertTrue(card["why"].startswith("Solar and wind curtailed in 2024: the largest, SPP (2,412 MWh), less the smallest, CAISO (1,320 MWh), is 1,092 MWh."),
                        card["why"])
        for lab, slug in (("CAISO", "caiso"), ("SPP", "spp")):
            self.assertIn(f"\n\n{lab}: {one[slug]['subtitle']}. {one[slug]['why']}", card["why"])
        self.assertIn("(CAISO) " + one["caiso"]["answers"], card["answers"])
        self.assertIn("(SPP) " + one["spp"]["answers"], card["answers"])
        words = (card["subtitle"] + " " + card["why"] + " " + card["answers"]).lower()
        for banned in ("better", "should", "saving", "best", "worse", "cheaper", chr(0x2014)):
            self.assertNotIn(banned, words)
        self.assertEqual(card["chart"]["kind"], "bars_free")
        self.assertEqual(card["chart"]["x"], ["CAISO", "SPP"])
        self.assertEqual(card["chart"]["series"][0]["values"], [1320.0, 2412.0])
        self.assertEqual([t["table"] for t in card["table_lines"]], ["iso_curtailment_monthly"])
        self.assertEqual(card["tables"], q_curtailment_year.TABLES)
        self.assertEqual(card["csv_name"], q_curtailment_year.CSV_NAME)
        # the one do-file: to the owner's rules, each side kept, exported and read by the answer's own commands
        do = card["do_file"]
        self.assertNotIn("///", do)
        for lab, slug in (("CAISO", "caiso"), ("SPP", "spp")):
            self.assertIn(f'keep if side == "{lab}"', do)
            self.assertIn(f'export delimited using "erw_2026_research_curtailment_year_{slug}.csv", replace', do)
            self.assertIn(f'import delimited "erw_2026_research_curtailment_year_{slug}.csv", varnames(1) rowrange(2) stringcols(_all) clear', do)
        self.assertIn(f'import delimited "{q_curtailment_year.CSV_NAME}", varnames({len(card["csv_header"]) + 1}) rowrange({len(card["csv_header"]) + 2})', do)
        self.assertEqual(do.count("destring mwh, replace force"), 2)
        for name in ("curtailment_year.py", "curtailment_year.do", "curtailment_year.json", q_curtailment_year.CSV_NAME):
            self.assertTrue(os.path.exists(os.path.join(self.d, "both", name)), name)

    def test_another_wording_gives_the_same_numbers_under_the_same_names(self):
        a = self.ask("How many MWh of wind and solar did CAISO curtail in 2024, against SPP?", "a", checks=False)
        b = self.ask("How much wind and solar did California curtail in 2024, in MWh, compared with the Southwest Power Pool?", "b")
        self.assertEqual(b["sides"], ["California", "Southwest Power Pool"])      # the sides as typed
        self.assertEqual(b["numbers"], a["numbers"])      # the prefixes are the entities' first names in SIDES: caiso_, spp_
        self.assertTrue(b["reproduced"]["python_all_matched"], b["reproduced"]["python"])
        self.assertIn('keep if side == "Southwest Power Pool"', b["do_file"])
        self.assertIn('export delimited using "erw_2026_research_curtailment_year_spp.csv", replace', b["do_file"])

    def test_a_long_pair_of_sentences_gives_the_short_one(self):
        with mock.patch.object(engine, "SUBTITLE_MAX", 60):
            card = self.ask("How many MWh of wind and solar did CAISO curtail in 2024, against SPP?", "short", checks=False)
        self.assertEqual(card["subtitle"], "Solar and wind curtailed in 2024: CAISO 1,320 MWh; SPP 2,412 MWh")

    def test_a_side_not_held_refuses_the_whole_by_name(self):
        card = self.ask("How many MWh of wind and solar did CAISO curtail in 2023, against SPP?", "refused")
        self.assertEqual(card["id"], "research_refusal")
        said = card["refusal"].split(" The questions it answers today:")[0]
        self.assertIn("sets CAISO against SPP side by side, and the side SPP is not answered", said)
        self.assertIn("the Southwest Power Pool's curtailment is not held for every month of 2023 (not held: 2023-07)", said)
        self.assertIn("a card with a side missing is not shown", said)
        self.assertEqual(card["numbers"], {})
        self.assertFalse(os.path.exists(os.path.join(self.d, "refused", q_curtailment_year.CSV_NAME)))      # nothing of the side that was held is left

    def test_a_question_that_is_not_a_comparison_is_as_before(self):
        card = self.ask("How much wind and solar did CAISO curtail in 2024, in MWh, against the year before?", "single")
        self.assertEqual(card["id"], "curtailment_year")
        self.assertNotIn("sides", card)
        self.assertEqual(card["title"], q_curtailment_year.TITLE)
        self.assertAlmostEqual(card["numbers"]["mwh"], 1320.0)
        self.assertAlmostEqual(card["numbers"]["mwh_year_before"], 660.0)
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertFalse(card["csv_text"].split("\n")[len(card["csv_header"])].startswith("side,"))

    def test_a_side_is_never_handed_to_the_planner(self):
        """With the general path on, a single question naming two years goes to the planner; a side that does is refused."""
        called = []
        stub = types.ModuleType("general")
        stub.answer = lambda *a, **k: called.append(a) or {"id": "research_refusal", "refusal": "a stub, not the planner"}
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "on"}), mock.patch.dict(sys.modules, {"general": stub}), \
                mock.patch.object(engine, "spend_line", lambda card: None), mock.patch.object(engine, "general_left", lambda today=None: 0.0):
            card = self.ask("How many MWh of wind and solar did CAISO curtail in 2021 and 2024, against SPP?", "planner", checks=False)
            self.assertEqual(called, [])
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("the side CAISO is not answered (the question names more than one year", card["refusal"])
            engine.answer("How many MWh of wind and solar did CAISO curtail in 2021 and 2024?", in_dir=self.d, out_dir=None, checks=False, log=quiet)
            self.assertEqual(len(called), 1)      # the single question takes the path it took before


if __name__ == "__main__":
    unittest.main()
