#!/usr/bin/env python3
"""D1: what the three d1 scripts share. Reads only; writes nothing.

slug() is copied from warehouse/analysis/findings/deep/builder.py (lines 88 to 89), not imported: importing builder
imports hunt and the lock, which this reader does not call.
"""
import json
import os
import re

W2 = "C:/Users/Shared/Documents/erw-w2"
ERW = "C:/Users/Shared/Documents/erw"
DEEP = W2 + "/runs/deep/2026-11-19"
FINDINGS = W2 + "/docs/findings"
# builder.run writes these reasons (builder.py lines 299 and 305)
BLOCKED = "a grid that needs a license or is held: never drafted"
NO_CLAIM = "no claim: fewer than two full years, or no change"
# warehouse/analysis/findings/deep/whole_hunt.py, EVENT_STUDIES: families that test an event or a filing, not a trend
EVENT_STUDIES = {"events", "large_load", "large_load_size"}


def slug_of(candidate, region):
    return re.sub(r"[^a-z0-9]+", "-", f"{candidate}-{region}".lower()).strip("-")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def folders():
    return sorted(x for x in os.listdir(DEEP) if os.path.isdir(os.path.join(DEEP, x)))


def family_json(folder):
    """The one family file of a run folder (its name is not always the folder's: large_load_size holds large_load.json)."""
    d = os.path.join(DEEP, folder)
    tops = sorted(f for f in os.listdir(d) if f.endswith(".json") and not f.startswith("scan-deep-"))
    if len(tops) != 1:
        raise SystemExit(f"{folder}: expected one family file, found {tops}")
    return tops[0], load(os.path.join(d, tops[0]))


def draft_files(folder):
    d = os.path.join(DEEP, folder)
    return sorted(f for f in os.listdir(d) if re.fullmatch(r"scan-deep-[0-9a-f]{12}\.json", f))


def counts(j):
    """One family file's counts, from its own keys and from its rows."""
    res = j["results"]
    tested = [r for r in res if "passed" in r]          # whole_hunt.read's and hunt.py's own rule for "claims tested"
    cand_key = j.get("candidates")
    cand_rows = sorted({r["candidate"] for r in res})
    return {
        "candidates_key": len(cand_key) if cand_key is not None else None,
        "candidates_in_rows": len(cand_rows),
        "claims_key": j["claims"],
        "rows": len(res),
        "blocked": sum(1 for r in res if r.get("reason") == BLOCKED),
        "no_claim": sum(1 for r in res if r.get("reason") == NO_CLAIM),
        "tested": len(tested),
        "passed_key": j["passed"],
        "passed_rows": sum(1 for r in tested if r["passed"]),
        "drafts_key": len(j["drafts"]),
        "drafted_rows": sum(1 for r in res if r.get("drafted")),
        "loaded": len(j["loaded"]),
        "dry_run": j["dry_run"],
        "computed_at": j.get("computed_at"),
    }


def ratio(a, b):
    return f"{a / b:.2f}" if b else "none"
