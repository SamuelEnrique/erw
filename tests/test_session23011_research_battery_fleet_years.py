"""Chain 910 (session 23011): the Research answer battery_fleet_years (the thirty's i01).

The MW of battery storage operating at the end of each of the last years, in the United States or one grid's balancing
area, from the ERW's storage build-out table (storage_buildout_monthly). Pinned here: the pick for three wordings and for
the questions it must not take, that battery_capacity keeps the questions it had (no table needed), what the question's
words are read as, and, on a small made-up table written into a temporary folder, the numbers, the December rule and the
Python file reprinting every number. No test reads a warehouse table, the network or the live database. RESEARCH_GENERAL
is set to off around each test and put back after it."""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_fleet_years as mod  # noqa: E402
from research_common import NoData  # noqa: E402

WORDINGS = ["How many MW of battery storage were operating in the United States at the end of each of the last five years?",
            "At each of the past five year ends, how much battery storage capacity was operating in the US, in MW?",
            "Year by year, how many megawatts of batteries were in operation across the United States at the end of the last 5 years?"]
HEADER = ["MADE-UP ROWS FOR A TEST (tests/test_session23011_research_battery_fleet_years.py): no figure here is a real one",
          "Energy Research Warehouse (ERW): Battery storage built, by grid and month, by duration, against solar, and planned by year online; EIA-860M inventory of 2025-10 (derived, session 69)",
          "Shape: series (docs/datastandard.md v0). freq P1M: ts_utc is the first of the month, 00:00:00Z, and a value is the fleet at that month's end. "
          "entity iso:<caiso|ercot|isone|miso|nyiso|pjm|spp>, us:outside_isos, us:total.",
          "Retrieved: 20261213T153441Z (UTC) by warehouse/derived/storage_buildout.py",
          "Source: erw:storage_buildout ERW derived table, storage build-out method (docs/methods/storage_buildout.md)",
          "Derived from: eia860m_operating_generators; eia860m_planned_generators; eia860m_retired_generators",
          "License: public. A derived table inherits the most restrictive license of its inputs (Decision 23)."]
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage"


def months(first=(2019, 1), last=(2025, 10)):
    y, m = first
    while (y, m) <= last:
        yield y, m
        y, m = (y, m + 1) if m < 12 else (y + 1, 1)


def us_mw(y, m):
    """A made-up fleet: 100 MW in January 2019 and 10 MW more each month."""
    return 100.0 + 10.0 * ((y - 2019) * 12 + (m - 1))


def write_table(folder, drop=None):
    lines = []
    for y, m in months():
        if drop == (y, m):
            continue
        ts = f"{y:04d}-{m:02d}-01T00:00:00Z"
        read = "2026-12-04T15:12:12Z" if (y, m) == (2022, 12) else "2026-11-25T15:07:41Z"
        lines.append(f"us:total,battery_operating_mw,{ts},{us_mw(y, m)},MW,P1M,US,,,test:made_up,,{read},")
        lines.append(f"us:total,battery_operating_mwh,{ts},{us_mw(y, m) * 3},MWh,P1M,US,,,test:made_up,,{read},")      # another variable: not read
        lines.append(f"iso:ercot,battery_operating_mw,{ts},{us_mw(y, m) / 4},MW,P1M,US,,,test:made_up,,{read},")
        lines.append(f"iso:nyiso,battery_operating_mw,{ts},888888.0,MW,P1M,US,,,test:made_up,,{read},")      # an entity the answer never reads
    with open(os.path.join(folder, "storage_buildout_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        for h in HEADER:
            f.write("# " + h + "\n")
        f.write(COLS + "\n" + "\n".join(lines) + "\n")


class General(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)


class ThePick(General):
    def test_three_wordings_go_to_the_module(self):
        for q in WORDINGS + [mod.EXAMPLE, "How many MW of battery storage were operating in ERCOT at the end of each of the last five years?",
                             "How many MW of battery storage were operating in CAISO at the end of each year since 2020?"]:
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, "battery_fleet_years", q)

    def test_questions_it_must_not_take(self):
        for q, kind in (("How many MW of battery storage were operating in New York at the end of each of the last five years?", "held"),
                        ("How many MW of battery storage were operating in New England at the end of each of the last five years?", "held"),
                        ("How many MW of battery storage were operating in MISO at the end of each of the last five years?", "held"),
                        ("How many MW of battery storage were operating in PJM at the end of each of the last five years?", "none"),
                        ("How many MW of battery storage were operating in Texas at the end of each of the last five years?", "place"),
                        ("How many MW of battery storage were operating in Arizona at the end of each of the last five years?", "place"),
                        ("How many MW of battery storage will be operating in the United States at the end of each year to 2030?", "none")):
            got, why = engine.pick(q)
            self.assertIsNone(got, q)
            self.assertEqual(why[0], kind, q)

    def test_battery_capacity_and_the_others_keep_the_questions_they_had(self):
        # session 23080: one year-end named now comes here (battery_capacity refused it, saying that the year-ends are held)
        for q, name in (("How much battery storage capacity was operating in the United States at the end of 2025?", "battery_fleet_years"),
                        ("How many MW of battery storage were operating in Texas in the latest month held?", "battery_capacity"),
                        ("How many MW of battery storage were added in California in 2025?", "battery_capacity"),
                        ("How much battery storage capacity does California have?", "battery_capacity"),
                        ("How many MW of battery storage were operating in Puerto Rico in the latest month of EIA-860M?", "battery_capacity"),
                        ("Which states added the most battery storage in 2025?", "battery_states"),
                        ("How far has the evening price premium in Texas fallen as batteries were added, year by year?", "premium_batteries_texas"),
                        ("Year by year, what happened to ERCOT's evening peak spread as battery storage grew?", "premium_batteries_texas")):
            got, _ = engine.pick(q)
            self.assertIsNotNone(got, q)
            self.assertEqual(got.NAME, name, q)


class TheQuestion(General):
    def test_the_area_and_the_years_are_read(self):
        self.assertEqual(mod.read_question(WORDINGS[0]), ("us", None, "count", 5))
        self.assertEqual(mod.read_question(WORDINGS[1]), ("us", None, "count", 5))
        self.assertEqual(mod.read_question(WORDINGS[2]), ("us", None, "count", 5))
        self.assertEqual(mod.read_question("How many MW of battery storage were operating in ERCOT at the end of each of the last three years?"),
                         ("ercot", None, "count", 3))
        self.assertEqual(mod.read_question("How many MW of battery storage were operating in the Southwest Power Pool at the end of each year?"),
                         ("spp", None, "default", 5))
        self.assertEqual(mod.read_question("How many MW of battery storage were operating in CAISO at the end of each year since 2020?"),
                         ("caiso", [2020], "since", None))
        self.assertEqual(mod.read_question("How many MW of battery storage were operating in the US at the end of each year from 2019 to 2022?"),
                         ("us", [2019, 2020, 2021, 2022], "named", None))
        self.assertEqual(mod.read_question("How many MW of battery storage were operating in the US at the end of each year, 2020 and 2024?"),
                         ("us", [2020, 2024], "named", None))

    def test_what_it_does_not_give_is_refused_by_name(self):
        for q, word in (("How many MWh of battery storage were operating in the United States at the end of each of the last five years?", "nameplate MW"),
                        ("How many MW of battery storage were added in the United States in each of the last five years?", "not what was added"),
                        ("How many MW of battery storage were operating in each state at the end of each of the last five years?", "not states"),
                        ("How many MW of battery storage were operating in the United States at the end of each of the last twenty years?", "not a count of years"),
                        ("How many MW of battery storage were operating in ERCOT and CAISO at the end of each of the last five years?", "more than one grid"),
                        ("How many MW of battery storage were operating outside ERCOT at the end of each of the last five years?", "outside"),
                        ("How many MW of pumped hydro and battery storage were operating in the US at the end of each of the last five years?", "batteries only")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)


class OnAMadeUpTable(General):
    def test_five_year_ends_the_latest_month_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            card = engine.answer(WORDINGS[0], in_dir=d, out_dir=out, checks=True, log=lambda *_: None)
            self.assertEqual(card["id"], "battery_fleet_years", card.get("refusal"))
            n = card["numbers"]
            # the table runs to October 2025, so the Decembers held are 2019 to 2024 and the five latest are 2020 to 2024
            self.assertEqual((n["year_ends"], n["first_year"], n["last_year"]), (5, 2020, 2024))
            for y in (2020, 2021, 2022, 2023, 2024):
                self.assertEqual(n[f"mw_{y}"], us_mw(y, 12))
            self.assertNotIn("mw_2019", n)
            self.assertNotIn("mw_2025", n)
            self.assertEqual((n["first_mw"], n["last_mw"], n["change_mw"]), (us_mw(2020, 12), us_mw(2024, 12), 480.0))
            self.assertAlmostEqual(n["times"], us_mw(2024, 12) / us_mw(2020, 12), places=5)
            self.assertEqual((n["latest_month"], n["latest_mw"]), ("2025-10", us_mw(2025, 10)))
            rep = card["reproduced"]
            self.assertTrue(rep["python_all_matched"], rep)
            self.assertEqual({p["key"] for p in rep["python"]}, set(n))      # the Python file reprints every number
            self.assertIn("at the end of 2020", card["subtitle"])
            self.assertIn("at the end of 2024", card["subtitle"])
            self.assertIn("in October 2025, the latest month held", card["subtitle"])
            self.assertEqual(card["subtitle"].count(" MW"), 3)
            self.assertIn("not a year-end", card["why"])
            self.assertIn("not EIA's inventories as published at each year-end", card["why"])
            self.assertIn("read 2026-12-04", card["source_line"])
            self.assertEqual(card["rows_count"], 6)
            self.assertNotIn("888888", card["csv_text"])
            self.assertNotIn("nyiso", card["csv_text"].lower())
            self.assertEqual(card["chart"]["x"][-1], "October 2025 (not a year-end)")
            for word in ("should", "best", "savings", "avoided", "better"):
                self.assertNotIn(word, (card["subtitle"] + card["why"]).lower())

    def test_three_wordings_give_the_same_numbers(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            got = [mod.numbers(mod.compute(d, question=q)[0]) for q in WORDINGS]
            self.assertEqual(got[0], got[1])
            self.assertEqual(got[0], got[2])

    def test_a_grid_s_area_a_span_and_years_named(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            rows, meta = mod.compute(d, question="How many MW of battery storage were operating in ERCOT at the end of each of the last three years?")
            n = mod.numbers(rows)
            self.assertEqual((n["first_year"], n["last_year"], n["mw_2024"]), (2022, 2024, us_mw(2024, 12) / 4))
            self.assertIn("ERCOT's balancing area", mod.card(rows, meta, n)["subtitle"])
            rows, _ = mod.compute(d, question="How many MW of battery storage were operating in the US at the end of each year since 2021?")
            self.assertEqual([r["year"] for r in rows], [2021, 2022, 2023, 2024, 2025])
            self.assertEqual(rows[-1]["kind"], "latest month held")
            rows, _ = mod.compute(d, question="How many MW of battery storage were operating in the US at the end of each year from 2019 to 2021?")
            self.assertEqual([(r["year"], r["kind"]) for r in rows], [(2019, "year-end"), (2020, "year-end"), (2021, "year-end")])
            self.assertNotIn("latest_mw", mod.numbers(rows))      # years named that stop before the latest December: no latest month beside them

    def test_a_december_not_held_is_refused_never_filled(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            for q, words in (("How many MW of battery storage were operating in the US at the end of each year from 2017 to 2020?", ("Decembers of 2017, 2018",)),
                             ("How many MW of battery storage were operating in the US at the end of each year from 2023 to 2025?", ("December 2025 is not held", "October 2025")),
                             ("How many MW of battery storage were operating in the US at the end of each of the last nine years?", ("9 year-ends were asked", "2019 to 2024"))):
                with self.assertRaises(NoData) as e:
                    mod.compute(d, question=q)
                for w in words:
                    self.assertIn(w, str(e.exception), q)
        with tempfile.TemporaryDirectory() as d:
            write_table(d, drop=(2022, 12))      # a December missing inside the run: the months beside it are not used in its place
            with self.assertRaises(NoData) as e:
                mod.compute(d, question="How many MW of battery storage were operating in the US at the end of each year from 2021 to 2023?")
            self.assertIn("December 2022 is not held", str(e.exception))
            card = engine.answer("How many MW of battery storage were operating in the US at the end of each year from 2021 to 2023?", in_dir=d, out_dir=None,
                                 log=lambda *_: None)
            self.assertEqual(card["id"], "research_refusal")


class TheFile(unittest.TestCase):
    def test_no_forbidden_dash_and_a_do_file_to_the_rules(self):
        with open(mod.SOURCE_PATH, encoding="utf-8") as f:
            src = f.read()
        self.assertNotIn(chr(0x2014), src)
        do = mod.stata(5)
        self.assertNotIn("///", do)
        self.assertIn("replace force", do)
        self.assertIn("varnames(6) rowrange(7)", do)

    def test_it_reads_the_build_out_table_and_not_the_latest_inventory(self):
        self.assertEqual(mod.TABLES, ["storage_buildout_monthly"])      # year-ends are not rebuilt here from EIA-860M's survivors


if __name__ == "__main__":
    unittest.main()
