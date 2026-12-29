"""Chain 1010, item ECO-02 (the words part): the energy mix's average day says, beside California's chart, that natural
gas reads too high on EIA's file, and gives gas's share on CAISO's own supply.

Energy Research Warehouse (ERW). The view draws California from EIA's file for every month to November 2025 but the
months of the hydro gap. From 12 December 2023 to 15 December 2025 EIA's natural gas for California also held
geothermal and biomass plants and battery charging (the site's own constant, CAISO_REBUILT_FROM; the method note on
the break). The 2024 view shows gas at 44.8 percent and the 2025 view at 42.3; on CAISO's own supply gas made 34.7
percent of generation in 2024 and 29.7 percent in January to November 2025. The page now says so, with the two shares
worked out from site/data/mix_caiso_own.json, which warehouse/derived/mix_caiso_own_shares.py writes from CAISO's two
supply tables. The list's "from mid 2022" is not reproduced: month by month EIA's gas is CAISO's own gas to November
2023, so the sentence carries the site's own day, 12 December 2023. For 2021 to 2023 the page gives the two shares
side by side and claims no cause.

The mix tables themselves (warehouse/derived/mix_profile.py) are for the owner to rule on.

    python -m unittest tests.test_c1010_eco02 -v
"""

import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
COUNTED = ("California's natural gas reads too high here from 12 December 2023 to 15 December 2025, because EIA's file counted geothermal and "
           "biomass plants and battery charging as gas. On CAISO's own supply gas made {a} percent of generation in 2024 and {b} percent in "
           "January to November 2025.")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def files():
    return json.loads(src("site", "data", "mix", "caiso.json")), json.loads(src("site", "data", "mix_caiso_own.json"))


def n1(v):
    return f"{v:,.1f}"


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError((r.stdout + r.stderr)[-1500:])
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def text(html):
    t = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))
    return re.sub(r" ([,.;:)])", r"\1", t)


def said(html):
    """The sentence beside California's chart: (its kind, its words), or (None, "")."""
    m = re.search(r'<p[^>]*data-caiso-gas="([a-z]+)"[^>]*>([\s\S]*?)</p>', html)
    return (m.group(1), text(m.group(2)).strip()) if m else (None, "")


class TheFile(unittest.TestCase):
    def test_gas_made_34_7_percent_in_2024_and_29_7_in_january_to_november_2025(self):
        _, own = files()
        self.assertEqual((n1(own["years"]["2024"]["natural_gas_share_pct"]), n1(own["years"]["2025"]["natural_gas_share_pct"])), ("34.7", "29.7"))
        self.assertEqual((own["years"]["2024"]["named"], own["years"]["2025"]["named"]), ("2024", "January to November 2025"))
        for y, r in own["years"].items():
            self.assertEqual(r["natural_gas_share_pct"], round(100 * r["natural_gas_mwh"] / r["generation_mwh"], 2), y)
            self.assertGreaterEqual(r["hours"], 0.95 * r["hours_in_months"], y)

    def test_a_year_is_the_pages_year_and_the_reading_is_the_mix_tables_own(self):
        page, own = files()
        self.assertEqual(own["page_file_built"], page["built"], "one of the two files was rebuilt without the other")
        for y, r in own["years"].items():
            ms = sorted(m for m in page["months"] if m.startswith(y + "-"))
            self.assertEqual((r["months"], r["first_month"], r["last_month"]), (len(ms), ms[0], ms[-1]), y)
            self.assertEqual((r["page_side"], r["page_natural_gas_share_pct"]), (page["years"][y]["side"], page["years"][y]["natural_gas_share_pct"]), y)
            # where the page's own year rests on CAISO's supply alone, this reading gives the page's share
            if r["page_side"] == "caiso":
                self.assertAlmostEqual(r["natural_gas_share_pct"], r["page_natural_gas_share_pct"], delta=0.05, msg=y)
        self.assertTrue(any(r["page_side"] == "caiso" for r in own["years"].values()))
        # on EIA's file gas reads higher in every year from 2021 to 2025, by 10 points and more from 2024
        for y in ("2021", "2022", "2023", "2024", "2025"):
            r = own["years"][y]
            self.assertEqual(r["page_side"], "eia930", y)
            self.assertGreater(r["page_natural_gas_share_pct"] - r["natural_gas_share_pct"], 10 if y >= "2024" else 3, y)


class TheScript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
        import mix_caiso_own_shares as mod
        cls.mod = mod

    def rows(self, ts, gas, batteries=0.0, skip=None):
        vals = {k: 0.0 for k in self.mod.NEEDED}
        vals.update(natural_gas_mw=gas, solar_mw=100.0, batteries_mw=batteries, imports_mw=5000.0)
        return "".join(f"caiso:ISO,{k},{ts},{v},MW\n" for k, v in vals.items() if k != skip)

    def test_the_share_is_gas_over_the_twelve_sources_batteries_net_imports_out(self):
        head = "# Source: a fixture\n# Retrieved: 2026-12-29T00:00:00Z\nentity,variable,ts_utc,value,unit\n"
        with tempfile.TemporaryDirectory() as tmp:
            old, new = os.path.join(tmp, "old.csv"), os.path.join(tmp, "new.csv")
            with open(old, "w", encoding="utf-8", newline="\n") as f:
                f.write(head + self.rows("2025-01-01T08:00:00Z", 100.0) + self.rows("2025-01-01T09:00:00Z", 999.0) + self.rows("2025-01-01T10:00:00Z", 500.0, skip="wind_mw"))
            with open(new, "w", encoding="utf-8", newline="\n") as f:
                f.write(head + self.rows("2025-01-01T09:00:00Z", 300.0, batteries=-200.0) + "caiso:other,natural_gas_mw,2025-01-01T11:00:00Z,7,MW\n")
            a, said_a = self.mod.read(old)
            b, _ = self.mod.read(new)
        self.assertEqual(said_a, ["Source: a fixture", "Retrieved: 2026-12-29T00:00:00Z"])
        hours = dict(a)
        hours.update(b)                      # an hour both hold is the newer table's
        months = self.mod.by_month(hours)
        # 08:00: gas 100 of 200. 09:00: gas 300 of 300 + 100 - 200 = 200. 10:00 is short of wind and is left out.
        self.assertEqual(months, {"2025-01": [400.0, 400.0, 2]})
        self.assertEqual((self.mod.hours_in("2025-03"), self.mod.hours_in("2025-11"), self.mod.hours_in("2024-02")), (743, 721, 696))

    def test_a_year_is_named_by_the_months_the_page_holds_and_written_when_nearly_whole(self):
        page = {"months": {"2025-01": {}, "2025-02": {}, "2024-01": {}, "2024-03": {}}, "years": {"2025": {"side": "eia930", "natural_gas_share_pct": 42.0}, "2024": {"side": "eia930", "natural_gas_share_pct": 44.0}}}
        months = {"2025-01": [300.0, 1000.0, 744], "2025-02": [100.0, 1000.0, 672], "2024-01": [1.0, 2.0, 100], "2024-03": [1.0, 2.0, 100]}
        whole, short = self.mod.years_of(months, page)
        self.assertEqual(list(whole), ["2025"])
        self.assertEqual((whole["2025"]["natural_gas_share_pct"], whole["2025"]["named"], whole["2025"]["hours_in_months"]), (20.0, "January to February 2025", 744 + 672))
        self.assertEqual((list(short), short["2024"]["named"]), (["2024"], "2 months of 2024"))
        code = src("warehouse", "derived", "mix_caiso_own_shares.py")
        self.assertIn("nothing written", code)
        self.assertNotIn("ERW_LOCK_EXEMPT", code)
        self.assertNotIn(EM, code)


class ThePage(unittest.TestCase):
    PERIODS = ("2025", "2024", "2023", "2022", "2021", "2020", "2026", "2024-06", "2023-12", "2023-11", "2022-07")

    @classmethod
    def setUpClass(cls):
        cls.page, cls.own = files()
        choice = lambda grids, period: {"view": "day", "grids": grids, "shown": grids, "period": period, "cal": None, "year": None, "season": "all", "norm": "mw", "factor": "none", "src": "solar", "states": [], "ba": None, "state": None}
        draws = [{"id": p, "component": "../components/mix/views.tsx", "name": "DayView", "props": {"c": choice(["caiso"], p)}} for p in cls.PERIODS]
        draws.append({"id": "texas", "component": "../components/mix/views.tsx", "name": "DayView", "props": {"c": choice(["ercot"], "2025")}})
        draws.append({"id": "both", "component": "../components/mix/views.tsx", "name": "DayView", "props": {"c": choice(["ercot", "caiso"], "2025")}})
        cls.got = draw(draws)
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k}: {v}")

    def counted(self):
        y = self.own["years"]
        return COUNTED.format(a=n1(y["2024"]["natural_gas_share_pct"]), b=n1(y["2025"]["natural_gas_share_pct"]))

    def test_the_2025_view_holds_29_7(self):
        kind, s = said(self.got["2025"])
        self.assertEqual((kind, s), ("counted", self.counted()))
        self.assertIn("29.7 percent in January to November 2025", s)
        self.assertIn("34.7 percent of generation in 2024", s)
        # the chart and the table keep EIA's figures: the fix adds
        self.assertIn(f"{n1(self.page['years']['2025']['natural_gas_share_pct'])}%", text(self.got["2025"]))

    def test_every_period_of_the_span_carries_the_sentence(self):
        for p in ("2024", "2024-06", "2023-12"):
            self.assertEqual(said(self.got[p]), ("counted", self.counted()), p)
        self.assertEqual(said(self.got["both"]), ("counted", self.counted()))

    def test_before_the_span_the_two_shares_stand_side_by_side_and_no_cause_is_claimed(self):
        for y in ("2021", "2022", "2023"):
            kind, s = said(self.got[y])
            here, own = n1(self.page["years"][y]["natural_gas_share_pct"]), n1(self.own["years"][y]["natural_gas_share_pct"])
            self.assertEqual(kind, "total", y)
            self.assertTrue(s.startswith(f"In {y} natural gas is {here} percent of generation here, on EIA's file. On CAISO's own supply gas made {own} percent."), (y, s))
            self.assertNotIn("mid 2022", s)
            self.assertEqual("From 12 December 2023 EIA's file also counted geothermal and biomass plants and battery charging as gas." in s, y == "2023", y)

    def test_nothing_is_said_where_the_view_rests_on_caisos_own_data_or_on_another_grid(self):
        for p in ("2026", "texas"):
            self.assertEqual(said(self.got[p]), (None, ""), p)
        # a year of two sources, and a month before the span, say nothing new
        for p in ("2020", "2023-11", "2022-07"):
            self.assertEqual(said(self.got[p])[0], None, p)

    def test_no_share_or_day_is_typed(self):
        for path in (("site", "components", "mix", "views.tsx"), ("site", "lib", "caisogas.ts"), ("site", "components", "grid", "MixView.tsx")):
            code = src(*path)
            for typed in ("34.7", "29.7", "12 December 2023", "15 December 2025", "mid 2022"):
                self.assertNotIn(typed, code, (path, typed))
            self.assertNotIn(EM, code, path)

    def test_the_hover_of_the_withheld_series_no_longer_calls_every_other_view_caisos_own_data(self):
        code = src("site", "components", "grid", "MixView.tsx")
        self.assertNotIn("California's mix from CAISO's own data is in the views beside this one", code)
        self.assertIn("from EIA's file before it", code)
        self.assertIn("caisoRebuiltDay()", code)


class TheMethodNote(unittest.TestCase):
    def test_the_note_gives_the_years_from_the_file(self):
        _, own = files()
        note = src("docs", "methods", "generation_mix_hourly.md")
        self.assertIn("California's natural gas on EIA's file and on CAISO's own supply (chain 1010", note)
        for y in ("2021", "2022", "2023", "2024", "2025"):
            r = own["years"][y]
            self.assertIn(f"| {r['named']} | {r['page_natural_gas_share_pct']:.1f} | {r['natural_gas_share_pct']:.1f} |", note, y)
        self.assertNotIn(EM, note)


if __name__ == "__main__":
    unittest.main()
