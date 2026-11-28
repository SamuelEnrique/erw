"""The note's section 11.2 (figures no check key carries), restated for the window November 2025 to October 2026 from
site/data/battery_scenario_steps.json and the finance written from the note's section 11.1. Standard library; writes
nothing. The finance is written again here, not imported."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
s = json.load(open(os.path.join(ROOT, "site", "data", "battery_scenario_steps.json"), encoding="utf-8"))
L12 = ("2025-11", "2026-10")


def l12(case, cell):
    c = s["cases"][case]
    v = c["cells"][cell]
    return sum(x for m, x in zip(c["months"], v) if L12[0] <= m <= L12[1]) / 1000.0


D = dict(capex=1110.0, share=20.0, rate=8.0, term=20, fom=22.0, deg=2.6, life=20, hurdle=12.0, cshare=0.0, cprice=0.0)


def crf(r, n):
    return 1.0 / n if r == 0 else r / (1 - (1 + r) ** -n)


def debt(a):
    return a["capex"] * a["share"] / 100 * crf(a["rate"] / 100, min(a["term"], a["life"]))


def flows(a, rev):
    dy = min(a["term"], a["life"])
    out = [-a["capex"] * (1 - a["share"] / 100)]
    for t in range(1, a["life"] + 1):
        r = rev * (1 - a["deg"] / 100) ** (t - 1)
        inc = (a["cshare"] / 100 * a["cprice"] * 12 + (1 - a["cshare"] / 100) * r) if t <= dy else r
        out.append(inc - a["fom"] - (debt(a) if t <= dy else 0))
    return out


def npv(rate, fl):
    return sum(c / (1 + rate / 100) ** t for t, c in enumerate(fl))


def irr(fl):
    lo, hi = -99.0, 1000.0
    flo = npv(lo, fl)
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = npv(mid, fl)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def cover(a, rev):
    return (a["cshare"] / 100 * a["cprice"] * 12 + (1 - a["cshare"] / 100) * rev - a["fom"]) / debt(a)


rev = l12("ercot|foresight|4", "86|1")
print("default revenue per kW %.4f" % rev)
print("ERCOT 4h day-ahead: last twelve %.2f; coverage %.2f" % (l12("ercot|dayahead|4", "86|1"), cover(D, l12("ercot|dayahead|4", "86|1"))))
print("CAISO 4h foresight: last twelve %.2f" % l12("caiso|foresight|4", "86|1"))
cd = l12("caiso|dayahead|4", "86|1")
print("CAISO 4h day-ahead (months 2025-11 to 2026-10 of the file): last twelve %.2f; coverage %.2f" % (cd, cover(D, cd)))
a = dict(D, cshare=50.0, cprice=10.0)
print("contract 50 at 10: coverage %.2f; NPV for 100 MW %.2f million" % (cover(a, rev), npv(12, flows(a, rev)) * 0.1))
a = dict(D, capex=620.0)
print("capex 620: NPV %.2f million; IRR %.1f" % (npv(12, flows(a, rev)) * 0.1, irr(flows(a, rev))))
print("92 percent and 2 cycles: %.2f; 1.5 cycles: %.2f" % (l12("ercot|foresight|4", "92|2"), l12("ercot|foresight|4", "86|1.5")))

base = npv(12, flows(D, rev))
SW = dict(capex=100, share=10, rate=1, term=5, fom=5, deg=1, life=5, hurdle=1)
BOUNDS = dict(capex=(0, 10000), share=(0, 100), rate=(0, 30), term=(1, 40), fom=(0, 500), deg=(0, 20), life=(1, 40), hurdle=(0, 40))
bars = []
for k, sw in SW.items():
    sides = []
    for sgn in (-1, 1):
        v = D[k] + sgn * sw
        if not (BOUNDS[k][0] <= v <= BOUNDS[k][1]):
            sides.append(None)
            continue
        a = dict(D, **{k: v})
        sides.append(npv(a["hurdle"], flows(a, rev)) - base)
    bars.append((k, sides))
for cyc in ("0.5", "1.5"):
    pass
cdn = npv(12, flows(D, l12("ercot|foresight|4", "86|0.5"))) - base
cup = npv(12, flows(D, l12("ercot|foresight|4", "86|1.5"))) - base
bars.append(("cycles", [cdn, cup]))
rup = npv(12, flows(D, l12("ercot|foresight|4", "89|1"))) - base
bars.append(("rte", [None, rup]))
bars.sort(key=lambda b: -max(abs(x) for x in b[1] if x is not None))
for k, (dn, up) in bars:
    f = lambda x: "none" if x is None else "%.2f" % (x * 0.1)
    print("sensitivity %-7s down %s up %s million (size %.2f)" % (k, f(dn), f(up), max(abs(x) for x in (dn, up) if x is not None) * 0.1))
