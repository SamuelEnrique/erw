"""Chain 805 (lab-desktop window 2, sessions 12400 to 12599): Thesis Builder made ready for a reviewer, Ask on a page of
its own, and the About, Data and Terms pages. What can be read without a model, a network or a build:

- Thesis Builder: the reviewer's page and route (site/lib/thesis/access.ts, the route), the progress box and the showcase
  (site/scripts/test-thesis-progress.mjs, run when the site's node_modules are there), the runner's subject check
  (warehouse/thesis/series.py shares_subject) and the catalogue's plain titles.
- Ask: /ask a page, not a redirect; the eight starters, none about a battery; a question in the address placed, never sent;
  a reviewer's cap counted on the route.
"""
import os
import re
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class ThesisRunner(unittest.TestCase):
    def test_a_series_is_drawn_only_beside_a_trend_that_names_its_subject(self):
        import series as sr
        cap = {"title": "time adjusted capacity, geothermal, all", "table": "eia_capacity_factors_annual", "entity": "eia_epa_cf:geothermal:all", "variable": "time_adjusted_capacity"}
        self.assertTrue(sr.shares_subject("US geothermal capacity grew faster in 2020 to 2024", cap))
        self.assertFalse(sr.shares_subject("Projects and wells in development", cap))     # the second geothermal run of 4 December
        self.assertFalse(sr.shares_subject("United States national trends", cap))          # place words alone are no subject
        run = src("warehouse", "thesis", "run.py")
        # chain 905: a series the fit check judged the niche's own is not refused for its title's words (test_session22000_fit)
        self.assertIn("if e is not None and picks[n][\"id\"] not in mine_ids and not sr.shares_subject(m1[\"trends\"][n - 1][\"title\"], e):", run)
        # the house style is asked of every writer prompt that writes the report's own sentences (session 12407)
        self.assertEqual(run.count("+ NEUTRAL + HOUSE"), 3)
        self.assertIn('write \\"datacenter\\" as one word, and money as USD before the figure', run)

    def test_the_queue_cohort_tables_are_offered_by_plain_variables_with_plain_titles(self):
        import series as sr
        self.assertNotIn("mw_active", sr.DERIVED_OK["interconnection_queue_summary"])        # a cohort's status now, not a backlog
        self.assertNotIn("mw_withdrawn", sr.DERIVED_OK["interconnection_queue_summary"])
        self.assertEqual(sr.title_of("interconnection_queue_summary", "queue:us:all", "mw_entered"),
                         "MW of requests entering the interconnection queue in the year, United States, all technologies")

    def test_fred_is_set_aside(self):
        import series as sr
        self.assertFalse(any(e.get("source") == "FRED" for e in sr.OUTSIDE))
        self.assertTrue(all(e.get("source") == "FRED" for e in sr.FRED_SET_ASIDE))


class ThesisInterrupted(unittest.TestCase):
    """Chain 805, A2: a run interrupted halfway (a cancelled GitHub job sends SIGINT, then SIGTERM) is recorded as failed,
    never left "running"; nothing is requested and no model is called."""

    def test_an_interrupted_run_is_caught_and_a_signal_ends_as_a_failure(self):
        import argparse
        import importlib.util
        import signal
        import tempfile
        old = os.environ.get("ERW_LEDGER")
        os.environ["ERW_LEDGER"] = "0"
        try:
            name = "erw_thesis_run"
            if name in sys.modules:
                R = sys.modules[name]
            else:
                spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "warehouse", "thesis", "run.py"))
                R = importlib.util.module_from_spec(spec)
                sys.modules[name] = R
                spec.loader.exec_module(R)
            seen = []
            real = R.execute_market
            for boom in (KeyboardInterrupt, lambda: SystemExit("stopped by signal 15")):
                def stub(*a, **k):
                    raise boom()
                R.execute_market = stub
                try:
                    with tempfile.TemporaryDirectory() as d:
                        args = argparse.Namespace(max_usd=1.0, spent_file=None, landscape_from=None, landscape_only=False, state_dir=d, no_evidence=True)
                        R.one(None, "20261204T000000Z-000000", "Interconnection software", "", "United States", args, seen.append)
                finally:
                    R.execute_market = real
            self.assertEqual(sum(1 for line in seen if "FAILED" in line), 2)
            with self.assertRaises(SystemExit):
                R.stopped(signal.SIGTERM, None)
        finally:
            if old is None:
                os.environ.pop("ERW_LEDGER", None)
            else:
                os.environ["ERW_LEDGER"] = old


class ThesisDay(unittest.TestCase):
    def test_the_pages_day_counts_the_pages_runs_only(self):
        """Migration 042: a run stored by hand (run.py --store, inserted running, its two times one now()) does not use
        the page's six runs a day; on 4 December sixteen such runs had closed the page to reviewers."""
        m = src("warehouse", "supabase", "migrations", "042_thesis_day_counts_page_runs.sql")
        self.assertIn("where (requested_at at time zone 'utc')::date = today and started_at is distinct from requested_at;", m)
        self.assertIn("if n >= greatest(1, least(coalesce(p_per_day, 6), 24)) then", m)
        self.assertIn("perform public.erw_dispatch('thesis.yml'", m)
        run = src("warehouse", "thesis", "run.py")
        self.assertIn("insert into public.thesis_runs (run_id, niche, stage, geography, status, started_at) values (%s, %s, %s, %s, 'running', now())", run)
        self.assertNotIn(chr(0x2014), m)


class ThesisPage(unittest.TestCase):
    def test_a_reviewer_is_let_in_by_chain_800s_link_and_the_internal_view_as_before(self):
        access = src("site", "lib", "thesis", "access.ts")
        self.assertIn("return reviewerOf(jar.get(REVIEWER_COOKIE)?.value, process.env, new Date());", access)
        self.assertIn("export const RUN_CAP_DEFAULT = THESIS_RUNS_PER_TOKEN;", access)
        page = src("site", "app", "thesis", "page.tsx")
        self.assertIn("if (!viewer) notFound();", page)
        self.assertIn('{status === "done" && viewer.kind === "internal" ? <PitchbookPanel', page)   # no provider panel for a reviewer
        self.assertIn("{internal ? (", page)                                                          # the runs table is the internal view's
        route = src("site", "app", "api", "thesis", "run", "route.ts")
        self.assertLess(route.index("if (!sameOrigin(req)) return hidden();"), route.index("internalOk(req.cookies.get(COOKIE)?.value)"))
        self.assertLess(route.index('const rc = await reviewerCap(req, "thesis");'), route.index("submitBy(viewer.label"))

    def test_the_node_tests(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or the site's node_modules is not here")
        for f in ("test-thesis-progress.mjs", "test-thesis-niche.mjs", "test-ask-closed.mjs", "test-ask-publishers.mjs", "test-about-counts.mjs", "test-thesis-cells.mjs", "test-research-no-battery.mjs"):
            r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", f"scripts/{f}"], cwd=SITE, capture_output=True, text=True, timeout=180)
            self.assertEqual(r.returncode, 0, f + "\n" + r.stdout[-2000:] + r.stderr[-2000:])


class AskPage(unittest.TestCase):
    def test_ask_is_a_page_and_carries_the_grid_and_the_question_without_sending_it(self):
        page = src("site", "app", "ask", "page.tsx")
        self.assertNotIn("redirect(", page)
        self.assertIn("const g = asked && !held && asked.slug !== \"us48\" ? asked : null;", page)
        form = src("site", "app", "ask", "AskWarehouse.tsx")
        self.assertIn("const [q, setQ] = useState(initial);", form)
        self.assertEqual(form.count('fetch("/api/ask"'), 1)
        self.assertLess(form.index("async function send(e: React.FormEvent)"), form.index('fetch("/api/ask"'))   # only on Ask
        self.assertIn("onClick={() => { setQ(x); box.current?.focus(); }}", form)                                # a starter is placed, not sent

    def test_eight_starters_across_the_system_none_about_a_battery(self):
        s = src("site", "lib", "chat", "starters.ts")
        topics = re.findall(r'topic: "([^"]+)"', s)
        # session 14501 (6 December): the two an investor asks first lead the list; the generation mix and emissions made room
        self.assertEqual(topics, ["large loads", "time to power", "prices", "demand", "curtailment", "queues", "datacenters", "across grids"])
        for q in re.findall(r'question: "([^"]+)"', s):
            self.assertNotRegex(q.lower(), r"batter|storage")

    def test_every_answer_shows_its_tables_with_source_and_read_day(self):
        form = src("site", "app", "ask", "AskWarehouse.tsx")
        for words in ("data-ask-sources={citations.length}", "data-ask-read-day=", "data-ask-publishers=\"1\">{publishersRead(c.source_report"):
            self.assertIn(words, form)

    def test_window_twos_pages_keep_the_brand(self):
        """Session 12409, from chain 810's brand read (rows W1 to W6): nothing under 12 px on About, its figures
        right-aligned, its step labels ink and sentence case; the Thesis showcase titles at a size of the scale; Data's
        "model-extracted" marked by weight, not cardinal."""
        ba = src("site", "components", "about", "BeforeAfter.tsx")
        self.assertNotIn("text-[11px]", ba)
        # chain 800 (session 13050, look B, Samuel's choice of 5 December 2026): the tables are CostTables, which right-align
        # a column of figures in mono; window 2's test of a cell is asked of the whole column, so the pin follows it
        self.assertIn("numeric: allFigures(g.rows.map((r) => r[i]))", ba)
        about = src("site", "app", "about", "page.tsx")
        # session 13050 (look B): the steps are one numbered list in ink, the verb in weight, no longer five labelled columns.
        # Session 14000 (look B, the mockup "About"): the numbered verb in a column of its own, the line beside it
        self.assertIn('<span className="w-24 shrink-0 font-semibold">{s.n}. {s.title}</span><span>{s.line}</span>', about)
        self.assertNotIn("uppercase tracking-wide text-accent", about)
        self.assertIn("font-serif text-xl leading-snug text-ink\">{c.niche}", src("site", "app", "thesis", "page.tsx"))
        data = src("site", "app", "data", "page.tsx")
        self.assertNotIn('<strong className="font-normal text-accent">', data)

    def test_the_rows_a_figure_is_computed_from_are_read_live(self):
        """Part D (session 12408): Next's data cache serves a stale copy first; on 4 December an answer read 6 days of a
        table that held 7. Every read of a table's rows is made with LIVE (no cache); only source names and header lines
        keep HOURLY."""
        tools = src("site", "lib", "chat", "tools.ts")
        self.assertIn("const LIVE = 0;", tools)
        self.assertIn("}, LIVE, max).then(thingsKept);", tools)
        self.assertIn("    restCount(shape, base, LIVE),", tools)
        self.assertEqual(len(re.findall(r"\bHOURLY\b", tools)), 4)   # the import, the comment, sources, headers

    def test_a_reviewers_questions_are_capped_on_the_route(self):
        route = src("site", "app", "api", "ask", "route.ts")
        self.assertIn('const rc = await reviewerCap(req, "ask");', route)
        self.assertLess(route.index("site_ask_admit"), route.index('reviewerCap(req, "ask")'))
        self.assertLess(route.index('reviewerCap(req, "ask")'), route.index("const qid = questionId();"))

    def test_a_reviewers_question_reads_no_battery_or_storage_table(self):
        """Session 12410, window 3's hostile read A13: the route sets the closed rule for a reviewer's request only, and
        ask()'s own runTool wrapper refuses a closed table before any tool runs, Ask ERCOT's own tools included."""
        route = src("site", "app", "api", "ask", "route.ts")
        self.assertIn("reviewer = rc !== null;", route)
        # session 13519 (LB43): closed to every request that is not the internal view's, a reviewer's among them
        self.assertIn("if (reviewer || askReadsClosed(access, evaluation)) Object.assign(ledgerOpts, { closed: CLOSED_TO_REVIEWER });", route)
        self.assertLess(route.index("Object.assign(ledgerOpts"), route.index("const r = await ask("))
        ask = src("site", "lib", "chat", "ask.ts")
        refuse = ask.index("if (closed && closedCall(name")   # session 13519 (LB46): the table, or a battery variable, entity or filter
        self.assertLess(refuse, ask.index("profile?.ownTool?.(name, input) ?? runWarehouseTool(name, input, sc)"))
        self.assertIn("if (closed) hideClosed(name, got.out, closed);", ask)
        self.assertIn("export const CLOSED_TO_REVIEWER = /batter|storage|shoulder|merchant_revenue/i;", src("site", "lib", "chat", "tools.ts"))   # session 13519 (LB44)

    def test_the_ask_page_says_what_it_does(self):
        """Session 12410, hostile read A6, A9, A10, A11, A15 and A14."""
        page = src("site", "app", "ask", "page.tsx")
        for words in ("A question about ERCOT, CAISO and SPP prices, US demand and generation, or fuel spot prices",
                      "Every figure is checked against the results of the queries made for it.", "cover about the",
                      "and {perDay} a day."):   # session 14000: the day's count the server binds at (lib/start.ts askReviewDay)
            self.assertIn(words, page)
        self.assertNotIn("Every figure is shown beside the table it came from", page)
        self.assertNotIn("35 days", page)
        w = src("site", "app", "ask", "AskWarehouse.tsx")
        self.assertIn("up to two minutes", w)
        self.assertNotIn("uppercase tracking-wide", w)
        self.assertNotIn("point to /board", src("site", "lib", "chat", "spec.json"))
        # A5: the source cell names the publishers of the rows read, the codes in its title
        self.assertIn("publishersRead(c.source_report, what.map((r) => r.entity))", w)
        self.assertIn("title={c.source_report || undefined}", w)

    def test_a_span_of_days_is_read_on_local_days_and_a_month_is_named(self):
        """Session 12410, hostile read A1, A3, A4, A7, A12: rule 5 reads "the last N days" as complete local operating days,
        each grid in its own zone, the dates named; the starters that ask of a month name one whole in its table."""
        rules = src("warehouse", "chat", "ask.py")
        for words in ("mean complete local operating days before today", "When two ISOs are compared, read each on its own local days.",
                      "Name the first and last day in the answer"):
            self.assertIn(words, rules)
            self.assertIn(words, src("site", "lib", "chat", "spec.json"))
        st = src("site", "lib", "chat", "starters.ts")
        # session 14501: SPP's September question left the list; the two new starters name a closed report and a closed year
        for words in ("curtail in November 2026?", "hub average in October 2026", "as of its June 2026 status report?", "began operating in ERCOT in 2025"):
            self.assertIn(words, st)
        for words in ("What did power cost", "latest complete month", "curtail last month"):
            self.assertNotIn(words, st)

    def test_ask_links_a_short_note_and_the_build_records_are_closed_to_a_reviewer(self):
        """Session 12410, hostile read A2: /ask links docs/methods/ask_answers.md, which names no battery; the two build
        records of Ask are in NEVER, the short note is not."""
        self.assertIn('<Link href="/data/methods/ask_answers">Method note</Link>', src("site", "app", "ask", "page.tsx"))
        note = src("docs", "methods", "ask_answers.md")
        self.assertNotRegex(note.lower(), r"batter|storage|/board")
        self.assertNotIn(chr(0x2014), note)
        never = re.compile(re.search(r"export const NEVER = /(.*)/i;", src("site", "lib", "reviewer.ts")).group(1), re.I)
        for p in ("/data/methods/ask", "/data/methods/ask_ercot", "/data/methods/ask#the-rule", "/data/methods/ask?x=1", "/data/methods/ask_ercot#a"):
            self.assertIsNotNone(never.search(p), p)
        for p in ("/data/methods/ask_answers", "/data/methods/ask_answers#limits", "/ask", "/data/methods/ask_limits", "/data/methods/asking"):
            self.assertIsNone(never.search(p), p)

    def test_the_held_grids_method_notes_are_not_listed_on_data(self):
        """Session 12410, hostile read M1 and M2: /data lists a tool's notes only where a reviewer may open them
        (reviewerMay, so NEVER), and window 1's NEVER closes the held grids' notes and those printing their prices: one
        list, which cannot drift from what a reviewer may open (window 1's word of 4 December). The long list of every
        note is gone (M9)."""
        ds = src("site", "lib", "datasources.ts")
        self.assertNotIn("NOTE_HELD_GRID", ds)
        self.assertIn("  return !NOTE_NOT_LISTED.test(slug);", ds)
        self.assertIn(".map((t) => ({ ...t, methods: t.methods.filter(noteListed) }))", ds)
        self.assertIn(".map((t) => ({ ...t, methods: t.methods.filter((m) => reviewerMay(`/data/methods/${m}`)) }))", ds)
        page = src("site", "app", "data", "page.tsx")
        self.assertNotIn("Every method note", page)  # session 12410 (M9): the list of every note is gone; the notes by tool remain
        self.assertNotIn("NOTE_NOT_LISTED", page)

    def test_the_thesis_page_mends_what_a_stored_report_gets_wrong(self):
        """Session 12410, hostile read T1, T4, T8, T12, T14, T16: R2 and R3 off the showcase; the cards say where the five
        ran; an ERW table's chart names its publishers; one currency, one sentence; no empty Read column; nothing at 11 px."""
        show = src("site", "lib", "thesis", "showcase.ts")
        for run in ("20261204T100520Z-0b17c1", "20261204T103130Z-e22561"):
            self.assertNotIn(f'run_id: "{run}"', show)
        page = src("site", "app", "thesis", "page.tsx")
        self.assertIn("A run from this page draws its trends from EIA", page)
        rep = src("site", "components", "thesis", "Report.tsx")
        for words in ("erwSourceLine(str(s.source_line))", "cell={oneAmount(x?.amount)}", "sameAs(p?.value, ps.slice(0, i).map((q) => q?.value))",
                      "{read ? <th className={TH}>Read</th> : null}"):
            self.assertIn(words, rep)
        self.assertNotIn("text-[11px]", rep)
        self.assertIn("table_publishers: tablePublishers(),", src("site", "scripts", "build-content.mjs"))

    def test_data_counts_its_tables_as_about_does_and_calls_no_held_table_public(self):
        """Session 12410, hostile read M3 and S1: /data's count is About's (lib/about.ts open), held tables counted apart."""
        page = src("site", "app", "data", "page.tsx")
        self.assertIn('import { open } from "@/lib/about";', page)
        self.assertIn("with public rows, {count(cat.data.length - open(cat.data).length)} held whole for a license", page)  # 13508 (FD12)
        self.assertNotIn("public tables</>", page)
        self.assertNotIn("Every public table, the publisher", page)

    def test_a_card_that_tested_nothing_prints_no_rounds_count(self):
        """Session 12410, hostile read L11: "26 claims were tested and 14 passed" only on a card that ran a test of its own."""
        card = src("site", "components", "analysis", "FindingCard.tsx")
        self.assertIn("  const tested = nw.length > 0 || qs.length > 0;", card)
        self.assertIn("      {!tested ? null : rd?.not_held ? (", card)

    def test_research_promises_no_file_a_card_does_not_have(self):
        """Session 12410, hostile read S11: 14 cards have data, 12 a Python file, 11 a do-file; no sentence says every card has all three."""
        for words in (src("site", "lib", "pages.ts"), src("site", "app", "research", "page.tsx")):
            self.assertNotIn("its Stata do-file and its Python file", words)
        self.assertIn("each with its data and, where the card has them, its Python and Stata files.", src("site", "lib", "pages.ts"))

    def test_start_counts_as_about_and_data_do(self):
        """Session 12410, hostile read S1 (window 1's request): /start reads lib/about.ts counts, its own copies gone."""
        page, lib = src("site", "app", "start", "page.tsx"), src("site", "lib", "start.ts")
        self.assertIn("counts(cat.data, DOCS.sources)", page)
        self.assertNotIn("publisherCount", page + lib)
        self.assertIn("Tables with public rows", page)
        self.assertIn("Outside publishers whose own reports the counted tables are read from", page)  # S4
        self.assertIn("Tables on the site's live catalogue with rows their publishers allow to be shown", page)  # S5
        self.assertIn('"The latest time a table on the site was loaded."', page)  # S15
        self.assertNotIn("prices refresh every 15 minutes", page)

    def test_the_builder_writes_the_next_runs_right(self):
        """Session 12410, hostile read T2, T3, T4, T11, T12, T14, in warehouse/thesis (no model, no request)."""
        import importlib.util
        spec = importlib.util.spec_from_file_location("thesis_run_12410", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
        R = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(R)
        self.assertEqual(R.amount_words("66 million USD", "USD"), "66 million USD")
        self.assertEqual(R.amount_words("12.5 million", "USD"), "12.5 million USD")
        self.assertEqual(R.amount_words("not disclosed", "USD"), "")
        self.assertEqual(R.series_line({"source": "ERW", "url": "erw:interconnection_durations_summary", "retrieved": "2026-12-04"}),
                         "Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 4 December 2026.")
        build = src("warehouse", "thesis", "build.py")
        # chain 845: the events stage may give the search a list of allowed hosts in place of the blocked list (the tool
        # takes one or the other); with none given the blocked list is sent as before, and no blocked host is allowed
        self.assertIn('{"blocked_domains": SEARCH_BLOCKED})}]', build)
        self.assertIn('allowed = [d for d in (domains or []) if not blocked_host("https://" + d + "/")]', build)
        self.assertIn("SEARCH_BLOCKED = list(LICENSED_HOSTS) + list(REPORT_MILLS)", build)
        self.assertIn('if bad and pool and "fact" in where and', build)
        self.assertIn('part = part[part["x_projected"].astype(str).str.lower() != "projected"]', src("warehouse", "thesis", "series.py"))

    def test_a_listed_company_has_no_series_round(self):
        """Session 12410, hostile read T1: R3 wrote a Series C for SolarEdge, which its own Incumbents tab gives as public.
        A venture round for a company the report's incumbents (a ticker, or a kind that says public) or the SEC's list of
        tickers give as listed is dropped and logged; a private company's Series A stays, and so does a listed company's loan."""
        import importlib.util
        spec = importlib.util.spec_from_file_location("thesis_run_12410_t1", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
        R = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(R)
        players = [{"name": "SunEdge Technologies, Inc.", "kind": "public", "ticker": "SUNE"},
                   {"name": "Panel Watch", "kind": "private", "ticker": "not disclosed"},
                   {"name": "Grid Listed Co", "kind": "publicly listed company", "ticker": "not disclosed"}]
        rounds = [{"company": "SunEdge", "kind": "Series C", "amount": "150 million", "currency": "USD", "sources": ["S1"]},
                  {"company": "Panel Watch", "kind": "Series A", "amount": "12 million", "currency": "USD", "sources": ["S2"]},
                  {"company": "Grid Listed", "kind": "Seed", "amount": "2 million", "currency": "USD", "sources": ["S3"]},
                  {"company": "SunEdge", "kind": "federal loan", "amount": "40 million", "currency": "USD", "sources": ["S4"]},
                  {"company": "Fermi", "kind": "Series B", "amount": "90 million", "currency": "USD", "sources": ["S5"]}]
        logs = []
        kept = R.tb.listed_rounds(rounds, players, logs.append, sec={"fermi": "FRMI on Nasdaq, SEC list of tickers 20261203"})
        self.assertEqual([(x["company"], x["kind"]) for x in kept], [("Panel Watch", "Series A"), ("SunEdge", "federal loan")])
        self.assertEqual(len(logs), 3)
        self.assertIn("SunEdge: a Series C round for a listed company (ticker SUNE in the report's Incumbents); dropped", logs[0])
        self.assertIn("FRMI on Nasdaq", logs[2])
        self.assertIn("Capital: a company listed on an exchange has no Seed, Series or other venture round",
                      src("warehouse", "thesis", "build.py"))
        self.assertEqual(src("warehouse", "thesis", "run.py").count("tb.listed_rounds(cap[\"rounds\"], "), 2)

    def _run_t5(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("thesis_run_12410_t5", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
        R = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(R)
        return R

    def test_an_incumbents_ticker_and_status_come_from_the_sec_list(self):
        """Session 12410, hostile read T5: a listed company's ticker and status from the SEC's list of tickers, matched on
        the name less its corporate suffixes; a ticker the list holds for another company, or for none, is blanked; a
        machine without the list changes nothing."""
        R = self._run_t5()
        sec = {"ge vernova": "GEV on NYSE, SEC list of tickers 20261203", "tigo energy": "TYGO on Nasdaq, SEC list of tickers 20261203"}
        tickers = {"GEV": "GE Vernova Inc.", "HY": "HYSTER-YALE, INC.", "META": "Meta Platforms, Inc.", "TYGO": "TIGO ENERGY, INC.", "GE": "GENERAL ELECTRIC CO"}
        players = [{"name": "GE Vernova", "kind": "Services provider", "ticker": "not applicable"},
                   {"name": "Hitachi", "kind": "Grid-control software provider", "ticker": "HY"},
                   {"name": "GE", "kind": "Grid-control software provider", "ticker": "GE"},
                   {"name": "Tigo Energy, Inc.", "kind": "private", "ticker": "not disclosed"},
                   {"name": "Meta", "kind": "Technology company", "ticker": "META"},
                   {"name": "Schneider Electric", "kind": "OEM", "ticker": "SCHN"},
                   {"name": "Panel Watch", "kind": "private", "ticker": "not disclosed"}]
        logs = []
        got = R.tb.incumbents_checked(players, logs.append, sec=sec, tickers=tickers)
        self.assertEqual([(p["ticker"], p["kind"]) for p in got],
                         [("GEV", "Services provider"), ("", "Grid-control software provider"), ("", "Grid-control software provider"),
                          ("TYGO", "listed on Nasdaq"), ("META", "Technology company"), ("", "OEM"), ("not disclosed", "private")])
        self.assertEqual(len(logs), 6)
        self.assertIn("incumbent Hitachi: ticker 'HY' is held by HYSTER-YALE, INC. in the SEC list of tickers; blanked", logs[1])
        self.assertIn("incumbent Schneider Electric: ticker 'SCHN' is in no SEC list of tickers; blanked", logs[5])
        self.assertEqual(players[0]["ticker"], "not applicable")      # the rows as written are not changed in place
        logs = []
        self.assertEqual(R.tb.incumbents_checked(players[:2], logs.append, sec={}, tickers={}), players[:2])
        self.assertEqual(len(logs), 1)
        run = src("warehouse", "thesis", "run.py")
        self.assertIn('players=tb.incumbents_checked(m2["incumbents"]["players"], log)', run)

    def test_a_capital_amount_is_kept_only_beside_its_currency_in_a_source(self):
        """Session 12410, hostile read T13: R1's "4 billion USD" rested on a source that says "combined 4 GW"."""
        R = self._run_t5()

        class Src:
            def texts_of(self, ids):
                t = {"S1": ["Meta's nuclear partnerships total a combined 4 GW"], "S2": ["The company raised $150 million in a Series C."],
                     "S3": ["a conditional commitment of USD 4.2 billion"], "S4": ["a loan of 1,200 million dollars"], "S5": ["up to $6,300,000 for well design"]}
                return [x for i in ids for x in t.get(i, [])]
        logs = []
        self.assertEqual(R.tb.amount_in_currency(Src(), {"company": "Meta", "amount": "estimate: 4 billion", "currency": "USD", "sources": ["S1"]}, logs.append),
                         "not disclosed")
        self.assertIn("capital Meta: 4 of 'estimate: 4 billion' is not written beside USD in a cited passage; written as not disclosed", logs[0])
        for amount, ids in (("150 million", ["S2"]), ("4.2 billion USD", ["S3"]), ("1,200 million", ["S4"]), ("not disclosed", ["S1"])):
            self.assertEqual(R.tb.amount_in_currency(Src(), {"company": "X", "amount": amount, "currency": "USD", "sources": ids}, logs.append), amount)
        self.assertEqual(len(logs), 1)
        self.assertEqual(R.tb.amount_in_currency(Src(), {"company": "X", "amount": "4.2 billion", "currency": "USD", "sources": ["S1"]}, logs.append), "not disclosed")
        # chain 975 (geothermal try 3): the sum the page writes out whole
        self.assertEqual(R.tb.amount_in_currency(Src(), {"company": "X", "amount": "6.3 million", "currency": "USD", "sources": ["S5"]}, logs.append), "6.3 million")
        self.assertEqual(R.tb.amount_in_currency(Src(), {"company": "X", "amount": "6.3 billion", "currency": "USD", "sources": ["S5"]}, logs.append), "not disclosed")
        self.assertEqual(src("warehouse", "thesis", "run.py").count('x["amount"] = tb.amount_in_currency(r, x, log)'), 2)

    def test_one_measure_is_drawn_once(self):
        """Session 12410, hostile read T10: R2 drew Berkeley Lab's median time to operation as years and as months."""
        R = self._run_t5()
        q = "erw:interconnection_queue_summary|queue:us:all|on_median_years_to_operation"
        d = "erw:interconnection_durations_summary|lbnl_durations:us|median_months"
        s = "erw:interconnection_queue_summary|queue:us:solar|on_median_years_to_operation"
        by_id = {q: {"id": q, "source": "ERW", "table": "interconnection_queue_summary", "entity": "queue:us:all", "variable": "on_median_years_to_operation"},
                 d: {"id": d, "source": "ERW", "table": "interconnection_durations_summary", "entity": "lbnl_durations:us", "variable": "median_months"},
                 s: {"id": s, "source": "ERW", "table": "interconnection_queue_summary", "entity": "queue:us:solar", "variable": "on_median_years_to_operation"},
                 "eia:generation:NUC": {"id": "eia:generation:NUC", "source": "EIA"}}
        picks = {1: {"id": q}, 2: {"id": d}, 3: {"id": s}, 4: {"id": "eia:generation:NUC"}, 5: {"id": "eia:generation:NUC"}}
        logs = []
        self.assertEqual(sorted(R.sr.one_chart_a_measure(picks, by_id, logs.append)), [1, 3, 4])
        self.assertEqual(len(logs), 2)
        self.assertIn(f"trend 2: {d} measures what trend 1's chart ({q}) measures; the trend is not drawn", logs[0])
        self.assertIn("picks = sr.one_chart_a_measure(picks, by_id, log)", src("warehouse", "thesis", "run.py"))

    def test_a_thin_year_is_no_first_or_last_value(self):
        """Session 12410, hostile read T9: "26.9 months in 1999" was one project."""
        import tempfile
        R = self._run_t5()
        pts = [["1999-01-01", 26.9], ["2000-01-01", 13.4], ["2001-01-01", 20.0], ["2002-01-01", 30.0], ["2003-01-01", 40.0]]
        counts = {"1999-01-01": 1, "2000-01-01": 12, "2001-01-01": 3, "2002-01-01": 38, "2003-01-01": 4}
        logs = []
        self.assertEqual([p[0][:4] for p in R.sr.thin_ends(pts, counts, logs.append, "x")], ["2000", "2001", "2002"])
        self.assertIn("2 year(s) counting fewer than 5 projects or requests not used as a first or last value (1999: 1, 2003: 4)", logs[0])
        with tempfile.TemporaryDirectory() as tmp:      # the pull reads the counts beside the values (a made-up table)
            rows = ["entity,variable,ts_utc,value,unit"]
            for (p, v), n in zip(pts, (1, 12, 3, 38, 4)):
                rows += [f"lbnl_durations:us,median_months,{p}T00:00:00Z,{v},month", f"lbnl_durations:us,projects,{p}T00:00:00Z,{n},count"]
            with open(os.path.join(tmp, "interconnection_durations_summary.csv"), "w", encoding="utf-8") as f:
                f.write("# test table, made up\n" + "\n".join(rows) + "\n")
            e = {"id": "erw:interconnection_durations_summary|lbnl_durations:us|median_months", "source": "ERW", "table": "interconnection_durations_summary",
                 "entity": "lbnl_durations:us", "variable": "median_months", "unit": "month", "freq": "P1Y", "title": "median months"}
            got = R.sr.pull(e, R.sr.Count(None), tmp, logs.append)
            self.assertEqual([p[0][:4] for p in got["points"]], ["2000", "2001", "2002"])

    def test_a_figure_stated_as_the_series_value_is_the_series_value(self):
        """Session 12410, hostile read T6, T7, T15: "The 2025 median build took 61 months" over a chart of 65.3."""
        R = self._run_t5()
        months = {"unit": "month", "points": [["2024-01-01", 60.1], ["2025-01-01", 65.3]]}
        logs = []
        self.assertEqual(R.series_checked("The 2025 median build took 61 months", months, logs.append, "trend 2 title"),
                         "The 2025 median build took 65 months")
        self.assertIn("trend 2 title: 61 for 2025 is not the series' value there (65.3 month); written 65", logs[0])
        ok = "The median was 65 months in 2025, up from 60.1 months in 2024, and 48 months in ERCOT."
        self.assertEqual(R.series_checked(ok, months, logs.append, "f"), ok)
        self.assertEqual(R.series_checked("Projects that began operating in 2025 waited 70.2 months.", months, logs.append, "f"),
                         "Projects that began operating in 2025 waited 65.3 months.")
        mw = {"unit": "MW", "points": [["2007-01-01", 101786.0], ["2026-01-01", 100101.0]]}
        self.assertEqual(R.series_checked("Capacity stood at 100,000 MW in 2026, down from 101,786 MW in 2007.", mw, logs.append, "f"),
                         "Capacity stood at 100,101 MW in 2026, down from 101,786 MW in 2007.")
        mwh = {"unit": "MWh", "points": [["2025-11-01", 60000000.0], ["2025-12-01", 64719687.0]]}
        cf = "Generation was 64,719,687 MWh in December 2025, and the fleet averaged a 91.2% capacity factor in 2025."
        self.assertEqual(R.series_checked(cf, mwh, logs.append, "f"), cf)      # a figure in another unit is not read here
        self.assertEqual(R.series_checked("Generation was 61,000,000 MWh in November 2025.", mwh, logs.append, "f"), "Generation was 60,000,000 MWh in November 2025.")
        self.assertEqual(len(logs), 4)
        run = src("warehouse", "thesis", "run.py")
        self.assertIn('facts = {**facts, n: series_checked(facts[n], s, log, f"trend {n} fact")}', run)
        self.assertIn('item["title"] = series_checked(item["title"], s, log, f"trend {n} title")', run)

    def test_about_names_only_tools_a_reviewer_may_open(self):
        about = src("site", "lib", "about.ts")
        self.assertIn(".filter((p) => !SITE_PAGES.has(p.href) && reviewerMay(p.href) && !NEVER.test(p.label))", about)
        # a table held whole (news_index) is neither counted nor named; one held for some grids only still is
        self.assertIn("if (!licenseNeeded(r.table_name, now) || licenseByRow(r.table_name)) return true;", about)
        # session 12410, S2: a table held by grid whose every grid is held is not counted
        self.assertIn("return grids.length === 0 || grids.some((g) => !held.has(g));", about)
        # S4: outside publishers of the counted tables, once each; S13: the menu's name
        self.assertIn('const notOutside = new Set(["erw", "research", ...licenseHeldGrids()]);', about)
        self.assertIn("label: p.menu ?? p.label", about)
        self.assertIn("const names = new Set(open(cat).map((r) => r.table_name).filter((n) => !NEVER.test(n)));", about)
        page = src("site", "app", "about", "page.tsx")
        for words in ("Samuel Enrique Camacho, with Ben Domingue and Khalid Osman.", 'id="glossary"', 'id="digest"', "/data/methods/periodicals"):
            self.assertIn(words, page)
        code = " ".join(l for l in page.splitlines() if not l.lstrip().startswith("//"))
        self.assertNotRegex(code, r"(?i)batter")

    def test_no_em_dash_in_the_files_of_this_chain(self):
        for parts in (("site", "app", "ask", "page.tsx"), ("site", "app", "ask", "AskWarehouse.tsx"), ("site", "lib", "chat", "starters.ts"),
                      ("site", "lib", "thesis", "access.ts"), ("site", "lib", "thesis", "progress.ts"), ("site", "lib", "thesis", "showcase.ts"),
                      ("site", "scripts", "test-thesis-progress.mjs")):
            self.assertNotIn(chr(0x2014), src(*parts), parts)


class ResearchNoBatteryForAReviewer(unittest.TestCase):
    """Session 12410, window 3's hostile read R1 and L1: on /research a reviewer saw battery cards, and the Ask form offered
    battery tables, because the page left them out only in the browser, if at all. Samuel's order: no battery card, table
    or menu item on /research for a reviewer, filtered on the server. The page reads on the server whether the reader is
    the internal view, and for any other reader leaves out every card, catalogue entry, table, template, week and Digest
    chart whose names NEVER matches, before anything is drawn. A week's page answers not found for a battery week and
    draws the model-and-cost note for the internal view only."""

    def test_the_filter_is_on_the_server(self):
        hide = src("site", "lib", "researchhide.ts")
        self.assertIn('import { NEVER } from "@/lib/reviewer";', hide)
        self.assertNotIn('"use client"', hide)
        self.assertIn("return { ...c, note_by: \"\", also_moved:", hide)
        viewer = src("site", "lib", "researchviewer.ts")
        self.assertIn('import "server-only";', viewer)
        self.assertIn("return cookieOpens((await cookies()).get(COOKIE)?.value, process.env.INTERNAL_COSTS_TOKEN);", viewer)

    def test_research_leaves_battery_out_for_a_reader_who_is_not_the_internal_view(self):
        page = src("site", "app", "research", "page.tsx")
        self.assertIn("const inside = await internalView();", page)
        self.assertLess(page.index("const inside = await internalView();"), page.index("return ("))
        for line in ("if (!inside) tables = tables.filter(tableShown);",
                     "const a = inside ? DOCS.analysis : analysisForReader(DOCS.analysis);",
                     "const all = loadCards().filter((c) => inside || cardShown(c));",
                     "const catalogue = loadCatalogue().filter((e) => inside || cardShown(e));",
                     "const days = digestChartDays().filter((d) => inside || digestShown(charts[d]));",
                     "(inside || cardShown(chosen.card) ?"):
            self.assertIn(line, page)
        # the pinned lines of sessions 238 and 315 stay
        self.assertIn("const week = newestChartWeek();", page)
        self.assertIn("<ChartOfWeekView c={ruleChart} />", page)

    def test_a_week_page_hides_a_battery_week_and_the_note(self):
        week = src("site", "app", "research", "[week]", "page.tsx")
        self.assertIn("if (!held || (!inside && !weekShown(held))) notFound();", week)
        self.assertIn("const c = inside ? held : weekForReader(held);", week)
        view = src("site", "app", "research", "view.tsx")
        self.assertIn("{c.note_by ? <>Note: {c.note_by}.</> : null}", view)
        self.assertNotIn("Picked by rule: {c.rule}. Note: {c.note_by}.", view)

    def test_no_em_dash_in_the_research_files(self):
        for parts in (("site", "lib", "researchhide.ts"), ("site", "lib", "researchviewer.ts"), ("site", "app", "research", "page.tsx"),
                      ("site", "app", "research", "view.tsx"), ("site", "app", "research", "[week]", "page.tsx"),
                      ("site", "scripts", "test-research-no-battery.mjs")):
            self.assertNotIn(chr(0x2014), src(*parts), parts)


if __name__ == "__main__":
    unittest.main()
