#!/usr/bin/env python3
"""D3, parts 5 (the list) and 6: the latest day's drafts as the scanner wrote them, and the daily chart's candidates.

Reads only:
  C:/Users/Shared/Documents/erw/runs/scanner/<latest>/{drafts,flags,daily_chart,scan_summary}.json
  C:/Users/Shared/Documents/erw/warehouse/metadata/{coverage,license_status}.csv
  C:/Users/Shared/Documents/erw/docs/digest/charts/*.json                 (which chart each Digest showed)
A series of ISO-NE, MISO, NYISO or SPP is written "held grid" and none of its figures is printed.
The pure functions rank, readable, degenerate, record_jump and the filters of choose are COPIED from
warehouse/analysis/findings/daily_chart.py (nothing of that module is imported: it can publish).
"""
import csv
import json
import os
import re
import sys
import collections

BASE = "C:/Users/Shared/Documents/erw/runs/scanner"
META = "C:/Users/Shared/Documents/erw/warehouse/metadata"
CHARTS = "C:/Users/Shared/Documents/erw/docs/digest/charts"
OUT_DIR = "C:/Users/Shared/Documents/erw/warehouse/output"

# copied from daily_chart.py (lines 62 to 82 of the copy in C:/Users/Shared/Documents/erw)
FIRST = ("record", "negative")
MAX_FLAGS, MAX_WATCH = 25, 12
RECORD_JUMP = 0.25
STRENGTH_FLOOR = 1.5
STRENGTH_CAP = 50.0
UNREADABLE = re.compile(r"[:_]|\b[A-Z0-9]{6,}\b")
HELD = ("nyiso", "spp")

HELD_GRID_TABLE = re.compile(r"(^|_)(isone|iso_ne|nyiso|miso|spp)(_|$)")
HELD_GRID_ENTITY = re.compile(r"(?i)^(isone|iso-ne|iso_ne|nyiso|miso|spp)(:|$)|eia930:(MISO|SWPP|NYIS|ISNE)\b|\biso:(isone|nyiso|miso|spp)\b")
HELD_GRID_WORD = re.compile(r"(?i)\b(iso-ne|isone|iso new england|nyiso|new york iso|miso|midcontinent|southwest power pool)\b|\bSPP\b")


def held_grid(table, series, text="", cov_iso=""):
    """Why a series is a held grid's (ISO-NE, MISO, NYISO, SPP), or '' when nothing says so."""
    why = []
    if HELD_GRID_TABLE.search(table or ""):
        why.append("table name")
    for c in ("entity", "ba", "x_to_ba", "node", "market"):
        v = str((series or {}).get(c, ""))
        if v and (HELD_GRID_ENTITY.search(v) or re.fullmatch(r"(?i)(isone|nyiso|miso|spp|swpp|nyis|isne)", v) or re.match(r"(?i)(isone|nyiso|miso|spp)_", v)):
            why.append(f"{c}={v}")
    iso = {x.strip().lower() for x in (cov_iso or "").split(";") if x.strip()}
    if iso and iso <= {"iso-ne", "isone", "miso", "nyiso", "spp"}:
        why.append(f"coverage iso {cov_iso}")
    if text and HELD_GRID_WORD.search(text):
        why.append("words of the text")
    return "; ".join(why)


def read_csv_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(ln for ln in f if not ln.startswith("#")))


def load(day, name):
    with open(os.path.join(BASE, day, name), encoding="utf-8") as f:
        return json.load(f)


def rank(flags):
    return sorted(flags, key=lambda f: (0 if f["rule"] in FIRST else 1, -float(f["strength"]), f["id"]))


def series_name(c):
    return str(c.get("fact", "")).split(": ")[0]


def readable(c):
    return not UNREADABLE.search(re.sub(r"\s*\([^)]*\)", "", series_name(c)))


def degenerate(c):
    try:
        return float((c.get("flag") or {}).get("strength", 0)) > STRENGTH_CAP
    except (TypeError, ValueError):
        return False


def record_jump(c):
    fl = c.get("flag") or {}
    if c.get("source") != "scanner" or fl.get("rule") != "record":
        return None
    try:
        v, old = float(fl["value"]), float((fl.get("compared") or {})["old_record"])
    except (KeyError, TypeError, ValueError):
        return None
    if old == 0:
        return 0.0 if v == 0 else float("inf")
    return abs(v - old) / abs(old)


def main():
    days = sorted(d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)))
    latest = days[-1]
    cov = {r["table"]: r for r in read_csv_rows(os.path.join(META, "coverage.csv"))}
    lic = read_csv_rows(os.path.join(META, "license_status.csv"))
    drafts = load(latest, "drafts.json")
    flags = load(latest, "flags.json")
    print(f"PART 5: the drafts of {latest} ({os.path.join(BASE, latest, 'drafts.json')}): {len(drafts)}")
    for i, d in enumerate(drafts, 1):
        fl, card = d["flag"], d["card"]
        t = d["table_name"]
        c = cov.get(t, {})
        hg = held_grid(t, fl["series"], card.get("subtitle", "") + " " + fl.get("label", ""), c.get("iso", ""))
        on_disk = os.path.exists(os.path.join(OUT_DIR, t + ".csv"))
        print("-" * 110)
        print(f"draft {i}: id {d['id']}")
        print(f"  rule: {d['rule']}   table: {t}   (coverage.csv: iso {c.get('iso', '?')!r}, interval {c.get('interval', '?')!r}, license {c.get('license', '?')!r}, tier {c.get('tier', '?')!r}, derived {c.get('derived', '?')!r})")
        print(f"  table file in warehouse/output: {'yes' if on_disk else 'NO'}" + (f", {os.path.getsize(os.path.join(OUT_DIR, t + '.csv'))} bytes" if on_disk else ""))
        print(f"  series: {json.dumps(fl['series'], ensure_ascii=False)}")
        print(f"  entity: {fl['series'].get('entity')}   variable: {fl['series'].get('variable')}   geo: {fl.get('geo')!r}   source: {fl.get('source')!r}")
        print(f"  flagged date: {d['flag_date']}   window: {fl.get('window')}   direction: {fl.get('direction')}   statistic: {fl.get('statistic')}   scan date: {fl.get('scan_date')}")
        if hg:
            print(f"  HELD GRID ({hg}): no figure of it is printed here")
            print(f"  headline: {card.get('title')}")
            continue
        print(f"  held grid: no (nothing in the table, the key or the words names ISO-NE, MISO, NYISO or SPP)")
        print(f"  headline: {card.get('title')}")
        print(f"  sentence (card.subtitle): {card.get('subtitle')}")
        for co in card.get("callouts", []):
            print(f"  callout: {json.dumps(co, ensure_ascii=False)}")
        print(f"  value: {d['value']!r} {fl.get('unit')}   strength: {d['strength']}")
        print(f"  threshold: {json.dumps(fl['threshold'], ensure_ascii=False)}")
        print(f"  compared: {json.dumps(fl['compared'], ensure_ascii=False)}")
        print(f"  history: {json.dumps(fl['history'])}   note: {fl.get('note')!r}")
        print(f"  footnote: {card.get('footnote')}")
        print(f"  full_card: {json.dumps(card.get('scanner', {}).get('full_card'))}   publisher figure on the card: {json.dumps(card.get('publisher')) if 'publisher' in card else 'none'}")
    print()
    print("drafts by rule:", dict(collections.Counter(d["rule"] for d in drafts)), " by table:", dict(collections.Counter(d["table_name"] for d in drafts)))
    ids = {f["id"]: f for f in flags}
    print("each draft is a flag of flags.json marked draft:", all(d["id"] in ids and ids[d["id"]].get("draft") for d in drafts))
    strongest = sorted(flags, key=lambda f: -f["strength"])
    print("the day's flags by strength, first 14 (the caps of scanner.yaml: 12 a day, 3 a table, 5 a rule, 1 an entity and rule):")
    for f in strongest[:14]:
        hg = held_grid(f["table"], f["series"], f.get("label", ""), cov.get(f["table"], {}).get("iso", ""))
        print(f"  strength {f['strength'] if not hg else 'held grid'}  {f['rule']}  {f['table']}  draft={f.get('draft')}  date {f['date']}")
    print("first held day on which each draft's id appears in a drafts.json:")
    for d in drafts:
        first = next((dd for dd in days if any(x["id"] == d["id"] for x in load(dd, "drafts.json"))), None)
        n = sum(1 for dd in days if any(x["id"] == d["id"] for x in load(dd, "drafts.json")))
        print(f"  {d['id']} ({d['table_name']}, {d['flag_date']}): first {first}, in drafts.json on {n} of {len(days)} days")

    print()
    print("=" * 110)
    print(f"PART 6: the daily chart's candidates of {latest} ({os.path.join(BASE, latest, 'daily_chart.json')})")
    dc = load(latest, "daily_chart.json")
    cands = dc["candidates"]
    print(f"keys of the file: {list(dc)}; day {dc['day']}, computed_at {dc['computed_at']}; candidates {len(cands)}: {dict(collections.Counter(c.get('source') for c in cands))}")
    print(f"keys of a scanner candidate: {list(cands[0])}")
    w0 = next((c for c in cands if c.get("source") == "watch"), None)
    if w0:
        print(f"keys of a watch candidate: {list(w0)}")
    # the path from the day's flags to the candidates, by the copied rule of from_flags
    needed = {r["table"] for r in lic if r.get("status") == "license needed"}
    ok = {t for t, r in cov.items() if r.get("license") == "public" and str(r.get("iso", "")).lower() not in HELD} - needed
    elig = [f for f in rank(flags) if f["table"] in ok and str(f["series"].get("entity", "")).split(":")[0].lower() not in HELD
            and not (f["rule"] == "pair" and f["compared"].get("x_table") not in ok)]
    not_ok = collections.Counter(f["table"] for f in flags if f["table"] not in ok)
    print(f"the day's flags: {len(flags)}; in a table a chart may read (coverage public, not 'license needed' in license_status.csv, iso not {HELD}) and not a held series: {len(elig)}; "
          f"left out by table: {dict(not_ok)}")
    print(f"the first {MAX_FLAGS} by the rule's rank become candidates; the file holds {sum(1 for c in cands if c.get('source') == 'scanner')}; "
          f"same ids in the same order as my copy of the rule: {[c['key'] for c in cands if c.get('source') == 'scanner'] == [f['id'] for f in elig[:MAX_FLAGS]]}")
    print(f"so the scanner candidates are {MAX_FLAGS} of {len(elig)} eligible flags of {len(flags)} raised; {len(elig) - MAX_FLAGS} eligible flags are below the cut")
    used = {}
    for fn in sorted(os.listdir(CHARTS)):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.json", fn):
            with open(os.path.join(CHARTS, fn), encoding="utf-8") as fh:
                r = json.load(fh)
            if r.get("key") and not r.get("proof"):
                used[r["key"]] = fn[:10]
    with open(os.path.join(CHARTS, "held.json"), encoding="utf-8") as fh:
        held_file = json.load(fh)
    waited = {k for k, v in held_file.items() if isinstance(v, dict) and str(v.get("held_on", "")) < latest}
    print(f"Digest chart records in {CHARTS}: {len(used)} keys shown (not proofs), the newest record {max(used.values())}; held.json: {len(held_file)} keys, {len(waited)} held before {latest}")
    print()
    print("the candidates, in the file's order (a held grid's fact is not printed; watch facts are the watch list's own sentences):")
    print("  rank source  rule    strength/score  table                                   readable  past cap 50  under floor 1.5  record jump  shown before  key")
    n_pass = []
    for c in cands:
        fl = c.get("flag") or {}
        hg = held_grid(c.get("table", ""), fl.get("series") or {}, c.get("fact", ""), cov.get(c.get("table", ""), {}).get("iso", ""))
        if c.get("source") == "scanner":
            j = record_jump(c)
            weak = float(fl.get("strength", 0)) < STRENGTH_FLOOR
            row = (c.get("rank"), "scanner", fl.get("rule"), fl.get("strength") if not hg else "held grid", c.get("table"), readable(c), degenerate(c), weak,
                   ("none" if j is None else f"{100 * j:.0f}%" + (" waits" if j > RECORD_JUMP and c["key"] not in waited else "")) if not hg else "held grid", used.get(c["key"], "no"), c["key"])
            if readable(c) and not degenerate(c) and not weak:
                n_pass.append(c)
        else:
            row = (c.get("rank"), "watch", "-", c.get("score") if not hg else "held grid", c.get("table"), readable(c), "-", "-", "-", used.get(c["key"], "no"), c["key"])
        print("  " + "  ".join(str(x) for x in row))
        print("        fact: " + ("HELD GRID (" + hg + "): not printed" if hg else str(c.get("fact"))))
    sc = [c for c in cands if c.get("source") == "scanner"]
    wc = [c for c in cands if c.get("source") == "watch"]
    print()
    print(f"scanner candidates: {len(sc)}; with a plain name (readable): {sum(1 for c in sc if readable(c))}; past the cap of {STRENGTH_CAP:g} among the readable: {sum(1 for c in sc if readable(c) and degenerate(c))}; "
          f"under the floor of {STRENGTH_FLOOR}: {sum(1 for c in sc if float(c['flag'].get('strength', 0)) < STRENGTH_FLOOR)}; readable, under the cap and over the floor: {len(n_pass)}")
    for c in n_pass:
        j = record_jump(c)
        print(f"   passes the three filters: rank {c['rank']} {c['key']} {c['table']}; shown before: {used.get(c['key'], 'no')}; record jump {'none' if j is None else f'{100 * j:.0f} percent'}; held before {latest}: {c['key'] in waited}")
    print(f"watch candidates: {len(wc)}; readable: {sum(1 for c in wc if readable(c))}; shown before: {sum(1 for c in wc if c['key'] in used)}; readable and not shown before: {[(c['rank'], c['key'], c.get('score')) for c in wc if readable(c) and c['key'] not in used]}")
    print()
    print("rank 1 of the file:", cands[0]["key"], cands[0]["table"], "rule", cands[0]["flag"]["rule"], "strength", cands[0]["flag"]["strength"], "readable", readable(cands[0]), "past the cap", degenerate(cands[0]))
    print()
    print("my copy of the rule choose(), WITHOUT the day's stories (relevance) and WITHOUT the dismissed drafts (both are not on this disk for this day):")
    fl_c = [c for c in sc if readable(c) and not degenerate(c) and float(c["flag"].get("strength", 0)) >= STRENGTH_FLOOR]
    fl_c.sort(key=lambda c: (0 if c["flag"]["rule"] in FIRST else 1, -float(c["flag"]["strength"]), c["key"]))
    heldk = [c["key"] for c in fl_c if c["key"] not in used and (record_jump(c) is not None and record_jump(c) > RECORD_JUMP and c["key"] not in waited)]
    pick = next((c for c in fl_c if c["key"] not in used and c["key"] not in heldk), None)
    if pick is None:
        w_c = sorted([c for c in wc if readable(c)], key=lambda c: (-float(c.get("score", 0)), -float(c.get("z", 0)), c["key"]))
        pick = next((c for c in w_c if c["key"] not in used), None)
        print(f"  no scanner flag is left ({len(fl_c)} pass the filters, {sum(1 for c in fl_c if c['key'] in used)} of them shown before, {len(heldk)} held a day by the record guard); the watch list's first readable change not shown before:")
    if pick is None:
        print("  nothing: every candidate was shown before, held or passed over")
    else:
        print(f"  {pick['source']} rank {pick.get('rank')} key {pick['key']} table {pick.get('table')}" + (f" score {pick.get('score')}" if pick["source"] == "watch" else f" strength {pick['flag']['strength']}"))
        print(f"  fact: {pick.get('fact')}")
        print(f"  watch candidates with a score at or above this one's: {sum(1 for c in wc if float(c.get('score', 0)) >= float(pick.get('score', 0)))} of {len(wc)}" if pick["source"] == "watch" else "")
    print()
    print("what the Digests on disk record (docs/digest/charts/<date>.json), the last five:")
    for fn in sorted(f for f in os.listdir(CHARTS) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.json", f))[-5:]:
        with open(os.path.join(CHARTS, fn), encoding="utf-8") as fh:
            r = json.load(fh)
        print(f"  {fn}: source {r.get('source')}, key {r.get('key')}, table {r.get('table')}, proof {r.get('proof', False)}")
        print(f"      why: {r.get('why')}")
        print(f"      candidates_from: {r.get('candidates_from')}")
        n = r.get("numbers") or {}
        print(f"      numbers: score {n.get('score')}, earlier {n.get('earlier')}, as_large {n.get('as_large')}; relevance {json.dumps(r.get('relevance'))[:200]}")
    print()
    print("the watch candidates' scores of the latest day (the share of the measure's own earlier changes that the newest exceeds):")
    print("  ", sorted((float(c.get("score", 0)) for c in wc), reverse=True))
    print("daily_chart.json held on", sum(1 for d in days if os.path.exists(os.path.join(BASE, d, "daily_chart.json"))), "of", len(days), "days; candidates a day over the last 7 days held:",
          [(d, len(load(d, "daily_chart.json")["candidates"])) for d in days[-7:] if os.path.exists(os.path.join(BASE, d, "daily_chart.json"))])
    return 0


if __name__ == "__main__":
    sys.exit(main())
