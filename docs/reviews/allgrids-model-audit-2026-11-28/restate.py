"""Session 11415 (chain 770, part D): an independent restatement of the regions section of the All grids tab
(https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions) from its own files, written from the contract
(docs/state/page_files_siting_regions.md) and the method note, not from the section's code.

Reads site/data/siting/regions/*.json of the worktree and the section as drawn by the site's own code
(drawn_default.json, from draw_default.mjs), and prints:
  1. the default view restated: every figure and word of the table, from the place files (not table.json)
  2. table.json against the place files, all 25 columns
  3. holds: any held cell that carries a figure, a month or a year; the held markets' sources
  4. each default column's hover: window, clock, dollars' basis, source
  5. trends: each cell's own figure against its months, and its 2025 against the months of 2025
  6. the order: every column's sort restated from the CSV the section makes

    python restate.py <worktree> <drawn.json>
"""
import csv
import io
import json
import os
import statistics
import sys

WT, DRAWN = sys.argv[1], sys.argv[2]
D = os.path.join(WT, "site", "data", "siting", "regions")
idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
tab = json.load(open(os.path.join(D, "table.json"), encoding="utf-8"))
files = {p["id"]: json.load(open(os.path.join(D, p["file"]), encoding="utf-8")) for p in idx["places"]}
drawn = json.load(open(DRAWN, encoding="utf-8"))
places = {p["id"]: p for p in idx["places"]}
DEC = {"USD/MWh", "pct", "years", "kgCO2/MWh"}


def fig(v, unit):
    """The page's figure, written from the contract's rule: whole with commas, else two decimals."""
    if float(v).is_integer() and unit not in DEC:
        return f"{int(v):,}"
    return f"{v:,.2f}"


def place_cell(pid, key):
    """A table column's count, read from the place's own file by the contract's words (not table.json)."""
    sec, k = key.split(".", 1)
    s = files[pid]["sections"][sec]
    ref = places[pid]["ref_hub"]
    if sec == "price":
        mk = "day-ahead" if k.endswith("_da") else "real-time"
        stat = k[:-3]
        for h in s.get("hubs", []):
            if h.get("hub_id") == ref and h.get("market") == mk and ref:
                return h.get(stat)
        return {"v": None, "held": s.get("status")}
    if key == "congestion.share_pct":
        for h in s.get("hubs", []):
            if h.get("hub_id") == ref and ref:
                return h.get("congestion_share_pct")
        return {"v": None, "held": s.get("status") or s.get("top_held")}
    return s.get(k)


def kind_of(held):
    h = (held or "").strip().lower()
    for k in ("license needed", "paused", "not published", "not held", "not a market", "too few"):
        if h == k or h.startswith(k + ":"):
            return k
    return "not held"


cols = tab["columns"]
ci_of = {c["key"]: i for i, c in enumerate(cols)}
seen, default = set(), []
for c in cols:
    if c["section"] not in seen:
        seen.add(c["section"])
        default.append(c["key"])

# ---- 1. the default view --------------------------------------------------------------------------------------------
print("== 1. the default view, restated from the place files")
v0 = drawn["view=allgrids"]
kinds = {}
for p in idx["places"]:
    kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
print("lead:", v0["lead"][:200])
print("restated lead counts:", len(idx["places"]), kinds, "floor", idx["ba_floor_mw"], idx["ba_floor_period"])
print("drawn columns:", [h["key"] for h in v0["heads"]] == default, [h["key"] for h in v0["heads"]])
print("drawn rows in the index's order:", [r["id"] for r in v0["rows"]] == [p["id"] for p in idx["places"]],
      "; table rows in the index's order:", [r["id"] for r in tab["rows"]] == [p["id"] for p in idx["places"]])
n_fig = n_word = n_blank = bad = 0
grid = []
for r in v0["rows"]:
    line = [r["id"]]
    for c in r["cells"]:
        pc = place_cell(r["id"], c["key"])
        unit = cols[ci_of[c["key"]]]["unit"]
        if pc is None:
            want_text, want_kind = "not held", "not held"
        elif pc.get("held") or pc.get("v") is None:
            k = kind_of(pc.get("held"))
            want_text, want_kind = ("" if k == "license needed" else k), k
        elif isinstance(pc["v"], (int, float)):
            want_text, want_kind = fig(pc["v"], unit), None
        else:
            want_text, want_kind = str(pc["v"]), None
        ok = c["text"] == want_text
        if want_kind is None:
            ok = ok and c["raw"] is not None and float(c["raw"]) == float(pc["v"])
            n_fig += 1
        elif want_kind == "license needed":
            ok = ok and c["license"] is not None
            n_blank += 1
        else:
            ok = ok and c["held"] == want_kind
            n_word += 1
        if not ok:
            bad += 1
            print("  DIFFERS", r["id"], c["key"], repr(c["text"]), "want", repr(want_text), want_kind)
        line.append(c["text"] if c["text"] else "[blank]")
    grid.append(line)
print(f"cells: {n_fig} figures, {n_word} words, {n_blank} blanks; differing: {bad}")
for line in grid:
    print("  " + " | ".join(line))

# ---- 2. table.json against the place files ---------------------------------------------------------------------------
print("\n== 2. table.json against the place files, all columns")
diff = n = 0
for row in tab["rows"]:
    for i, c in enumerate(cols):
        own = (row.get("cell") or {}).get(str(i)) or {}
        tv, th = row["v"][i], own.get("held")
        pc = place_cell(row["id"], c["key"]) or {}
        pv, ph = pc.get("v"), pc.get("held")
        n += 1
        same_v = (tv is None and pv is None) or (tv is not None and pv is not None and float(tv) == float(pv))
        same_h = kind_of(th) == kind_of(ph) if (th or ph) else True
        per = own.get("period") if own.get("period") is not None or own else None
        per = own.get("period", c.get("period")) if own else c.get("period")
        src = own.get("src", c.get("src")) if own else c.get("src")
        same_p = th is not None or pv is None or (per == pc.get("period") and src == pc.get("src"))
        if not (same_v and same_h and same_p):
            diff += 1
            if diff <= 15:
                print("  DIFFERS", row["id"], c["key"], "table", tv, th and th[:50], per, src, "| place", pv, ph and ph[:50], pc.get("period"), pc.get("src"))
print(f"{n} cells, {diff} differ (value, reason kind, or period and source)")

# ---- 3. holds ----------------------------------------------------------------------------------------------------------
print("\n== 3. holds")
leaks = []


def walk(o, path, pid):
    if isinstance(o, dict):
        if {"v", "held"} <= set(o) and "unit" in o:
            if o.get("held"):
                if o.get("v") is not None:
                    leaks.append((pid, path, "v", o["v"]))
                for part in ("trend", "years"):
                    t = o.get(part) or {}
                    if any(x is not None for x in (t.get("v") or [])):
                        leaks.append((pid, path, part, [x for x in t["v"] if x is not None][:3]))
        for k, v in o.items():
            walk(v, path + [k], pid)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, path + [i], pid)


for pid, fdoc in files.items():
    walk(fdoc["sections"], [], pid)
walk({"rows": tab["rows"]}, [], "table")
print("held cells carrying a figure, a month or a year:", len(leaks))
for l in leaks[:20]:
    print("  ", l)
for pid in ("op-isone", "op-nyiso", "op-miso", "op-pjm", "region-ne", "region-ny", "region-midw", "region-mida"):
    fdoc = files[pid]
    pr = fdoc["sections"]["price"]
    vals = [(h.get("hub_id"), h.get("market"), k, h[k].get("v")) for h in pr.get("hubs", []) for k in ("mean", "p95", "hours", "hours_over_100", "hours_below_0") if isinstance(h.get(k), dict) and h[k].get("v") is not None]
    srcs = {k: (s.get("license"), s.get("held")) for k, s in fdoc["sources"].items() if k.startswith("iso_prices") or k.startswith("ercot_prices")}
    dc = fdoc["sections"]["datacenters"]
    print(f"  {pid}: price status {str(pr.get('status'))[:40]!r}; figures in price hubs {len(vals)}; price sources (license, held) {srcs}; "
          f"datacenter list {len(dc.get('list') or [])}, facilities {dc.get('facilities_n', {}).get('v')}; spare.negative_price_hours {str(files[pid]['sections']['spare'].get('negative_price_hours', {}).get('held'))[:45]!r}")
print("  table.json sources with license public whose held is not null, or internal:",
      {k: (s.get("license"), (s.get("held") or "")[:40]) for k, s in tab["sources"].items() if s.get("license") != "public" or s.get("held")})
pub_held = []
for pid, fdoc in files.items():
    for k, s in fdoc["sources"].items():
        used_held = False
        # is the source key used by a cell held for a license?
        def uses(o):
            if isinstance(o, dict):
                if o.get("src") == k and kind_of(o.get("held")) in ("license needed", "paused") and o.get("held"):
                    return True
                return any(uses(v) for v in o.values())
            if isinstance(o, list):
                return any(uses(v) for v in o)
            return False
        if s.get("license") == "public" and not s.get("held") and uses(fdoc["sections"]):
            pub_held.append((pid, k))
print("  sources said public with no hold, whose cells are held for a license or a pause:", pub_held)

# ---- 4. each default column's hover ------------------------------------------------------------------------------------
print("\n== 4. the default columns' hovers")
for h in v0["heads"]:
    print(f"  {h['key']}: {h['tips'][0] if h['tips'] else ''} | links {h['links']}")
own_tips = [(r["id"], c["key"], c["tips"][0]) for r in v0["rows"] for c in r["cells"] if c["tips"] and not c["license"] and not c["held"]]
print("  figures with a hover of their own:", len(own_tips))
for t in own_tips[:6]:
    print("   ", t)
words = v0["allWords"] + " " + " ".join(v0["allTips"])
for w in ("UTC", "nominal", "dollars", "each hour's", "real dollars", "2026 dollars", "inflation", "local time", "clock"):
    print(f"  the word {w!r} in the default view's words and hovers: {w.lower() in words.lower()}")

# ---- 5. trends ---------------------------------------------------------------------------------------------------------
print("\n== 5. trends and years")
rows5 = []
for pid, fdoc in files.items():
    def cells_with_trend(o, path):
        if isinstance(o, dict):
            if "trend" in o and isinstance(o.get("trend"), dict):
                yield path, o
            for k, v in o.items():
                if k not in ("trend", "years"):
                    yield from cells_with_trend(v, path + [k])
        elif isinstance(o, list):
            for i, v in enumerate(o):
                yield from cells_with_trend(v, path + [i])
    for path, c in cells_with_trend(fdoc["sections"], []):
        t = c["trend"]
        tv = t.get("v") or []
        last12 = [x for x in tv[12:] if x is not None]
        held = [x for x in tv if x is not None]
        name = ".".join(str(p) for p in path)
        kind = "peak" if name.endswith("peak_mw") else "sum" if "curtailed" in name else "mean"
        check = None
        if c.get("v") is not None and len(last12) == 12:
            if kind == "peak":
                check = abs(max(last12) - c["v"]) <= 0.5
            elif kind == "sum":
                check = abs(sum(last12) - c["v"]) <= 0.5 + 1e-6 * abs(c["v"])
            else:
                check = min(last12) - 0.01 <= c["v"] <= max(last12) + 0.01
        y = c.get("years") or {}
        y25 = dict(zip(y.get("years") or [], y.get("v") or [])).get("2025")
        m25 = [x for m, x in zip(t.get("months") or [], tv) if m.startswith("2025-") and x is not None]
        ycheck = None
        if y25 is not None and len(m25) == 12:
            if kind == "peak":
                ycheck = abs(max(m25) - y25) <= 0.5
            elif kind == "sum":
                ycheck = abs(sum(m25) - y25) <= 0.5 + 1e-6 * abs(y25)
            else:
                ycheck = min(m25) - 0.01 <= y25 <= max(m25) + 0.01
        rng = (max(held) - min(held)) / abs(statistics.mean(held)) * 100 if len(held) >= 2 and statistics.mean(held) else None
        rows5.append((pid, name, c.get("v"), len(held), check, y25, ycheck, rng, kind))
print("cells with a trend:", len(rows5), "; held (all months null):", sum(1 for r in rows5 if r[3] == 0))
print("own figure agrees with its last 12 months (peak: the highest; sum: the sum; mean: inside the months):",
      sum(1 for r in rows5 if r[4] is True), "true,", sum(1 for r in rows5 if r[4] is False), "false,", sum(1 for r in rows5 if r[4] is None), "not testable")
for r in rows5:
    if r[4] is False:
        print("   FALSE", r)
print("2025 agrees with the months of 2025:", sum(1 for r in rows5 if r[6] is True), "true,", sum(1 for r in rows5 if r[6] is False), "false,", sum(1 for r in rows5 if r[6] is None), "not testable")
for r in rows5:
    if r[6] is False:
        print("   FALSE", r)
small = sorted([r for r in rows5 if r[7] is not None and r[3] >= 2], key=lambda r: r[7])
print("trends whose whole range is under 5 percent of their mean (drawn full height by the small chart):", sum(1 for r in small if r[7] < 5), "of", len(small))
for r in small[:8]:
    print(f"   {r[0]} {r[1]}: range {r[7]:.2f} percent of the mean, {r[3]} months")

# ---- 6. the order ------------------------------------------------------------------------------------------------------
print("\n== 6. the order, restated from the download")
allq = [q for q in drawn if q.startswith("view=allgrids&srsort=")]
agree = 0
for q in allq:
    key = q.split("srsort=")[1].split("&")[0]
    d = drawn[q]
    page = [r["id"] for r in d["rows"]]
    lines = [l for l in d["csv"].split("\n") if l and not l.startswith("#")]
    rd = list(csv.DictReader(io.StringIO("\n".join(lines))))
    file_order = {p["id"]: i for i, p in enumerate(idx["places"])}
    have = [r for r in rd if r[key] not in ("", None)]
    none = [r for r in rd if r[key] in ("", None)]
    try:
        have.sort(key=lambda r: (-float(r[key]), file_order[r["place_id"]]))
    except ValueError:
        print("  a word in a figure's column:", key)
    none.sort(key=lambda r: file_order[r["place_id"]])
    mine = [r["place_id"] for r in have + none]
    if mine == page:
        agree += 1
    else:
        print("  DIFFERS", key, page[:5], mine[:5])
print(f"orders restated from the CSV equal to the page's: {agree} of {len(allq)}")
csv0 = drawn["view=allgrids"]["csv"]
print("the default CSV's first lines:")
for l in csv0.split("\n")[:16]:
    print("   ", l[:230])
