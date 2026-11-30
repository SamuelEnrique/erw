"""Chain 795 (the congestion audit's finding 2, decided on 29 November 2026 in a smaller form than session 11407 readied):
SPP's listing with no contingency is joined to the same name under BASE, and nothing else is.

SPP's files until November 2021 name no contingency and from then list the same element under BASE, so
TEXAS_CO_TXPS_TXCO_PHSHFT_PS stood as rows 1 and 2 of SPP's "every year held" list by hours (60,293 and 31,835). The
builder's join_elements makes the two one row of 92,128 hours. They share no hour, so no two shadow prices are summed in
one hour; two true contingencies, SPP's or CAISO's, stay two rows.

The builder's input, constraints_binding_hourly, is on the data machine only: the page file is rebuilt at landing by the
desk. The first class runs the builder's own functions on a few rows written here; the second measures the join from a
page file built before it; the third holds the page file once rebuilt; the fourth the words.
"""
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FILE = os.path.join(ROOT, "site", "data", "conditions", "congestion.json")
TEXAS = "spp:TEXAS_CO_TXPS_TXCO_PHSHFT_PS"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load():
    with open(FILE, encoding="utf-8") as f:
        return json.load(f)


def joined_file():
    return os.path.exists(FILE) and any("contingencies" in c for c in load()["constraints"]["spp"]["constraints"].values())


def rows():
    r = [  # op, name, contingency, ts_utc, value
        # joined: no contingency until the change, BASE after
        ("spp", "EL1", "", "2021-11-10T04:00:00Z", -1.0), ("spp", "EL1", "", "2021-11-10T05:00:00Z", -2.0),
        ("spp", "EL1", "BASE", "2021-11-10T06:00:00Z", -3.0), ("spp", "EL1", "BASE", "2021-11-10T07:00:00Z", -5.0),
        # joined: its last hour with none is years before its first under BASE
        ("spp", "EL2", "", "2016-01-01T08:00:00Z", -1.0), ("spp", "EL2", "BASE", "2024-01-01T08:00:00Z", -1.0),
        # apart: a true contingency after
        ("spp", "EL3", "", "2021-11-10T05:00:00Z", -4.0), ("spp", "EL3", "5947", "2021-11-10T06:00:00Z", -4.0),
        # apart: both listings in one hour
        ("spp", "EL4", "", "2021-11-10T06:00:00Z", -7.0), ("spp", "EL4", "BASE", "2021-11-10T06:00:00Z", -8.0),
        # apart: no contingency again after the change
        ("spp", "EL5", "", "2023-05-01T06:00:00Z", -1.0), ("spp", "EL5", "BASE", "2024-05-01T06:00:00Z", -1.0),
        # apart: BASE before the change
        ("spp", "EL6", "", "2019-05-01T06:00:00Z", -1.0), ("spp", "EL6", "BASE", "2020-05-01T06:00:00Z", -1.0),
        # joined, and its true contingency in the same hour as BASE stays apart
        ("spp", "EL7", "", "2020-05-01T06:00:00Z", -1.0), ("spp", "EL7", "BASE", "2023-05-01T06:00:00Z", -2.0),
        ("spp", "EL7", "C9", "2023-05-01T06:00:00Z", -9.0),
        # CAISO: never joined, whatever the listings are called
        ("caiso", "BR9", "C1", "2025-03-01T20:00:00Z", 4.0), ("caiso", "BR9", "C2", "2025-03-01T20:00:00Z", 6.0),
        ("caiso", "BR9", "C2", "2025-03-01T21:00:00Z", 1.0), ("caiso", "ND7", "Base Case", "2025-03-01T20:00:00Z", 2.5),
        ("caiso", "XX1", "", "2021-11-01T20:00:00Z", 1.0), ("caiso", "XX1", "BASE", "2021-11-20T20:00:00Z", 1.0),
    ]
    return [(f"{op}:{n}|{c}" if c else f"{op}:{n}", t, v, f"{op}_dam", n, c) for op, n, c, t, v in r]


class TheBuilderJoinsOnlyThat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import pandas as pd
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
        import congestion_page as cp
        c = pd.DataFrame(rows(), columns=["entity", "ts_utc", "value", "market", "x_constraint", "x_contingency"])
        for col in ("x_monitored", "x_constraint_type", "x_nerc_id"):
            c[col] = ""
        c = cp.localize(c)
        c["abs"] = c["value"].abs()
        cls.c, cls.cp = c, cp
        cls.page = cp.constraint_page(c)

    def test_no_contingency_and_base_are_one_row(self):
        O = self.page["spp"]
        e = O["constraints"]["spp:EL1|BASE"]
        self.assertNotIn("spp:EL1", O["constraints"])
        self.assertEqual((e["hours"], e["cost"], e["abs_max"]), (4, 11.0, 5.0))
        self.assertEqual(e["contingency"], "BASE")
        self.assertEqual(e["contingencies"], ["", "BASE"])
        self.assertEqual((e["first"], e["last"]), ("2021-11-10T04:00:00Z", "2021-11-10T07:00:00Z"))
        self.assertEqual(O["constraints"]["spp:EL2|BASE"]["hours"], 2)
        # a constraint-hour is a row of the table, joined or not
        self.assertEqual(sum(O["hours_by_year"].values()), sum(1 for r in rows() if r[3] == "spp_dam"))

    def test_every_other_listing_stays_apart(self):
        K = self.page["spp"]["constraints"]
        for key in ("spp:EL3", "spp:EL3|5947", "spp:EL4", "spp:EL4|BASE", "spp:EL5", "spp:EL5|BASE", "spp:EL6", "spp:EL6|BASE", "spp:EL7|C9"):
            self.assertIsNone(K[key]["contingencies"], key)
            self.assertEqual(K[key]["hours"], 1, key)
        self.assertEqual(K["spp:EL7|BASE"]["hours"], 2)

    def test_caiso_contingencies_stay_apart(self):
        O = self.page["caiso"]
        self.assertEqual(set(O["constraints"]), {"caiso:BR9|C1", "caiso:BR9|C2", "caiso:ND7|Base Case", "caiso:XX1", "caiso:XX1|BASE"})
        self.assertTrue(all(c["contingencies"] is None for c in O["constraints"].values()))
        self.assertEqual(O["hours_by_year"], {"2021": 2, "2025": 4})
        self.assertEqual(O["constraints"]["caiso:BR9|C2"]["abs_max"], 6.0)

    def test_no_hour_holds_both_listings(self):
        for op, d in self.c.groupby("op"):
            j = self.cp.join_elements(d)
            self.assertEqual(len(j), len(d))
            self.assertFalse(j.duplicated(["entity", "ts_utc"]).any(), op)
            self.assertEqual(j["value"].tolist(), d["value"].tolist(), "no shadow price is summed or changed")

    def test_two_rows_of_one_constraint_in_one_hour_stop_the_build(self):
        import pandas as pd
        with self.assertRaises(ValueError):
            self.cp.constraint_page(pd.concat([self.c, self.c.iloc[[0]]], ignore_index=True))


@unittest.skipUnless(os.path.exists(FILE), "the congestion file is not on this machine")
class TheJoinMeasuredFromTheFileBeforeIt(unittest.TestCase):
    def setUp(self):
        if joined_file():
            self.skipTest("the page file already joins SPP's listing with no contingency to BASE")
        self.spp = load()["constraints"]["spp"]["constraints"]

    def test_texas_phase_shifter_is_92128_hours_once_joined(self):
        a, b = self.spp[TEXAS], self.spp[f"{TEXAS}|BASE"]
        self.assertLess(a["last"], b["first"], "the two keys never share an hour")
        self.assertEqual(a["hours"] + b["hours"], 92128)
        self.assertAlmostEqual(a["cost"] + b["cost"], 396339.0, delta=0.15)

    def test_the_names_the_file_would_join(self):
        names = {c["name"] for c in self.spp.values() if c["contingency"] is None} & {c["name"] for c in self.spp.values() if c["contingency"] == "BASE"}
        self.assertTrue({"TEXAS_CO_TXPS_TXCO_PHSHFT_PS", "SPSNMTIES", "Ozrk_B-xfmr_A"} <= names)
        for n in names:
            self.assertLess(self.spp[f"spp:{n}"]["last"], self.spp[f"spp:{n}|BASE"]["first"], n)


@unittest.skipUnless(joined_file(), "the page file is rebuilt with the join at landing by the desk")
class TheFileOnceRebuilt(unittest.TestCase):
    def test_texas_phase_shifter_is_one_row(self):
        K = load()["constraints"]["spp"]["constraints"]
        self.assertNotIn(TEXAS, K)
        self.assertGreaterEqual(K[f"{TEXAS}|BASE"]["hours"], 92128)
        self.assertEqual(K[f"{TEXAS}|BASE"]["contingencies"], ["", "BASE"])

    def test_only_spp_base_rows_are_joined(self):
        for op, O in load()["constraints"].items():
            for k, c in O["constraints"].items():
                if c["contingencies"]:
                    self.assertEqual((op, c["contingency"], c["contingencies"]), ("spp", "BASE", ["", "BASE"]), k)


class TheWordsSayIt(unittest.TestCase):
    def test_the_page_labels_a_joined_row(self):
        s = src("site", "app", "congestion", "page.tsx")
        self.assertIn("if (c.contingencies) return `${c.name} (listed with no contingency before November 2021 and as BASE after)`;", s)
        self.assertIn("no two shadow prices are summed in one hour", s)
        self.assertIn("an hour it bound under both counts as two constraint-hours", s)
        self.assertIn("contingencies?: string[] | null;", src("site", "lib", "congestion.ts"))

    def test_the_decision_the_note_and_the_contract_say_it(self):
        d = src("site", "app", "congestion", "Decisions.tsx")
        self.assertIn("listed with no contingency before November 2021 and as BASE after", d)
        self.assertIn("No two shadow prices are summed in one hour", d)
        n = src("docs", "methods", "grid_congestion.md")
        self.assertIn("an SPP name listed with no contingency is joined to the same name under BASE", n)
        self.assertIn("Two true contingencies are never joined, at SPP or CAISO", n)
        self.assertNotIn("joining such keys is a ruling", n)
        self.assertIn("`contingencies` (29 November 2026, chain 795", src("docs", "state", "page_files_conditions.md"))

    def test_the_replication_joins_the_same_case(self):
        s = src("replication", "congestion", "replicate.py")
        self.assertIn('last[n] < start[n] and lastm[n] <= "2021-11" <= startm[n]', s)
        self.assertIn('if op == "spp":', s)

    def test_no_em_dash(self):
        for p in (("site", "app", "congestion", "page.tsx"), ("site", "app", "congestion", "Decisions.tsx"),
                  ("docs", "methods", "grid_congestion.md"), ("warehouse", "derived", "congestion_page.py"),
                  ("site", "lib", "congestion.ts"), ("replication", "congestion", "replicate.py")):
            self.assertNotIn(chr(0x2014), src(*p), p)


if __name__ == "__main__":
    unittest.main()
