"""Chain 910, session 23003 (14 December 2026): the sample of 60 datacenter facilities read against the audit of
6 November 2026 (docs/reviews/deals-audit-2026-11-06/).

    .venv\\Scripts\\python.exe runs/c910/facilities_draw.py            (from the repository root; reads only)

The sampling rule, exactly:

1. The pool is every row of today's warehouse/output/datacenter_facilities.csv whose `kinds` column holds `news`:
   a row with at least one member (`member_ids`) that is an entity_id of datacenter_projects, the model's extraction.
   Operator-only and queue-only rows are outside the pool.
2. First, each of the 60 entity_ids of docs/reviews/deals-audit-2026-11-06/sample_facilities.csv, in the order F001 to
   F060, where it is still a member of a pool row. Each is recorded as `own_row` (the facility row carries its id),
   `folded` (it is a member of a facility row with another id, an operator's site: the row read is that one) or
   `removed` (no row of datacenter_projects carries the id; the script then looks for today's rows that hold its
   stories through datacenter_projects_evidence and records them, and the id is not in the sample).
3. Then the fill, only if fewer than 60 were found: the pool rows not yet taken whose `first_story_at` (its UTC day)
   is after 2026-11-06, sorted by first_story_at descending then entity_id ascending; with `need` rows to fill and
   `m` such rows, every k-th with k = m / need (the rows at positions int(i * k), i = 0 .. need - 1), or all of
   them when m <= need.
4. The sample is numbered G001 to G060 in that order (the shared rows first, in the order of F001 to F060).

Outside the sample, for the report only (never counted in the 60): `after_6_november` (every pool row first seen
after 2026-11-06 that the rule did not take), `extracted_after_6_november` (every pool row whose project member has
fields_version 2236 and extracted_at after 2026-11-06 and is not in the sample) and `joined` (every pool row with
more than one member).

Outputs, both under runs/c910/ (not in git; the stories table is internal):
  facilities_read.json   each row's stored fields in both tables, its evidence sentences, its stories' title and
                         summary (the first 1500 characters, as the audit's draw_sample.py had it), and the grades of
                         6 November (the first read's and the second read's) where the row was in that sample
  facilities_read.txt    the same, as plain text for reading
"""
import json
import pandas as pd

O = "warehouse/output/"
SP = "docs/reviews/deals-audit-2026-11-06/"
OUT = "runs/c910/"
CUT = "2026-11-06"
N = 60


def rd(name, **k):
    return pd.read_csv(O + name + ".csv", comment="#", dtype=str, low_memory=False, **k).fillna("")


f = rd("datacenter_facilities")
p = rd("datacenter_projects").set_index("entity_id", drop=False)
pe = rd("datacenter_projects_evidence")
ops = rd("datacenter_operator_sites").set_index("entity_id", drop=False)
s = rd("news_stories", usecols=["event_id", "event_date", "source", "title", "summary", "cluster_id"])
s = s.drop_duplicates("event_id").set_index("event_id")
old = pd.read_csv(SP + "sample_facilities.csv", dtype=str).fillna("")
old2 = pd.read_csv(SP + "second_read_facilities.csv", dtype=str).fillna("").set_index("n")

pool = f[f.kinds.str.split(";").apply(lambda ks: "news" in ks)].copy()
member_of = {}
for r in pool.itertuples():
    for m in r.member_ids.split(";"):
        member_of[m] = r.entity_id
pool = pool.set_index("entity_id", drop=False)
pool.index.name = None

taken, where = [], []
for r in old.itertuples():
    e = r.entity_id
    if e in p.index and e in member_of:
        fid = member_of[e]
        taken.append((fid, e, r.n))
        where.append({"earlier_n": r.n, "entity_id": e, "today": "own_row" if fid == e else "folded", "facility_row": fid})
    else:
        stories_then = pe.loc[pe.facility_id == e, "story_id"].tolist()
        now = sorted({x.entity_id for x in p.itertuples() if set(x.story_ids.split(";")) & set(stories_then)})
        where.append({"earlier_n": r.n, "entity_id": e, "today": "removed", "facility_row": "", "stories_now_in": now})

taken_f = {t[0] for t in taken}
after = pool[(pool.first_story_at.str[:10] > CUT) & ~pool.entity_id.isin(taken_f)]
after = after.sort_values(["first_story_at", "entity_id"], ascending=[False, True])
need = N - len(taken)
if need <= 0:
    fill = []
elif len(after) <= need:
    fill = after.entity_id.tolist()
else:
    k = len(after) / need
    fill = [after.entity_id.iloc[int(i * k)] for i in range(need)]

FF = ["entity_id", "name", "operator", "developer", "state", "county", "city", "country", "geo", "mw", "mw_basis",
      "mw_from", "mw_span", "queue_mw", "status", "project_status", "phase", "planned_year", "energized_year",
      "power_source", "power_kind", "utility", "utility_eia861", "grid", "grid_basis", "confidence", "first_story_at",
      "kind", "kinds", "site_type", "n_members", "member_ids", "lat", "lon", "geo_precision", "geo_note"]
PF = ["entity_id", "name", "operator", "developer", "site_name", "state", "county", "city", "country", "mw", "mw_basis",
      "phase", "status", "project_status", "planned_year", "energized_year", "power_source", "power_kind", "utility",
      "utility_eia861", "grid", "grid_basis", "confidence", "first_story_at", "n_stories", "story_ids", "model_id",
      "extracted_at", "fields_version", "lat", "lon", "geo_precision", "geo_note"]
OF = ["entity_id", "name", "operator", "site_type", "place_text", "state", "county", "city", "mw", "mw_span", "status",
      "status_text", "detail", "geo_precision", "geo_note"]


def stories(ids):
    out = []
    for sid in [x for x in ids.split(";") if x]:
        if sid in s.index:
            r = s.loc[sid]
            out.append({"story_id": sid, "date": r.event_date[:10], "outlet": r.source, "title": r.title,
                        "summary": r.summary[:1500], "cluster_id": r.cluster_id})
        else:
            out.append({"story_id": sid, "missing": True})
    return out


def row(fid, n, pid=None, earlier=None):
    fr = pool.loc[fid]
    mem = fr.member_ids.split(";")
    news = [m for m in mem if m in p.index]
    out = {"n": n, "entity_id": fid, "earlier_n": earlier or "", "project_id": pid or (news[0] if news else ""),
           "facility": {c: fr[c] for c in FF if fr[c] != ""}, "projects": [], "operator_sites": [], "queue_members": []}
    for m in mem:
        if m in p.index:
            pr = p.loc[m]
            out["projects"].append({"fields": {c: pr[c] for c in PF if pr[c] != ""},
                                    "evidence": pe.loc[pe.facility_id == m, ["story_id", "evidence"]].to_dict("records"),
                                    "stories": stories(pr.story_ids)})
        elif m in ops.index:
            out["operator_sites"].append({c: ops.loc[m][c] for c in OF if ops.loc[m][c] != ""})
        else:
            out["queue_members"].append(m)
    if earlier:
        g1 = old[old.n == earlier].iloc[0].to_dict()
        out["grade_2026_11_06_first_read"] = g1
        out["grade_2026_11_06_second_read"] = old2.loc[earlier].to_dict() if earlier in old2.index else {}
    return out


sample = []
for i, (fid, e, fn) in enumerate(taken[:N], 1):
    sample.append(row(fid, f"G{i:03d}", e, fn))
for j, fid in enumerate(fill, len(sample) + 1):
    sample.append(row(fid, f"G{j:03d}"))
in_sample = {x["entity_id"] for x in sample}

rest_after = [e for e in after.entity_id if e not in in_sample]
new_ext = []
for r in pool.itertuples():
    if r.entity_id in in_sample:
        continue
    ms = [m for m in r.member_ids.split(";") if m in p.index]
    if any(p.loc[m].fields_version == "2236" and p.loc[m].extracted_at[:10] > CUT for m in ms):
        new_ext.append(r.entity_id)
new_ext = sorted(new_ext, key=lambda e: (pool.loc[e].first_story_at, e), reverse=True)
joined = [e for e in pool.entity_id if int(pool.loc[e].n_members) > 1]

outside = {"after_6_november": [row(e, f"A{i:02d}") for i, e in enumerate(rest_after, 1)],
           "extracted_after_6_november": [row(e, f"X{i:02d}") for i, e in enumerate(new_ext, 1)],
           "joined": [row(e, f"J{i:02d}") for i, e in enumerate(joined, 1)]}
counts = {"facilities_rows": len(f), "pool_rows_with_a_news_member": len(pool), "projects_rows": len(p),
          "old_sample_rows": len(old), "old_found": len(taken),
          "old_own_row": sum(w["today"] == "own_row" for w in where), "old_folded": sum(w["today"] == "folded" for w in where),
          "old_removed": sum(w["today"] == "removed" for w in where),
          "pool_first_seen_after_cut": int((pool.first_story_at.str[:10] > CUT).sum()), "fill_needed": max(need, 0),
          "fill_taken": len(fill), "sample": len(sample), "outside_after": len(rest_after),
          "outside_extracted_after": len(new_ext), "outside_joined": len(joined),
          "projects_fields_version": p.fields_version.value_counts().to_dict(),
          "projects_extracted_after_cut": int((p.extracted_at.str[:10] > CUT).sum()),
          "missing_stories": sum(1 for x in sample for pr in x["projects"] for st in pr["stories"] if st.get("missing"))}
json.dump({"rule": __doc__, "counts": counts, "old_sample_today": where, "sample": sample, "outside_sample": outside},
          open(OUT + "facilities_read.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def text(x):
    L = [f"===== {x['n']} {x['entity_id']} earlier={x['earlier_n'] or '-'}"]
    fa = x["facility"]
    L.append("FACILITY ROW: " + " | ".join(f"{k}={v}" for k, v in fa.items() if k not in ("entity_id", "lat", "lon", "member_ids")))
    for o in x["operator_sites"]:
        L.append("OPERATOR SITE MEMBER: " + " | ".join(f"{k}={v}" for k, v in o.items()))
    for q in x["queue_members"]:
        L.append("QUEUE MEMBER: " + q)
    for pr in x["projects"]:
        pf = pr["fields"]
        L.append("PROJECT ROW: " + " | ".join(f"{k}={v}" for k, v in pf.items() if k not in ("lat", "lon", "story_ids", "model_id")))
        for ev in pr["evidence"]:
            L.append(f"  EVIDENCE [{ev['story_id'][-6:]}]: {ev['evidence']}")
        for st in pr["stories"]:
            if st.get("missing"):
                L.append(f"  STORY {st['story_id']} MISSING")
            else:
                L.append(f"  STORY [{st['story_id'][-6:]}] {st['date']} {st['outlet']}: TITLE: {st['title']}")
                L.append(f"    SUMMARY: {st['summary']}")
    if x.get("grade_2026_11_06_first_read"):
        g = x["grade_2026_11_06_first_read"]
        L.append("THEN (first read): " + " ".join(f"{k}={v}" for k, v in g.items() if k not in ("n", "entity_id", "note")) + " NOTE: " + g["note"])
        g2 = x.get("grade_2026_11_06_second_read") or {}
        if g2:
            L.append("THEN (second read, a replay, not the stored row): " + " ".join(f"{k}={v}" for k, v in g2.items() if k != "note") + " NOTE: " + g2.get("note", ""))
    return "\n".join(L)


with open(OUT + "facilities_read.txt", "w", encoding="utf-8") as fh:
    fh.write("\n\n".join(text(x) for x in sample))
    for key, rows in outside.items():
        fh.write(f"\n\n######## OUTSIDE THE SAMPLE: {key} ({len(rows)})\n\n")
        fh.write("\n\n".join(text(x) for x in rows))
    fh.write("\n")
print(json.dumps(counts, indent=1))
for w in where:
    if w["today"] != "own_row":
        print(w)
