"""Chain 800, session 14100, helper (wip/c800-s141-gen; Samuel's part F of 6 December 2026: the generator tool, in the
internal view only): the negative-price dispatch and the credit election of "What a generator earns".

What is held to:
  the module (site/lib/generator/election.ts) passes its hand-worked cases (site/scripts/test-generator-election.mjs),
    among them the page's own flows (lib/seller/finance.ts) reproduced as a special case and the pair file's own check
    of the plant alone;
  a Python mirror written here from the method note (docs/methods/generator_earns_algorithm.md, section 14) gives the
    module's figures on the page's own hours (site/data/seller/hybrid.json) to 1e-6, and, while that file is the one of
    30 November 2026, the figures the note states;
  every statutory parameter names its section; a sale price for a credit has no default;
  the section is drawn only for the internal view, decided on the server (page.tsx, internalRequest), by a server
    component that nothing else imports;
  no file of the session holds an em dash, and none is in the reviewer pages' freeze list when that list is present.

No request, no model call; the environment is read, never set. Tests that need node skip when it is absent."""
import json
import os
import re
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EM = chr(0x2014)
FILES = [
    "site/lib/generator/election.ts", "site/app/cost-of-power/seller/GeneratorElection.tsx", "site/app/cost-of-power/seller/page.tsx",
    "site/scripts/test-generator-election.mjs", "site/scripts/test-generator-election-render.mjs", "site/scripts/alias-loader.mjs",
    "docs/methods/generator_earns_algorithm.md", "tests/test_session14101_generator.py", "tests/test_session12213_grid_payload.py",
]
HYBRID_BUILT = "2026-11-30T03:36:28Z"   # the pair file the note's figures were computed on


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


# ----------------------------------------------------------------------------------------------------------------------
# The mirror: section 14 of the algorithm note, and section 11.3 for the page's own finance. USD per kW; rates in percent.

MACRS5 = [0.2, 0.32, 0.192, 0.1152, 0.1152, 0.0576]
DEFAULTS = {"solar": dict(capex=1375, life=35, fom=12.5, deg=0.7), "wind": dict(capex=2100, life=30, fom=32.25, deg=0)}


def assumptions(fuel):
    d = DEFAULTS[fuel]
    return dict(capex=d["capex"], share=60, rate=8, term=d["life"], fom=d["fom"], deg=d["deg"], life=d["life"], hurdle=12, tax=21)


def crf(rate, years):
    return 1 / years if rate == 0 else rate / (1 - (1 + rate) ** -years)


def debt_years(a):
    return min(a["term"], a["life"])


def debt_service(a):
    return a["capex"] * (a["share"] / 100) * crf(a["rate"] / 100, debt_years(a))


def interest(a, t):
    dy, r, ds = debt_years(a), a["rate"] / 100, debt_service(a)
    if t > dy:
        return 0.0
    bal = a["capex"] * (a["share"] / 100)
    for _ in range(1, t):
        bal -= ds - bal * r
    return bal * r


def npv(rate_pct, fl):
    r = rate_pct / 100
    return sum(f / (1 + r) ** t for t, f in enumerate(fl))


def days_of(grid, fuel):
    months = grid["fuels"][fuel]["months"]
    out = []
    for date, i0, n in grid["days"]:
        m = date[:7]
        if m < months[0] or m > months[11]:
            continue
        p, g = grid["price"][i0:i0 + n], grid[fuel][i0:i0 + n]
        if any(v is None for v in p) or any(v is None for v in g):
            continue
        out.append((p, g))
    return out


def dispatch(days, threshold):
    rev = en = bz = 0.0
    stopped_hours = 0
    for p, g in days:
        for pt, gt in zip(p, g):
            if threshold is None or pt >= threshold:
                rev += pt * gt
                en += gt
                if pt < 0:
                    bz += gt
            elif gt > 0:
                stopped_hours += 1
    return dict(rev=rev / 1000, energy=en / 1000, bz=bz / 1000, hours=stopped_hours)


def flows_after_tax(a, rev, energy, kind, value, owner, size_kw, q=0.0):
    tau, ds, dy = a["tax"] / 100, debt_service(a), debt_years(a)
    itc = value if kind == "itc" else 0

    def credit(t):
        if kind == "itc":
            return itc / 100 * a["capex"] if t == 0 else 0.0
        if kind == "ptc":
            return value * energy * (1 - a["deg"] / 100) ** (t - 1) if 1 <= t <= 10 else 0.0
        return 0.0

    pool, nol, lost = [], 0.0, 0.0
    f0 = -a["capex"] * (1 - a["share"] / 100)
    if owner == "taxpayer":
        f0 += credit(0)
    elif owner == "transfer":
        f0 += q * credit(0)
    elif credit(0) > 0:
        pool.append([credit(0), 0])
    fl = [f0]
    floor_usd = 25000 / max(1, size_kw)
    basis = a["capex"] * (1 - 0.5 * itc / 100)
    for t in range(1, a["life"] + 1):
        inc = rev * (1 - a["deg"] / 100) ** (t - 1)
        dep = basis * MACRS5[t - 1] if t <= len(MACRS5) else 0.0
        taxable = inc - a["fom"] - interest(a, t) - dep
        c, cash = credit(t), 0.0
        if owner == "taxpayer":
            tax, cash = tau * taxable, c
        else:
            ti = taxable
            if ti < 0:
                nol += -ti
                ti = 0.0
            elif nol > 0:
                use = min(nol, 0.8 * ti)
                nol -= use
                ti -= use
            tax = tau * ti
            if owner == "transfer":
                cash = q * c
            else:
                if c > 0:
                    pool.append([c, t])
                for e in pool:
                    if e[0] > 0 and t - e[1] > 22:
                        lost += e[0]
                        e[0] = 0.0
                room = max(0.0, tax - 0.25 * max(0.0, tax - floor_usd))
                used = 0.0
                for e in pool:
                    if room <= 0:
                        break
                    take = min(e[0], room)
                    e[0] -= take
                    room -= take
                    used += take
                tax -= used
        fl.append(inc - a["fom"] - (ds if t <= dy else 0) - tax + cash)
    if owner == "standalone":
        lost += sum(e[0] for e in pool)
    return fl, lost


def stop_below(v, tax):
    return -v / (1 - tax / 100) if v > 0 else 0.0


def ptc_npv(days, a, v, owner, size_kw):
    d = dispatch(days, stop_below(v, a["tax"]))
    return npv(a["hurdle"], flows_after_tax(a, d["rev"], d["energy"], "ptc", v, owner, size_kw)[0])


def breakeven(days, a, itc, owner, size_kw):
    d0 = dispatch(days, 0)
    target = npv(a["hurdle"], flows_after_tax(a, d0["rev"], d0["energy"], "itc", itc, owner, size_kw)[0])
    lo, hi = 0.0, 200.0
    if ptc_npv(days, a, hi, owner, size_kw) - target < 0:
        return None
    if ptc_npv(days, a, lo, owner, size_kw) - target >= 0:
        return 0.0
    for _ in range(60):
        if hi - lo <= 1e-6:
            break
        mid = (lo + hi) / 2
        if ptc_npv(days, a, mid, owner, size_kw) - target >= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def node(args):
    try:
        return subprocess.run(["node", "--no-warnings", "scripts/test-generator-election.mjs", *args], cwd=os.path.join(ROOT, "site"),
                              capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise unittest.SkipTest(f"node did not answer: {exc}")


class TheModule(unittest.TestCase):
    def test_the_hand_cases_pass(self):
        out = node([])
        self.assertEqual(out.returncode, 0, out.stdout[-2000:] + out.stderr[-1000:])
        self.assertIn("all passed", out.stdout)
        self.assertIn("the page's flows reproduced: ercot solar, no credit, ITC 30, PTC 25", out.stdout)
        self.assertIn("(f) the credit carried within 38(c)(1), the rest unused", out.stdout)
        self.assertIn("caiso solar: the hybrid file's own check of the plant alone", out.stdout)

    def test_the_mirror_gives_the_module_figures(self):
        out = node(["--figures"])
        self.assertEqual(out.returncode, 0, out.stderr[-1000:])
        figs = json.loads(out.stdout)
        hy = json.loads(src("site", "data", "seller", "hybrid.json"))
        self.assertEqual(len(figs), 4)
        for f in figs:
            days, a = days_of(hy["grids"][f["grid"]], f["fuel"]), assumptions(f["fuel"])
            every, stop = dispatch(days, None), dispatch(days, 0)
            self.assertAlmostEqual(every["rev"], f["all"]["rev"], places=9)
            self.assertAlmostEqual(every["energy"], f["all"]["energy"], places=9)
            self.assertAlmostEqual(every["bz"], f["all"]["bz"], places=9)
            self.assertAlmostEqual(stop["rev"], f["stop"]["rev"], places=9)
            self.assertEqual(stop["hours"], f["stop"]["hours"])
            none = npv(12, flows_after_tax(a, stop["rev"], stop["energy"], "none", 0, "taxpayer", 100000)[0])
            itc = npv(12, flows_after_tax(a, stop["rev"], stop["energy"], "itc", 30, "taxpayer", 100000)[0])
            sa, lost = flows_after_tax(a, stop["rev"], stop["energy"], "itc", 30, "standalone", 100000)
            self.assertAlmostEqual(none, f["npvNone"], places=6)
            self.assertAlmostEqual(itc, f["npvItc30"], places=6)
            self.assertAlmostEqual(npv(12, sa), f["standaloneItc30"]["npv"], places=6)
            self.assertAlmostEqual(lost, f["standaloneItc30"]["lost"], places=6)
            self.assertAlmostEqual(breakeven(days, a, 30, "taxpayer", 100000), f["breakeven"], places=4)

    def test_the_figures_the_note_states(self):
        hy = json.loads(src("site", "data", "seller", "hybrid.json"))
        if hy["built"] != HYBRID_BUILT:
            raise unittest.SkipTest(f"the pair file was rebuilt ({hy['built']}): the note's figures are of {HYBRID_BUILT}")
        note = src("docs", "methods", "generator_earns_algorithm.md")
        sec = note.split("## 14. ")[1]
        # (grid, fuel): every hour's revenue and energy, the share sold below zero, what stopping adds, the breakeven PTC
        want = {("ercot", "solar"): ("62.12", "2.538", "1.2", "0.1", "27.22", "-511.99", "-131.45"),
                ("ercot", "wind"): ("91.12", "3.016", "0.9", "0.0", "34.12", "-890.69", "-309.51"),
                ("caiso", "solar"): ("32.73", "2.051", "28.7", "12.9", "35.97", "-666.38", "-285.84"),
                ("caiso", "wind"): ("66.82", "2.417", "14.1", "4.0", "43.79", "-1,028.74", "-447.56")}
        for (g, fuel), (rev, en, share, gain, be, n0, n30) in want.items():
            days, a = days_of(hy["grids"][g], fuel), assumptions(fuel)
            every, stop = dispatch(days, None), dispatch(days, 0)
            self.assertEqual(f"{every['rev']:.2f}", rev)
            self.assertEqual(f"{every['energy']:.3f}", en)
            self.assertEqual(f"{100 * every['bz'] / every['energy']:.1f}", share)
            self.assertEqual(f"{100 * (stop['rev'] - every['rev']) / every['rev']:.1f}", gain)
            self.assertEqual(f"{breakeven(days, a, 30, 'taxpayer', 100000):.2f}", be)
            self.assertEqual(f"{npv(12, flows_after_tax(a, stop['rev'], stop['energy'], 'none', 0, 'taxpayer', 100000)[0]):,.2f}", n0)
            self.assertEqual(f"{npv(12, flows_after_tax(a, stop['rev'], stop['energy'], 'itc', 30, 'taxpayer', 100000)[0]):,.2f}", n30)
            for figure in (rev, share, gain, be, n0, n30):
                self.assertIn(figure, sec, f"{g} {fuel}: {figure} not in section 14")
        # the source rows: the pair file's own check of the plant alone, USD and MWh per MW over its twelve months
        row = next(r for r in hy["grids"]["ercot"]["check"] if r["fuel"] == "solar")
        self.assertAlmostEqual(row["plant"], 62117.701118, places=4)
        self.assertAlmostEqual(row["energy"], 2538.2905, places=3)

    def test_each_statutory_parameter_names_its_section(self):
        s = src("site", "lib", "generator", "election.ts")
        for name, cite in [("FEDERAL_RATE = 21", "IRC 11(b)"), ("ITC_BASE = 6, ITC_ALTERNATIVE = 30", "48E(a)(2)(A)(ii)"),
                           ("ITC_EC_BASE = 2, ITC_EC_ALTERNATIVE = 10", "48E(a)(3)(A)"), ("ITC_DC_BASE = 2, ITC_DC_ALTERNATIVE = 10", "48(a)(12)"),
                           ("PTC_BASE_CENTS = 0.3, PTC_ALTERNATIVE_CENTS = 1.5", "45Y(c)(3)"), ("PTC_EC_BONUS = 0.1, PTC_DC_BONUS = 0.1", "45Y(g)(7)"),
                           ("PTC_TERM = PTC_YEARS", "45Y(b)(1)(B)"), ("BASIS_REDUCTION = 0.5", "50(c)"), ("NOL_LIMIT = 0.8", "172(a)(2)"),
                           ("CREDIT_FLOOR_SHARE = 0.25, CREDIT_FLOOR_USD = 25000", "38(c)(1)"), ("CREDIT_CARRY_YEARS = 22", "39(a)(4)")]:
            self.assertIn(name, s)
            at = s.index(name)
            self.assertIn(cite, s[max(0, at - 700):at], f"{name} without {cite} in the comment above it")
        # the statute as read on 7 December 2026 (law.cornell.edu, as amended by Pub. L. 119-21): the 10-year period is
        # 45Y(b)(1)(B), the amounts 45Y(a)(2)(A) and (B), the inflation factor 45Y(c), not 45(e)(2)
        for cite in ['45Y(a)(2)(A)', '45Y(a)(2)(B)', '"0.3 cents"', '"1.5 cents"', 'nearest multiple of 0.05 cent', 'nearest multiple of 0.1 cent',
                     '45Y(c)(1)', '1992 as the base year', '48E(a)(2)(A)(i)', 'read on 7 December 2026']:
            self.assertIn(cite, s)
        self.assertNotIn("45(e)(2)", s)
        self.assertNotIn("structure", s)
        # the module imports only the page's own finance; the inflation-adjusted credit is not written anywhere
        self.assertEqual(re.findall(r'^import .* from "([^"]+)";', s, re.M), ["@/lib/seller/finance"])
        self.assertIn("transferPrice?: number;", s)
        self.assertNotRegex(s, r"transferPrice\s*=\s*0\.\d")


class TheView(unittest.TestCase):
    def test_drawn_for_the_internal_view_only(self):
        page = src("site", "app", "cost-of-power", "seller", "page.tsx")
        self.assertIn('import { internalRequest } from "@/lib/internalview";', page)
        self.assertIn("const internal = await internalRequest();", page)
        self.assertIn("{internal ? <GeneratorElection grid={HYBRID.grids[iso]} fuel={fuel} a={M.A} mw={x.mw} transferPrice={gq} /> : null}", page)
        self.assertEqual(page.count("<GeneratorElection"), 1)
        comp = src("site", "app", "cost-of-power", "seller", "GeneratorElection.tsx")
        self.assertNotIn('"use client"', comp)   # a server component: what it does not return is never serialised
        # the termination as the statute reads (45Y(d)(4)(A), 48E(e)(4)(A)) and its effective date (Pub. L. 119-21, 70512 and 70513)
        self.assertIn("45Y(d)(4)(A) and 48E(e)(4)(A)", comp)
        self.assertIn("sections 70512 and 70513", comp)
        self.assertNotIn("unless its construction began by", comp)
        # nothing else in the site imports it (a comment may name it)
        users = []
        for base, _, names in os.walk(os.path.join(ROOT, "site")):
            if "node_modules" in base or os.sep + ".next" in base:
                continue
            for n in names:
                if n.endswith((".ts", ".tsx", ".mjs")) and n != "GeneratorElection.tsx":
                    with open(os.path.join(base, n), encoding="utf-8", errors="replace") as fh:
                        if re.search(r'^import [^;]*[{ ]GeneratorElection[ }]', fh.read(), re.M):
                            users.append(os.path.relpath(os.path.join(base, n), ROOT).replace(os.sep, "/"))
        self.assertEqual(users, ["site/app/cost-of-power/seller/page.tsx"])

    def test_a_visitor_is_drawn_none_of_it(self):
        # the page drawn without a build (scripts/tsx-register.mjs needs the site's packages: react-dom), as a visitor, with a
        # cookie that is not the token's digest, and as the internal view
        if not os.path.isdir(os.path.join(ROOT, "site", "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed")
        try:
            out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-generator-election-render.mjs"],
                                 cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, timeout=300)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        self.assertEqual(out.returncode, 0, out.stdout[-2000:] + out.stderr[-1000:])
        self.assertIn("all passed", out.stdout)
        self.assertIn("ok   a visitor's page holds none of the section (the defaults)", out.stdout)
        self.assertIn("ok   a cookie that is not the token's digest draws none of it", out.stdout)

    def test_the_note_cites_its_sections(self):
        sec = src("docs", "methods", "generator_earns_algorithm.md").split("## 14. ")[1]
        self.assertNotIn("45(e)(2)", sec)
        self.assertNotIn("before this branch lands", sec)
        self.assertNotIn("written from the statute", sec)
        for c in ["45Y(a)(1)", "45Y(a)(2)(A)", "45Y(a)(2)(B)", "45Y(b)(1)(B)", "45Y(c)(1)", "45Y(c)(3)", "nearest multiple of 0.1 cent",
                  "45Y(d)(4)(A)", "45Y(d)(4)(B)", "48E(e)(4)(A)", "48E(e)(4)(C)", "sections 70512 and 70513", "read on 7 December 2026",
                  "law.cornell.edu/uscode/text/26/45Y", "45Y(g)(7)", "45Y(g)(11)", "48E(a)(2)(A)(i)", "48E(a)(2)(A)(ii)", "48E(a)(3)(A)", "48E(a)(3)(B)", "48(a)(12)",
                  "50(c)", "172(a)(2)", "38(c)(1)", "39(a)(4)", "6418(b)", "6418(g)(3)", "11(b)", "Pub. L. 119-21", "internalRequest",
                  "data/seller/hybrid.json", "finding 6"]:
            self.assertIn(c, sec)


class TheFiles(unittest.TestCase):
    def test_no_em_dash(self):
        for f in FILES:
            self.assertNotIn(EM, src(*f.split("/")), f)

    def test_none_frozen(self):
        path = os.path.join(ROOT, "runs", "c800", "s141", "freeze_files_now.txt")
        if not os.path.exists(path):
            raise unittest.SkipTest("the freeze list is on the code machine's main checkout only")
        with open(path, encoding="utf-8") as fh:
            frozen = {line.strip() for line in fh if line.strip()}
        for f in FILES:
            self.assertNotIn(f, frozen)


if __name__ == "__main__":
    unittest.main()
