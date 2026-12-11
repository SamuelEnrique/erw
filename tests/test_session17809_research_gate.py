"""Session 17809 (chain 890, the red team of 11 December 2026, rows RT8 and RT9 of docs/reviews/redteam-2026-12-11.md):
Research's gate (warehouse/analysis/research/engine.py pick()) stops a held grid's question typed as a hub, a zone or a
short name, and does not give a written answer's whole-year figure to a question about a season, a quarter, a half or
the night. The written answers that read such a part themselves keep their questions. No model, no table read.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402


def kind(q):
    mod, why = engine.pick(q)
    return getattr(mod, "__name__", None), why[0], why[1]


def test_held_wordings_stop_at_the_gate():
    # the red team's R1 to R4, R8 and R9: held, with the grid named
    for q, grid in [("What was the average day-ahead price at ISO NE's Mass Hub in November 2026?", "ISO-NE"),
                    ("What was the day-ahead price in N.Y.C. zone J in November 2026?", "NYISO"),
                    ("What was the average day-ahead price at the Indiana hub in November 2026?", "MISO"),
                    ("What was the average price in New-York's Zone J in November 2026?", "NYISO"),
                    ("What did NEPOOL's hub price average in November 2026?", "ISO-NE"),
                    ("What was the average day-ahead price in Albany in November 2026?", "NYISO")]:
        mod, why, detail = kind(q)
        assert (mod, why) == (None, "held") and grid in detail, (q, why, detail)


def test_pjm_without_its_name_is_refused_by_name():
    mod, why, detail = kind("What was the average power price at the Western Hub in the Mid-Atlantic in 2025?")
    assert mod is None and why == "none" and any("PJM" in d for d in detail), detail


def test_new_york_harbor_is_still_eia_s():
    # chain 840 (D2): New York Harbor is EIA's product spot market, not NYISO, written either way
    for q in ["What was the New York Harbor gasoline spot price in October 2026?", "What was the N.Y. Harbor diesel spot price in October 2026?"]:
        assert kind(q)[1] != "held", q


def test_a_part_of_the_year_or_day_leaves_the_written_answer():
    # the red team's R14 to R17: the written ERCOT hub answer reads a whole year; these go to the general path
    for q in ["What was the average ERCOT Houston hub price at night in 2025?", "What was the average ERCOT Houston hub price in summer 2025?",
              "What was the average ERCOT Houston hub price in Q3 2025?", "What was the average ERCOT Houston hub price in the second half of 2025?"]:
        mod, why, detail = kind(q)
        assert mod is None and why == "measure" and "part of the year or of the day" in detail[1], (q, why, detail)
    # the same question with no part still takes it
    assert kind("What was the average ERCOT Houston hub price in 2025?")[0] == "q_ercot_hub_price"


def test_written_answers_that_read_a_part_keep_their_questions():
    # ERCOT's reserve margin by season (SEASONS), and the evening premium (its own MATCH word)
    assert kind("What planning reserve margin does ERCOT's latest Capacity, Demand and Reserves report give for summer 2027?")[0] == "q_reserve_margin"
    assert kind("How far has the evening price premium in Texas moved as batteries were added, year by year?")[0] == "q_premium_batteries"
