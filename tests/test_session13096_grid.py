"""Chain 800, sessions 13090 to 13096: the Grid tool (/grid) in look B, and the laptop's audit rows of
docs/state/landing_request_window1.md that fell to this branch (wip/c800-grid).

One test (or more) a row mended. Samuel's rulings of 4 December 2026 decide the battery rows: batteries are out of
anything a reviewer reaches; a grid's own totals that include batteries stay whole; LA15, the storage group is folded
into "Other" for a reviewer; the choice is made on the server, so a figure left out is not in the payload. Look B: inputs
left, results right; one figure or one chart a panel; explanation in hover tips or a Fold; no visible grey paragraph; a
paragraph at most 68 characters a line. The words and figures that leave the face stay reachable (a tip or a Fold), and
the internal view keeps whatever a reviewer is not drawn.
"""
import csv
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def code(s):
    """The source without its comments (a comment may quote the words a mend took out)."""
    s = re.sub(r"\{/\*.*?\*/\}", "", s, flags=re.S)
    return re.sub(r"(?m)^\s*//.*$", "", s)


def grid(name):
    return src("site", "components", "grid", name)


def node_eval(code):
    """Run a short ES module in node from site/ (type stripping reads a .ts file with no imports); None without node."""
    node = shutil.which("node")
    if not node:
        return None
    r = subprocess.run([node, "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise AssertionError(r.stderr[-1500:])
    return json.loads(r.stdout.strip().splitlines()[-1])


class TheReviewerFold(unittest.TestCase):
    """LA15 to LA18: the storage group folded into Other on the server, the sums kept whole."""

    def test_la15_the_fold_keeps_the_total_and_names_no_storage(self):
        out = node_eval(
            "const m = await import('./lib/reviewerfuels.ts');"
            "const rows = [{variable:'net_generation_natural_gas_mw',value:100},{variable:'net_generation_battery_mw',value:-5},"
            "{variable:'net_generation_solar_with_battery_mw',value:7},{variable:'net_generation_other_mw',value:3}];"
            "const r = m.foldRows(rows, true); const i = m.foldRows(rows, false);"
            "const g = m.groupsFor([{key:'gas'},{key:'storage'},{key:'other'}], true).map(x=>x.key);"
            "const p = m.foldPeriod({avg:{other:[1,null],storage:[2,3]},other_share_pct:1.5,storage_share_pct:0.25,other_mwh:10,storage_mwh:2.5}, true);"
            "console.log(JSON.stringify({r, i: i.length, g, k: m.foldedKey('storage', true), ki: m.foldedKey('storage', false), p}));")
        if out is None:
            self.skipTest("node is not here")
        self.assertEqual(sum(x["value"] for x in out["r"]), 105)
        self.assertEqual([x["variable"] for x in out["r"]], ["net_generation_natural_gas_mw", "net_generation_other_mw"])
        self.assertEqual(out["r"][1], {"variable": "net_generation_other_mw", "value": 5, "folded": True})
        self.assertEqual(out["i"], 4)                       # the internal view's rows as they were
        self.assertEqual(out["g"], ["gas", "other"])
        self.assertEqual((out["k"], out["ki"]), ("other", "storage"))
        self.assertEqual(out["p"]["avg"], {"other": [3, 3]})
        self.assertEqual((out["p"]["other_share_pct"], out["p"]["other_mwh"]), (1.75, 12.5))
        self.assertNotIn("storage_share_pct", out["p"])
        self.assertNotIn("storage_mwh", out["p"])

    def test_la15_la16_decided_on_the_server_in_the_mix_tab(self):
        now = grid("NowView.tsx")
        self.assertIn("const shownFuels = foldRows(fuels, reviewer)", now)
        self.assertIn('data-folded="other"', now)
        cond = grid("Conditions.tsx")
        for f, s in (("NowView.tsx", now), ("Conditions.tsx", cond), ("YourGrid.tsx", grid("YourGrid.tsx")), ("MixView.tsx", grid("MixView.tsx"))):
            self.assertIn("internalRequest()", s, f)
        self.assertIn("groupsFor", cond)
        self.assertNotIn('"use client"', now)

    def test_la17_la19_the_storage_words_are_the_internal_views(self):
        yg = grid("YourGrid.tsx")
        self.assertIn("EIA's hourly CO2 estimates over CAISO's own supply, imports excluded, for the power made here", yg)
        self.assertIn("batteries net", yg)                  # the internal view's words kept

    def test_la18_the_mix_files_fold_in_day_and_region_views(self):
        v = src("site", "components", "mix", "views.tsx")
        self.assertIn("p: p0 ? foldPeriod(p0, reviewer) : p0", v)
        self.assertIn("foldPeriod", grid("RegionViews.tsx"))
        now = src("site", "components", "mix", "Now.tsx")
        self.assertIn('reviewer && f.key === "oil_and_other" ? "Oil, other gases and other"', now)
        self.assertIn('.filter((r) => !reviewer || !STORAGE_WORD.test(r.fuel))', v)


class TheMixViews(unittest.TestCase):
    def setUp(self):
        self.v = src("site", "components", "mix", "views.tsx")

    def test_la12_the_clean_table_draws_the_open_grids_for_a_reviewer(self):
        self.assertIn("clean.GRIDS.filter((g) => !reviewer || !held(g))", self.v)
        self.assertIn("reviewer ? `The grids open here, ${year}` : `The seven grids, ${year}`", self.v)

    def test_la13_the_battery_fleet_columns_are_the_internal_views(self):
        self.assertIn('...(reviewer ? [] : [val(stress.get(f, y, "calm_longest_fleet_mw")', self.v)

    def test_la14_the_supply_view_draws_no_storage_capacity_for_a_reviewer(self):
        self.assertIn("PLUS[c.grids[0]].av_fuels.filter((f) => !reviewer || !STORAGE_WORD.test(f))", self.v)
        self.assertIn('"hydro_storage"].filter((fuel) => !reviewer || !STORAGE_WORD.test(fuel))', self.v)
        self.assertIn("(!reviewer || !STORAGE_WORD.test(k))", self.v)

    def test_la24_the_forecast_tip_names_no_session(self):
        self.assertIn("when it was looked for", self.v)
        self.assertNotIn("when session 133 looked", self.v)

    def test_la31_a_year_not_whole_is_named_to_its_month(self):
        m = src("site", "lib", "mix2.ts")
        self.assertIn("export function periodTitle(", m)
        self.assertIn("mix.periodTitle(", self.v)
        self.assertIn("periodTitle", grid("RegionViews.tsx"))

    def test_la40_the_lower_48_line_is_said_in_the_title(self):
        mv = grid("MixView.tsx")
        self.assertIn("{names} (the Lower 48 is not a grid of this view)", mv)
        self.assertIn('<h2 className="font-serif text-3xl text-accent">Energy mix<ByGridTitle c={c} /></h2>', mv)
        self.assertNotIn('<p className="mb-3 max-w-3xl text-sm text-ink">This view is by grid', src("site", "app", "grid", "page.tsx"))
        self.assertIn("This view is by grid, and the Lower 48 is not one of its grids", mv)   # the words, in the tip

    def test_la46_the_day_line_breaks_and_is_held_to_the_measure(self):
        now = src("site", "components", "mix", "Now.tsx")
        self.assertIn("UTC:<br />", re.sub(r"\s+", "", now).replace("UTC:<br/>", "UTC:<br />"))


class TheMixTabWords(unittest.TestCase):
    def setUp(self):
        self.c = grid("Conditions.tsx")
        self.y = grid("YourGrid.tsx")

    def test_la30_the_carbon_read_reaches_back_a_week(self):
        self.assertIn('series("carbon_intensity_hourly", { entity: g.entity, since: daysAgo(7) })', src("site", "lib", "grid.ts"))

    def test_la32_the_daily_tables_hour_is_not_called_right_now(self):
        self.assertIn("Today so far: demand", self.y)
        self.assertNotIn('"Right now: demand"', self.y)
        self.assertIn("Today so far: demand", src("site", "lib", "tour.ts"))

    def test_la33_a_peak_on_another_local_day_names_it(self):
        self.assertIn("localDayOf(peakT, r.ba.tz) !== r.day ? `, ${localDayWords(peakT, r.ba.tz)}` : \"\"", self.c)

    def test_la35_la36_the_notes_are_in_folds(self):
        self.assertIn("data-grid-note", self.y)
        self.assertGreaterEqual(self.y.count("<Note "), 5)

    def test_la37_the_news_line_is_short_with_a_tip(self):
        i = self.y.index("The scored stories are held for a license")
        self.assertIn("<Tip", self.y[max(0, i - 1200):i + 400])

    def test_la39_the_method_is_in_a_fold(self):
        now = grid("NowView.tsx")
        self.assertIn('<Fold label="How these figures are read">', now)
        self.assertIn('Public domain (EIA, Form EIA-930).', now)

    def test_la42_the_days_note_is_a_tip(self):
        self.assertIn('Latest complete day: {r.day}<Tip label="the day shown"', self.c)
        self.assertIn('The mix is of {r.genDay ?? "no complete day"}<Tip label="the mix\'s day"', self.c)

    def test_la43_la44_held_to_the_measure(self):
        self.assertIn("max-w-3xl", self.y)
        i = self.y.index("What a large load pays for energy here")
        self.assertIn("max-w-3xl", self.y[max(0, i - 200):i])


class TheCaliforniaNotes(unittest.TestCase):
    def test_la41_la45_the_evidence_once_in_a_tip(self):
        c = src("site", "components", "CaisoMixWithheld.tsx")
        self.assertIn("{FAULT ? <Tip label=\"the evidence\"", c)
        self.assertNotIn('<p className="mt-1 text-xs text-muted">{FAULT.evidence}</p>', c)
        self.assertIn('<p className="max-w-3xl">', c)

    def test_la41_the_reliability_notes_are_folds(self):
        r = grid("Reliability.tsx")
        self.assertIn('<Fold label="How the notices are counted">', r)
        self.assertIn('<Fold label="What these tables leave out">', r)
        self.assertNotIn('<p className="mb-4 max-w-3xl text-xs text-muted">', r)


class TheCleanView(unittest.TestCase):
    def test_la38_no_grey_paragraph_under_the_tables(self):
        e = grid("Emissions.tsx")
        self.assertEqual(len(re.findall(r'<p className="mt-1 text-xs text-muted">', e)), 0)
        for label in ("About this chart", "Of generation, of demand: how each is counted", "About these figures"):
            self.assertIn(f'<Note label="{label}"', e)
        self.assertIn('<Link href={METHOD}>Method</Link>', e)


class TheRegions(unittest.TestCase):
    def test_la47_la62_held_to_the_measure(self):
        r = grid("RegionViews.tsx")
        self.assertGreaterEqual(r.count('className="mb-3 max-w-3xl text-sm"') + r.count("max-w-3xl text-sm"), 2)

    def test_la56_the_authorities_are_counted_as_drawn(self):
        r = grid("RegionViews.tsx")
        self.assertIn("data-region-in-network", r)
        self.assertIn("Not drawn in the network", r)


class TheNetworkAndGravity(unittest.TestCase):
    def test_la57_one_read_and_one_sign(self):
        x = grid("ExchangeView.tsx")
        self.assertIn("pickSnapshot(await fetchHourly(HOURLY), committed)", x)
        self.assertNotIn("fetchHourly(0)", code(x))
        self.assertIn("pickSnapshot(await fetchHourly(HOURLY), committed)", grid("NetworkView.tsx"))
        self.assertIn('head={["Grid", "Net import, MW", "Ties reporting"]}', x)
        self.assertIn("check={`net|import|${g.ba}|${hour}`}", x)
        self.assertIn('"Net import, MW"', grid("NetworkFigures.tsx"))

    def test_la58_the_counts_are_computed_from_the_snapshot(self):
        snap = json.loads(src("site", "data", "grid_network.json"))
        ids = json.dumps([n["id"] for n in snap["nodes"]])
        out = node_eval(f"const m = await import('./lib/networkGravity.ts'); console.log(JSON.stringify([m.notDrawn({ids}), m.notDrawnWords({ids})]));")
        if out is None:
            self.skipTest("node is not here")
        abroad = {"AESO", "BCHA", "CEN", "HQT", "IESO", "MHEB", "NBSO", "SPC"}
        n = len(snap["nodes"])
        here = sum(1 for x in snap["nodes"] if x["id"] in abroad)
        self.assertEqual(out[0], {"authorities": n - 7 - here, "abroad": here})
        self.assertIn(f"and {here} neighbours abroad", out[1])
        self.assertNotIn("The 63 other", code(src("site", "app", "network", "NetworkGravity.tsx")))
        self.assertIn("notDrawnWords(snap.nodes.map((n) => n.id))", src("site", "app", "network", "Network.tsx"))
        self.assertIn("operators of the network (the US authorities and their neighbours abroad)", grid("ExchangeView.tsx"))

    def test_la61_the_notes_are_folds_and_tips(self):
        for f in ("NetworkFigures.tsx", "ExchangeView.tsx", "NetworkView.tsx"):
            s = grid(f)
            self.assertIn("<GridNote ", s, f)
            self.assertNotIn('text-xs text-muted" data-network-source', s, f)
        self.assertNotIn(" note={", grid("NetworkFigures.tsx"))
        n = src("site", "app", "network", "Network.tsx")
        self.assertIn('<Tip label="the hour shown" id="net-showing">', n)
        self.assertIn('<Tip label="the gravity key" id="net-gravity-key">', n)
        self.assertIn('<Fold label="What a trace is">', n)
        self.assertIn('<Fold label="About this shape">', src("site", "app", "network", "NetworkGravity.tsx"))

    def test_la63_two_notes_held_to_the_measure(self):
        n = src("site", "app", "network", "Network.tsx")
        self.assertIn('<p className="max-w-3xl border border-rule bg-panel p-4 text-sm">', n)
        self.assertIn('<p className="mt-2 max-w-3xl" data-neighbours-not-held={pick.id}>', n)


class TheAlertsPage(unittest.TestCase):
    def setUp(self):
        self.p = src("site", "app", "grid", "caiso", "alerts", "page.tsx")

    def test_la60_the_models_note_is_in_ink(self):
        self.assertIn('<p className="max-w-3xl text-sm text-ink" data-alerts-models-note="1">', self.p)

    def test_la64_the_answer_is_held_to_the_measure(self):
        self.assertIn('<p className="mb-2 max-w-3xl text-lg">', self.p)
        self.assertIn('<p className="max-w-3xl text-sm">\n            That is <V r={P("pooled_reduction_pct")}', self.p)

    def test_la59_the_decisions_figures_meet_the_tables(self):
        out = os.environ.get("ERW_OUTPUT_DIR") or os.path.join(ROOT, "warehouse", "output")
        mp, ep = os.path.join(out, "flex_alert_model.csv"), os.path.join(out, "flex_alert_effects.csv")
        if not (os.path.exists(mp) and os.path.exists(ep)):
            self.skipTest("flex_alert_model.csv and flex_alert_effects.csv are not on this machine")
        def rows(p):
            with open(p, encoding="utf-8") as f:
                return list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
        m = {r["variable"]: float(r["value"]) for r in rows(mp) if r["ts_utc"].startswith("2018-07-01")}
        d = src("site", "app", "grid", "caiso", "alerts", "Decisions.tsx")
        days = int(m["pooled_days"])
        self.assertIn(f"{days} alert days are scored", d)
        self.assertIn(f"none of the {days} needed it", d)
        self.assertIn(f"{int(m['pooled_hours'])} alert hours in all", d)
        self.assertIn(f"pooled {m['variant_chosen_pooled_reduction_mw']:.1f} MW", d)
        self.assertIn(f"gives {m['variant_base_pooled_reduction_mw']:+.1f} MW", d)
        self.assertIn(f"by {abs(m['oos_bias_mw']):.1f} MW on average", d)
        self.assertIn(f"to {m['pooled_reduction_mw_net_of_bias']:.1f} MW", d)
        self.assertIn(f"({int(m['oos_days'])} days, a weighted high of at least {m['heldout_threshold_temp_f']:.1f} F)", d)
        self.assertIn(f"{int(m['train_days']):,} complete non-alert days", d)
        self.assertIn(f"of the {days} days ({int(m['pooled_value_hours'])} alert hours)", d)
        self.assertIn(f"{int(m['bootstrap_replicates']):,} replicates", d)
        y2021 = {r["ts_utc"][:10] for r in rows(ep) if r["variable"] == "alert_hours" and r["ts_utc"].startswith("2021")}
        self.assertIn(f"So 2021 shows {len(y2021)} days", self.p)


class TheQueue(unittest.TestCase):
    def test_the_queues_storage_kind_is_the_internal_views(self):
        y = grid("YourGrid.tsx")
        self.assertIn(".filter((r) => (r.n || r.done) && !(reviewer && STORAGE_WORD.test(r.t)))", y)
        self.assertIn("<Building g={g} d={d} reviewer={reviewer} />", y)
        self.assertEqual(y.count("check="), 17)            # test_session473's count: no figure key added or lost


class ThePayloadCheck(unittest.TestCase):
    def test_the_grid_shows_no_battery_word_to_a_reviewer(self):
        s = src("site", "scripts", "check-reviewer-payload.mjs")
        self.assertIn("export const GRID_NO_BATTERY = (address) => /^\\/grid(?:\\?|$)/.test(address);", s)
        self.assertIn("const gridWords = GRID_NO_BATTERY(address) && html?.status === 200 ? bodyBatteryWords(html.body) : [];", s)
        out = node_eval(
            "const m = await import('./scripts/check-reviewer-payload.mjs');"
            "const h = '<html><head><meta name=\"description\" content=\"renewables, storage and transmission\"></head><body>"
            "<p data-network-source=\"storage\">fresh</p><td>storage</td><span title=\"battery fleet\">x</span></body></html>';"
            "console.log(JSON.stringify(m.bodyBatteryWords(h).length));")
        if out is None:
            self.skipTest("node is not here")
        self.assertEqual(out, 2)                            # the cell and the hover title; not the head, not the data attribute


if __name__ == "__main__":
    unittest.main()
