"""Session 11412 (chain 770, part E): coal, biopower and the CSP trough on /impact, restated independently.

Written from docs/methods/forecast.md (sections 2 to 8 and 14) and the parameter files of site/data/forecast/, not from
site/lib/forecast.ts or replication/impact/replicate.py. Reads, with nothing else: the parameter files, the JEDI rows of
tests/fixtures/forecast/jedi_rows.json (copied from nlr_jedi_multipliers of 26 November for coal in Wyoming and Texas,
biopower in North Dakota and Georgia, the trough in North Dakota and Arizona), and the page's own figures as
site/scripts/impact-figures.mjs drew them (replication/impact/page_figures.json). Compares every figure of the four
cases of the new plant types (coal_wy_tx, coal_ga_ia, biopower_nd_ga, csp_trough_nd_az) that this machine can restate:
coal_ga_ia's jobs, earnings and income need JEDI's coal rows for Georgia and Iowa, which this machine does not hold, so
only its defaults and its property and sales lines are restated. The states chart (states:*) is not restated.

Usage: python restate.py <repository root>. Writes restate.out beside itself. Exit 0 when every restated figure agrees.
"""
import json
import math
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(ROOT, "site", "data", "forecast")


def load(name):
    with open(os.path.join(F, name), encoding="utf-8") as f:
        return json.load(f)


CAPEX, DEFL, JC, TAX, SALES, INC, PROP, EXEM = (load(n) for n in (
    "eia_capex.json", "deflator.json", "jedi_costs.json", "jedi_taxable.json", "sales_tax.json", "income_tax.json",
    "property_rules.json", "sales_exemptions.json"))
CF = {"coal": load("coal.json")["capacity_factor"], "biopower": load("biopower.json")["capacity_factor"],
      "csp_trough": load("csp_trough.json")["capacity_factor"]}
with open(os.path.join(ROOT, "tests", "fixtures", "forecast", "jedi_rows.json"), encoding="utf-8") as f:
    JEDI = {(r["entity"], r["variable"]): float(r["value"]) for r in json.load(f)["rows"]}
with open(os.path.join(ROOT, "replication", "impact", "page_figures.json"), encoding="utf-8") as f:
    PAGE = json.load(f)
IDX = DEFL["index"]


def idx(y):
    return IDX[str(y)]


def r2(v, d):
    # the page's rounding of a default: half away from zero at d places, as Math.round does for positives
    return math.floor(v * 10 ** d + 0.5) / 10 ** d


def default_inputs(tech, st):
    """Section 2 and 14: each default from its file, by the note's words."""
    t = CAPEX["technologies"][tech]
    s = t["states"].get(st)
    if s:
        mean = sum(c["usd_per_kw"] for c in s["cities"]) / len(s["cities"])
        assert abs(mean - s["usd_per_kw"]) < 1e-9, (tech, st, mean, s["usd_per_kw"])
        base = s["usd_per_kw"]
    else:
        base = t["base_usd_per_kw"]
    capex = r2(base * idx(2025) / idx(t["dollar_year"]), 2)
    sr = SALES["states"].get(st)
    rule_levy = None
    for r in PROP["states"].get(st, {}).get("rules", []):
        if tech in r["technologies"] and r["kind"] == "valuation" and "default_levy" in r:
            rule_levy = r["default_levy"]
            break
    share = TAX["technologies"][tech]["taxable_share"]
    return {"mw": t["case_mw"], "capex": capex, "start": 2027, "build": math.ceil(t["construction_months"] / 12),
            "life": t["operating_life_years"], "local": 100, "om": 100, "rate": 7, "cf": r2(CF[tech], 4),
            "sales": r2((sr["state_rate"] + sr["avg_local_rate"]) * 100, 4) if sr else 0,
            "taxable": None if share is None else r2(share * 100, 4),
            "exempt": EXEM["states"].get(st, {}).get(tech, {}).get("exempt_pct", 0), "levy": rule_levy}


def income_tax(st, wage):
    s = INC["states"].get(st)
    if not s or s.get("none") or wage <= 0:
        return 0.0
    base = max(0.0, wage - (s.get("standard_deduction_single") or 0) - (s.get("personal_exemption_single") or 0))
    b = s["brackets"]
    tax = 0.0
    for i, br in enumerate(b):
        top = b[i + 1]["over_usd"] if i + 1 < len(b) else float("inf")
        if base > br["over_usd"]:
            tax += (min(base, top) - br["over_usd"]) * br["rate"]
    return max(0.0, tax - (s.get("personal_credit_single") or 0))


def property_year(tech, st, x, i):
    """Section 4, for the rule kinds the four cases meet: capacity, production, valuation by schedule, the reader's rate."""
    rules = [r for r in PROP["states"].get(st, {}).get("rules", []) if tech in r["technologies"]]
    spend = x["capex"] * x["mw"] * 1000
    mwh = x["mw"] * 8760 * x["cf"]
    tax, used, adds = 0.0, [], []
    for r in rules:
        if "min_mw" in r and x["mw"] < r["min_mw"]:
            continue
        k = r["kind"]
        if k == "capacity":
            tax += x["mw"] * r["usd_per_mw_year"]
        elif k == "production":
            tax += 0.0 if i < r.get("exempt_years", 0) else mwh * r["usd_per_mwh"]
        elif k == "valuation":
            if r.get("requires") == "option":
                continue
            if x["levy"] is None:
                return None
            sched = r["schedule_pct"]
            pct = sched[i] if i < len(sched) else r.get("then_pct", 0)
            tax += spend * pct / 100 * r.get("assessment_ratio", 1) * x["levy"] / 1000
        elif k in ("note", "own_exempt"):
            continue
        else:
            raise SystemExit("rule kind not restated here: %s %s" % (st, k))
        used.append(r["id"])
        adds.append(bool(r.get("adds_to_property")))
    own = x.get("own")
    if used and all(adds) and own is not None:
        return tax + spend * max(0.0, 1 - i / x["ownyears"]) * own / 100
    if used:
        return tax
    if own is not None:
        return spend * max(0.0, 1 - i / x["ownyears"]) * own / 100
    return None


def run(tech, st, x):
    cost = JC["technologies"][tech]["states"][st]["cost_usd_per_mw"]
    yj = JC["technologies"][tech]["dollar_year"]
    k = idx(2025) / idx(yj)
    S = x["capex"] * x["mw"] * 1000
    out = {}
    have = ("nlr_jedi:%s:%s:construction:total" % (tech, st), "jobs") in JEDI
    con, ope = {}, {}
    if have:
        for m in ("jobs", "earnings", "output"):
            pc = JEDI[("nlr_jedi:%s:%s:construction:total" % (tech, st), m)]
            po = JEDI[("nlr_jedi:%s:%s:operations:total" % (tech, st), m)]
            f = 1 if m == "jobs" else k
            con[m] = pc / cost * (S / k) * f      # section 3: in proportion to spending in JEDI's dollars, then to 2025
            ope[m] = po * x["mw"] * f             # each operating year, at 100 percent local and O&M
            out["c:%s:total" % m] = con[m]
            out["o:%s:total" % m] = ope[m]
    sales_total = None if x["taxable"] is None else S * x["taxable"] / 100 * x["sales"] / 100 * (1 - x["exempt"] / 100)
    years = []
    for i in range(x["build"]):
        y = {"year": x["start"] + i, "property": None, "sales": None if sales_total is None else sales_total / x["build"]}
        if have:
            jobs = con["jobs"] / x["build"]
            earn = con["earnings"] / x["build"]
            y.update(jobs=jobs, earnings=earn, output=con["output"] / x["build"], income=jobs * income_tax(st, earn / jobs))
        years.append(y)
    for i in range(x["life"]):
        y = {"year": x["start"] + x["build"] + i, "property": property_year(tech, st, x, i), "sales": None}
        if have:
            y.update(jobs=ope["jobs"], earnings=ope["earnings"], output=ope["output"],
                     income=ope["jobs"] * income_tax(st, ope["earnings"] / ope["jobs"]))
        years.append(y)
    disc = lambda yr: (1 + x["rate"] / 100) ** -(yr - x["start"])
    props = [y["property"] for y in years if y["year"] >= x["start"] + x["build"]]
    held = all(p is not None for p in props)
    out["y1:property"] = props[0]
    out["sum:property"] = sum(props) if held else None
    out["sum:sales"] = None if sales_total is None else sales_total
    if have:
        out["sum:income"] = sum(y["income"] for y in years)
        out["pv:earnings"] = sum(y["earnings"] * disc(y["year"]) for y in years)
        pvp = sum(p * disc(y["year"]) for p, y in zip(props, years[x["build"]:])) if held else 0
        pvs = 0 if sales_total is None else sum(y["sales"] * disc(y["year"]) for y in years[:x["build"]])
        out["pv:taxes"] = pvp + pvs + sum(y["income"] * disc(y["year"]) for y in years)
    for y in years:
        for s in ("jobs", "earnings", "output", "property", "sales", "income"):
            if s in y:
                out["year:%d:%s" % (y["year"], s)] = y[s]
    return out


def case_inputs(case, scen):
    q = case["query"]
    p = "" if scen == "a" else "b"
    tech = q.get(p + "tech") or (q.get("tech") if scen == "b" else None) or "land_based_wind"
    st = q.get(p + "state") or "tx"
    x = default_inputs(tech, st)
    if q.get(p + "own"):
        x["own"], x["ownyears"] = float(q[p + "own"]), float(q[p + "ownyears"])
    return tech, st, x


def main():
    lines, bad, n = [], 0, 0
    keys = ["mw", "capex", "start", "build", "life", "local", "om", "rate", "cf", "sales", "taxable", "exempt", "levy"]
    for case in PAGE["cases"]:
        if not case["id"].startswith(("coal_", "biopower_", "csp_trough_")):
            continue
        for scen in ("a", "b"):
            tech, st, x = case_inputs(case, scen)
            # the page's own inputs key, field by field, against the defaults restated
            key = case["inputs_key"][scen].split("|")
            order = ["tech", "state", "mw", "capex", "start", "build", "life", "local", "om", "rate", "cf", "ilr", "sales",
                     "taxable", "exempt", "iaval", "levy", "own", "ownyears", "heat", "instate", "gasprice", "optrate"]
            kv = dict(zip(order, key[1:]))
            for kname in keys:
                n += 1
                mine = x[kname]
                theirs = None if kv[kname] == "-" else float(kv[kname])
                ok = (mine is None and theirs is None) or (mine is not None and theirs is not None and abs(mine - theirs) < 1e-9)
                bad += not ok
                if not ok:
                    lines.append("DIFF default %s %s %s: page %s, restated %s" % (case["id"], scen, kname, theirs, mine))
            mine = run(tech, st, x)
            for f in PAGE["figures"]:
                if f["case"] != case["id"] or f["scenario"] != scen or f["figure"] not in mine:
                    continue
                n += 1
                a, b = f["page"], mine[f["figure"]]
                ok = (a is None and b is None) or (a is not None and b is not None and abs(a - b) <= 1e-6 * max(1, abs(a)))
                bad += not ok
                if not ok:
                    lines.append("DIFF %s %s %s: page %s, restated %s" % (case["id"], scen, f["figure"], a, b))
            lines.append("%s %s (%s, %s): capex %s, cf %s, sales %s, taxable %s, exempt %s, levy %s; y1 property %s, sum sales %s"
                         % (case["id"], scen, tech, st, x["capex"], x["cf"], x["sales"], x["taxable"], x["exempt"], x["levy"],
                            mine.get("y1:property"), mine.get("sum:sales")))
    lines.append("restated %d figures and defaults; %d differ" % (n, bad))
    with open(os.path.join(HERE, "restate.out"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines[-12:]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
