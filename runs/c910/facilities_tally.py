"""Chain 910, session 23003 (14 December 2026): the fault classes of the 60 facilities read today, beside the first
read of 6 November 2026 on the rows the two samples share.

    .venv\\Scripts\\python.exe runs/c910/facilities_tally.py > docs/reviews/extraction-read-2026-12-14/facilities_60_tally.txt

Reads docs/reviews/deals-audit-2026-11-06/sample_facilities.csv (then) and
docs/reviews/extraction-read-2026-12-14/facilities_60.csv (now); the classes are those of the audit's tally.py, with
"timeline wrong" and "join wrong" added. Where they are on the machine it also reads
runs/c910/facilities_supplement_32.csv (the rows extracted after 6 November, outside the sample) and today's
warehouse/output tables (counts of stored values only). Every count is from a file.
"""
import os
import pandas as pd

THEN = "docs/reviews/deals-audit-2026-11-06/sample_facilities.csv"
NOW = "docs/reviews/extraction-read-2026-12-14/facilities_60.csv"
SUP = "runs/c910/facilities_supplement_32.csv"
O = "warehouse/output/"
FIELDS = ["operator", "site", "state", "mw", "status", "power_source", "utility", "timeline"]


def classes(f):
    c = [("not a facility", f.not_a_facility == "1"),
         ("operator missed", f.operator == "missed"), ("operator wrong", f.operator == "wrong"),
         ("site missed or wrong", f.site.isin(["missed", "wrong"])),
         ("state missed or wrong", f.state.isin(["missed", "wrong"])),
         ("MW missed or wrong", f.mw.isin(["missed", "wrong", "invented"])),
         ("MW basis unstated (IT or total)", f.mw_basis == "unstated"),
         ("status missed", f.status == "missed"), ("status wrong", f.status.isin(["wrong", "unsupported"])),
         ("power source missed or wrong", f.power_source.isin(["missed", "wrong"])),
         ("utility missed or wrong", f.utility.isin(["missed", "wrong"])),
         ("timeline missed", f.timeline == "missed"), ("timeline wrong (a year of another event)", f.timeline == "wrong"),
         ("confidence too high", f.confidence_fit == "too_high"), ("confidence too low", f.confidence_fit == "too_low")]
    if "join" in f.columns:
        c.append(("join wrong (an operator site or queue position the words do not support)", f["join"] == "wrong"))
    return c


def clean(f):
    m = (f.not_a_facility != "1") & (f.confidence_fit == "ok")
    for c in FIELDS:
        m &= f[c] == "ok"
    if "join" in f.columns:
        m &= f["join"] == "ok"
    return m


then = pd.read_csv(THEN, dtype=str).fillna("")
now = pd.read_csv(NOW, dtype=str).fillna("")
shared = now[now.earlier_n != ""]
new = now[now.earlier_n == ""]
then_s = then[then.n.isin(shared.earlier_n)]
print("# Facilities read on 14 December 2026 against the first read of 6 November 2026")
print(f"rows then {len(then)}; rows now {len(now)}; shared {len(shared)}; new {len(new)}; "
      f"of the 6 November sample not in today's {len(then) - len(then_s)}")
print(f"rows whose grade differs from 6 November in any rubric column: {(shared.changed_since != '').sum()}")
print()
print("class | 6 November (shared rows) | today, shared rows | today, new rows | today, all")
ct = dict((n, int(m.sum())) for n, m in classes(then_s))
for (name, ms), (_, mn), (_, ma) in zip(classes(shared), classes(new), classes(now)):
    print(f"{name} | {ct.get(name, 'no column then')} | {int(ms.sum())} | {int(mn.sum())} | {int(ma.sum())}")
print(f"rows clean on every rubric field | {int(clean(then_s).sum())} | {int(clean(shared).sum())} | {int(clean(new).sum())} | {int(clean(now).sum())}")
print()
print("the notes' tags (no column for them in the rubric of 6 November; today's rows)")
for tag, label in [("[country not stored:", "a country the words name, no country and no US state stored"),
                   ("[two places folded]", "two or more places in one row (the 6 November report counted 3 by hand: F051, F053, F056)"),
                   ("[stored basis unstated, words say", "stored mw_basis unstated where the words give a tenant's share or a phase")]:
    m = now.note.str.contains(tag, regex=False)
    print(f"{label} | {int(m.sum())} | {' '.join(now.n[m])}")
print("the 6 November report's class 13 (a year of another event, F010) was counted by hand: its CSV says timeline ok")
print()
print("the grades that differ, row by row (column then>now)")
for r in shared[shared.changed_since != ""].itertuples():
    print(f"{r.n} {r.earlier_n} | {r.changed_since}")

if os.path.exists(SUP):
    s = pd.read_csv(SUP, dtype=str).fillna("")
    r = s[s["read"] == "1"]
    print()
    print(f"# Outside the sample: the {len(s)} rows extracted after 6 November 2026 (fields_version 2236); read {len(r)}, "
          f"story not in today's news_stories.csv {len(s) - len(r)}")
    print(f"of them first seen after 6 November: {(s.first_story_at > '2026-11-06').sum()}")
    print("class | rows read with the fault | rows")
    for name, m in classes(r):
        print(f"{name} | {int(m.sum())} | {' '.join(r.n[m])}")
    print(f"rows clean on every rubric field | {int(clean(r).sum())} |")

if os.path.exists(O + "datacenter_projects.csv"):
    rd = lambda n: pd.read_csv(O + n + ".csv", comment="#", dtype=str, low_memory=False).fillna("")  # noqa: E731
    p, f = rd("datacenter_projects"), rd("datacenter_facilities")
    print()
    print("# Today's tables (stored values, no reading)")
    print(f"datacenter_facilities rows {len(f)}; by kinds {f.kinds.value_counts().to_dict()}")
    print(f"datacenter_projects rows {len(p)}; fields_version {p.fields_version.value_counts().to_dict()}; "
          f"extracted after 2026-11-06 {(p.extracted_at.str[:10] > '2026-11-06').sum()}; "
          f"first seen after 2026-11-06 {(p.first_story_at.str[:10] > '2026-11-06').sum()}")
    sp = p[p.entity_id.isin(now.entity_id)]
    print(f"the sample's {len(sp)} project rows: fields_version {sp.fields_version.value_counts().to_dict()}; "
          f"latest extracted_at {sp.extracted_at.max()[:10]}")
    print(f"facility rows with more than one member {(f.n_members.astype(int) > 1).sum()}; of them in the sample "
          f"{f[f.n_members.astype(int) > 1].entity_id.isin(now.entity_id).sum()}")
    pc = p[p.country != ""]
    fc = f.set_index("entity_id").country.reindex(pc.entity_id).fillna("")
    print(f"project rows with a country stated {len(pc)} ({pc.country.value_counts().to_dict()})")
    print(f"of them rows whose datacenter_facilities row has an empty country {(fc == '').sum()}")
    print(f"project rows with neither a US state nor a country {((p.state == '') & (p.country == '')).sum()}; "
          f"of them fields_version upgraded {((p.state == '') & (p.country == '') & (p.fields_version == 'upgraded')).sum()}")
    st = p[p.project_status != ""].project_status.value_counts().to_dict()
    print(f"project rows with a status {(p.project_status != '').sum()} {st}; without {(p.project_status == '').sum()}; "
          f"without among fields_version upgraded {((p.project_status == '') & (p.fields_version == 'upgraded')).sum()} of "
          f"{(p.fields_version == 'upgraded').sum()}, among 2236 {((p.project_status == '') & (p.fields_version == '2236')).sum()} of "
          f"{(p.fields_version == '2236').sum()}")
    print(f"project rows with MW {(p.mw != '').sum()}; stored mw_basis {p[p.mw != ''].mw_basis.value_counts().to_dict()}")
