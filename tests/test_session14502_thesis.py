"""Session 14502 (chain 805, lab-desktop window 2, 6 December 2026): the site's side of Thesis Builder (/thesis) after the
owner's rulings of that day.

- B1: Run is off for a reviewer. The form is drawn with its button disabled and one plain line; the route that queues a
  run answers a reviewer's POST with 403 and the same words before anything is read, counted or queued. The internal
  view's box is as it was.
- The page explains itself without a run: the finished reports first, each card with one finding read from its stored
  run (never typed), then the steps of a run, open, then the table of the tabs. The line about a run from the page
  drawing EIA series only is the internal view's alone.
- The "Try" examples are the niches of the finished reports the reader is shown, taken from that list in code.
- A report's new optional fields are drawn (a company's status and latest round, the last twelve months, the open
  questions); a report written before draws as it did. The tab "Incumbents" is labeled "Companies"; its id stays.

The node tests draw the components and call the route with stand-ins: no request leaves the machine. They are run here
when the site's node_modules are there. Nothing here writes a file.
"""
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
LONG = (chr(0x2014), chr(0x2013))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class RunIsOffForAReviewer(unittest.TestCase):
    def test_the_route_refuses_first(self):
        route = src("site", "app", "api", "thesis", "run", "route.ts")
        off = 'if (viewer.kind === "reviewer" && REVIEWER_RUNS_OFF) return json({ ok: false, reason: runsOffWords(showcaseFor(true).length) }, 403);'
        self.assertIn(off, route)
        at = route.index(off)
        self.assertLess(route.index("if (!viewer) return hidden();"), at)
        for later in ("await req.text()", "await judge(niche, gateModel())", 'const rc = await reviewerCap(req, "thesis");', "await submitBy(", "await submitRun("):
            self.assertLess(at, route.index(later), later)

    def test_the_words_are_one_function_s(self):
        words = src("site", "lib", "thesis", "runwords.ts")
        self.assertIn("export const REVIEWER_RUNS_OFF = true as boolean;", words)
        self.assertIn('const off = "Live runs are off for this preview: each run calls a paid model.";', words)
        self.assertIsNone(re.search(r"^import ", words, re.M))   # the Run box is drawn in the browser
        # /start's line still compiles: the functions it reads are where they were
        for name in ("export function thesisRuns(", "export function runBoxLine(", "export function runBoxValue("):
            self.assertIn(name, words)
        form = src("site", "components", "thesis", "RunForm.tsx")
        self.assertIn("const off = !!reviewer && REVIEWER_RUNS_OFF;", form)
        self.assertIn("if (busy || closed) return;", form)
        self.assertIn("{runsOffWords(reviewer.reports)}", form)
        self.assertNotIn('label="Runs from this link"', form)

    def test_the_page_promises_a_reviewer_no_run(self):
        page = src("site", "app", "thesis", "page.tsx")
        for gone in ("usedBy", "runCap", "THESIS_RUNS_PER_TOKEN", "HeadlineFigure", "SHOWCASE"):
            self.assertNotIn(gone, page, gone)
        # "EIA series only", of a run from the page, is the internal view's alone
        self.assertIn("{internal && showcase.length ? <Machine /> : null}", page)
        self.assertIn('{internal ? "Run a report" : "Reports"}', page)
        # the sentence that names Run is the internal view's branch of the lead
        lead = page.split("function Lead(", 1)[1].split("\nfunction ", 1)[0]
        self.assertLess(lead.index("{reviewer"), lead.index("press Run"))
        self.assertIn(": <>Name one product for one customer and press Run.", lead)


class OnlyTheListedReports(unittest.TestCase):
    def test_a_reviewer_opens_no_other_run_while_run_is_off(self):
        page = src("site", "app", "thesis", "page.tsx")
        self.assertIn("if (REVIEWER_RUNS_OFF || !reviewerMayRead(viewer, run, false, by)) run = null;", page)
        route = src("site", "app", "api", "thesis", "run", "route.ts")
        self.assertIn('if (REVIEWER_RUNS_OFF || !reviewerMayRead(viewer, run, false, by)) return json({ status: null, note: "" }, 404);', route)

    def test_the_results_come_first_on_a_reviewer_s_phone(self):
        page = src("site", "app", "thesis", "page.tsx")
        self.assertIn("<InputsAndResults inputs={ask} resultsFirst={!internal}>", page)
        part = src("site", "components", "look", "InputPanel.tsx")
        self.assertIn('<div className={resultsFirst ? "order-2 lg:order-none" : undefined}>{inputs}</div>', part)
        # under 640 px the table of the tabs is a list: its third column no longer leaves the box
        self.assertIn('<div className="hidden sm:block">', page)
        self.assertIn('<ol className="m-0 list-none border-t border-ink p-0 sm:hidden" data-thesis-holds-list={STAGES.length}>', page)


class ThePageExplainsItself(unittest.TestCase):
    def test_reports_first_then_the_steps_then_the_tabs(self):
        page = src("site", "app", "thesis", "page.tsx")
        order = ["<Lead reviewer={!internal} reports={showcase.length} />", "<Cards selected={choice.run} list={showcase} facts={facts} reviewer={!internal} />",
                 "{choice.run ? null : <Steps />}", "{choice.run ? null : <Holds />}", "<Closing stepsAbove={!choice.run} />"]
        at = [page.index(x) for x in order]
        self.assertEqual(at, sorted(at))

    def test_a_card_s_finding_is_read_from_the_stored_run(self):
        page = src("site", "app", "thesis", "page.tsx")
        self.assertIn("getRun(s.run_id).then(", page)
        self.assertIn("cardFacts(got.report)", page)
        self.assertIn('{read?.finding ? <span className="mt-1.5 block max-w-[68ch] text-sm leading-normal text-ink" data-thesis-finding="1">{read.finding}</span> : null}', page)
        # a run that cannot be read leaves its card without the line
        self.assertIn("return [s.run_id, null];", page)
        view = src("site", "lib", "thesis", "view.ts")
        self.assertIn("export function cardFacts(report: unknown): CardFacts | null {", view)
        self.assertIn("const fact: unknown = trends[0]?.fact;", view)
        # nothing of a report is typed into the list of finished reports
        showcase = src("site", "lib", "thesis", "showcase.ts")
        self.assertNotIn("finding", showcase.split("export const SHOWCASE", 1)[1].split("];", 1)[0])

    def test_the_steps_are_the_runner_s_order(self):
        progress = src("site", "lib", "thesis", "progress.ts")
        ids = re.findall(r'\{ id: "([a-z]+)", label: "[^"]+", line: "[^"]+" \},', progress.split("export const RUN_STEPS = [", 1)[1].split("] as const;", 1)[0])
        self.assertEqual(ids, ["niche", "research", "scope", "money", "series", "policy", "check", "open"])
        # the runner's own stages, in its order (warehouse/thesis/run.py)
        run = src("warehouse", "thesis", "run.py")
        stages = re.search(r"MARKET_STAGES = \(([^)]*)\)", run)
        self.assertIsNotNone(stages)
        names = re.findall(r'"([^"]+)"', stages.group(1))
        want = [n for n in ("market research", "market structure", "market structure rest", "series pick", "market write", "policy pick") if n in names]
        self.assertEqual([n for n in names if n in want], want)
        for n in names:
            self.assertIn(f'"{n}": {{ at: ', progress, f"the strip does not know the runner's stage {n}")


class TheExamples(unittest.TestCase):
    def test_they_are_the_showcase_s_niches(self):
        niche = src("site", "lib", "thesis", "niche.ts")
        self.assertIn("export const nicheExamples = (reviewer: boolean): string[] => [...new Set(showcaseFor(reviewer).map((s) => s.niche))];", niche)
        self.assertNotIn("export const NICHE_EXAMPLES", niche)
        form = src("site", "components", "thesis", "RunForm.tsx")
        self.assertIn("const examples = nicheExamples(!!reviewer);", form)


class TheReport(unittest.TestCase):
    def test_the_tab_is_labeled_companies_and_keeps_its_id(self):
        view = src("site", "lib", "thesis", "view.ts")
        self.assertIn('{ id: "incumbents", label: "Companies" }', view)
        progress = src("site", "lib", "thesis", "progress.ts")
        for line in ('{ id: "incumbents", label: "Companies", line: "The companies the sources name: public or private, their role, the latest round a source gives.", reads: "" }',
                     'line: "What could go wrong for the market, and the open questions."',
                     'line: "Still in pilots or deploying at scale, and what changed in the last twelve months."',
                     'line: "Up to five trends, each with a number and a chart of a published series.", reads: "ERW tables and EIA data"',
                     'reads: "The ERW\'s policy monitor"'):
            self.assertIn(line, progress)

    def test_the_new_fields_are_optional(self):
        types = src("site", "lib", "thesis", "types.ts")
        for field in ("status?: string;", "round?: Cell | null;", "changed?: Changed[] | null", "open_questions?: OpenQuestion[] | null"):
            self.assertIn(field, types)
        report = src("site", "components", "thesis", "Report.tsx")
        self.assertIn('const withStatus = ps.some((p) => typeof p?.status === "string");', report)
        for head in ("<H2>Open questions</H2>", "<H2>The last twelve months</H2>"):
            self.assertIn(head, report)

    def test_the_words_of_the_site(self):
        pages = src("site", "lib", "pages.ts")
        self.assertIn("up to five trends each drawn with a real series, capital, the companies its sources name, risks, policy and timing", pages)
        note = src("docs", "methods", "thesis.md")
        self.assertIn("**The page since 6 December 2026 (session 14502).**", note)
        self.assertIn("| Trends | Up to five trends, each charted from a published series.", note)
        self.assertIn("| Companies (labeled Incumbents until 6 December 2026", note)

    def test_no_long_dash(self):
        for parts in (("site", "app", "thesis", "page.tsx"), ("site", "components", "thesis", "Report.tsx"), ("site", "components", "thesis", "RunForm.tsx"),
                      ("site", "components", "thesis", "HowItWorks.tsx"), ("site", "lib", "thesis", "runwords.ts"), ("site", "lib", "thesis", "progress.ts"),
                      ("site", "lib", "thesis", "niche.ts"), ("site", "lib", "thesis", "view.ts"), ("site", "lib", "thesis", "types.ts"),
                      ("site", "app", "api", "thesis", "run", "route.ts"), ("site", "scripts", "test-thesis-report-render.mjs"),
                      ("site", "scripts", "test-thesis-reviewer-off.mjs"), ("site", "scripts", "thesis-stub.mjs"), ("docs", "methods", "thesis.md")):
            text = src(*parts)
            for ch in LONG:
                self.assertNotIn(ch, text, "/".join(parts))


class NodeTests(unittest.TestCase):
    def run_node(self, register, name, last):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or the site's node_modules is not here")
        r = subprocess.run([node, "--no-warnings", "--import", f"./scripts/{register}", f"scripts/{name}"], cwd=SITE, capture_output=True, text=True, timeout=240)
        self.assertEqual(r.returncode, 0, name + "\n" + r.stdout[-2500:] + r.stderr[-2500:])
        self.assertRegex(r.stdout.strip().splitlines()[-1], last)

    def test_a_reviewer_s_post_is_refused_and_nothing_is_queued(self):
        self.run_node("alias-register.mjs", "test-thesis-reviewer-off.mjs", r"^8 tests pass$")

    def test_an_old_report_and_a_new_one_both_draw(self):
        self.run_node("tsx-register.mjs", "test-thesis-report-render.mjs", r"^(\d+) of \1 checks pass$")

    def test_the_tests_mended_this_session(self):
        for name, last in (("test-thesis-niche.mjs", r"^17 tests pass$"), ("test-thesis-progress.mjs", r"^14 tests pass$"), ("test-thesis-pitchbook.mjs", r"^15 tests pass$")):
            self.run_node("alias-register.mjs", name, last)


if __name__ == "__main__":
    unittest.main()
