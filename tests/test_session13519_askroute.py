"""Session 13519 (chain 805, the long run of 5 December 2026): the laptop's audit rows LB43 to LB46 and LB48 on Ask's and
Thesis Builder's routes. LB43: POST /api/ask answers 404 while /ask is in review to a request that is not the internal
view's, a live reviewer's or an evaluation's, and closes its battery, storage, shoulder and seller tables to every request
but the internal view's (lib/askgate.ts). LB44: the seller's table is closed, and a closed question's guide offers no
closed table (lib/chat/tools.ts closedGuide). LB45: a closed question's page_figures reads no battery row of the price
board. LB46: a call's variable, entity and filter values are tested too, and a result loses its battery rows. LB48: a
battery niche typed in other words is not shown to a reviewer. LB47 (EIA's figures for a held grid) is Samuel's.
The node tests (site/scripts/test-ask-closed.mjs and test-thesis-niche.mjs) run the rules themselves."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class AskRoute(unittest.TestCase):
    def test_lb43_the_route_is_shut_before_any_work_and_closed_to_all_but_the_internal_view(self):
        route = src("site", "app", "api", "ask", "route.ts")
        self.assertIn('import { askAccess, askClosed, askReadsClosed } from "@/lib/askgate";', route)
        shut = route.index("const shut = askClosed(access, evaluationEarly);")
        self.assertLess(route.index("if (!sameOrigin(req))"), shut)
        self.assertLess(shut, route.index("if (scripted(req))"))
        self.assertLess(shut, route.index("const raw = await req.text();"))
        self.assertIn("if (reviewer || askReadsClosed(access, evaluation)) Object.assign(ledgerOpts, { closed: CLOSED_TO_REVIEWER });", route)
        gate = src("site", "lib", "askgate.ts")
        self.assertIn('import "server-only";', gate)
        self.assertIn('export const ASK_PAGE = "/ask";', gate)
        self.assertIn('if (statusOf(ASK_PAGE) === "live" || access.internal || access.reviewer || evaluation) return null;', gate)
        self.assertIn("status: 404", gate)
        self.assertIn("if (access.internal) return false;\n  if (evaluation) return access.reviewer;\n  return true;", gate)

    def test_lb43_no_live_page_asks_the_route(self):
        rel = src("site", "lib", "release.ts")
        self.assertNotRegex(rel, r'"/ask"\s*:\s*"live"')
        for d in ("site/app/demos", "site/components/demos"):
            base = os.path.join(ROOT, *d.split("/"))
            for dirpath, _, files in os.walk(base):
                for f in files:
                    with open(os.path.join(dirpath, f), encoding="utf-8", errors="replace") as fh:
                        self.assertNotIn("/api/ask", fh.read(), os.path.join(dirpath, f))

    def test_lb44_the_sellers_table_is_closed_and_the_guide_is_cut_per_request(self):
        tools = src("site", "lib", "chat", "tools.ts")
        self.assertIn("export const CLOSED_TO_REVIEWER = /batter|storage|shoulder|merchant_revenue/i;", tools)
        self.assertIn("export function closedGuide(s: string, closed: RegExp = CLOSED_TO_REVIEWER): string {", tools)
        ask = src("site", "lib", "chat", "ask.ts")
        self.assertIn("const guideFor = (t: string) => (opts.closed ? closedGuide(t, opts.closed) : t);", ask)
        self.assertIn("text: guideFor(profile ? profile.system : spec.system)", ask)
        self.assertIn("text: guideFor(spec.grid_system)", ask)
        # the generated guides stay whole for the internal view
        self.assertIn("merchant_revenue_monthly", src("site", "lib", "chat", "spec.json"))

    def test_lb45_page_figures_of_a_closed_question(self):
        panel = src("site", "lib", "chat", "panel.ts")
        self.assertIn("export const CLOSED_BOARD = /batter|storage|shoulder|merchant/i;", panel)
        self.assertIn("const rows = closed ? boardRows(iso).filter((r) => !closedBoardRow(r)) : boardRows(iso);", panel)
        ask = src("site", "lib", "chat", "ask.ts")
        self.assertIn("pageFigures((input ?? {}) as { page?: string; find?: string; series?: string }, p0.scope!.slug, p0.scope!.iso, true)", ask)
        self.assertIn("system: unclosedWords(p0.system)", ask)

    def test_lb46_values_and_rows(self):
        tools = src("site", "lib", "chat", "tools.ts")
        self.assertIn("export const CLOSED_ARG = /batter|shoulder|merchant_revenue|(^|[^a-z])bess([^a-z]|$)/i;", tools)
        self.assertNotRegex(tools.split("export const CLOSED_ARG")[1].split(";")[0], r"storage")   # a fuel mix keeps its storage group
        self.assertIn("if (closedCall(name, a, closed)) return { out: { error: CLOSED_MESSAGE }, isError: true };", tools)
        self.assertIn("if (closed && closedCall(name, (input ?? {}) as Record<string, unknown>, closed)) return", src("site", "lib", "chat", "ask.ts"))

    def test_lb48_battery_niches_in_other_words(self):
        niche = src("site", "lib", "thesis", "niche.ts")
        m = re.search(r"export const NOT_SHOWN = /(.*)/i;", niche)
        rx = re.compile(m.group(1), re.I)
        for x in ("BESS developers", "lithium-ion grid assets", "LFP cell makers", "sodium-ion startups", "Battery recycling", "Thermal storage"):
            self.assertTrue(rx.search(x), x)
        for x in ("Geothermal resource mapping software", "Obsessive grid analytics", "Dynamic line rating sensors"):
            self.assertFalse(rx.search(x), x)

    def test_no_em_dash(self):
        for f in (("site", "lib", "askgate.ts"), ("site", "app", "api", "ask", "route.ts"), ("site", "lib", "chat", "tools.ts"), ("site", "lib", "chat", "ask.ts"),
                  ("site", "lib", "chat", "panel.ts"), ("site", "lib", "thesis", "niche.ts")):
            self.assertNotIn(chr(0x2014), src(*f), f)


if __name__ == "__main__":
    unittest.main()
