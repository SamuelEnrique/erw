"""Chain 910 (session 23001): the 106 deals of the audit of 6 November 2026, as they stand in today's table.

For each event_id of docs/reviews/deals-audit-2026-11-06/sample_deals.csv: today's stored fields from
warehouse/output/energy_deals.csv, its evidence sentences, its stories' title and summary (as draw_sample.py did),
and the 6 November grades beside it. An event_id no longer in the table is kept: the duplicates register
(warehouse/deals/duplicates.csv) says whether it was folded; otherwise its first story is found by reversing the id
(extract.deal_id: sha1 of "<first story>#<n>") and today's rows that rest on that story or its cluster are listed.
Reads only. Run from the repository root: .venv\\Scripts\\python.exe runs/c910/deals_reread_draw.py <out.json> <out.txt>
"""
import hashlib, json, sys
import pandas as pd

O = "warehouse/output/"
SP = "docs/reviews/deals-audit-2026-11-06/"
OUT_JSON, OUT_TXT = sys.argv[1], sys.argv[2]

def read(path, **kw):
    return pd.read_csv(path, comment="#", low_memory=False, dtype=str, **kw).fillna("")

d = read(O + "energy_deals.csv")
e = read(O + "energy_deals_evidence.csv")
s = read(O + "news_stories.csv", usecols=["event_id", "event_date", "source", "source_url", "title", "summary", "cluster_id"])
s = s.drop_duplicates("event_id").set_index("event_id")
dup = pd.read_csv("warehouse/deals/duplicates.csv", dtype=str).fillna("")
chk = pd.read_csv("warehouse/deals/checked.csv", dtype=str).fillna("")
old = pd.read_csv(SP + "sample_deals.csv", dtype=str).fillna("")
second = pd.read_csv(SP + "second_read_deals.csv", dtype=str).fillna("").set_index("n")
assert len(old) == 106 and old.event_id.is_unique

by_id = d.set_index("event_id", drop=False)
# the id of a deal is sha1("<first story>#<n>"): every story id, n from 0 to 19
rev = {}
for sid in s.index:
    for n in range(20):
        rev["deal:" + hashlib.sha1(f"{sid}#{n}".encode()).hexdigest()[:16]] = (sid, n)

def stories(ids):
    out = []
    for sid in [x for x in ids if x]:
        if sid in s.index:
            r = s.loc[sid]
            out.append({"story_id": sid, "date": r.event_date[:10], "outlet": r.source,
                        "title": r.title, "summary": r.summary[:1500], "cluster_id": r.cluster_id})
        else:
            out.append({"story_id": sid, "missing": True})
    return out

DF = ["event_id", "event_date", "deal_type", "kind", "kind_basis", "buyer", "seller", "other_parties", "asset", "technology",
      "state", "country", "grid", "mw", "mwh", "dollars", "price", "price_value", "price_unit", "term_years", "status",
      "stage", "status_history", "announced_date", "date_basis", "ai_power", "ai_power_basis", "confidence", "flags",
      "fields_version", "n_stories", "model_id", "extracted_at"]
GR = ["not_a_deal", "party", "kind", "kind_ok", "mw", "mwh", "usd", "price", "term", "status", "ai_power", "place",
      "confidence_fit"]

rows, counts = [], {"yes": 0, "folded": 0, "removed": 0}
for r in old.itertuples():
    rec = {"n": r.n, "event_id": r.event_id,
           "nov6": {g: getattr(r, g) for g in GR}, "nov6_note": r.note,
           "second_read_note": second.loc[r.n, "note"] if r.n in second.index else "",
           "second_read_row": second.loc[r.n, "row"] if r.n in second.index else ""}
    if r.event_id in by_id.index:
        t = by_id.loc[r.event_id]
        rec["present_today"] = "yes"
        rec["today"] = {c: t[c] for c in DF}
        ev = e[e.deal_id == r.event_id]
        rec["evidence"] = [{"story_id": x.story_id, "evidence": x.evidence, "stage_text": x.stage_text,
                            "confidence_basis": x.confidence_basis, "spans": x.spans} for x in ev.itertuples()]
        rec["stories"] = stories(t["story_ids"].split(";"))
    else:
        fold = dup[(dup.duplicate_event_id == r.event_id)]
        first = rev.get(r.event_id)
        rec["first_story"] = {"story_id": first[0], "n": first[1]} if first else None
        rec["stories"] = stories([first[0]]) if first else []
        near = []
        if first:
            sid = first[0]
            cl = s.loc[sid, "cluster_id"]
            same_cluster = set(s.index[s.cluster_id == cl]) if cl else {sid}
            same_cluster.add(sid)
            for t in d.itertuples():
                ids = set(t.story_ids.split(";"))
                if ids & same_cluster:
                    near.append({c: getattr(t, c) for c in DF} | {"story_ids": t.story_ids,
                                "shares": "first story" if sid in ids else "cluster"})
            c = chk[chk.story_id == sid]
            rec["first_story_checked"] = c.to_dict("records")
        rec["today_rows_on_its_story"] = near
        if len(fold) and (fold.ruling == "fold").any():
            rec["present_today"] = "folded"
            rec["went"] = "folded into " + fold[fold.ruling == "fold"].kept_event_id.iloc[0] + " (warehouse/deals/duplicates.csv)"
        elif near:
            rec["present_today"] = "folded"
            rec["went"] = "its story now rests under " + ";".join(x["event_id"] for x in near) + " (not in duplicates.csv)"
        else:
            rec["present_today"] = "removed"
            rec["went"] = "removed: no row of today's table rests on its first story or that story's cluster"
        rec["evidence"] = [{"story_id": x.story_id, "evidence": x.evidence} for x in e[e.deal_id == r.event_id].itertuples()]
    counts[rec["present_today"]] += 1
    rows.append(rec)

json.dump({"table_rows": len(d), "evidence_rows": len(e), "deals": rows},
          open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# a plain rendering for reading row by row
with open(OUT_TXT, "w", encoding="utf-8") as f:
    for rec in rows:
        f.write(f"=== {rec['n']} {rec['event_id']} present={rec['present_today']}\n")
        if rec["present_today"] != "yes":
            f.write(f"  WENT: {rec['went']} first_story={rec['first_story']} checked={rec.get('first_story_checked')}\n")
            for x in rec["today_rows_on_its_story"]:
                f.write("  NEAR: " + " | ".join(f"{k}={v}" for k, v in x.items() if v != "") + "\n")
        else:
            t = rec["today"]
            f.write("  TODAY: " + " | ".join(f"{k}={v}" for k, v in t.items() if v != "" and k != "event_id") + "\n")
        for x in rec["evidence"]:
            f.write("  EVID: " + " | ".join(f"{k}={v}" for k, v in x.items() if v != "" and k != "story_id") + "\n")
        for st in rec["stories"]:
            if st.get("missing"):
                f.write(f"  STORY {st['story_id']} MISSING\n")
            else:
                f.write(f"  STORY {st['date']} {st['outlet']}: T: {st['title']}\n")
                if st["summary"] and st["summary"].strip() != st["title"].strip():
                    f.write(f"        S: {st['summary']}\n")
        g = rec["nov6"]
        f.write("  NOV6: " + " ".join(f"{k}={v}" for k, v in g.items()) + f" :: {rec['nov6_note']}\n")
        if rec["second_read_note"]:
            f.write(f"  2ND({rec['second_read_row']}): {rec['second_read_note']}\n")
        f.write("\n")
print(len(d), "rows in today's table;", len(rows), "sampled;", counts,
      "; missing stories:", sum(1 for x in rows for st in x["stories"] if st.get("missing")))
