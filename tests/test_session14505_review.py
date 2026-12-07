"""Session 14505 (chain 805, part D): warehouse/analysis/findings/deep/review.py, the hunt's drafts read again with the
checks of the audit of 26 November 2026 as flags. The checks are pure functions; the rows are read from the files of
the repository (the draft audit of 19 November, each draft's yearly CSV, the ranking of 6 November)."""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "findings", "deep"))
import review  # noqa: E402


class Checks(unittest.TestCase):
    def test_typical_move_is_the_hunts(self):
        # hunt.test_claim: 1.4826 times the median absolute change between neighbouring years
        self.assertAlmostEqual(review.typical_move([1, 2, 4, 7, 11]), 1.4826 * 2.5)
        self.assertEqual(review.typical_move([5]), 0.0)

    def test_a_trend_of_ten_years_carries_no_flag(self):
        years = list(range(2016, 2026))
        m = review.measure(years, [10, 12, 13, 15, 18, 19, 21, 24, 25, 27])
        self.assertEqual((m["years"], m["shape"], m["gaps"], m["spike_years"]), (10, "trend", 0, []))
        self.assertEqual(review.flags(m, "res_price", "The average residential electricity price in Texas"), [])

    def test_a_step_is_flagged_by_the_engines_own_rule(self):
        years = list(range(2014, 2026))
        m = review.measure(years, [10.0, 10.2, 9.9, 10.1, 10.0, 10.1, 20.0, 20.2, 19.9, 20.1, 20.0, 20.1])
        self.assertEqual((m["shape"], m["break_year"]), ("step", "2020"))
        self.assertIn("step", review.flags(m))

    def test_fewer_than_eight_years_is_a_note_and_never_a_flag(self):
        # the ruling decided on 29 November 2026: "A floor of eight years? No." The count stays beside the draft.
        m = review.measure(list(range(2019, 2026)), [1, 2, 3, 4, 5, 6, 7])
        self.assertEqual(m["years"], 7)
        self.assertNotIn("short", review.FLAGS)
        self.assertNotIn("short", review.flags(m))
        self.assertEqual(review.notes(m), ["short"])
        m8 = review.measure(list(range(2018, 2026)), [1, 2, 3, 4, 5, 6, 7, 8.5])
        self.assertEqual(review.notes(m8), [])
        self.assertEqual(review.notes(m8, one_a_year=True), ["one_a_year"])

    def test_a_year_that_leaves_and_comes_back(self):
        years = list(range(2016, 2026))
        self.assertEqual(review.spikes(years, [70, 71, 70, 72, 71, 48, 70, 69, 68, 67]), [2021])
        self.assertEqual(review.spikes(years, [70, 71, 72, 73, 74, 75, 76, 77, 78, 79]), [])
        # the first and the last year are never one: there is no year on the other side
        self.assertEqual(review.spikes([2019, 2020, 2021, 2022], [1, 1.1, 1.2, 9]), [])
        m = review.measure(years, [70, 71, 70, 72, 71, 48, 70, 69, 68, 67])
        self.assertIn("spike", review.flags(m))

    def test_a_typical_move_near_zero(self):
        years = list(range(2010, 2026))
        m = review.measure(years, [9, 9, 9, 9, 9, 9, 9, 9, 12, 12, 12, 12, 12, 12, 20, 20])
        self.assertGreaterEqual(m["zero_moves"], review.ZERO_SHARE)
        self.assertIsNone(m["strength"])
        self.assertIn("flat", review.flags(m))

    def test_years_missing_inside_the_window(self):
        m = review.measure([2010, 2011, 2012, 2014, 2015, 2016, 2017, 2018, 2019], [1, 2, 3, 4, 5, 6, 7, 8, 9])
        self.assertEqual(m["gaps"], 1)
        self.assertIn("gaps", review.flags(m))

    def test_words_and_candidates(self):
        m = review.measure(list(range(2016, 2026)), [10, 12, 13, 15, 18, 19, 21, 24, 25, 27])
        self.assertEqual(review.flags(m, "cheapest_hour", "The cheapest hour of the day at ERCOT's West hub"), ["clock"])
        self.assertEqual(review.flags(m, "tight_solar", "Solar's output in ERCOT's tightest hours"), ["net_load"])
        # Samuel's answer 4 of 30 November 2026: EIA's own figures for a held grid's area are public. A note, never a flag.
        self.assertEqual(review.flags(m, "pair_flow", "The flow from Canada to New York (EIA's region)"), [])
        self.assertEqual(review.notes(m, text="The flow from Canada to New York (EIA's region)"), ["held_area"])
        self.assertEqual(review.notes(m, text="Southwest Power Pool (SWPP, EIA-930 balancing authority)"), ["held_area"])
        self.assertEqual(review.notes(m, text="The hottest hour in the Midwest (EIA's region)", region="wt_midw"), ["held_area"])
        self.assertEqual(review.notes(m, text="ERCOT (ERCO, EIA-930 balancing authority)", region="ba_erco"), [])
        # New York the state (Census, a tariff) is not EIA's region for a grid; a grid's own name always counts
        self.assertEqual(review.notes(m, text="Pay in data processing and hosting: New York", region="pay518_NY", tables="census_cbp_hosting_annual"), [])
        self.assertEqual(review.notes(m, text="NYISO's zone prices", tables="nyiso_zone_prices"), ["held_area"])
        self.assertNotIn("held_grid", review.FLAGS)
        self.assertEqual(review.flags(m, "ba_mean_mw", "ERCOT (ERCO, EIA-930 balancing authority)"), [])
        self.assertEqual(review.flags(m, "queue_share", "Batteries' share of the MW requested"), ["battery"])
        self.assertEqual(review.flags(m, "x", "y", verdict="not checked"), ["audit"])
        self.assertEqual(review.flags(m, "x", "y", license="license needed: large_load_waits is internal"), ["license"])
        self.assertEqual(review.flags(None, "x", "y"), ["no_claim"])
        # an event draft is one event against other years: none of the checks of a yearly series reads it
        steps = review.measure(list(range(2014, 2026)), [10.0, 10.2, 9.9, 10.1, 10.0, 10.1, 20.0, 20.2, 19.9, 20.1, 20.0, 20.1])
        self.assertEqual(review.flags(steps, "x", "y", event=True), ["event"])
        self.assertEqual(review.flags(None, "x", "y", event=True), ["event"])
        self.assertEqual(review.notes(steps, event=True), [])

    def test_one_years_move_larger_than_the_whole_change_is_a_note(self):
        m = review.measure(list(range(2016, 2026)), [10, 11, 12, 18, 12, 13, 13, 14, 14, 15])
        self.assertAlmostEqual(m["largest_move_share"], 6 / 5)
        self.assertIn(m["largest_move_year"], (2019, 2020))
        self.assertIn("big_year", review.notes(m))
        steady = review.measure(list(range(2016, 2026)), [10, 12, 13, 15, 18, 19, 21, 24, 25, 27])
        self.assertNotIn("big_year", review.notes(steady))
        for key in review.flags(None, "tight_solar", "Batteries in New York, hour of the day", verdict="", license="internal"):
            self.assertIn(key, review.FLAGS)

    def test_no_dash_in_the_words(self):
        text = open(os.path.join(ROOT, "warehouse", "analysis", "findings", "deep", "review.py"), encoding="utf-8").read()
        self.assertNotIn(chr(0x2014), text)
        self.assertNotIn(chr(0x2013), text)


class Files(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        need = [os.path.join(ROOT, review.AUDIT, "inventory.csv"), os.path.join(ROOT, review.SHORTLIST), os.path.join(ROOT, review.DRAFTS)]
        if not all(os.path.exists(p) for p in need):
            raise unittest.SkipTest("the draft audit, the shortlist or docs/findings is not in this checkout")
        cls.rows = review.drafts(ROOT)
        cls.by = {r["slug"]: r for r in cls.rows}

    def test_every_draft_is_read(self):
        self.assertEqual(len(self.rows), 549)
        self.assertEqual(sum(1 for r in self.rows if r["in_forty"] == "yes"), 40)

    def test_the_yearly_file_is_read_past_its_comment_lines(self):
        rows = review.read_yearly(os.path.join(ROOT, "docs", "findings", "authorities", "ba-co2-intensity-ba-erco.csv"))
        self.assertEqual(rows[0][0], 2018)
        self.assertFalse(rows[0][3])                                   # 2018 is not a full year of the table
        full = review.claim_years(rows, 2019, 2025)
        self.assertEqual([y for y, _, _ in full], list(range(2019, 2026)))
        self.assertAlmostEqual(full[0][1], 408.4747335908475)
        self.assertIsNone(review.claim_years(rows, 2018, 2025))        # the claim's first year must be a full year

    def test_the_audits_counts_on_the_forty_are_found_again(self):
        # the audit of 26 November: 12 of the forty a step by the engine's own rule (finding 6); draft 3 on hours chosen
        # by net load (finding 3); draft 6 a mean of clock hours (finding 4); drafts 8 and 9 EIA's rows for New York
        # and New England (finding 2)
        c = review.counts(self.rows)
        self.assertEqual(c["step"][0], 12)
        self.assertEqual(c["net_load"][0], 1)
        self.assertEqual(c["clock"][0], 1)
        self.assertEqual(review.note_counts(self.rows)["held_area"][0], 2)   # drafts 8 and 9: a note since the answer of 30 November
        self.assertEqual(c["event"][0], 2)                             # two of the forty are event drafts, not yearly series
        self.assertEqual(c["audit"][0], 0)                             # the forty were chosen from the drafts that passed
        # finding 7: nine of the forty on six or seven years
        self.assertEqual(review.note_counts(self.rows)["short"][0], 9)

    def test_a_real_draft_with_a_year_that_leaves_and_returns(self):
        r = self.by["ba-load-factor-ba-nwmt"]                          # 73.4, 72.3, 49.0, 68.6, ... percent: 2021 stands alone
        self.assertEqual(r["spike_years"], "2021")
        self.assertIn("spike", r["flags"].split(";"))

    def test_a_held_grids_row_repeats_no_sentence_and_no_figure(self):
        import csv
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "all.csv")
            review.write_csv(p, self.rows, ["a first line"])
            lines = open(p, encoding="utf-8", newline="").read().splitlines()
            self.assertEqual(lines[0], "# a first line")
            got = {r["slug"]: r for r in csv.DictReader(lines[1:])}
        self.assertEqual(len(got), 549)
        held = [r for r in self.rows if review.withheld(r)]
        self.assertGreater(len(held), 20)
        for r in held:
            g = got[r["slug"]]
            self.assertEqual(g["sentence"], review.NOT_REPEATED)
            self.assertEqual((g["first"], g["last"], g["change"], g["typical_move"]), ("", "", "", ""))
        open_row = got["ba-co2-intensity-ba-erco"]
        self.assertIn("315 kg CO2 per MWh in 2025", open_row["sentence"])
        self.assertEqual(got["ba-co2-intensity-ba-isne"]["sentence"], review.NOT_REPEATED)
        text = "\n".join(lines)
        self.assertNotIn(chr(0x2014), text)
        self.assertNotIn(chr(0x2013), text)

    def test_years_that_do_not_follow_the_two_end_years(self):
        # the share of ERCOT West's dearest hours that fell in winter: 12.5, 14.8, 35.2, 12.5, 0, 42.0, 100, 17.0, 1.1,
        # 18.2, 64.8 percent. The last year is above the first and the five tests pass; the years between follow no line.
        r = self.by["winter-top-share-ercot-lz-west"]
        self.assertGreater(float(r["p_trend"]), review.P_TREND)
        self.assertIn("no_trend", r["flags"].split(";"))
        # Florida's gas fleet's fuel per MWh, 2001 to 2024: every stretch of years points the same way
        r = self.by["gas-heat-rate-hr-gas-fl"]
        self.assertLess(float(r["p_trend"]), 0.001)
        self.assertNotIn("no_trend", r["flags"].split(";"))

    def test_the_internal_pages_file_is_what_the_tool_writes(self):
        import json
        p = os.path.join(ROOT, "site", "data", "findings_review.json")
        if not os.path.exists(p):
            self.skipTest("site/data/findings_review.json is not in this checkout")
        held = json.load(open(p, encoding="utf-8"))
        clean, kept = review.reading_list(self.rows)
        made = review.site_file(self.rows, kept, held["made"])
        self.assertEqual(json.loads(json.dumps(made)), held)
        self.assertEqual(len(held["drafts"]), 549)
        self.assertEqual(held["counts"], {"drafts": 549, "forty_no_flag": sum(1 for r in self.rows if r["in_forty"] == "yes" and not r["flags"]),
                                          "rest_no_flag": len(clean), "listed": len(kept)})
        for row in held["drafts"].values():                            # no sentence and no figure: the page has the draft's own
            self.assertEqual(sorted(row), ["break_year", "first_year", "flags", "last_year", "notes", "order", "p_trend", "shape", "spike_years", "years"])
            for k in row["flags"]:
                self.assertIn(k, held["flags"])
            for k in row["notes"]:
                self.assertIn(k, held["notes"])
        self.assertNotIn("short", held["flags"])                       # no floor of eight years (ruled 29 November 2026)
        self.assertEqual(held["rulings"], "docs/reviews/rulings-decided-2026-11-29.md")

    def test_the_internal_page_draws_the_line_beside_each_draft(self):
        page = open(os.path.join(ROOT, "site", "app", "internal", "findings", "page.tsx"), encoding="utf-8").read()
        self.assertEqual(page.count("<ReviewLine id={d.id} row={reviewOf(d.id)} />"), 1)
        self.assertEqual(page.count("<ReviewLine id={id} row={reviewOf(id)} />"), 1)
        self.assertIn("data-review-source={REVIEW.counts.drafts}", page)
        lib = open(os.path.join(ROOT, "site", "lib", "findingreview.ts"), encoding="utf-8").read()
        self.assertIn('import "server-only";', lib)                    # the internal view only: never in a browser bundle
        for name in ("site/lib/findingreview.ts", "site/components/analysis/ReviewLine.tsx", "site/scripts/test-findings-review-render.mjs"):
            text = open(os.path.join(ROOT, *name.split("/")), encoding="utf-8").read()
            self.assertNotIn(chr(0x2014), text)
            self.assertNotIn(chr(0x2013), text)

    def test_the_reading_list(self):
        clean, kept = review.reading_list(self.rows)
        self.assertTrue(all(r["in_forty"] == "no" and not r["flags"] for r in clean))
        self.assertTrue(all(r["verdict"] in ("passed", "passed after a fix") and r["shape"] == "trend" for r in clean))
        self.assertTrue(any("short" in r["notes"].split(";") for r in kept))   # no floor of eight years: such a draft is listed, with its note
        seen = {}
        for r in kept:
            seen[r["candidate"]] = seen.get(r["candidate"], 0) + 1
        self.assertLessEqual(max(seen.values()), review.MAX_PER_CANDIDATE)
        order = [(-(r["rank_sum"] or 0), -float(r["strength"] or 0)) for r in kept]
        self.assertEqual(order, sorted(order))
        self.assertGreater(len(kept), 50)
        for r in kept:
            self.assertIsNone(review.BATTERY_WORDS.search(r["sentence"]))
            if review.HELD_NAMES.search(r["sentence"]):                # a held grid by name: listed, its figures not repeated
                self.assertTrue(review.withheld(r))
        self.assertFalse(any(r["family"] in review.EVENT_FAMILIES for r in kept))


if __name__ == "__main__":
    unittest.main()
