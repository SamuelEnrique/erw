"""Session 12600 (chain 810, 4 December 2026): Research is one finding a day, in the motion layout of the owner's posts.

What these tests hold:
- the page's order: today's finding and the days before it, then the library; what the page had before is kept, in the
  order it had, in the internal view only;
- a finding reaches a reader only once the owner has approved it: the findings' file is read on the server alone, the
  page is handed the approved ones, and the ones that wait are served to the internal view by a route that answers
  nobody else;
- the queue: at least fourteen findings on days that run one after another, no two alike in chart, none about a
  battery or storage, every title plain, no word that claims more than a figure (the audit's finding 1), every
  finding over time on at least eight full years (finding 7), every figure checked two ways by the builder;
- the frame: the header "ERW Research", the chart's ten seconds at an even pace, the source line after it, a replay
  control, the last frame still under reduced motion, the figures under the pointer once it has finished;
- the whole drawn in Node with the site's own code (site/scripts/test-research-daily-render.mjs).
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
QUEUE = os.path.join(ROOT, "docs", "reviews", "scv-2026-12-04", "research-queue")
BATTERY = re.compile(r"batter|storage", re.I)
CLAIMS = re.compile(r"\b(significan\w*|statistical\w*|proves?|proven|trend\w*|robust|confirm\w*|surg\w*|soar\w*|plung\w*|collaps\w*|skyrocket\w*|record|unprecedented)\b", re.I)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def findings():
    return json.loads(src("site", "data", "findings", "daily", "findings.json"))


class ThePage(unittest.TestCase):
    def setUp(self):
        self.page = src("site", "app", "research", "page.tsx")

    def test_the_library_card_keeps_the_brand_for_a_reviewer(self):
        """Session 12602 (part C on Research): "Use in Roundup" is drawn in the internal view only (a reviewer met a
        refusal), and the card's text is never under 12 px nor its callout figures off the scale (docs/brand.md)."""
        btn = src("site", "components", "analysis", "RoundupButton.tsx")
        self.assertIn("const internal = useInternal();", btn)
        self.assertIn("  if (!internal) return null;\n  return (", btn)
        for name in ("FindingCard.tsx", "MultiChart.tsx", "FormChart.tsx", "FormPicker.tsx", "RoundupButton.tsx"):
            s = src("site", "components", "analysis", name)
            self.assertNotIn("text-[11px]", s, name)
            self.assertNotIn("text-[10px]", s, name)
            self.assertNotIn("uppercase tracking-wide", s, name)
            self.assertNotIn('<strong className="text-lg"', s, name)

    def test_the_grids_one_figure_is_not_drawn_as_a_label(self):
        """Session 12602 (part D): the site sets chart text to 12 px (app/tokens.css), which beats an SVG fontSize; the
        grid of 100 squares is drawn for one figure, so that figure takes an inline 20 px, a size on the brand's scale."""
        s = src("site", "components", "research", "motion", "charts-b.tsx")
        self.assertIn("style={{ fontSize: 20 }} className=\"mo-n mo-f-card\">{fmt(c.steps[at].value, c.fmt)}", s)
        self.assertIn('.brand-a svg[role="img"] text', src("site", "app", "tokens.css"))

    def test_no_link_leads_to_the_days_before_it_when_there_are_none(self):
        """Session 12602: with no finding approved a reviewer's page has no "days before it" section, so its link in the
        page index is drawn only when an approved finding of an earlier day exists."""
        self.assertIn('{approvedFindings().filter((f) => f.date <= todayPacific()).length > 1 ? <a className="inline-block py-1" href="#before">', self.page)

    def test_the_order_is_todays_finding_the_days_before_it_then_the_library(self):
        order = ['href="#finding"', 'href="#before"', "<Daily approved={approvedFindings()} built={todayPacific()} />", '<ToolSection title="Findings library" id="library">', "<InternalOnly>"]
        at = [self.page.index(o) for o in order]
        self.assertEqual(at, sorted(at))
        daily = src("site", "components", "research", "Daily.tsx")
        self.assertLess(daily.index('id="finding"'), daily.index('id="before"'))
        self.assertIn("<Stage key={shown.id} f={shown} />", daily)                      # full width, playing by itself
        self.assertIn('"The days before it"', daily)

    def test_what_the_page_had_is_kept_in_its_order_for_the_internal_view(self):
        inside = self.page[self.page.index("<InternalOnly>"):self.page.index("</InternalOnly>")]
        order = ['<AskForm tables={tables} />', 'id="choose"', "<RequestFlow", 'id="requests"', 'id="today"', 'id="week"', 'id="scanner"', "<ScannerFound />", 'id="archive"']
        at = [inside.index(o) for o in order]
        self.assertEqual(at, sorted(at))
        self.assertEqual(self.page.count("<InternalOnly>"), 1)
        # nothing of it is drawn outside
        outside = self.page[:self.page.index("<InternalOnly>")]
        for part in ("<AskForm", "<RequestFlow", "<RequestForm", "<ScannerFound", "data-today-chart", "data-week-chart", "chart-archive"):
            self.assertNotIn(part, outside[outside.index("return ("):], part)
        only = src("site", "components", "research", "InternalOnly.tsx")
        self.assertIn("return useInternal() ? <div data-internal-only=\"1\">{children}</div> : null;", only)

    def test_no_battery_card_is_drawn_for_a_reviewer(self):
        self.assertIn("internal: BATTERY.test(`${c.card_id} ${c.title} ${topicsOf(c).join(\" \")}`),", self.page)
        lib = src("site", "components", "research", "Library.tsx")
        self.assertIn("const items = useMemo(() => every.filter((i) => internal || !i.internal), [every, internal]);", lib)
        rules = src("site", "lib", "dailyrules.ts")
        self.assertIn("export const BATTERY = /batter|storage/i;", rules)
        # the rule, on the cards held today: the five whose id, title or tables name a battery or storage
        hidden = []
        for name in sorted(os.listdir(os.path.join(SITE, "data", "findings"))):
            if not name.endswith(".json") or name == "catalogue.json":
                continue
            c = json.loads(src("site", "data", "findings", name))
            if BATTERY.search(f"{c.get('card_id', '')} {c.get('title', '')}") or any(re.search(r"storage|battery", t) for t in c.get("tables", [])):
                hidden.append(c.get("card_id", name[:-5]))
        for must in ("batteries_curtailment", "batteries_curtailment_hourly", "batteries_lunch", "batteries_lunch_grids", "siting_battery_swing"):
            self.assertIn(must, hidden)

    def test_the_styles_are_the_pages_and_hold_no_colour_of_their_own(self):
        self.assertIn('import "@/components/research/motion/motion.css";', self.page)
        self.assertIn('import "@/components/research/daily.css";', self.page)
        for rel in (("site", "components", "research", "motion", "motion.css"), ("site", "components", "research", "daily.css")):
            self.assertIsNone(re.search(r"#[0-9A-Fa-f]{3,8}\b", re.sub(r"/\*.*?\*/", "", src(*rel), flags=re.S)), rel)
        for name in ("Stage.tsx", "charts-a.tsx", "charts-b.tsx", "draw.ts", "types.ts"):
            self.assertIsNone(re.search(r"#[0-9A-Fa-f]{6}\b", src("site", "components", "research", "motion", name)), name)


class OnlyTheApprovedReachAReader(unittest.TestCase):
    def test_the_file_is_read_on_the_server_alone(self):
        readers = []
        for base, _dirs, files in os.walk(SITE):
            if "node_modules" in base or os.sep + ".next" in base:
                continue
            for f in files:
                if f.endswith((".ts", ".tsx")) and "daily/findings.json\"" in open(os.path.join(base, f), encoding="utf-8").read():
                    readers.append(os.path.relpath(os.path.join(base, f), SITE).replace(os.sep, "/"))
        self.assertEqual(readers, ["lib/daily.ts"])
        lib = src("site", "lib", "daily.ts")
        self.assertIn('import "server-only";', lib)
        self.assertIn("return byNewest(ALL.filter((f) => f.approved === true && allowed(f)));", lib)
        self.assertIn("return byNewest(ALL.filter((f) => f.approved !== true && allowed(f))).reverse();", lib)
        # no client file imports the server's reader
        for rel in ("components/research/Daily.tsx", "components/research/motion/Stage.tsx", "components/research/Library.tsx"):
            self.assertNotIn('from "@/lib/daily"', src("site", *rel.split("/")), rel)
        self.assertFalse(os.path.exists(os.path.join(SITE, "public", "findings", "daily")))

    def test_the_ones_that_wait_are_served_to_the_internal_view_and_nobody_else(self):
        route = src("site", "app", "internal", "research", "queue", "route.ts")
        self.assertIn("if (!(await internalOk(req.cookies.get(COOKIE)?.value))) return new NextResponse(null, { status: 404, headers: NO_STORE });", route)
        self.assertLess(route.index("internalOk(req.cookies"), route.index("awaitingFindings()"))
        self.assertIn('export const dynamic = "force-dynamic";', route)
        self.assertNotIn("searchParams", route)
        self.assertNotIn('from "node:fs"', route)
        daily = src("site", "components", "research", "Daily.tsx")
        self.assertIn("if (!internal) return;", daily)
        self.assertLess(daily.index("if (!internal) return;"), daily.index('fetch("/internal/research/queue"'))
        self.assertIn("Awaiting approval: only the internal view shows it", daily)

    def test_the_day_turns_over_by_the_date_with_no_job(self):
        rules = src("site", "lib", "dailyrules.ts")
        self.assertIn('timeZone: "America/Los_Angeles"', rules)
        self.assertIn("return byNewest(list).find((f) => f.date <= today) ?? null;", rules)
        daily = src("site", "components", "research", "Daily.tsx")
        self.assertIn("setToday(todayPacific());", daily)                      # the browser chooses again when it opens the page
        self.assertIn('window.addEventListener("popstate", back);', daily)   # the back button holds
        for wf in os.listdir(os.path.join(ROOT, ".github", "workflows")):
            self.assertNotIn("findings/daily", src(".github", "workflows", wf), wf)


class TheQueue(unittest.TestCase):
    def setUp(self):
        self.f = findings()

    def test_fourteen_days_one_after_another_no_two_alike_in_chart(self):
        self.assertGreaterEqual(len(self.f), 14)
        days = sorted(datetime.date.fromisoformat(x["date"]) for x in self.f)
        self.assertEqual(days[0], datetime.date(2026, 12, 4))
        self.assertTrue(all((b - a).days == 1 for a, b in zip(days, days[1:])))
        types = [x["chart"]["type"] for x in self.f[:14]]
        self.assertEqual(len(set(types)), 14)
        every = [x["chart"]["type"] for x in self.f]
        for i in range(len(every)):
            self.assertEqual(len(set(every[i:i + 7])), len(every[i:i + 7]), f"a chart repeats within seven days from {self.f[i]['date']}")
        topics = {x["topic"] for x in self.f}
        for part in ("power prices", "demand", "generation mix", "interchange", "interconnection queues", "natural gas", "oil", "nuclear", "datacenters", "emissions"):
            self.assertIn(part, topics)

    def test_none_is_about_a_battery_and_no_word_claims_more_than_a_figure(self):
        for x in self.f:
            words = f"{x['id']} {x['title']} {x['topic']} {x['sentence']} {x['source']}"
            self.assertIsNone(BATTERY.search(words), x["id"])
            for text in (x["title"], x["sentence"]):
                self.assertIsNone(CLAIMS.search(text), f"{x['id']}: {text}")
                self.assertNotIn(chr(0x2014), text)
            self.assertLessEqual(len(x["title"]), 60, x["id"])
            self.assertTrue(x["source"].startswith("Source: "), x["id"])
            for t in x["table"]:
                self.assertIn(t, x["source"], x["id"])
            self.assertIsInstance(x["approved"], bool)
        # the same words rule in the site's own file
        self.assertIn("significan", src("site", "lib", "dailyrules.ts"))

    def test_every_figure_was_computed_two_ways_and_a_finding_over_time_has_eight_years(self):
        checks = json.loads(src("docs", "reviews", "scv-2026-12-04", "research-queue", "checks.json"))
        by = {}
        for c in checks["checks"]:
            by.setdefault(c["finding"], []).append(c)
            self.assertLessEqual(abs(c["a"] - c["b"]), 6e-3 * max(1.0, abs(c["a"])), c)
        for x in self.f[:14]:
            self.assertGreaterEqual(len(by.get(x["id"], [])), 2, x["id"])
        tests = dict(checks["tests"])
        # part D's seven (18 to 24 December), built by build_more.py on the data machine's own tables
        more = json.loads(src("docs", "reviews", "scv-2026-12-04", "research-queue", "checks_more.json"))
        mby = {}
        for c in more["checks"]:
            mby.setdefault(c["finding"], []).append(c)
            self.assertLessEqual(abs(c["a"] - c["b"]), 6e-3 * max(1.0, abs(c["a"])), c)
        for x in self.f[14:]:
            self.assertGreaterEqual(len(mby.get(x["id"], [])), 2, x["id"])
        tests.update(more["tests"])
        for fid, t in tests.items():
            self.assertGreaterEqual(t["years"], 8, fid)
            self.assertTrue(0.0 <= t["p"] <= 1.0)
        builder = src("docs", "reviews", "scv-2026-12-04", "research-queue", "build_queue.py")
        self.assertIn("MIN_YEARS = 8", builder)
        self.assertIn('raise SystemExit(f"{finding}: {figure} does not agree', builder)
        for banned in ("anthropic", "openai", "requests.post"):
            self.assertNotIn(banned, builder.lower())

    def test_a_series_that_wanders_does_not_pass_the_sign_flip_test_more_often_than_it_says(self):
        """The audit's finding 1: the hunt's five tests pass a random walk 50 to 83 percent of the time. The builder's
        test of the yearly changes passes one, at the 5 percent line, about 5 percent of the time."""
        import importlib.util
        import numpy as np
        spec = importlib.util.spec_from_file_location("build_queue", os.path.join(QUEUE, "build_queue.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        rng = np.random.default_rng(12600)
        for kind in ("walk", "independent"):
            passed = 0
            for _ in range(400):
                steps = rng.normal(size=11)
                series = np.cumsum(steps) if kind == "walk" else steps
                passed += mod.sign_flip(series)["p"] < 0.05
            self.assertLess(passed / 400, 0.09, kind)
        self.assertLess(mod.sign_flip(np.arange(12.0))["p"], 0.001)   # a steady rise of eleven changes: 2 of 2,048 ways


class TheFrame(unittest.TestCase):
    def setUp(self):
        self.stage = src("site", "components", "research", "motion", "Stage.tsx")
        self.css = src("site", "components", "research", "motion", "motion.css")

    def test_the_posts_frame(self):
        self.assertIn('<span className="mo-erw">ERW</span> <span className="mo-research">Research</span>', self.stage)
        self.assertLess(self.stage.index('className="mo-kicker"'), self.stage.index('className="mo-title"'))
        self.assertLess(self.stage.index('className="mo-title"'), self.stage.index('className="mo-chart"'))
        self.assertLess(self.stage.index('className="mo-chart"'), self.stage.index('className="mo-source"'))
        self.assertIn(".mo-erw { font-family: var(--font-brand-serif)", self.css)
        self.assertIn("color: var(--mo-card); }", self.css)
        self.assertNotIn("erw-character", self.stage)   # no character in the frame

    def test_ten_seconds_at_an_even_pace_then_the_source(self):
        self.assertIn("export const PLAY_MS = 10000;", self.stage)
        self.assertIn("const v = reduced ? 1 : Math.min(1, done / PLAY_MS);", self.stage)          # linear in time: an even pace
        self.assertIn('window.matchMedia("(prefers-reduced-motion: reduce)").matches', self.stage)   # the last frame, still
        self.assertIn('data-motion-source={finished ? "shown" : "waiting"}', self.stage)
        self.assertIn('.mo-source[data-motion-source="shown"] { opacity: 1; transform: none; }', self.css)
        self.assertIn("data-motion-replay", self.stage)
        self.assertIn("if (t < 1) return;", self.stage)                                              # figures under the pointer once finished
        self.assertIn('if (e.pointerType !== "touch") setTip(null);', self.stage)                    # a finger's lift does not take the card away
        draw = src("site", "components", "research", "motion", "draw.ts")
        self.assertIn("return clamp01((t * (n + span - 1) - i) / span);", draw)

    def test_it_is_drawn_in_the_page_not_as_a_video(self):
        self.assertNotIn("<video", self.stage)
        self.assertIn("<svg viewBox={`0 0 ${w} ${h}`}", self.stage)
        self.assertIn("new ResizeObserver(read)", self.stage)   # a phone's frame is drawn again for its width, not shrunk


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")), "node or the site's modules are not on this machine")
class DrawnInNode(unittest.TestCase):
    def test_every_finding_draws_and_the_rules_of_the_day_hold(self):
        p = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "scripts/test-research-daily-render.mjs"], cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(p.returncode, 0, p.stdout[-2000:])
        self.assertIn("ok: ", p.stdout)


if __name__ == "__main__":
    unittest.main()
