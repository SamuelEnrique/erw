"""Session 31009: the Electric Power Monthly's later months appended to eia_capacity_factors_monthly.

Energy Research Warehouse (ERW). Tests the extension in warehouse/connectors/eia_epa_tables.py on small sheets built here
in EIA's form (figures made up for the test, not EIA's): "Sept" read as a month, the held rows kept as they are, the later
months appended, and the run stopped when the two publications do not agree, share too few months, or leave a gap. No
network.

    python -m unittest tests.test_session31009_fresher_tables -v
"""

import os
import sys
import tempfile
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import eia_epa_tables as E  # noqa: E402

COLS = E.ip.SERIES_COLS
ANNUAL = {"source": E.SOURCE, "source_url": "u_annual", "retrieved_at": "r1", "vintage": "v1"}
MONTHLY = {"source": E.EPM_SOURCE, "source_url": "u_monthly", "retrieved_at": "r2", "vintage": ""}
NAMES = E.MONTHS[:8] + ["Sept"] + E.MONTHS[9:]
NOTE = "Values for 2025 and prior years are final. Values for 2026 are preliminary."


def sheet(months_2026, sept="Sept"):
    """Geothermal and wind, all of 2025 and the first months of 2026."""
    tac, cf = "Time Adjusted Capacity (MW)", "Capacity Factor"
    rows = [["Table 6.07.B. Capacity Factors", None, None, None, None], [None, "Geothermal", None, "Wind", None],
            ["Year/Month", None, None, None, None], [None, tac, cf, tac, cf], ["Annual Data", None, None, None, None],
            [2025, 2680.0, 0.65, 155000.0, 0.33], ["Year 2025", None, None, None, None]]
    rows += [[sept if n == "Sept" else n, 2600.5 + i, round(0.6 + i / 100, 3), 150000.0 + i, round(0.3 + i / 100, 3)] for i, n in enumerate(NAMES)]
    rows += [["Year 2026", None, None, None, None]]
    rows += [[n, 2700.5 + i, round(0.7 + i / 100, 3), 160000.0 + i, round(0.4 + i / 100, 3)] for i, n in enumerate(NAMES[:months_2026])]
    return pd.DataFrame(rows + [[NOTE, None, None, None, None]])


def read(d, base):
    s = pd.DataFrame(E.capacity_factors(d, base))
    return s[s["freq"] == "P1M"][COLS].reset_index(drop=True)


def held():
    s = read(sheet(0, sept="September"), ANNUAL)
    return s.assign(value=s["value"].map(repr)).sort_values(E.KEY).reset_index(drop=True)


class Extension(unittest.TestCase):
    def test_sept_is_a_month_and_the_note_is_read(self):
        m = read(sheet(9), MONTHLY)
        self.assertEqual(m["ts_utc"].max(), "2026-09-01T00:00:00Z")
        self.assertEqual(m["ts_utc"].nunique(), 21)
        self.assertEqual(E.preliminary_years(sheet(9)), ["2026"])
        with self.assertRaises(RuntimeError):
            E.preliminary_years(sheet(9).iloc[:-1])

    def test_append_keeps_the_held_rows(self):
        h, m = held(), read(sheet(9), MONTHLY)
        self.assertEqual(E.agreement(h, m), (48, "2025-01", "2025-12"))
        s, new = E.extend(h, m)
        self.assertEqual(len(new), 36)   # nine months, two series, two variables
        kept = s[s["source"] == E.SOURCE].reset_index(drop=True)
        pd.testing.assert_frame_equal(kept, h)
        sept = s[(s["entity"] == "eia_epa_cf:geothermal:all") & (s["variable"] == "capacity_factor") & (s["ts_utc"] == "2026-09-01T00:00:00Z")].iloc[0]
        self.assertEqual((float(sept["value"]), sept["unit"], sept["source"], sept["source_url"]), (0.78, "ratio", E.EPM_SOURCE, "u_monthly"))
        self.assertFalse(s.duplicated(E.KEY).any())

    def test_a_series_not_in_the_monthly_table_stays(self):
        coal = held().query("entity == 'eia_epa_cf:wind:all'").assign(entity="eia_epa_cf:coal:all")
        h = pd.concat([held(), coal], ignore_index=True)
        m = read(sheet(9), MONTHLY)
        E.agreement(h, m)
        s, _ = E.extend(h, m)
        self.assertEqual(s.loc[s["entity"] == "eia_epa_cf:coal:all", "ts_utc"].max(), "2025-12-01T00:00:00Z")

    def test_a_disagreement_stops(self):
        m = read(sheet(9), MONTHLY)
        for change in ("value", "unit", "gone", "new series"):
            h = held()
            if change == "value":
                h.loc[3, "value"] = repr(float(h.loc[3, "value"]) + 0.001)
            elif change == "unit":
                h.loc[3, "unit"] = "percent"
            elif change == "gone":
                h = h.drop(index=3)
            else:
                h = h[h["entity"] != "eia_epa_cf:wind:all"]
            with self.subTest(change), self.assertRaises(RuntimeError):
                E.agreement(h, m)

    def test_too_few_shared_months_stop(self):
        h = held()
        with self.assertRaises(RuntimeError):
            E.agreement(h[h["ts_utc"] >= "2025-06"], read(sheet(9), MONTHLY))

    def test_a_gap_or_nothing_new_stops(self):
        m = read(sheet(9), MONTHLY)
        with self.assertRaises(RuntimeError):
            E.extend(held(), m[m["ts_utc"] != "2026-04-01T00:00:00Z"])
        with self.assertRaises(RuntimeError):
            E.extend(held(), read(sheet(0), MONTHLY))

    def test_held_file_read_as_text(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "t.csv")
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write("# a header, with a comma\n")
                held().to_csv(f, index=False, lineterminator="\n")
            pd.testing.assert_frame_equal(E.read_held(p), held())


if __name__ == "__main__":
    unittest.main()
