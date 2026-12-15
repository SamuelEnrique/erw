"""Chain 910, session 23003: what the extractor's own word rules (no model) read from the stories of the sampled
rows. Reads runs/c910/facilities_read.json; imports warehouse/datacenters/extract.py for its pure functions only
(facility_country, facility_state) and facility_fields (status_from_words, power_from_words). No call, no write
outside the printed lines.

Part 1, the 60 sampled rows: for each stored field left empty, what the rule of session 2262 (country), 2272 (state),
2263 (status) or 2273 (power source) gives from the row's own stories, as extract.py applies them to a new answer.
Part 2, the rows extracted after 6 November: the status the word rule gives from the evidence sentence and from the
cluster's words, beside the stored status (to see whether a stored status is the word rule's).
"""
import importlib.util
import json
import os
import sys

ROOT = os.path.abspath(".")
spec = importlib.util.spec_from_file_location("dc_extract", os.path.join(ROOT, "warehouse", "datacenters", "extract.py"))
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)
ff = ex.ff

d = json.load(open("runs/c910/facilities_read.json", encoding="utf-8"))


def words(pr):
    st = [s for s in pr["stories"] if not s.get("missing")]
    return " ".join(s["title"] for s in st) + " " + " ".join(s["summary"] for s in st)


print("## part 1: the 60 sampled rows, a stored field empty and what the word rule reads")
n = {"country": 0, "state": 0, "status": 0, "power_source": 0}
one = {"country": 0, "state": 0, "status": 0, "power_source": 0}
for x in d["sample"]:
    pr = x["projects"][0]
    f = pr["fields"]
    raw = words(pr)
    ev = " ".join(e["evidence"] for e in pr["evidence"])
    single = f.get("n_stories") == "1"
    out = []
    country = f.get("country", "")
    if not country:
        c, cw = ex.facility_country(f.get("site_name"), raw)
        if c and not (f.get("state") and c != "United States"):
            country = c
            if not f.get("state"):
                out.append(("country", c, cw))
    if not f.get("state") and country in ("", "United States"):
        s, sw = ex.facility_state(raw)
        if s:
            out.append(("state", s, sw))
    if not f.get("project_status"):
        s, sw = ff.status_from_words(ev)
        if not s:
            s, sw = ff.status_from_words(raw)
        if s:
            out.append(("status", s, sw))
    if not f.get("power_source"):
        p, k = ff.power_from_words(raw)
        if p:
            out.append(("power_source", p, k))
    for field, v, w in out:
        n[field] += 1
        one[field] += single
        print(f"{x['n']} {x['earlier_n']} n_stories={f.get('n_stories')} {field}: {v!r} from {w!r}")
print("rows a rule would fill, by field:", n)
print("of them rows with one story:", one)

print("\n## part 3: the whole table, rows of fields_version upgraded with one story that no other row holds")
import pandas as pd  # noqa: E402

O = "warehouse/output/"
p = pd.read_csv(O + "datacenter_projects.csv", comment="#", dtype=str, low_memory=False).fillna("")
pe = pd.read_csv(O + "datacenter_projects_evidence.csv", comment="#", dtype=str, low_memory=False).fillna("")
s = pd.read_csv(O + "news_stories.csv", comment="#", dtype=str, low_memory=False,
                usecols=["event_id", "title", "summary"]).fillna("").drop_duplicates("event_id").set_index("event_id")
held = {}
for r in p.itertuples():
    for sid in r.story_ids.split(";"):
        held[sid] = held.get(sid, 0) + 1
up = p[p.fields_version == "upgraded"]
pool = up[(up.n_stories == "1") & up.story_ids.map(lambda x: held.get(x, 0) == 1 and x in s.index)]
m = {"country": 0, "state": 0, "status": 0, "power_source": 0}
gaps = {"country": int(((pool.state == "") & (pool.country == "")).sum()), "state": int((pool.state == "").sum()),
        "status": int((pool.project_status == "").sum()), "power_source": int((pool.power_source == "").sum())}
for r in pool.itertuples():
    raw = s.loc[r.story_ids].title + " " + s.loc[r.story_ids].summary
    ev = " ".join(pe.loc[pe.facility_id == r.entity_id, "evidence"])
    country = r.country
    if not country:
        c, _ = ex.facility_country(r.site_name, raw)
        if c and not (r.state and c != "United States"):
            country = c
            if not r.state:
                m["country"] += 1
    if not r.state and country in ("", "United States") and ex.facility_state(raw)[0]:
        m["state"] += 1
    if not r.project_status and (ff.status_from_words(ev)[0] or ff.status_from_words(raw)[0]):
        m["status"] += 1
    if not r.power_source and ff.power_from_words(raw)[0]:
        m["power_source"] += 1
print(f"rows of fields_version upgraded {len(up)}; of them with one story no other row holds {len(pool)}")
print("of those, rows with the field empty:", gaps)
print("of those, rows a word rule would fill:", m)

print("\n## part 2: rows extracted after 6 November, the stored status against the word rule")
for x in d["outside_sample"]["extracted_after_6_november"]:
    pr = x["projects"][0]
    f = pr["fields"]
    raw = words(pr)
    ev = " ".join(e["evidence"] for e in pr["evidence"])
    a = ff.status_from_words(ev)
    b = ff.status_from_words(raw)
    print(f"{x['n']} {x['entity_id']} stored={f.get('project_status', '') or '-'} evidence_rule={a[0] or '-'}:{a[1]!r} "
          f"cluster_rule={b[0] or '-'}:{b[1]!r}")
