#!/usr/bin/env python3
"""The findings hunt's drafts read again before a person reads them (chain 805, session 14505): a reading list.

Energy Research Warehouse (ERW). The audit of 26 November 2026 (docs/reviews/analysis-model-audit-2026-11-26.md) found
that the hunt's five tests let through drafts a reader would take wrongly: a step read as a trend (finding 6), a
mean of clock hours across midnight (finding 4), hours chosen by net load (finding 3), a held grid's figure
(finding 2). This file writes those findings as checks, adds four of the same
kind seen on 7 December (a year that leaves and comes back, a typical move near zero, years missing inside the window,
years that do not follow the two end years, a battery or storage word), and runs them over every draft of docs/findings. A draft with a flag is not wrong: the
flag names what a reader should look at before the sentence is used. A draft with no flag is not approved: only the
owner approves, at /internal/findings, having run the Stata himself (the ruling of 12 October 2026).

The rulings decided on 29 November 2026 (docs/reviews/rulings-decided-2026-11-29.md) hold here. "A floor of eight
years? No": fewer than eight full years is a note beside a draft (NOTES), never a flag, and keeps no draft off the
list. "Tight hours by demand? No": the flag says how the hours are chosen and changes nothing. "Which test against
chance? Left": no check here is one. The statistics block that ruling landed (deep/whole_hunt.py: the step-or-trend
shape, the claims counted over the whole hunt) is the lasting place for the shape; this file reads the same rule
(findings_common.step_or_trend) from each draft's yearly file, because no card of a deep draft held the block on
7 December.

Samuel's answers of 30 November 2026 (docs/reviews/for-samuel-2026-11-30.md) hold too. Answer 4: "Your hold covers
those grids' own prices. EIA publishes their demand, generation and carbon free of any license." So a draft that
names a held grid or its area on another publisher's rows carries a note (held_area), not a flag; a table that needs
a license is the flag. The answer names EIA's figures; a draft noted so on another table (the regional weather table,
FERC Form 714's filed forecasts) is covered by no answer, and the note says only what the words name. The two lists
still repeat no sentence and no yearly value of such a draft (its count of years, its strength and its p are kept):
the draft holds them.

It reads files of the repository only: the draft audit of 19 November (docs/reviews/findings-audit-2026-11-19: the
inventory, the verdict table, what a publisher already prints), the shortlist of forty, each draft's yearly CSV and
the ranking of 6 November. It reads no table, asks no service and no model, and changes no draft.

    python warehouse/analysis/findings/deep/review.py --out docs/reviews/findings-next-2026-12-07
        (and: --site site/data/findings_review.json --day "7 December 2026")

The order is the hunt's own (deep/rank.py): consequence + novelty + strength (3 at two typical yearly moves, else 2),
ties by the strength; at most two regions of one candidate (builder.MAX_PER_CANDIDATE).
"""

import argparse
import csv
import io
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FINDINGS = os.path.abspath(os.path.join(HERE, ".."))
ROOT = os.path.abspath(os.path.join(FINDINGS, "..", "..", ".."))
sys.path.insert(0, FINDINGS)
import findings_common as common  # noqa: E402

AUDIT = os.path.join("docs", "reviews", "findings-audit-2026-11-19")
SHORTLIST = os.path.join("docs", "reviews", "findings-shortlist-2026-11-19.md")
RANKED = os.path.join("docs", "reviews", "findings-ranked-2026-11-06.md")
DRAFTS = os.path.join("docs", "findings")
CONSEQUENCE = os.path.join("docs", "reviews", "findings-next-2026-12-07", "consequence_2026-11-19.csv")

NOTE_YEARS = 8           # finding 7's count (nine of the forty rest on six or seven years): a note, not a floor (ruled 29 November)
SPIKE_MOVES = 3.0        # a year that leaves and comes back: both moves around it larger than this many typical moves
ZERO_SHARE = 0.4         # this share of the yearly moves equal to zero: the typical move is near zero
P_TREND = 0.05           # a straight line through the full years (findings_common.trend_p, the weekly hunt's) above this
MAX_PER_CANDIDATE = 2    # builder.MAX_PER_CANDIDATE

# deep/rank.py's NOVELTY, by candidate (its main reads the review list over the network; nothing of it runs here)
NOVELTY = {"daily_spread": 2, "spread_4h": 2, "wide_spread_days": 2, "top_days_share": 2, "midday_discount": 2,
           "evening_premium": 2, "midday_minus_night": 2, "cheapest_hour": 2, "solar_midday_share": 2,
           "gas_evening_share": 2, "battery_fleet_mw": 1, "fleet_hours": 1}

# A held grid by its name, its EIA-930 code or the region EIA names for it (the audit's finding 2, drafts 8 and 9), and
# EIA's Midwest and Central regions by their region keys (MISO's and SPP's areas with smaller authorities). A note.
HELD_WORDS = re.compile(r"ISO New England|ISO-NE|\bISNE\b|NYISO|\bNYIS\b|New York Independent|\bMISO\b|Midcontinent|\bSPP\b|"
                        r"\bSWPP\b|Southwest Power Pool|New England|New York", re.I)
# the grids by name alone: "New York" and "New England" are EIA's regions only on EIA-930's tables, else a state or states
HELD_NAMES = re.compile(r"ISO New England|ISO-NE|\bISNE\b|NYISO|\bNYIS\b|New York Independent|\bMISO\b|Midcontinent|\bSPP\b|"
                        r"\bSWPP\b|Southwest Power Pool", re.I)
HELD_REGIONS = re.compile(r"New England|New York", re.I)
HELD_KEYS = re.compile(r"(^|_)(midw|cent)(_|$)", re.I)
EVENT_FAMILIES = {"events"}   # one event against other years: not a yearly series
BATTERY_WORDS = re.compile(r"batter|storage|\bBESS\b", re.I)
CLOCK_HOURS = re.compile(r"hour of the day|_hour$|^cheapest_hour|^peak_hour|dearest_hour")

FLAGS = {
    "audit": "the draft audit of 19 November did not pass it",
    "license": "a table that needs a license or is internal",
    "battery": "a battery or storage word",
    "no_claim": "the yearly file does not hold the claim's first and last year",
    "event": "an event study (one event against other years), not a yearly series: the checks of a trend do not read it",
    "step": "a step by the engine's own rule, written as a change between two years (finding 6)",
    "spike": "one year leaves and comes back",
    "flat": "the typical yearly move is near zero, so the strength divides by almost nothing",
    "gaps": "years missing inside the window",
    "no_trend": f"the years between do not follow the two end years: a straight line through them is not told from flat (p above {P_TREND})",
    "clock": "a mean of clock hours (finding 4): the measure is a circular mean since 29 November, and the draft's stored figure moves when the hunt next runs",
    "net_load": "hours chosen by net load, as the method note defines them (finding 3; ruled on 29 November to stay so)",
}

# Beside a draft, never a reason to leave it off the list.
NOTES = {
    "short": f"fewer than {NOTE_YEARS} full years (finding 7; no floor of eight years, ruled 29 November)",
    "one_a_year": "one observation a year: the test 'sample large enough' cannot fail",
    "held_area": "names a held grid or its area on another publisher's rows: EIA's are public by the answer of 30 November, which names no other publisher; the lists repeat no sentence and no yearly value of it",
    "big_year": "one year's move is larger than the whole change the sentence states",
}


def typical_move(values):
    """hunt.test_claim's typical yearly move: 1.4826 times the median absolute change between neighbouring years."""
    v = np.asarray([float(a) for a in values])
    return 1.4826 * float(np.median(np.abs(np.diff(v)))) if len(v) >= 2 else 0.0


def spikes(years, values, moves=SPIKE_MOVES):
    """The years that leave and come back: the move into the year and the move out of it are each larger than
    `moves` typical yearly moves and point opposite ways. The first and last year are never one."""
    sp = typical_move(values)
    if sp <= 0:
        return []
    v = [float(a) for a in values]
    return [years[i] for i in range(1, len(v) - 1)
            if abs(v[i] - v[i - 1]) > moves * sp and abs(v[i + 1] - v[i]) > moves * sp and (v[i] - v[i - 1]) * (v[i + 1] - v[i]) < 0]


def measure(years, values):
    """What the checks read from a claim's full years, first to last: the hunt's own change, typical move and strength,
    the engine's step-or-trend verdict (findings_common.step_or_trend, the weekly hunt's), and the four counts."""
    v = [float(a) for a in values]
    sp = typical_move(v)
    d = np.abs(np.diff(v))
    shape = common.step_or_trend(list(years), v)
    return {"years": len(v), "first_year": int(years[0]), "last_year": int(years[-1]), "first": v[0], "last": v[-1], "change": v[-1] - v[0],
            "typical_move": sp, "strength": (abs(v[-1] - v[0]) / sp) if sp > 0 else None,
            "shape": None if shape is None else ("step" if shape["step_better"] else "trend"),
            "break_year": shape["break_year"] if shape and shape["step_better"] else None,
            "p_trend": common.trend_p(list(years), v),
            "spike_years": spikes(list(years), v), "zero_moves": float((d == 0).mean()) if len(d) else 0.0,
            "gaps": (int(years[-1]) - int(years[0]) + 1) - len(v),
            "largest_move_share": (float(d.max()) / abs(v[-1] - v[0])) if len(d) and v[-1] != v[0] else None,
            "largest_move_year": int(years[int(d.argmax()) + 1]) if len(d) else None}


def flags(m, candidate="", text="", verdict="passed", license="public", event=False):
    """The keys of FLAGS a draft carries. `m` is measure()'s result, or None when the yearly file does not hold the claim.
    An event draft carries `event` and none of the checks of a yearly series."""
    out = []
    if verdict not in ("passed", "passed after a fix"):
        out.append("audit")
    if license not in ("public", ""):
        out.append("license")
    if BATTERY_WORDS.search(text):
        out.append("battery")
    if event:
        out.append("event")
    elif m is None:
        out.append("no_claim")
    else:
        if m["shape"] == "step":
            out.append("step")
        if m["spike_years"]:
            out.append("spike")
        if m["zero_moves"] >= ZERO_SHARE or m["strength"] is None:
            out.append("flat")
        if m["gaps"] > 0:
            out.append("gaps")
        if m["p_trend"] is None or m["p_trend"] > P_TREND:
            out.append("no_trend")
    if CLOCK_HOURS.search(candidate) or "hour of the day" in text:
        out.append("clock")
    if candidate.startswith("tight_") or "tightest hours" in text:
        out.append("net_load")
    return out


def held_area(text="", region="", tables="eia930"):
    """True when the words name a held grid, or (on EIA-930's tables and the weather by EIA's regions) the region EIA
    names for one, or the region key is EIA's Midwest or Central. New York as a state (Census, a tariff) is not one."""
    eia = "eia930" in tables or "region_weather" in tables
    return bool(HELD_NAMES.search(text) or (eia and (HELD_REGIONS.search(text) or HELD_KEYS.search(region))))


def notes(m, one_a_year=False, text="", region="", event=False, tables="eia930"):
    """The keys of NOTES a draft carries."""
    out = []
    if m is not None and not event and m["years"] < NOTE_YEARS:
        out.append("short")
    if one_a_year and not event:
        out.append("one_a_year")
    if held_area(text, region, tables):
        out.append("held_area")
    if m is not None and not event and m["largest_move_share"] is not None and m["largest_move_share"] > 1.0:
        out.append("big_year")
    return out


def read_yearly(path):
    """A draft's yearly file as (year, value, observations, full year) rows. The '#' lines at its top are counted and
    skipped by count: a filter on '#' would cut a data row that holds the character."""
    lines = io.open(path, encoding="utf-8", newline="").read().splitlines()
    k = 0
    while k < len(lines) and lines[k].startswith("#"):
        k += 1
    out = []
    for r in csv.DictReader(lines[k:]):
        try:
            n = r.get("n_observations")
            out.append((int(float(r["year"])), float(r["value"]), float(n) if n not in (None, "") else None,
                        str(r.get("full_year", "1")).strip() in ("1", "1.0", "True", "true")))
        except (ValueError, KeyError, TypeError):
            continue
    return out


def claim_years(rows, first_year, last_year):
    """The full years from the claim's first to its last, or None when either end is not a full year of the file."""
    full = [(y, v, n) for y, v, n, f in rows if f and first_year <= y <= last_year]
    if len(full) < 2 or full[0][0] != first_year or full[-1][0] != last_year:
        return None
    return full


def _rows(path):
    with io.open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _read(path):
    return io.open(path, encoding="utf-8").read()


def ranking(root=ROOT):
    """consequence and novelty by draft id, from the ranking of 6 November and its two renewals (a later row wins)."""
    out = {}
    p = os.path.join(root, RANKED)
    if not os.path.exists(p):
        return out
    for line in _read(p).splitlines():
        m = re.search(r"score \d+ \(consequence (\d), novelty (\d), strength \d; [\d.,]+ typical moves\).*`(scan-deep-[0-9a-f]+)`", line)
        if m:
            out[m.group(3)] = (int(m.group(1)), int(m.group(2)))
        t = re.match(r"\| \d+ \| \d+ \| (\d) \| (\d) \| \d \| [\d.,]+ \| .*`(scan-deep-[0-9a-f]+)` \|", line)
        if t:
            out[t.group(3)] = (int(t.group(1)), int(t.group(2)))
    return out


def consequences(root=ROOT):
    """consequence by draft id for the drafts of 19 November (chain 502), which the ranking of 6 November does not
    hold: CONSEQUENCE, copied on 7 December 2026 from each draft's own card (`card.hunt.consequence` of
    runs/deep/2026-11-19/<family>/<draft>.json on the data machine, the value builder.candidate was given). Two
    families name a candidate alike with different counts, so the count is kept by draft, not by candidate."""
    p = os.path.join(root, CONSEQUENCE)
    if not os.path.exists(p):
        return {}
    lines = _read(p).splitlines()
    k = 0
    while k < len(lines) and lines[k].startswith("#"):
        k += 1
    return {r["draft_id"]: int(r["consequence"]) for r in csv.DictReader(lines[k:])}


def drafts(root=ROOT):
    """Every draft of the inventory as one row: what the draft audit found, the checks' measures, and the flags."""
    aud = os.path.join(root, AUDIT)
    inv = _rows(os.path.join(aud, "inventory.csv"))
    known = {r["slug"]: r["result"] for r in _rows(os.path.join(aud, "partc.csv"))}
    verdict = {}
    for line in _read(aud + ".md").splitlines():
        m = re.match(r"\| [a-z_0-9]+ \| \[([a-z0-9-]+)\]\(", line)
        if m:
            cells = [c.strip() for c in line.split(" | ")]
            verdict[m.group(1)] = cells[-2] if len(cells) >= 3 else ""
    forty = set(re.findall(r"docs/findings/[a-z_0-9]+/([a-z0-9-]+)\.png", _read(os.path.join(root, SHORTLIST))))
    ranked, cons = ranking(root), consequences(root)
    out = []
    for r in inv:
        slug, fam, did, cand = r["slug"], r["family"], r["draft_id"], r["candidate"]
        text = " ".join([r["title"], r["sentence"], r["region"]])
        m = None
        ends = re.match(r"\s*(\d{4}) [-\d.]+, (\d{4}) ", r.get("expected") or "")
        p = os.path.join(root, DRAFTS, fam, slug + ".csv")
        obs = None
        if ends and os.path.exists(p):
            full = claim_years(read_yearly(p), int(ends.group(1)), int(ends.group(2)))
            if full:
                m = measure([y for y, _, _ in full], [v for _, v, _ in full])
                ns = [n for _, _, n in full if n is not None]
                obs = int(min(ns)) if ns else None
        c, nov = ranked.get(did, (cons.get(did), NOVELTY.get(cand, 3)))
        st = None if m is None or m["strength"] is None else (3 if m["strength"] >= 2.0 else 2)
        event = fam in EVENT_FAMILIES
        fl = flags(m, cand, text, verdict.get(slug, ""), r["license"], event)
        row = {"family": fam, "slug": slug, "draft_id": did, "chain": r["chain"], "candidate": cand, "region": r["region"],
               "in_forty": "yes" if slug in forty else "no", "verdict": verdict.get(slug, ""), "known": known.get(slug, ""),
               "license": r["license"], "consequence": c if c is not None else "", "novelty": nov,
               "rank_sum": (c + nov + st) if (c is not None and st is not None) else "",
               "flags": ";".join(fl), "notes": ";".join(notes(m, obs is not None and obs <= 1, text, r["region"], event, r["tables"])),
               "one_observation_a_year": "yes" if obs is not None and obs <= 1 else "no",
               "tables": r["tables"], "sentence": r["sentence"]}
        for k in ("first_year", "last_year", "years", "first", "last", "change", "typical_move", "strength", "shape", "break_year", "p_trend", "zero_moves", "gaps", "largest_move_share", "largest_move_year"):
            v = "" if m is None or m[k] is None else m[k]
            row[k] = round(v, 6) if isinstance(v, float) else v
        row["spike_years"] = "" if m is None else ";".join(str(y) for y in m["spike_years"])
        out.append(row)
    return out


def reading_list(rows):
    """The drafts outside the forty with no flag, in the hunt's order, at most two regions a candidate."""
    clean = [r for r in rows if r["in_forty"] == "no" and not r["flags"]]
    clean.sort(key=lambda r: (-(r["rank_sum"] or 0), -float(r["strength"] or 0), r["draft_id"]))
    seen, kept = {}, []
    for r in clean:
        seen[r["candidate"]] = seen.get(r["candidate"], 0) + 1
        if seen[r["candidate"]] <= MAX_PER_CANDIDATE:
            kept.append(r)
    return clean, kept


COLS = ["family", "slug", "draft_id", "chain", "candidate", "region", "in_forty", "verdict", "known", "license", "consequence", "novelty", "rank_sum",
        "first_year", "last_year", "years", "first", "last", "change", "typical_move", "strength", "shape", "break_year", "p_trend", "spike_years", "zero_moves",
        "gaps", "largest_move_share", "largest_move_year", "one_observation_a_year", "flags", "notes", "tables", "sentence"]


FIGURES = ("first", "last", "change", "typical_move")
NOT_REPEATED = "(not repeated here: the draft holds it)"


def withheld(row):
    """A draft on a table that needs a license, one that names a held grid or its area, or one with a battery or
    storage word: its row keeps its flags, notes and counts of years, and repeats neither its sentence nor its figures."""
    return bool({"license", "battery"} & set(row["flags"].split(";"))) or "held_area" in row.get("notes", "").split(";")


def write_csv(path, rows, head, cols=COLS):
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        for h in head:
            f.write("# " + h + "\n")
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols} if not withheld(r) else
                       {k: (NOT_REPEATED if k == "sentence" else "" if k in FIGURES else r.get(k, "")) for k in cols})


def site_file(rows, kept, day):
    """What /internal/findings draws beside each draft (site/data/findings_review.json): by draft id, the flags' keys,
    the years, the shape and the place on the reading list. No sentence and no figure: the page has the draft's own."""
    order = {r["draft_id"]: i for i, r in enumerate(kept, 1)}
    clean40 = sum(1 for r in rows if r["in_forty"] == "yes" and not r["flags"])
    clean = sum(1 for r in rows if r["in_forty"] == "no" and not r["flags"])
    out = {"made": day, "made_by": "warehouse/analysis/findings/deep/review.py",
           "audit": "docs/reviews/analysis-model-audit-2026-11-26.md", "doc": "docs/reviews/findings-next-2026-12-07.md",
           "rulings": "docs/reviews/rulings-decided-2026-11-29.md",
           "flags": FLAGS, "notes": NOTES, "counts": {"drafts": len(rows), "forty_no_flag": clean40, "rest_no_flag": clean, "listed": len(kept)},
           "list": [r["draft_id"] for r in kept], "drafts": {}}
    for r in rows:
        out["drafts"][r["draft_id"]] = {
            "flags": [k for k in r["flags"].split(";") if k], "notes": [k for k in r["notes"].split(";") if k],
            "years": r["years"] if r["years"] != "" else None,
            "first_year": r["first_year"] if r["first_year"] != "" else None, "last_year": r["last_year"] if r["last_year"] != "" else None,
            "shape": r["shape"] or None, "break_year": r["break_year"] or None,
            "p_trend": round(float(r["p_trend"]), 4) if r["p_trend"] != "" else None,
            "spike_years": r["spike_years"], "order": order.get(r["draft_id"], 0)}
    return out


def counts(rows):
    """For each flag, how many of the forty and how many of the other drafts carry it."""
    out = {}
    for key in FLAGS:
        out[key] = (sum(1 for r in rows if r["in_forty"] == "yes" and key in r["flags"].split(";")),
                    sum(1 for r in rows if r["in_forty"] == "no" and key in r["flags"].split(";")))
    return out


def note_counts(rows):
    """For each note, how many of the forty and how many of the other drafts carry it."""
    return {key: (sum(1 for r in rows if r["in_forty"] == "yes" and key in r["notes"].split(";")),
                  sum(1 for r in rows if r["in_forty"] == "no" and key in r["notes"].split(";"))) for key in NOTES}


def main(argv=None):
    ap = argparse.ArgumentParser(description="The hunt's drafts with the audit's checks as flags, and a reading list.")
    ap.add_argument("--out", help="the folder the two CSV files are written to (docs/reviews/findings-next-<day>); none: print only")
    ap.add_argument("--day", default="", help="the day the list is made, for the files' first lines")
    ap.add_argument("--site", help="also write what /internal/findings draws beside each draft (site/data/findings_review.json)")
    a = ap.parse_args(argv)
    rows = drafts()
    clean, kept = reading_list(rows)
    print(f"drafts {len(rows)}; the forty {sum(1 for r in rows if r['in_forty'] == 'yes')}; with no flag: {sum(1 for r in rows if r['in_forty'] == 'yes' and not r['flags'])} of the forty, {len(clean)} of the rest; listed at two regions a candidate: {len(kept)}")
    for key, (a40, rest) in counts(rows).items():
        print(f"  {key}: the forty {a40}, the rest {rest}  ({FLAGS[key]})")
    for key, (a40, rest) in note_counts(rows).items():
        print(f"  note {key}: the forty {a40}, the rest {rest}  ({NOTES[key]})")
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        src = "warehouse/analysis/findings/deep/review.py from the draft audit of 19 November 2026, each draft's yearly CSV and the ranking of 6 November"
        write_csv(os.path.join(a.out, "all_drafts.csv"), rows,
                  [f"Energy Research Warehouse (ERW): every draft of docs/findings with the checks of the audit of 26 November 2026 as flags{', made ' + a.day if a.day else ''}",
                   "Made by " + src, "Nothing here is approved. A flag names what to look at; it does not say the figure is wrong. No table was read."])
        for i, r in enumerate(kept, 1):
            r["order"] = i
        write_csv(os.path.join(a.out, "reading_list.csv"), kept,
                  [f"Energy Research Warehouse (ERW): the drafts outside the forty with no flag, at most two regions a candidate, in the hunt's own order{', made ' + a.day if a.day else ''}",
                   "Made by " + src, "Nothing here is approved: each is a draft until the owner approves it at /internal/findings. No table was read."],
                  cols=["order"] + COLS)
        print(f"written: {a.out}/all_drafts.csv ({len(rows)} rows), {a.out}/reading_list.csv ({len(kept)} rows)")
    if a.site:
        with io.open(a.site, "w", encoding="utf-8", newline=chr(10)) as f:
            json.dump(site_file(rows, kept, a.day), f, ensure_ascii=False, indent=1, sort_keys=True)
            f.write(chr(10))
        print(f"written: {a.site}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
