"""Energy Research Warehouse (ERW), chain 985 (session 33002): the figures of the Thesis Builder design directions.

    python docs/state/c985/tools/design_thesis_data.py <the folder of the warehouse's tables>

Writes site/data/design985/thesis.json. For four niches, with no model and no request:
  - the narrowing of the builder's own catalog of series (warehouse/thesis/series.py, file_catalog and narrow, the call of
    run.py with n=80): how many series there are, how many share a word with the niche, and the eighty a run is offered;
  - one real series of those eighty, whole, as its table holds it.
A run also asks a small model for up to twelve words of its own. No model is called here: the first niche uses the words the
method note gives for grid-enhancing technologies (docs/methods/thesis.md), the others only their own words.
The series each niche is drawn with was picked by hand for the design, from the eighty. No report is shown or quoted.
"""
import csv
import datetime as dt
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import series as sr  # noqa: E402

GEN = "state_generation_mix_monthly"
NICHES = [
    {"id": "solar", "niche": "Robotic installation for utility-scale solar", "words": "", "table": GEN, "entity": "eia:US", "variable": "net_generation_solar_mwh"},
    {"id": "wires", "niche": "Grid-enhancing technologies for transmission owners", "words": "transmission congestion curtailment queue", "table": "iso_curtailment_monthly", "entity": "caiso:ISO", "variable": "curtailed_solar_mwh"},
    {"id": "nuclear", "niche": "Inspection robotics for nuclear plants", "words": "", "table": GEN, "entity": "eia:US", "variable": "net_generation_nuclear_mwh"},
    {"id": "wind", "niche": "Wake optimization software for wind farm operators", "words": "", "table": GEN, "entity": "eia:US", "variable": "net_generation_wind_mwh"},
]


def table(folder, name):
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8", newline="") as f:
        lines = f.readlines()
    i = 0
    while lines[i].startswith("#"):
        i += 1
    return list(csv.DictReader(io.StringIO("".join(lines[i:]))))


def main(folder):
    cat = sr.file_catalog()
    at = {e["id"]: i for i, e in enumerate(cat)}
    held = {t: table(folder, t) for t in {n["table"] for n in NICHES}}
    out = []
    for n in NICHES:
        primary = f"{n['niche']} {n['words']}".strip()
        first = sr._words(primary)
        for w in list(first):
            first |= sr.SYN.get(w, set())
        hits = [i for i, e in enumerate(cat) if first & sr._words(f"{e['table']} {e['entity']} {e['variable']} {e['title']}")]
        kept = sr.narrow(cat, "United States", n=80, primary=primary)
        want = f"erw:{n['table']}|{n['entity']}|{n['variable']}"
        rank = [e["id"] for e in kept].index(want) + 1          # fails loudly when the series is not among the eighty
        rows = sorted((r["ts_utc"][:7], float(r["value"]), r["unit"]) for r in held[n["table"]] if r["entity"] == n["entity"] and r["variable"] == n["variable"])
        months = [r[0] for r in rows]
        if len(set(months)) != len(months):
            sys.exit(f"{want}: a month twice")
        y, m = int(months[0][:4]), int(months[0][5:])
        whole = []
        while f"{y}-{m:02d}" <= months[-1]:
            whole.append(f"{y}-{m:02d}")
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
        v = dict((r[0], r[1]) for r in rows)
        gaps = [x for x in whole if x not in v]
        out.append({**{k: n[k] for k in ("id", "niche", "table", "entity", "variable")}, "words": sorted(first), "hits": hits, "kept": [at[e["id"]] for e in kept],
                    "shares": sum(1 for e in kept if at[e["id"]] in set(hits)), "rank": rank, "picked": at[want],
                    "titles": [{"title": e["title"], "table": e["table"], "span": e["span"]} for e in kept[:40]],
                    "from": whole[0], "to": whole[-1], "unit": rows[-1][2], "value": [v.get(x) for x in whole], "gaps": gaps})
        print(f"{n['niche']}: words {sorted(first)}; {len(hits)} share one, {len(kept)} kept, rank {rank}; {whole[0]} to {whole[-1]}, {len(gaps)} months not held, latest {rows[-1][1]}")
    bands = []
    for e in cat:
        if bands and bands[-1][0] == e["table"]:
            bands[-1][1] += 1
        else:
            bands.append([e["table"], 1])
    doc = {"built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "catalog": {"series": len(cat), "tables": len({e["table"] for e in cat}), "bands": bands}, "niches": out}
    p = os.path.join(ROOT, "site", "data", "design985", "thesis.json")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
    print(p, os.path.getsize(p), "bytes;", doc["catalog"]["series"], "series of", doc["catalog"]["tables"], "tables")


if __name__ == "__main__":
    main(sys.argv[1])
