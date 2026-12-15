"""Chain 910 (session 23040): the flat-load answer by month and for a daily window of hours
(warehouse/analysis/research/q_flat_load_dollars_tons.py), the fifth thirty's gc02 and gc03 and the sixth thirty's hc01 and hc02.

By month: asked which month, the card names each grid's month with the highest and the month with the lowest dollars and tons, a
month ranking on its total over the hours counted; a month under 99 percent of its hours is named and not ranked; fewer than two
months to rank is a refusal. A daily window: a load that runs only between two clock hours takes its MW in those hours of the
day, on the grid's standard time all year (no daylight saving shift), the period's days on that clock too, the 95 percent floor
of the window's own hours. The sixth thirty: a data center running around the clock, and a constant load, are flat loads.

Pinned on tables MADE UP here and written into a temporary folder (every price and rate is invented: a pattern, not data),
against arithmetic done in the test with the datetime module and fixed offsets, never with the answer's own code. No model is
called: RESEARCH_GENERAL is set to off for each test and put back after. No real table is read and no request is made.
"""
import csv
import datetime as dt
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_flat_load_dollars_tons as q  # noqa: E402
import research_marginal as rm  # noqa: E402
from research_common import NoData  # noqa: E402

YEAR = 2019          # a made-up year of made-up rows
# the UTC year and two days more: a year on a grid's standard time ends 6 or 8 hours into the next UTC year
HOURS = [dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i) for i in range(8760 + 48)]
READ = "2020-02-02T02:02:02Z"
DAYS = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
# ERCOT's hub average by UTC month: February the highest per MWh, December the highest month's total (46 x 744 against 50 x 672)
ERCOT = {1: 22, 2: 50, 3: 26, 4: 28, 5: 30, 6: 32, 7: 34, 8: 36, 9: 38, 10: 40, 11: 42, 12: 46}
OLD_COLUMNS = ["grid", "measure", "month", "mw", "hours", "hours_in_month", "sum", "unit", "table", "tables", "read"]
NAME = "flat_load_dollars_tons"


def stamp(h):
    return h.strftime("%Y-%m-%dT%H:00:00Z")


def ercot_price(h):
    return ERCOT[h.month]


def erco_rate(h):
    return 300 + 10 * h.month


def caiso_price(h):          # the plain mean of NP15 (the UTC hour) and SP15 (the UTC hour plus 10)
    return h.hour + 5


def ciso_rate(h):
    return 200 + h.hour


def write(folder, table, head, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910): {head}\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder, ercot_lacks=(), ciso_rate_lacks=(), marginal=False):
    """Every figure invented. Day-ahead: ERCOT's hub average by UTC month (ERCOT above); CAISO's NP15 the UTC hour of the day and SP15 ten
    more; SPP's hubs 10 and 14. Average rates: ERCO 300 plus ten times the UTC month, CISO 200 plus the UTC hour, SWPP 500. `ercot_lacks`
    and `ciso_rate_lacks`: hours (datetimes, UTC) left out of ERCOT's price and of CISO's rate. Marginal rates of 2023's hours: Texas 600
    plus the hour of the day on Central standard time, California 350 plus the month on Pacific standard time."""
    ercot_lacks, ciso_rate_lacks = set(ercot_lacks), set(ciso_rate_lacks)
    write(folder, "ercot_all_hub_prices_history", "ERCOT hub prices", ["ts_utc", "value", "market", "node", "year", "retrieved_at"],
          [(stamp(h), ercot_price(h), "ercot_dam", "HB_HUBAVG", h.year, READ) for h in HOURS if h not in ercot_lacks]
          + [(stamp(h), 999, "ercot_rtm", "HB_HUBAVG", h.year, READ) for h in HOURS[:48]])      # real-time rows the answer must not read
    write(folder, "iso_hub_prices_history", "hub prices", ["ts_utc", "value", "market", "node", "retrieved_at"],
          [(stamp(h), h.hour + 10, "caiso_dam", "TH_SP15_GEN-APND", READ) for h in HOURS]
          + [(stamp(h), h.hour, "caiso_dam", "TH_NP15_GEN-APND", READ) for h in HOURS]
          + [(stamp(h), 10, "spp_dam", "SPPNORTH_HUB", READ) for h in HOURS] + [(stamp(h), 14, "spp_dam", "SPPSOUTH_HUB", READ) for h in HOURS]
          + [(stamp(h), 77, "nyiso_dam", "A HELD HUB", READ) for h in HOURS[:24]])               # a held grid's rows, never read
    write(folder, "iso_dam_hub_prices", "daily hub prices", ["ts_utc", "value", "market", "node", "retrieved_at"], [])
    write(folder, "carbon_intensity_hourly", "carbon intensity", ["entity", "variable", "ts_utc", "value", "retrieved_at"],
          [("eia930:ERCO", "intensity_demand", stamp(h), erco_rate(h), READ) for h in HOURS]
          + [("eia930:CISO", "intensity_demand", stamp(h), ciso_rate(h), READ) for h in HOURS if h not in ciso_rate_lacks]
          + [("eia930:SWPP", "intensity_demand", stamp(h), 500, READ) for h in HOURS])
    if marginal:
        rows = []
        for entity, off in (("avert:texas", 6), ("avert:california", 8)):
            t = dt.datetime(2023, 1, 1)
            while t.year == 2023:      # t is the standard-time hour; its row is written at the UTC hour
                rows.append((entity, rm.VARIABLE, stamp(t + dt.timedelta(hours=off)), 600 + t.hour if entity == "avert:texas" else 350 + t.month, READ))
                t += dt.timedelta(hours=1)
        write(folder, rm.TABLE, "hourly marginal rates", ["entity", "variable", "ts_utc", "value", "retrieved_at"], rows)


def on_clock(off, hours_of_day, shift=lambda h: 0):
    """The UTC hours of the tables whose hour on a clock `off` hours from UTC (plus `shift(h)`, for a clock that changes) falls in YEAR and
    in the hours of the day given: by datetime arithmetic alone."""
    out = []
    for h in HOURS + [HOURS[0] - dt.timedelta(hours=i) for i in range(1, 25)]:
        local = h + dt.timedelta(hours=off + shift(h))
        if local.year == YEAR and local.hour in hours_of_day:
            out.append(h)
    return out


def utc_year():
    return [h for h in HOURS if h.year == YEAR]


def columns(card):
    body = "\n".join(line for line in card["csv_text"].split("\n") if not line.startswith("#"))
    return next(csv.reader(io.StringIO(body)))


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"
        rm._cache.clear()

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question, checks=True, **kw):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, **kw)
            return engine.answer(question, in_dir=d, out_dir=out, checks=checks, log=lambda *a: None)

    def picked(self, question):
        mod, why = engine.pick(question)
        return mod.NAME if mod else "none (" + why[0] + ")"


GC02 = "Which month of 2025 cost a flat 100 MW load the most at day-ahead prices in ERCOT?"
GC03 = "How many tons of CO2 would a 100 MW load that ran only from 10 a.m. to 4 p.m. have carried in CAISO in 2025?"
HC01 = "For a 200 MW data center running around the clock, which was cheaper for day-ahead energy in 2025, ERCOT or CAISO, and which carried less CO2?"
HC02 = "How many tons of CO2 would a constant 50 MW load have added in ERCOT in 2025 at the marginal rate, compared with the average rate?"


class ThePick(General):
    def test_the_fifth_thirty_s_two_questions_three_ways_each(self):
        for question in (GC02,
                         "In which month of 2025 did a flat 100 MW load pay the most for day-ahead energy in ERCOT?",
                         "What did a flat 100 MW load pay for day-ahead energy in ERCOT in 2025, month by month?",
                         GC03,
                         "How many tons of CO2 did a 100 MW load carry in CAISO in 2025 if it ran only between 10:00 and 16:00?",
                         "A 100 MW load in California running only from 10 am to 4 pm every day: how much CO2 did it carry in 2025?"):
            self.assertEqual(self.picked(question), NAME, question)

    def test_the_sixth_thirty_s_two_questions(self):
        for question in (HC01, HC02):
            self.assertEqual(self.picked(question), NAME, question)

    def test_a_data_center_comes_here_only_with_a_word_that_says_it_runs_flat(self):
        # session 23093 (the owner's ruling of 15 December 2026): a data center of a size named, asked in dollars or tons, with no word for
        # when it draws, now comes here and is read as flat (test_session23093); one with no size, planned, still does not
        for question in ("What did a 200 MW data center pay for day-ahead energy in ERCOT in 2025?",
                         "How many tons of CO2 did a 200 MW data center carry in CAISO in 2025?"):
            self.assertEqual(self.picked(question), NAME, question)
        self.assertNotEqual(self.picked("How many MW of data center load are planned in Texas, and what will it cost?"), NAME)

    def test_a_part_of_the_day_or_week_that_is_not_two_clock_hours_is_not_answered(self):
        for question, kind in (("What would a 100 MW load that ran only on weekdays have paid for day-ahead energy in ERCOT in 2025?", "none (measure)"),
                               ("What would a 100 MW load that ran only in solar hours have paid for day-ahead energy in CAISO in 2025?", "none (measure)"),
                               ("What did a flat 100 MW load pay for day-ahead energy in ERCOT in June 2025?", "none (period)"),
                               ("Which month of 2025 cost a flat 100 MW load the most at day-ahead prices in New York?", "none (held)"),
                               ("Which month of 2027 will cost a flat 100 MW load the most in ERCOT?", "none (none)")):
            self.assertEqual(self.picked(question), kind, question)
        for question in ("What would a 100 MW battery that charged only from 10 a.m. to 4 p.m. have paid in CAISO in 2025?",
                         "What would a 100 MW load that ran only in the hours CAISO curtailed solar have paid in 2025?"):
            self.assertNotEqual(self.picked(question), NAME, question)

    def test_the_stored_flat_load_question_stays_with_the_earlier_card(self):
        self.assertEqual(self.picked("For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year?"),
                         "flat_load_spread_grids")


class TheWords(General):
    def test_a_window_is_two_whole_clock_hours(self):
        for text, start, end, hours in (
                ("a load that ran only from 10 a.m. to 4 p.m. in 2025", 10, 16, [10, 11, 12, 13, 14, 15]),
                ("running only between 10:00 and 16:00", 10, 16, [10, 11, 12, 13, 14, 15]),
                ("from 6 p.m. to 10 p.m.", 18, 22, [18, 19, 20, 21]),
                ("only from 10 PM until 6 AM", 22, 6, [22, 23, 0, 1, 2, 3, 4, 5]),
                ("from noon to midnight", 12, 0, list(range(12, 24))),
                ("only 10am-4pm", 10, 16, [10, 11, 12, 13, 14, 15]),
                ("from 12 a.m. to 12 p.m.", 0, 12, list(range(12)))):
            got = q._window(text)
            self.assertEqual((got["start"], got["end"], got["hours"]), (start, end, hours), text)
        self.assertEqual(q._window("from 10 a.m. to 4 p.m.")["words"], "from 10 a.m. to 4 p.m.")
        self.assertEqual(q._window("between 12:00 and 24:00")["words"], "from noon to midnight")

    def test_a_question_with_no_clock_hour_has_no_window(self):
        for text in ("What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025?",
                     "a flat load of between 5 and 10 MW", "a round-the-clock load of 100 megawatts", HC01, HC02, GC02):
            self.assertIsNone(q._window(text), text)

    def test_clock_words_that_are_not_one_window_are_refused_by_name(self):
        for text, said in (("a flat 100 MW load at 5 p.m.", "one clock hour"),
                           ("from 10 to 4 p.m.", "one clock hour"),
                           ("from 9 to 5", "cannot read as clock hours"),
                           ("from 10:30 a.m. to 4 p.m.", "not a whole hour"),
                           ("from 13 p.m. to 4 p.m.", "does not exist"),
                           ("between 25:00 and 26:00", "does not exist"),
                           ("from 10 a.m. to 10 a.m.", "begins and ends at the same clock hour"),
                           ("at 10 a.m. and 4 p.m.", "cannot read as one daily window"),
                           ("from 6 a.m. to 9 a.m. and from 5 p.m. to 8 p.m.", "more than two clock hours")):
            with self.assertRaises(NoData) as e:
                q._window(text)
            self.assertIn(said, str(e.exception), text)
            self.assertIn("from 10 a.m. to 4 p.m.", str(e.exception), text)      # the refusal says what it reads

    def test_the_words_that_ask_for_the_months(self):
        for text in ("which month", "what month", "in which months", "each month", "by month", "every month", "month by month", "the dearest month",
                     "its cheapest month", "the costliest month", "the cleanest month", "the dirtiest month", "the most expensive month"):
            self.assertIsNotNone(q.BY_MONTH.search(q._words(text)), text)
            self.assertIsNone(q.SPAN_NOT_READ.search(q._words(text)), text)
        for text in ("per month", "its monthly bill", "in a single month", "in one month"):      # a mean of the months, or one month: not given
            self.assertIsNone(q.BY_MONTH.search(q._words(text)), text)
            self.assertIsNotNone(q.SPAN_NOT_READ.search(q._words(text)), text)

    def test_cheaper_asks_for_the_dollars(self):
        self.assertEqual(q._asked(HC01), ["price", "co2"])
        self.assertEqual(q._asked(HC02), ["co2", "co2m"])
        self.assertEqual(q._asked(GC03), ["co2"])
        self.assertEqual(q._asked(GC02), ["price"])
        self.assertEqual(q._asked("How many tons of CO2 did it carry?"), ["co2"])      # as before


class TheMonths(General):
    def test_the_highest_and_the_lowest_month_rank_on_the_month_s_total(self):
        card = self.ask(f"Which month of {YEAR} cost a flat 100 MW load the most at day-ahead prices in ERCOT?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["ercot_usd_top_month"], n["ercot_usd_low_month"]), (f"{YEAR}-12", f"{YEAR}-01"))      # not February, the highest per MWh
        self.assertAlmostEqual(n["ercot_usd_top_month_value"], 100 * 46 * 744, places=2)
        self.assertAlmostEqual(n["ercot_usd_low_month_value"], 100 * 22 * 744, places=2)
        self.assertEqual((n["ercot_usd_top_month_hours"], n["ercot_usd_low_month_hours"]), (744, 744))
        self.assertAlmostEqual(n["ercot_usd_top_month_per_mwh"], 46.0, places=4)
        self.assertEqual((n["months_ranked"], n["months_not_ranked"]), (12, 0))
        self.assertAlmostEqual(n["ercot_usd"], 100 * sum(ERCOT[m] * DAYS[m] * 24 for m in DAYS), places=2)      # the whole period stays
        self.assertEqual(n["hours"], 8760)
        self.assertFalse([k for k in n if k.endswith("_t") or "_t_" in k or "co2" in k or "window" in k], n)
        self.assertTrue(card["subtitle"].startswith(f"A flat 100 MW load in {YEAR}, at day-ahead prices, by month: on ERCOT it cost the most in "
                                                    f"December {YEAR} (USD 3.42 million) and the least in January {YEAR} (USD 1.64 million), "
                                                    "of the 12 months ranked"), card["subtitle"])
        self.assertIn("over the 744 hours counted in it (USD 46.00 per MWh)", card["why"])
        self.assertIn("The whole period: ERCOT USD ", card["why"])
        self.assertIn("By month:", card["answers"])
        self.assertEqual(card["chart"]["x"], [f"{YEAR}-{m:02d}" for m in range(1, 13)])
        self.assertAlmostEqual(card["chart"]["series"][0]["values"][11], 3.422, places=3)
        self.assertEqual(columns(card), OLD_COLUMNS + ["ranked"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertGreaterEqual(len(card["reproduced"]["python"]), 14)
        self.assertIn('keep if ranked == "yes"', card["do_file"])
        for word in ("should", "better", "best", "worst", "saving", "avoided", chr(0x2014)):      # neutral: it states and compares
            self.assertNotIn(word, (card["subtitle"] + " " + card["why"]).lower(), word)

    def test_a_month_under_99_percent_of_its_hours_is_named_and_not_ranked(self):
        lacks = [h for h in HOURS if h.year == YEAR and h.month == 1][:100] + [h for h in HOURS if h.year == YEAR and h.month == 3][:5]
        card = self.ask(f"Which month of {YEAR} cost a flat 100 MW load the least at day-ahead prices in ERCOT?", ercot_lacks=lacks)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual(n["hours"], 8760 - 105)
        self.assertEqual((n["months_ranked"], n["months_not_ranked"]), (11, 1))
        # January holds 644 of 744 hours and is not ranked, though its dollars are the fewest; March, 739 of 744 (99.3 percent), is
        self.assertEqual(n["ercot_usd_low_month"], f"{YEAR}-03")
        self.assertEqual(n["ercot_usd_low_month_hours"], 739)
        self.assertAlmostEqual(n["ercot_usd_low_month_value"], 100 * 26 * 739, places=2)
        self.assertIn(f"not ranked, under 99 percent of its hours in the comparison: January {YEAR} (644 of 744 hours)", card["subtitle"])
        self.assertIn("a short month is not set against a whole one", card["why"])
        self.assertNotIn(f"{YEAR}-01", card["chart"]["x"])
        self.assertEqual(len(card["chart"]["x"]), 11)
        ranked = {r["month"]: r["ranked"] for r in card["rows"] if r["measure"] == "price"}
        self.assertEqual((ranked[f"{YEAR}-01"], ranked[f"{YEAR}-03"]), ("no", "yes"))
        self.assertAlmostEqual(n["ercot_usd"], 100 * (sum(ERCOT[m] * DAYS[m] * 24 for m in DAYS) - 100 * 22 - 5 * 26), places=2)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_fewer_than_two_whole_months_is_a_refusal(self):
        lacks = [h for m in range(1, 12) for h in [x for x in HOURS if x.year == YEAR and x.month == m][:10]]      # 110 hours: 98.7 percent of the year
        card = self.ask(f"Which month of {YEAR} cost a flat 100 MW load the most at day-ahead prices in ERCOT?", ercot_lacks=lacks)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("fewer than two are left to rank", card["refusal"])
        self.assertIn("1 of the 12 months", card["refusal"])
        whole = self.ask(f"What did a flat 100 MW load pay for day-ahead energy in ERCOT in {YEAR}?", ercot_lacks=lacks)      # the year is still answered
        self.assertEqual(whole["id"], NAME, whole.get("refusal"))
        self.assertEqual(whole["numbers"]["hours"], 8760 - 110)

    def test_dollars_and_tons_each_grid_s_months_on_their_own(self):
        card = self.ask(f"Which month of {YEAR} cost a flat 100 MW load the most at day-ahead prices in ERCOT against CAISO, and which carried the most CO2?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["ercot_usd_top_month"], n["ercot_usd_low_month"]), (f"{YEAR}-12", f"{YEAR}-01"))
        # ERCO's rate is 300 plus ten times the month: the most tons in December (420 x 744), the least in February (320 x 672)
        self.assertEqual((n["ercot_t_top_month"], n["ercot_t_low_month"]), (f"{YEAR}-12", f"{YEAR}-02"))
        self.assertAlmostEqual(n["ercot_t_top_month_value"], 100 * 420 * 744 / 1000, places=3)
        self.assertAlmostEqual(n["ercot_t_low_month_value"], 100 * 320 * 672 / 1000, places=3)
        # CAISO's made-up day is the same every day: the seven months of 31 days are level, and the earlier is named
        self.assertEqual((n["caiso_usd_top_month"], n["caiso_usd_low_month"]), (f"{YEAR}-01", f"{YEAR}-02"))
        self.assertAlmostEqual(n["caiso_usd_top_month_value"], 100 * 31 * sum(k + 5 for k in range(24)), places=2)
        self.assertEqual((n["caiso_t_top_month"], n["caiso_t_low_month"]), (f"{YEAR}-01", f"{YEAR}-02"))
        self.assertAlmostEqual(n["caiso_t_low_month_value"], 100 * 28 * sum(200 + k for k in range(24)) / 1000, places=3)
        self.assertIn("the months of one grid are not set against another's", card["why"])
        self.assertIn("on ERCOT it cost the most in", card["subtitle"])
        self.assertIn("on CAISO it cost the most in", card["subtitle"])
        self.assertIn("carried the most CO2 in", card["subtitle"])
        self.assertEqual(len(card["chart"]["series"]), 2)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_the_months_at_the_marginal_rate_on_a_made_up_table(self):
        card = self.ask(f"In which month of {YEAR} did a flat 100 MW load carry the most CO2 in CAISO at the marginal rate?", marginal=True)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        by = {}
        for h in utc_year():      # California's made-up marginal rate is 350 plus the month on Pacific standard time
            by[h.month] = by.get(h.month, 0) + 350 + (h - dt.timedelta(hours=8)).month
        top, low = max(sorted(by), key=by.get), min(sorted(by), key=by.get)
        self.assertEqual((n["caiso_t_marginal_top_month"], n["caiso_t_marginal_low_month"]), (f"{YEAR}-{top:02d}", f"{YEAR}-{low:02d}"))
        self.assertAlmostEqual(n["caiso_t_marginal_top_month_value"], 100 * by[top] / 1000, places=3)
        self.assertAlmostEqual(n["caiso_t_marginal_low_month_value"], 100 * by[low] / 1000, places=3)
        self.assertNotIn("caiso_t_top_month", n)
        self.assertIn("carried the most CO2 at the marginal rate in", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])


def daylight(h):
    """One hour more while daylight time was in force in the United States in 2019 (10 March 10:00 UTC to 3 November 09:00 UTC, on Pacific
    time): what a clock that changes would add, for the test that shows the answer's clock does not change."""
    return 1 if dt.datetime(YEAR, 3, 10, 10) <= h < dt.datetime(YEAR, 11, 3, 9) else 0


class TheWindow(General):
    def test_the_hours_are_on_standard_time_all_year_across_the_daylight_saving_change(self):
        card = self.ask(f"How many tons of CO2 would a 100 MW load that ran only from 10 a.m. to 4 p.m. have carried in CAISO in {YEAR}?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        standard = on_clock(-8, range(10, 16))
        self.assertEqual({h.hour for h in standard}, {18, 19, 20, 21, 22, 23})      # 10 a.m. to 4 p.m. at UTC-8, every day of the year
        self.assertEqual((n["hours"], n["hours_period"], len(standard)), (2190, 2190, 2190))
        self.assertAlmostEqual(n["caiso_t"], 100 * sum(ciso_rate(h) for h in standard) / 1000, places=3)
        self.assertAlmostEqual(n["caiso_t"], 100 * 365 * (6 * 200 + 18 + 19 + 20 + 21 + 22 + 23) / 1000, places=3)
        changing = on_clock(-8, range(10, 16), shift=daylight)      # a clock that moves to daylight time counts other hours, and other tons
        self.assertEqual(len(changing), 2190)
        self.assertNotAlmostEqual(n["caiso_t"], 100 * sum(ciso_rate(h) for h in changing) / 1000, places=0)
        self.assertEqual((n["window_start"], n["window_end"], n["window_hours_a_day"]), (10, 16, 6))
        self.assertAlmostEqual(n["mwh"], 100 * 2190, places=3)
        march = [r for r in card["rows"] if r["month"] == f"{YEAR}-03"]      # the month the clocks changed: the same six hours every day
        self.assertEqual(len(march), 1)
        self.assertEqual((march[0]["hours"], march[0]["hours_in_month"]), (186, 186))
        self.assertAlmostEqual(march[0]["sum"], 31 * (6 * 200 + 123), places=4)
        self.assertEqual(march[0]["clock"], "Pacific standard time, UTC-8")
        self.assertTrue(card["subtitle"].startswith(f"A 100 MW load running only from 10 a.m. to 4 p.m. each day, on Pacific standard time, UTC-8 all "
                                                    f"year, in {YEAR}: CAISO "), card["subtitle"])
        self.assertIn("over the 2,190 hours of that window it holds (100.0% of the window's 2,190 hours in the period)", card["subtitle"])
        self.assertIn("with no daylight saving shift", card["why"])
        self.assertIn("while daylight time is in force the same hours read from 11 a.m. to 5 p.m.", card["why"])
        self.assertIn("running only from 10 a.m. to 4 p.m. each day", card["answers"])
        self.assertFalse([k for k in n if "usd" in k or "month" in k], n)
        self.assertEqual(columns(card), OLD_COLUMNS + ["window_start", "window_end", "clock"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_the_period_s_days_are_on_the_grid_s_clock_too(self):
        # 6 p.m. to 10 p.m. Central standard time is 00:00 to 04:00 UTC of the next day: 31 December's window lies in the next UTC year
        card = self.ask(f"What would a 100 MW load running only between 18:00 and 22:00 have paid for day-ahead energy in ERCOT in {YEAR}?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        mine = on_clock(-6, range(18, 22))
        self.assertEqual((n["hours"], len(mine)), (1460, 1460))
        self.assertIn(dt.datetime(YEAR + 1, 1, 1, 3), mine)
        self.assertNotIn(dt.datetime(YEAR, 1, 1, 3), mine)
        self.assertAlmostEqual(n["ercot_usd"], 100 * sum(ercot_price(h) for h in mine), places=2)
        self.assertIn("on Central standard time, UTC-6 all year", card["subtitle"])
        self.assertIn(", at day-ahead prices: ERCOT USD ", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_two_grids_each_on_its_own_clock_over_the_same_clock_hours(self):
        card = self.ask(f"What did a 100 MW load that ran only from 6 p.m. to 10 p.m. pay for day-ahead energy in ERCOT against CAISO in {YEAR}, "
                        "and how many tons of CO2 did it carry?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        texas, california = on_clock(-6, range(18, 22)), on_clock(-8, range(18, 22))
        self.assertEqual(n["hours"], 1460)
        self.assertAlmostEqual(n["ercot_usd"], 100 * sum(ercot_price(h) for h in texas), places=2)
        self.assertAlmostEqual(n["caiso_usd"], 100 * sum(caiso_price(h) for h in california), places=2)
        self.assertAlmostEqual(n["ercot_t"], 100 * sum(erco_rate(h) for h in texas) / 1000, places=3)
        self.assertAlmostEqual(n["caiso_t"], 100 * sum(ciso_rate(h) for h in california) / 1000, places=3)
        self.assertIn("each grid's own standard time all year: ", card["subtitle"])
        self.assertIn("CAISO on Pacific standard time, UTC-8", card["subtitle"])
        self.assertIn("ERCOT on Central standard time, UTC-6", card["subtitle"])
        self.assertIn("over the same 1,460 hours of that window every grid compared holds", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_a_window_through_midnight(self):
        card = self.ask(f"How many tons of CO2 would a 100 MW load that ran only from 10 p.m. to 6 a.m. have carried in CAISO in {YEAR}?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        mine = on_clock(-8, [22, 23, 0, 1, 2, 3, 4, 5])
        self.assertEqual((n["hours"], len(mine), n["window_hours_a_day"]), (2920, 2920, 8))
        self.assertAlmostEqual(n["caiso_t"], 100 * sum(ciso_rate(h) for h in mine) / 1000, places=3)
        self.assertIn("from 10 p.m. to 6 a.m.", card["subtitle"])

    def test_the_floor_is_of_the_window_s_own_hours(self):
        # CISO's rate lacks the six window hours of 30 days: 180 of the year's 8,760 hours (2.1 percent), and 180 of the window's 2,190 (8.2)
        lacks = [h for h in on_clock(-8, range(10, 16)) if h.month == 6]
        self.assertEqual(len(lacks), 180)
        window = self.ask(f"How many tons of CO2 would a 100 MW load that ran only from 10 a.m. to 4 p.m. have carried in CAISO in {YEAR}?", ciso_rate_lacks=lacks)
        self.assertEqual(window["id"], "research_refusal")
        self.assertIn("95 percent of the window's hours", window["refusal"])
        self.assertIn("2,010 of 2,190", window["refusal"])
        flat = self.ask(f"How many tons of CO2 would a flat 100 MW load have carried in CAISO in {YEAR}?", ciso_rate_lacks=lacks)
        self.assertEqual(flat["id"], NAME, flat.get("refusal"))
        self.assertEqual(flat["numbers"]["hours"], 8760 - 180)

    def test_a_window_s_months(self):
        card = self.ask(f"Which month of {YEAR} cost a 100 MW load that ran only from 10 a.m. to 4 p.m. the most at day-ahead prices in CAISO?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        a_day = sum(k + 5 for k in range(18, 24))
        self.assertEqual((n["caiso_usd_top_month"], n["caiso_usd_low_month"]), (f"{YEAR}-01", f"{YEAR}-02"))
        self.assertAlmostEqual(n["caiso_usd_top_month_value"], 100 * 31 * a_day, places=2)
        self.assertEqual((n["caiso_usd_top_month_hours"], n["caiso_usd_low_month_hours"]), (186, 168))
        self.assertEqual(n["months_ranked"], 12)
        self.assertIn("by month: on CAISO it cost the most in", card["subtitle"])
        self.assertIn("hours of that window it holds", card["subtitle"])
        self.assertEqual(columns(card), OLD_COLUMNS + ["ranked", "window_start", "window_end", "clock"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_a_window_at_the_marginal_rate_on_a_made_up_table(self):
        card = self.ask(f"How many tons of CO2 would a 100 MW load that ran only from 10 a.m. to 4 p.m. have carried in ERCOT in {YEAR} at the marginal rate?",
                        marginal=True)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]      # Texas's made-up marginal rate is 600 plus the hour of the day on Central standard time
        self.assertEqual(n["hours"], 2190)
        self.assertAlmostEqual(n["ercot_t_marginal"], 100 * 365 * (6 * 600 + 10 + 11 + 12 + 13 + 14 + 15) / 1000, places=3)
        self.assertNotIn("ercot_t", n)
        self.assertIn("over the window's 2,190 hours in the period", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_a_window_at_the_marginal_rate_without_the_table_names_it(self):
        card = self.ask(f"How many tons of CO2 would a 100 MW load that ran only from 10 a.m. to 4 p.m. have carried in ERCOT in {YEAR} at the marginal rate?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn(rm.TABLE, card["refusal"])
        self.assertIn("not on this machine", card["refusal"])


class TheRefusalsKept(General):
    def test_refused_by_name_before_any_table_is_read(self):
        for question, said in (
                ("How many tons of CO2 would a 100 MW load that ran only overnight have carried in CAISO in 2025?", "a span this answer does not read (overnight)"),
                ("What did a 100 MW load that ran only in the evening pay for day-ahead energy in ERCOT in 2025?", "a span this answer does not read (evening)"),
                ("What did a flat 100 MW load pay per month for day-ahead energy in ERCOT in 2025?", "a span this answer does not read (per month)"),
                ("What was a flat 100 MW load's monthly bill for day-ahead energy in ERCOT in 2025?", "a span this answer does not read (monthly)"),
                ("What did a flat 100 MW load pay for day-ahead energy in ERCOT in one month of 2025?", "a span this answer does not read (one month)"),
                ("What would a flat 100 MW load have paid for day-ahead energy in ERCOT last summer?", "a span this answer does not read (summer)"),
                ("What did a flat 100 MW load pay each day for day-ahead energy in ERCOT in 2025?", "a span this answer does not read (each day)"),
                ("What would a 100 MW load that ran only when the wind blew have paid for day-ahead energy in ERCOT in 2025?", "names no two clock hours"),
                ("How many tons of CO2 would a flat 100 MW load have carried in CAISO in 2025 at 5 p.m.?", "one clock hour"),
                ("What did a 100 MW load that ran only from 10:30 a.m. to 4 p.m. pay for day-ahead energy in ERCOT in 2025?", "not a whole hour"),
                ("Which month of 2025 cost a flat 100 MW load the most at real-time prices in ERCOT?", "day-ahead hourly prices"),
                ("Which month cost a flat 100 MW load the most in ERCOT in 2024 and in 2025?", "more than one year")):
            with self.assertRaises(NoData) as e:
                q.compute("a folder that does not exist", question)
            self.assertIn(said, str(e.exception), question)

    def test_each_day_beside_a_window_names_no_span(self):
        card = self.ask(f"How many tons of CO2 did a 100 MW load carry in CAISO in {YEAR} if it ran only from 10 a.m. to 4 p.m. each day?", checks=False)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        self.assertEqual(card["numbers"]["hours"], 2190)

    def test_through_the_engine_the_refusal_names_what_was_not_read(self):
        card = self.ask("How many tons of CO2 would a 100 MW load that ran only overnight have carried in CAISO in 2025?", checks=False)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("a span this answer does not read (overnight)", card["refusal"])
        self.assertIn("between two clock hours", card["refusal"])


class TheOlderAnswers(General):
    def test_a_flat_load_s_year_is_as_before(self):
        card = self.ask(f"What did a flat 100 MW load pay for day-ahead energy in ERCOT against CAISO in {YEAR}, and how many tons of CO2 did it carry?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual(sorted(n), sorted(["mw", "grids", "hours", "hours_period", "mwh", "ercot_usd", "ercot_usd_mwh", "ercot_t", "ercot_kg_mwh", "caiso_usd",
                                            "caiso_usd_mwh", "caiso_t", "caiso_kg_mwh", "lowest_cost_grid", "highest_cost_grid", "usd_apart",
                                            "lowest_co2_grid", "highest_co2_grid", "t_apart"]))
        year = utc_year()
        self.assertAlmostEqual(n["ercot_usd"], 100 * sum(ercot_price(h) for h in year), places=2)
        self.assertAlmostEqual(n["caiso_t"], 100 * sum(ciso_rate(h) for h in year) / 1000, places=3)
        self.assertEqual(columns(card), OLD_COLUMNS)
        self.assertTrue(card["subtitle"].startswith(f"A flat 100 MW load in {YEAR}, at day-ahead prices: "), card["subtitle"])
        self.assertTrue(card["why"].startswith("A flat load takes 100 MW in every hour: 876,000 MWh over those hours. Per MWh, "), card["why"])
        self.assertIn("over the same 8,760 hours every grid compared holds (100.0% of the period's 8,760)", card["subtitle"])
        self.assertEqual(card["chart"]["x_label"], "Grid")
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_a_data_center_running_around_the_clock_is_a_flat_load_on_both_grids(self):
        card = self.ask(HC01.replace("2025", str(YEAR)))
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        year = utc_year()
        self.assertEqual((n["mw"], n["grids"], n["hours"]), (200.0, 2, 8760))
        self.assertAlmostEqual(n["ercot_usd"], 200 * sum(ercot_price(h) for h in year), places=2)
        self.assertAlmostEqual(n["caiso_usd"], 200 * sum(caiso_price(h) for h in year), places=2)
        self.assertAlmostEqual(n["ercot_t"], 200 * sum(erco_rate(h) for h in year) / 1000, places=3)
        self.assertAlmostEqual(n["caiso_t"], 200 * sum(ciso_rate(h) for h in year) / 1000, places=3)
        self.assertEqual((n["lowest_cost_grid"], n["lowest_co2_grid"]), ("CAISO", "CAISO"))      # which is lower, with no advice
        self.assertTrue(card["subtitle"].startswith(f"A flat 200 MW load in {YEAR}, at day-ahead prices: "), card["subtitle"])
        for word in ("should", "better", "best", "saving", "avoided", "cheaper"):
            self.assertNotIn(word, (card["subtitle"] + " " + card["why"]).lower(), word)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_a_constant_load_at_both_rates_on_a_made_up_table_and_refused_by_name_without_it(self):
        question = HC02.replace("2025", str(YEAR))
        card = self.ask(question, marginal=True)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        n = card["numbers"]
        year = utc_year()
        self.assertAlmostEqual(n["ercot_t"], 50 * sum(erco_rate(h) for h in year) / 1000, places=3)
        self.assertAlmostEqual(n["ercot_t_marginal"], 50 * (8760 * 600 + 365 * sum(range(24))) / 1000, places=3)
        self.assertIn("ercot_marginal_over_average", n)
        self.assertNotIn("ercot_usd", n)
        self.assertIn("is not a small change", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        without = self.ask(question)
        self.assertEqual(without["id"], "research_refusal")
        self.assertIn(rm.TABLE, without["refusal"])
        self.assertIn("not on this machine", without["refusal"])


if __name__ == "__main__":
    unittest.main()
