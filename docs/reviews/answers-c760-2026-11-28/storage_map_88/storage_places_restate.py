"""Chain 760, five-tools data request 88: /storage/places' October edition restated from EIA-860M itself on the desktop
(the old laptop holds the September vintage). Standard library only; none of the builder's code. The rule as the file
states it: every battery unit (prime mover BA) of the operating and planned inventories, by its own state and authority;
MWh summed over the units that give it. Compares the US totals, every state's and every authority's operating MW, units,
MWh and planned MW and units with site/data/storage/places.json. Prints and writes OUT.

    python runs/c760/storage_places_restate.py OUT
"""
import csv
import json
import sys
from collections import defaultdict

OUT_DIR = r"C:\Users\Shared\Documents\erw\warehouse\output"
SITE = r"C:\Users\Shared\Documents\erw\site\data\storage\places.json"


def rows(name):
    with open(f"{OUT_DIR}\\{name}.csv", encoding="utf-8", newline="") as fh:
        return [r for r in csv.DictReader(ln for ln in fh if not ln.startswith("#")) if r["prime_mover"] == "BA"]


def f(x):
    try:
        return float(x)
    except ValueError:
        return None


op, pl = rows("eia860m_operating_generators"), rows("eia860m_planned_generators")
vint = sorted({r["vintage"] for r in op + pl})


def sums(key):
    s = defaultdict(lambda: dict(operating_mw=0.0, operating_units=0, operating_mwh=0.0, planned_mw=0.0, planned_units=0))
    for r in op:
        k = key(r)
        s[k]["operating_mw"] += f(r["nameplate_mw"]) or 0
        s[k]["operating_units"] += 1
        if f(r["energy_capacity_mwh"]) is not None:
            s[k]["operating_mwh"] += f(r["energy_capacity_mwh"])
    for r in pl:
        k = key(r)
        s[k]["planned_mw"] += f(r["nameplate_mw"]) or 0
        s[k]["planned_units"] += 1
    return s


site = json.load(open(SITE, encoding="utf-8"))
checks, bad = 0, []
FIELDS = ("operating_mw", "operating_units", "operating_mwh", "planned_mw", "planned_units")


def compare(label, mine, theirs):
    global checks
    for fld in FIELDS:
        checks += 1
        a, b = round(mine.get(fld) or 0, 1), round(theirs.get(fld) or 0, 1)   # the file writes null for none
        if abs(a - b) > 0.051:
            bad.append(f"{label} {fld}: restated {a}, file {b}")


compare("US", sums(lambda r: "US")["US"], site["us"])
st = sums(lambda r: r["state"])
sites_states = site["states"] if isinstance(site["states"], dict) else {x["state"]: x for x in site["states"]}
for k in sorted(set(st) | set(sites_states)):
    compare(f"state {k}", st.get(k, {}), sites_states.get(k, {}))
au = sums(lambda r: r["balancing_authority"] or "not named")
sa = site["authorities"] if isinstance(site["authorities"], dict) else {x.get("code") or x.get("authority"): x for x in site["authorities"]}
for k in sorted(set(au) | set(sa)):
    compare(f"authority {k}", au.get(k, {}), sa.get(k, {}))
lines = [f"vintages {vint}; operating BA units {len(op)}, planned {len(pl)}", f"{checks - len(bad)} of {checks} checks agree"]
lines += ["  differs: " + b for b in bad[:80]]
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))
