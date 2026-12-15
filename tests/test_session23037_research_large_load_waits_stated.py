"""Chain 910 (session 23037): the written answer "the waits for a grid connection that public documents state for a large load"
(warehouse/analysis/research/q_large_load_waits_stated.py), the fourth thirty's fc08 and the fifth's gc07.

Pinned here: the pick of the answer's own wordings, of the two questions it refuses by name and of the questions that stay where
they were (the Texas large-load answer's own, a generator's queue, a place outside the three grids, a held grid); and, on a table
MADE UP here and written into a temporary folder (every entity, figure, title and address is invented: a pattern, not data), the
counts, the statements listed as written, the rows that are never read (another grid's, a duration that is not a load's wait, a
figure for every distribution project, a megawatt row), the Python file reprinting every count, and each refusal by name. No
duration is added, averaged or ranked anywhere. No model is called: RESEARCH_GENERAL is set to off for each test and put back
after. No real table, network or database is read.
"""
import csv
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_large_load_waits_stated as q  # noqa: E402

NAME = "large_load_waits_stated"
READ = "2032-01-05T00:00:00Z"
COLUMNS = ["event_id", "event_date", "event_type", "parties", "entity_ids", "mw", "price", "currency", "status", "source", "source_url", "entity_group",
           "entity_type", "row_kind", "mw_low", "mw_high", "duration_as_stated", "wait_basis", "wait_counted", "load_scope", "stage_class",
           "document_title", "document_type", "page", "event_date_basis", "document_class", "public_basis", "regulator", "state", "grid", "source_flag",
           "statement_id", "retrieved_at"]
LARGE = "large loads (or every load at transmission voltage: the notes say which)"
EVERY = "all distribution projects, not large loads"
IN_WORDS = "stated in words, not as a figure: see the document"


def row(i, grid, parties, duration, basis, stage, day, doc, kind="wait", counted="yes", scope=LARGE, mw="", state="ZZ", dtype="commission filing"):
    r = dict.fromkeys(COLUMNS, "")
    r.update({"event_id": f"llpub:madeup{i:02d}", "event_date": day, "event_type": "large_load_statement", "parties": parties, "mw": mw,
              "status": stage, "source": "erw:large_load_public", "source_url": f"https://example.invalid/made-up/{doc}.pdf", "entity_group": parties,
              "entity_type": "utility", "row_kind": kind, "duration_as_stated": duration, "wait_basis": basis, "wait_counted": counted if kind == "wait" else "",
              "load_scope": scope if kind == "wait" else "", "stage_class": stage, "document_title": f"MADE UP title of document {doc}, with a comma",
              "document_type": dtype, "page": str(i + 1), "event_date_basis": "document", "document_class": "regulatory filing",
              "public_basis": "public regulatory filing", "regulator": "MADE UP Commission", "state": state, "grid": grid,
              "statement_id": f"llstmt:madeup{i:02d}", "retrieved_at": READ})
    return r


def rows_made_up(with_spp=False):
    """ERCOT: five statements read (two measured in one document of one entity, one expected, one general statement, one written in words)
    and three rows never read; CAISO: two expected; four rows of grids this answer never reads, each with a figure that must appear nowhere."""
    rows = [row(1, "ercot", "MADE UP Utility A", "11 made-up days", "measured", "5 under construction or energized", "2031-03-03", "a"),
            row(2, "ercot", "MADE UP Utility A", "12 made-up days", "measured", "5 under construction or energized", "2031-03-03", "a"),
            row(3, "ercot", "MADE UP Operator B", "13 made-up weeks", "expected", "2 study or engineering", "2031-06-09", "b", dtype="operator report"),
            row(4, "ercot", "MADE UP Regulator C", "a few made-up months", "general statement", "2 study or engineering", "2030-11-20", "c"),
            row(5, "ercot", "MADE UP Utility D", IN_WORDS, "what happened, no duration written", "none", "2031-07-01", "d"),
            row(6, "ercot", "MADE UP Utility A", "771 made-up days", "measured", "none", "2031-03-03", "a", counted="no: a regulator's approval time"),
            row(7, "ercot", "MADE UP Utility A", "772 made-up days", "measured", "5 under construction or energized", "2031-03-03", "e", scope=EVERY),
            row(8, "ercot", "MADE UP Utility A", "", "", "2 study or engineering", "2031-08-08", "f", kind="mw", mw="773"),
            row(9, "caiso", "MADE UP Utility E", "14 to 15 made-up months", "expected", "4 signed service agreement", "2031-02-02", "g"),
            row(10, "caiso", "MADE UP Operator F", "16 made-up days", "expected", "2 study or engineering", "2031-09-30", "h", dtype="operator report"),
            row(11, "pjm", "MADE UP Utility G", "991 made-up days", "measured", "5 under construction or energized", "2031-10-10", "i"),
            row(12, "nyiso", "MADE UP Utility H", "992 made-up days", "measured", "5 under construction or energized", "2031-10-11", "j"),
            row(13, "more than one", "MADE UP Utility I", "993 made-up days", "expected", "2 study or engineering", "2031-10-12", "k", state="TX"),
            row(14, "none of the seven", "MADE UP Utility J", "994 made-up days", "expected", "2 study or engineering", "2031-10-13", "l", state="TX")]
    if with_spp:
        rows.append(row(15, "spp", "MADE UP District K", "up to 17 made-up years", "expected", "5 under construction or energized", "2031-04-04", "m"))
    return rows


def write_table(folder, rows):
    with open(os.path.join(folder, "large_load_public.csv"), "w", encoding="utf-8", newline="") as f:
        f.write("# MADE UP for a test (chain 910, session 23037): the large-load statements whose source document is public, as facts with a link\n"
                "# Shape: events; one row a figure a public document states. NO QUOTED TEXT. DO NOT SUM across rows or entities.\n"
                "# Retrieved: 20320105T000000Z (UTC) by a test; no request to anyone\n"
                "# License: public (made up)\n")
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question, with_spp=False):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d, rows_made_up(with_spp))
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def refused(self, question, **kw):
        card = self.ask(question, **kw)
        self.assertEqual(card["id"], "research_refusal", question)
        self.assertEqual(card["numbers"], {}, question)
        return card["refusal"].split(" The questions it answers today:")[0]

    @staticmethod
    def name(question):
        m, why = engine.pick(question)
        return (m.NAME if m is not None else None), why


class ThePick(General):
    def test_its_wordings_and_the_two_questions_it_refuses_by_name_go_to_it(self):
        for question in (q.EXAMPLE,
                         "How long do large loads wait to connect to the grid in Texas, according to public filings?",
                         "What delays do public documents state for a data center to be energized on ERCOT's grid?",
                         "What waits for a grid connection do public filings state for large loads in CAISO?",
                         "What waits for a grid connection do public filings state for large loads in the Southwest Power Pool?",
                         "How long would a 150 MW load wait for a grid connection in Texas?",      # the fourth thirty's fc08
                         "How many large loads are waiting to connect in ERCOT, and how many MW do they add up to?",      # the fifth thirty's gc07
                         "What is the median wait for a large load to connect in ERCOT?",
                         "How long does a load larger than 75 MW wait to connect in ERCOT?"):
            self.assertEqual(self.name(question)[0], NAME, question)

    def test_the_texas_large_load_answer_keeps_its_own_questions(self):
        texas = engine.load("q_large_loads_texas")
        for question in (texas.EXAMPLE,
                         "How much of the large load ERCOT has approved to energize was drawing power at its joint peak?",
                         "How many MW of large loads has ERCOT approved to energize?",
                         "How many MW of large loads has ERCOT approved to energize in its latest report?",
                         "How many MW of large loads has ERCOT approved to energize, and how many MW were they drawing at their joint peak?",
                         "How many MW of large load were observed running in ERCOT in its latest report?"):
            self.assertEqual(self.name(question)[0], texas.NAME, question)

    def test_a_generator_s_queue_and_a_data_center_s_dollars_stay_where_they_were(self):
        for question, want in (("How long did projects take from interconnection request to commercial operation in ERCOT?", "interconnection_time"),
                               ("How many projects, and how many MW, are active in ERCOT's interconnection queue?", "queue_mw"),
                               ("How fast is US private spending on data center construction growing?", "datacenter_construction_growth"),
                               ("How long does a 100 MW battery beside a data center wait to interconnect in ERCOT?", None)):
            got = self.name(question)[0]
            self.assertNotEqual(got, NAME, question)
            if want:
                self.assertEqual(got, want, question)

    def test_a_place_outside_the_three_grids_is_refused_at_the_pick_as_a_place(self):
        # the main session's word of 14 December 2026: tests/test_session15210_research.py pins the first of these, and its picks stand
        for question in ("How long do data centers wait to connect in Virginia?",
                         "What waits for a grid connection do public filings state for large loads in Pennsylvania?",
                         "How long does a 100 MW load wait for an interconnection in Georgia?",      # the third thirty's z08
                         "How long does a large load wait to connect in Dallas?",
                         "What waits for a grid connection do public filings state for large loads in Arizona?"):
            got, why = self.name(question)
            self.assertIsNone(got, question)
            self.assertEqual(why[0], "place", question)
        self.assertEqual(q.PLACES, {"ercot", "texas", "caiso", "california", "spp", "southwest power pool"})

    def test_a_held_grid_pjm_and_a_forecast_are_refused_before_it(self):
        for question, kind in (("How long does a large load wait to connect in New York?", "held"),
                               ("How long do data centers wait to connect in NY?", "held"),
                               ("What waits for a grid connection do public filings state for large loads in New England?", "held"),
                               ("What waits for a grid connection do public filings state for large loads in MISO?", "held"),
                               ("What waits for a grid connection do public filings state for large loads in PJM?", "none"),
                               ("How long do data centers wait to connect in Chicago?", "none"),
                               ("How long does a data center wait for a grid connection in Northern Virginia?", "none"),
                               ("How long will a large load wait to connect in ERCOT in 2099?", "none"),
                               ("What does a large load pay to connect in ERCOT, and how long does it wait?", "measure")):
            got, why = self.name(question)
            self.assertIsNone(got, question)
            self.assertEqual(why[0], kind, question)

    def test_what_it_declares(self):
        for attr in ("NAME", "TITLE", "ASKS", "EXAMPLE", "MATCH", "AVOID", "PLACES", "COVERS", "TABLES", "READS", "CSV_NAME", "SOURCE_PATH", "TAKES_QUESTION"):
            self.assertTrue(hasattr(q, attr), attr)
        self.assertIn("q_large_load_waits_stated", engine.MODULES)
        self.assertEqual(q.READ_GRIDS, ("ercot", "caiso", "spp"))
        for t in q.TABLES:
            self.assertTrue(engine.common.may_read(t, q.READS.get(t, []))[0], t)


class TheNumbers(General):
    def test_the_counts_and_the_statements_as_written(self):
        card = self.ask(q.EXAMPLE)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual(n, {"statements": 5, "measured": 2, "expected": 1, "general_statement": 1, "no_duration_written": 1, "documents": 4,
                             "entities": 4, "oldest_document": "2030-11-20", "newest_document": "2031-07-01"})
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertEqual({x["key"] for x in card["reproduced"]["python"]}, set(n))      # the Python file reprints every one of them
        sub, why = card["subtitle"], card["why"]
        self.assertIn("Public documents state 5 waits for a large load on ERCOT's grid (2 measured, 1 expected, 1 general statement, 1 with no duration "
                      "written), in 4 documents of 4 entities, dated 20 November 2030 to 1 July 2031", sub)
        self.assertIn("stage class under construction or energized, measured: 11 made-up days and 12 made-up days (MADE UP Utility A, commission filing "
                      "of 3 March 2031)", sub)
        self.assertIn("Stage class study or engineering, expected: 13 made-up weeks (MADE UP Operator B, operator report of 9 June 2031)", why)
        self.assertIn("Stage class study or engineering, a general statement: a few made-up months (MADE UP Regulator C, commission filing of 20 November "
                      "2030)", why)
        self.assertIn("not waits the ERW measured", why)
        self.assertIn("not added, averaged or ranked", why)
        self.assertIn("None of them says how long a load asked about today would wait", why)
        self.assertIn("picture of a chart", why)
        self.assertIn("Texas is read as ERCOT's grid", why)
        self.assertEqual(card["answers"], "What waits for a grid connection do public documents state for a large load on ERCOT's grid (each statement as "
                                          "written, counted and not combined)?")
        self.assertEqual(card["chart"]["kind"], "bars_free")
        self.assertEqual(card["chart"]["series"][0]["values"], [2, 1, 1, 1])
        self.assertEqual(card["rows_count"], 5)
        self.assertIn("MADE UP Operator B; MADE UP Regulator C; MADE UP Utility A; MADE UP Utility D", card["source_line"])
        self.assertIn("read 2032-01-05", card["source_line"])
        for text in (sub, why, card["footnote"], card["csv_text"], card["python_file"], card["do_file"]):
            self.assertNotIn(chr(0x2014), text)

    def test_the_statement_written_in_words_is_kept_as_it_is_and_counted(self):
        card = self.ask(q.EXAMPLE)
        self.assertEqual(card["numbers"]["no_duration_written"], 1)
        self.assertIn(f"Stage class not classed, what happened, with no duration written: {IN_WORDS} (MADE UP Utility D, commission filing of 1 July 2031)",
                      card["why"])
        self.assertEqual([r["duration_as_stated"] for r in card["rows"] if r["parties"] == "MADE UP Utility D"], [IN_WORDS])

    def test_no_other_row_is_read_shown_or_counted(self):
        for question in (q.EXAMPLE, "What waits for a grid connection do public filings state for large loads in CAISO?"):
            card = self.ask(question)
            everything = " ".join([card["subtitle"], card["why"], card["csv_text"], card["footnote"], card["source_line"], str(card["numbers"])])
            # not a load's wait, every distribution project, a megawatt row; PJM's, NYISO's, more than one grid's and no grid's
            for figure in ("771", "772", "773", "991", "992", "993", "994", "MADE UP Utility G", "MADE UP Utility H", "MADE UP Utility I", "MADE UP Utility J"):
                self.assertNotIn(figure, everything, (question, figure))
            self.assertEqual({r["grid"] for r in card["rows"]}, {"ercot" if "ERCOT" in question else "caiso"})
            self.assertTrue(all(r["wait_counted"] == "yes" and r["load_scope"] == LARGE for r in card["rows"]))

    def test_each_csv_row_carries_where_the_figure_stands(self):
        card = self.ask(q.EXAMPLE)
        for r in card["rows"]:
            for col in ("duration_as_stated", "source_url", "document_title", "page", "event_date", "public_basis", "parties", "table", "read"):
                self.assertTrue(str(r[col]).strip(), (col, r))
            self.assertEqual((r["table"], r["read"]), ("large_load_public", READ))
        body = [ln for ln in card["csv_text"].splitlines() if not ln.startswith("#")]
        self.assertEqual(len(list(csv.DictReader(body))), 5)      # a title with a comma stays one field

    def test_the_numbers_are_counts_and_nothing_is_made_of_the_durations(self):
        rows = [dict(r, table="large_load_public", read=r["retrieved_at"]) for r in rows_made_up()[:5]]
        n = q.numbers(rows)
        self.assertEqual(set(n), {"statements", "measured", "expected", "general_statement", "no_duration_written", "documents", "entities",
                                  "oldest_document", "newest_document"})
        self.assertEqual(n["measured"] + n["expected"] + n["general_statement"] + n["no_duration_written"], n["statements"])
        # the Python file and the do-file never take the column of the figures, and turn no text into a number
        for word in ('["duration_as_stated"]', "to_numeric", "astype(float)", "mean(", "median("):
            self.assertNotIn(word, q.PY)
        do = q.stata(5)
        self.assertNotIn("destring duration_as_stated", do)
        self.assertNotIn("summarize duration", do)
        self.assertNotIn("///", do)
        # the list is in the order of stage class, reading and document date, whatever the figures are
        swapped = [dict(r, duration_as_stated={"11 made-up days": "99 made-up days"}.get(r["duration_as_stated"], r["duration_as_stated"])) for r in rows]
        self.assertEqual([r["event_id"] for r in sorted(rows, key=q._order)], [r["event_id"] for r in sorted(swapped, key=q._order)])

    def test_a_reading_the_table_did_not_have_before_is_counted_apart(self):
        rows = [dict(r, table="large_load_public", read=r["retrieved_at"]) for r in rows_made_up()[:3]]
        rows[2]["wait_basis"] = "a made-up reading"
        n = q.numbers(rows)
        self.assertEqual((n["statements"], n["measured"], n["expected"], n["other_basis"]), (3, 2, 0, 1))
        self.assertIn("other_basis=", q.PY)

    def test_texas_is_ercot_and_california_is_caiso(self):
        a = self.ask("How long do large loads wait to connect to the grid in Texas, according to public filings?")
        b = self.ask(q.EXAMPLE)
        self.assertEqual(a["numbers"], b["numbers"])
        c = self.ask("How long do public filings say a large load waits to connect in California?")
        self.assertEqual(c["id"], NAME, c.get("refusal"))
        self.assertEqual((c["numbers"]["statements"], c["numbers"]["expected"], c["numbers"]["measured"]), (2, 2, 0))
        self.assertIn("on CAISO's grid (all expected)", c["subtitle"])
        self.assertIn("None is measured. As written, stage class study or engineering, expected: 16 made-up days (MADE UP Operator F, operator report of "
                      "30 September 2031). Stage class signed service agreement, expected: 14 to 15 made-up months (MADE UP Utility E", c["subtitle"])
        self.assertIn("California is read as CAISO's grid", c["why"])
        self.assertNotIn("picture of a chart", c["why"])      # ERCOT's reason is not said of another grid
        self.assertTrue(c["reproduced"]["python_all_matched"])

    def test_one_statement_one_document_one_day(self):
        card = self.ask("What waits for a grid connection do public filings state for large loads in the Southwest Power Pool?", with_spp=True)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        self.assertIn("Public documents state 1 wait for a large load on the Southwest Power Pool's grid (expected), in 1 document of 1 entity, dated "
                      "4 April 2031. None is measured. As written, stage class under construction or energized, expected: up to 17 made-up years", card["subtitle"])


class TheRefusals(General):
    def test_a_load_of_a_stated_size(self):
        said = self.refused("How long would a 150 MW load wait for a grid connection in Texas?")      # fc08
        self.assertIn("puts a size on the load (150 MW)", said)
        self.assertIn("no statement the table holds is tied to a load's size", said)
        self.assertIn(q.EXAMPLE, said)
        self.assertNotIn("made-up", said)      # no figure of the table is given in its place
        self.assertIn("puts a size on the load (75 MW)", self.refused("How long does a load larger than 75 MW wait to connect in ERCOT?"))
        # the reason, on the rows this answer reads: none carries megawatts beside its duration
        with tempfile.TemporaryDirectory() as d:
            write_table(d, rows_made_up())
            rows, _ = q.compute(d, question=q.EXAMPLE)
        self.assertTrue(rows and all("mw" not in r for r in rows))

    def test_a_count_or_the_mw_of_the_loads_waiting(self):
        said = self.refused("How many large loads are waiting to connect in ERCOT, and how many MW do they add up to?")      # gc07
        self.assertIn("not this answer's figure", said)
        self.assertIn("picture of a chart", said)
        self.assertIn("ercot_large_load_status", said)
        self.assertIn("DO NOT SUM", said)
        self.assertIn("large_loads_texas_peak_share", said)
        self.assertIn(engine.load("q_large_loads_texas").EXAMPLE, said)
        self.assertNotIn("made-up", said)
        other = self.refused("How many large loads are waiting to connect in CAISO?")
        self.assertNotIn("picture of a chart", other)
        self.assertIn("counts statements, not loads", other)
        self.assertIn("not this answer's figure", self.refused("How many MW of large loads were still waiting for ERCOT's approval to energize in its latest report?"))

    def test_a_median_an_average_and_the_typical_wait(self):
        for question, word in (("What is the median wait for a large load to connect in ERCOT?", "median"),
                               ("How long does a large load wait on average for a grid connection in CAISO?", "average"),
                               ("What is the typical wait for a data center to connect to the grid in California?", "typical"),
                               ("What is the longest wait for a grid connection a public filing states for large loads in ERCOT?", "longest")):
            said = self.refused(question)
            self.assertIn(f"(its word: {word})", said, question)
            self.assertIn("combines no durations", said, question)
            self.assertNotIn("made-up", said, question)

    def test_a_forecast_and_a_load_of_one_s_own(self):
        self.assertIn("not forecasts", self.refused("How long is a large load projected to wait for a grid connection in ERCOT?"))
        self.assertIn("a load of the asker's own", self.refused("How long would our data center wait for a grid connection in ERCOT?"))

    def test_a_period_no_grid_and_two_grids(self):
        self.assertIn("names a period (2025)", self.refused("What waits for a grid connection did public filings state for large loads in ERCOT in 2025?"))
        self.assertIn("names a period (since 2024)",
                      self.refused("What waits for a grid connection have public filings stated for large loads in ERCOT since 2024?"))
        self.assertIn("names no grid", self.refused("What waits for a grid connection do public filings state for large loads?"))
        two = self.refused("What waits for a grid connection do public filings state for large loads in ERCOT and in CAISO?")
        self.assertIn("one grid's statements at a time", two)
        self.assertFalse(two.split("Not held: ")[1].startswith("the question names more than one"))      # that start would hand it to the planner

    def test_a_grid_with_no_statement_is_refused_by_name(self):
        said = self.refused("What waits for a grid connection do public filings state for large loads in the Southwest Power Pool?")
        self.assertIn("holds no statement of a large load's wait for the Southwest Power Pool", said)

    def test_a_held_grid_or_another_place_that_reached_it_is_refused_without_a_count(self):
        # the engine refuses these before the answer is asked; asked of the answer itself they are refused by name, and no table is opened
        for question, word in (("How long does a large load wait to connect in New York?", "New York"),
                               ("How long does a large load wait to connect in PJM?", "PJM"),
                               ("How long does a large load wait to connect in MISO?", "MISO"),
                               ("How long does a large load wait to connect in Virginia?", "Virginia"),
                               ("How long does a large load wait to connect in Pennsylvania?", "Pennsylvania"),
                               ("How long does a large load wait to connect in New Mexico?", "New Mexico")):
            with self.assertRaises(q.NoData) as got:
                q.compute(os.path.join(ROOT, "no such folder"), question=question)
            said = str(got.exception)
            self.assertIn(word, said, question)
            self.assertNotRegex(said, r"\d", question)      # no count, no figure
        self.assertIn("the question names New Mexico;", str(got.exception))      # New Mexico is one place, not two
        with self.assertRaises(q.NoData):
            q.compute(os.path.join(ROOT, "no such folder"))      # no question: no grid


if __name__ == "__main__":
    unittest.main()
