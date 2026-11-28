"""Session 11412 (chain 770, part E): what the property tax of coal, biopower and the CSP trough would be at the page's
defaults if the gas plant's rule of a state were extended to them, in the seven states whose gas rule they do not take
(California, Washington, West Virginia, Tennessee, New Mexico, Texas; North Dakota left out, its statute excludes coal
by name and already reaches biopower and the trough). Uses restate.py's defaults and property arithmetic (written from
the method note, not the site's code). Usage: python measures.py <repository root>. Writes measures.out beside itself.
"""
import copy
import os
import sys

sys.argv = sys.argv[:2]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import restate as R  # noqa: E402

STATES = ["ca", "wa", "wv", "tn", "nm", "tx"]
TECHS = ["coal", "biopower", "csp_trough"]


def life(tech, st, x):
    years = [R.property_year(tech, st, x, i) for i in range(x["life"])]
    if any(v is None for v in years):
        return None, None, None
    disc = [(1 + x["rate"] / 100) ** -(x["build"] + i) for i in range(x["life"])]
    return years[0], sum(years), sum(v * d for v, d in zip(years, disc))


def main():
    out = []
    base = copy.deepcopy(R.PROP)
    for st in STATES:
        for tech in TECHS:
            R.PROP = copy.deepcopy(base)
            x = R.default_inputs(tech, st)
            now = life(tech, st, x)
            gas = [r for r in R.PROP["states"][st]["rules"] if "natural_gas" in r["technologies"] and r["kind"] != "note"]
            for r in gas:
                r["technologies"] = r["technologies"] + [tech]
            x2 = R.default_inputs(tech, st)  # the levy default follows the rule now held
            ext = life(tech, st, x2)
            fmt = lambda v: "none" if v is None else "{:,.0f}".format(v)
            out.append("%s %s: capex %s USD/kW x %s MW; now y1 %s, life %s, pv %s; with the gas rule(s) %s (levy %s): y1 %s, life %s, pv %s"
                       % (st, tech, x["capex"], x["mw"], fmt(now[0]), fmt(now[1]), fmt(now[2]),
                          "+".join(r["id"] for r in gas), x2["levy"], fmt(ext[0]), fmt(ext[1]), fmt(ext[2])))
    R.PROP = base
    with open(os.path.join(HERE, "measures.out"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
