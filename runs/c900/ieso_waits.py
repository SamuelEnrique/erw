"""Chain 900, part E (session 21016): how long Ontario's load connection proposals waited for the IESO's assessment,
measured from dated copies of the IESO's Application Status list. CANADA, not the United States: every row says so.
INTERNAL: writes warehouse/output/analysis_internal/ieso_load_waits.csv (outside coverage, the live set and every
release; read by no page).

The list. https://www.ieso.ca/Sector-Participants/Connection-Process/Application-Status draws its table from
https://www.ieso.ca/-/media/files/IESO/files/applicationstatusdata.json: one record a proposal, "CaaId" (the IESO's
identifier), "CaaIdAndDate" (printed "YYYY-NNN": the year, then a number), "Type", "Size", "ProposedInServiceDate",
"SiaStatus" (Active, Complete, Withdrawn, On-Hold) and "Committed" (Yes or blank). The page: "This list provides the
status of all connection proposals (transmission, load, generation and ancillary services) that have submitted a
connection application package and executed the required agreement." and ""Active" in Status column indicates that
assessment work, possibly an addendum, is in progress and the SIA report or addendum has not been finalized yet."

Steps, each its own call:
    python -I runs/c900/ieso_waits.py pull     each distinct copy the Internet Archive holds of the JSON, once (id_ form),
                                               two seconds apart; today's copy was fetched by hand first (manifest.csv)
    python -I runs/c900/ieso_waits.py read     no request: follow every load proposal, measure, print, and (with --write,
                                               under the data lock) write the internal table

THE RULE THAT DIFFERS FROM THE WAITS METHOD (docs/methods/large_load_waits.md dates a copy by its publisher). The JSON
carries no date (no Last-Modified, today or in the Archive's saved headers), and the page's "Last Updated" line has no
capture beside the copies of 2019, 2021, 2022 and 2023. So a copy is dated by its capture, and what is measured is the
time until the LIST SHOWS a stage, which is what a capture can bound: the file the IESO served at a capture is what
the list showed then. A stage first shown by copy k and not by copy k-1 was published after copy k-1's LAST capture
and by copy k's FIRST capture. One file captured twice is one copy (its Archive digest).

THE START. The year "CaaIdAndDate" prints: from 1 January to 31 December of it, and no later than the first capture
that holds the proposal. Nothing narrower is printed.

A LOAD PROPOSAL is one whose Type, in every copy that holds it, is one of: Load, Additional Load, New load facility,
Increase load. ("Load Transfer", 5 proposals today, moves load between stations: not taken.) A proposal whose Type
differs between copies is counted, not followed. A proposal is followed by CaaId; one whose printed CaaIdAndDate
differs between copies is counted, not followed. A proposal held by one copy only is counted, not followed.

STAGES, in the list's words: "Complete" (the System Impact Assessment finalized), "Withdrawn", "Committed" = Yes, the
Committed flag cleared after a Yes (its meaning not stated on the page today: not read into), and leaving the list.
Status words are kept as written in each copy ("Part 1 SIA Comp", "Unspecified", "Cancelled", one "Actice"); none is
corrected. Each stage's first showing is bounded as above. A return from Complete to Active (an addendum) is
recorded. Durations are ranges, never midpoints: at least = the stage's earlier bound less the start's later bound;
at most = the stage's later bound less the start's earlier bound. Labels: "measured" (the stage came between two
copies that hold the proposal); "lower bound" (the stage had not come by the last copy: at least the last copy's
first capture less the start's later bound); "upper bound" (the stage had already come in the first copy that holds
the proposal: at most that copy's first capture less the start's earlier bound).
"""
import csv
import datetime as dt
import hashlib
import json
import os
import re
import statistics
import sys
import time

import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RAW = os.path.join(ROOT, "runs", "c900", "raw_ieso")
OUT = os.path.join(ROOT, "warehouse", "output", "analysis_internal", "ieso_load_waits.csv")
JSON_URL = "https://www.ieso.ca/-/media/files/IESO/files/applicationstatusdata.json"
UA = "ERW research project, github.com/SamuelEnrique/erw"
LOAD_TYPES = {"Load", "Additional Load", "New load facility", "Increase load"}
TODAY_FILE, TODAY_AT = "applicationstatusdata_20261214.json", "2026-12-14T12:19:46Z"  # the Date header of the hand fetch


def ts_iso(t):
    return f"{t[:4]}-{t[4:6]}-{t[6:8]}T{t[8:10]}:{t[10:12]}:{t[12:14]}Z"


def captures():
    rows = [r for r in json.load(open(os.path.join(RAW, "cdx_json.txt")))[1:] if r[2] == "200"]
    rows.sort(key=lambda r: r[0])
    copies = []  # one a digest, in order: first and last capture
    for t, orig, _, digest, _ in rows:
        if copies and copies[-1]["digest"] == digest:
            copies[-1]["last"] = ts_iso(t)
            continue
        copies.append(dict(digest=digest, first=ts_iso(t), last=ts_iso(t), ts=t, orig=orig,
                           file=f"archive_{t}.json", url=f"https://web.archive.org/web/{t}id_/{orig}"))
    copies.append(dict(digest="today", first=TODAY_AT, last=TODAY_AT, ts="20261214", orig=JSON_URL, file=TODAY_FILE, url=JSON_URL))
    return copies


def pull():
    n = 0
    for c in captures():
        p = os.path.join(RAW, c["file"])
        if os.path.exists(p):
            continue
        time.sleep(2)
        r = requests.get(c["url"], headers={"User-Agent": UA}, timeout=120, allow_redirects=False)
        n += 1
        print(f"{c['ts']}: HTTP {r.status_code}, {len(r.content)} bytes")
        if r.status_code == 200:
            open(p, "wb").write(r.content)
            with open(os.path.join(RAW, "manifest.csv"), "a", encoding="utf-8") as f:
                f.write(f"{c['url']},{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},{hashlib.sha256(r.content).hexdigest()}\n")
    print(f"requests: {n}")


def load(c):
    d = json.loads(open(os.path.join(RAW, c["file"]), encoding="utf-8-sig").read())
    return d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list))


def day(s):
    return dt.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc)


def years(a, b):
    return round((b - a).days / 365.25, 2)


def read():
    copies = [c for c in captures() if os.path.exists(os.path.join(RAW, c["file"]))]
    print(f"copies: {len(copies)} ({copies[0]['first'][:10]} to {copies[-1]['first'][:10]})")
    seen = {}  # CaaId -> list of (copy index, record)
    for k, c in enumerate(copies):
        recs = load(c)
        c["n"] = len(recs)
        ids = [r.get("CaaId") for r in recs]
        dup = {i for i in ids if ids.count(i) > 1}
        c["dup"] = len(dup)
        for r in recs:
            if r.get("CaaId") in dup:
                continue
            seen.setdefault(r["CaaId"], []).append((k, r))
        print(f"  {c['first'][:10]}{' to ' + c['last'][:10] if c['last'][:10] != c['first'][:10] else ''}: {len(recs)} proposals"
              f"{', ' + str(len(dup)) + ' identifiers on two rows (left)' if dup else ''}")
    counts = dict(load_any=0, one_copy=0, type_differs=0, id_date_differs=0, followed=0)
    rows, retrieved = [], dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for cid, hist in sorted(seen.items()):
        types = {r["Type"] for _, r in hist}
        if not types & LOAD_TYPES:
            continue
        counts["load_any"] += 1
        if not types <= LOAD_TYPES:
            counts["type_differs"] += 1
            continue
        if len({r["CaaIdAndDate"] for _, r in hist}) > 1:
            counts["id_date_differs"] += 1
            continue
        if len(hist) < 2:
            counts["one_copy"] += 1
            continue
        counts["followed"] += 1
        first_k, last_k = hist[0][0], hist[-1][0]
        if last_k - first_k + 1 != len(hist):
            note_gap = "absent from a copy between its first and last"
        else:
            note_gap = ""
        y = int(re.match(r"(\d{4})", hist[-1][1]["CaaIdAndDate"]).group(1))
        start_lo = dt.datetime(y, 1, 1, tzinfo=dt.timezone.utc)
        start_hi = min(dt.datetime(y, 12, 31, 23, 59, 59, tzinfo=dt.timezone.utc), day(copies[first_k]["first"]))
        rec = hist[-1][1]
        base = dict(entity=f"ieso:caa:{cid}", entity_group="Independent Electricity System Operator, Ontario (Canada)",
                    request_id=rec["CaaIdAndDate"], x_country="Canada", x_type=rec["Type"], x_size=re.sub(r"<[^>]+>", " ", rec.get("Size") or "").strip(),
                    x_proposed_in_service=re.sub(r"<[^>]+>", " ", rec.get("ProposedInServiceDate") or "").strip(),
                    x_status_last=rec["SiaStatus"], x_committed_last=rec.get("Committed") or "", x_copies=len(hist),
                    x_first_copy=copies[first_k]["first"], x_last_copy=copies[last_k]["first"], x_note=note_gap,
                    start_lo=start_lo.strftime("%Y-%m-%d"), start_hi=start_hi.strftime("%Y-%m-%dT%H:%M:%SZ"))
        byk = {k: r for k, r in hist}
        statuses = [byk[k]["SiaStatus"] for k in sorted(byk)]
        base["x_returned_to_active"] = "yes" if any(a == "Complete" and b == "Active" for a, b in zip(statuses, statuses[1:])) else ""
        tests = [("assessment_complete", lambda r: r["SiaStatus"] == "Complete"),
                 ("withdrawn", lambda r: r["SiaStatus"] == "Withdrawn"),
                 ("committed", lambda r: (r.get("Committed") or "") == "Yes")]
        for stage, test in tests:
            ks = [k for k in sorted(byk) if test(byk[k])]
            if not ks:
                if stage == "assessment_complete" and byk[last_k]["SiaStatus"] in ("Active", "On-Hold"):
                    lo = day(copies[last_k]["first"])
                    rows.append(dict(base, stage=stage, label="lower bound", end_lo="", end_hi="",
                                     at_least_years=years(start_hi, lo), at_most_years=""))
                continue
            k = ks[0]
            if k == first_k:
                hi = day(copies[k]["first"])
                rows.append(dict(base, stage=stage, label="upper bound", end_lo="", end_hi=copies[k]["first"],
                                 at_least_years="", at_most_years=years(start_lo, hi)))
                continue
            prev = max(j for j in byk if j < k)
            lo, hi = day(copies[prev]["last"]), day(copies[k]["first"])
            rows.append(dict(base, stage=stage, label="measured", end_lo=copies[prev]["last"], end_hi=copies[k]["first"],
                             at_least_years=max(0.0, years(start_hi, lo)), at_most_years=years(start_lo, hi)))
        yes = [k for k in sorted(byk) if (byk[k].get("Committed") or "") == "Yes"]
        if yes:
            after = [k for k in sorted(byk) if k > yes[0] and (byk[k].get("Committed") or "") != "Yes"]
            if after:
                k = after[0]
                prev = max(j for j in byk if j < k)
                lo, hi = day(copies[prev]["last"]), day(copies[k]["first"])
                rows.append(dict(base, stage="committed_flag_cleared", label="measured", end_lo=copies[prev]["last"], end_hi=copies[k]["first"],
                                 at_least_years=max(0.0, years(start_hi, lo)), at_most_years=years(start_lo, hi)))
        if last_k < len(copies) - 1:
            lo, hi = day(copies[last_k]["last"]), day(copies[last_k + 1]["first"])
            rows.append(dict(base, stage="left_the_list", label="measured", end_lo=copies[last_k]["last"], end_hi=copies[last_k + 1]["first"],
                             at_least_years=max(0.0, years(start_hi, lo)), at_most_years=years(start_lo, hi)))
    print("load proposals:", counts)
    for stage in ("assessment_complete", "committed", "committed_flag_cleared", "withdrawn", "left_the_list"):
        for label in ("measured", "lower bound", "upper bound"):
            rs = [r for r in rows if r["stage"] == stage and r["label"] == label]
            if not rs:
                continue
            if label == "measured":
                lo = [r["at_least_years"] for r in rs]
                hi = [r["at_most_years"] for r in rs]
                if len(rs) >= 5:
                    print(f"  {stage}, {label}: {len(rs)} proposals; at least, median {statistics.median(lo):.2f} y; at most, median {statistics.median(hi):.2f} y")
                else:
                    print(f"  {stage}, {label}: {len(rs)} proposals; ranges {[(a, b) for a, b in zip(lo, hi)]}")
            elif label == "lower bound":
                v = [r["at_least_years"] for r in rs]
                print(f"  {stage}, {label}: {len(rs)} proposals still waiting; waited at least {min(v):.2f} to {max(v):.2f} y")
            else:
                print(f"  {stage}, {label}: {len(rs)} proposals already there in their first copy")
    if "--write" in sys.argv:
        head = [
            "# Energy Research Warehouse (ERW): Ontario (Canada) load connection proposals, how long until the IESO's Application Status list showed each stage (INTERNAL: outside coverage, the live set and every release; read by no page)",
            "# Shape: one row a proposal and stage. Durations are ranges in years (at_least_years, at_most_years), never midpoints; label says which side is bounded. Start: the year the IESO prints in CaaIdAndDate. A copy is dated by its Internet Archive capture (the JSON carries no date): see runs/c900/ieso_waits.py.",
            f"# Retrieved: {retrieved} (UTC) by runs/c900/ieso_waits.py (chain 900, session 21016) from {len(copies)} copies under runs/c900/raw_ieso/ (manifest.csv: address, time, sha256)",
            f"# Source: ieso:application_status {JSON_URL} (the data of https://www.ieso.ca/Sector-Participants/Connection-Process/Application-Status), and its Internet Archive copies 2019 to 2026",
            "# License: Copyright 2004-2026 Independent Electricity System Operator, all rights reserved (the IESO's Terms of Use, the license record's read 1880: may be public, with the notice). Held internal.",
        ]
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", newline="", encoding="utf-8") as f:
            f.write("\n".join(head) + "\n")
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"{OUT}: {len(rows)} rows")


def names():
    """In each copy: the load proposals whose name says "data center" or "data centre" (the name's own words; a data
    center not so named is not counted), their number, the MW the Size field states, and their status."""
    for c in [c for c in captures() if os.path.exists(os.path.join(RAW, c["file"]))]:
        dc = [r for r in load(c) if r["Type"] in LOAD_TYPES and re.search(r"data\s*cent(er|re)", r["Name"], re.I)]
        mws = [re.match(r"\s*([\d.]+)\s*MW", re.sub(r"<[^>]+>", " ", r.get("Size") or "")) for r in dc]
        stated = sum(float(m.group(1)) for m in mws if m)
        st = {}
        for r in dc:
            st[r["SiaStatus"]] = st.get(r["SiaStatus"], 0) + 1
        print(f"{c['first'][:10]}: {len(dc)} load proposals naming a data center; {stated:,.1f} MW stated"
              f"{' (' + str(sum(1 for m in mws if not m)) + ' with no MW)' if any(not m for m in mws) else ''}; {st}")


if __name__ == "__main__":
    {"pull": pull, "read": read, "names": names}[sys.argv[1]]()
