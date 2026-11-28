"""Companies rebuilt on 26 November: operating MW from EIA-860M's October inventory, planned MW from its September one.
A generator in September's planned list that began operating by October is then in both. Counts it from the shards'
public links alone (standard library). Also diffs the index before and after the rebuild (git show of the two
commits' index.json). Read only; run from the repository root: python <this> [before_index] [after_index]."""
import json
import os
import subprocess
import sys
from collections import defaultdict

ROOT = os.getcwd()
REV_BEFORE = "8bfc0cc50^"
REV_AFTER = "8bfc0cc50"


def show(rev, path):
    out = subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, cwd=ROOT).stdout
    return json.loads(out.decode("utf-8"))


def shards(rev):
    for i in range(256):
        yield show(rev, f"site/data/companies/c/{i:02x}.json")


def gen_key(row):
    # eia860m rows: "eia860:<plant>:<gen>" in the row column
    return row


def overlap(rev):
    ix = show(rev, "site/data/companies/index.json")
    tables = ix["tables"]
    ti = {t: i for i, t in enumerate(tables)}
    op, pl = ti.get("eia860m_operating_generators"), ti.get("eia860m_planned_generators")
    res = {"companies": 0, "generators": 0, "mw_planned_side": 0.0, "mw_operating_side": 0.0, "examples": []}
    all_op, all_pl = {}, {}
    for sh in shards(rev):
        for cid, c in sh.items():
            o = {l[2]: float(l[6] or 0) for l in c["links"] if l[1] == op}
            p = {l[2]: float(l[6] or 0) for l in c["links"] if l[1] == pl}
            for k, v in o.items():
                all_op[k] = v
            for k, v in p.items():
                all_pl[k] = v
            both = set(o) & set(p)
            if both:
                res["companies"] += 1
                res["generators"] += len(both)
                res["mw_planned_side"] += sum(p[k] or 0 for k in both)
                res["mw_operating_side"] += sum(o[k] or 0 for k in both)
                if len(res["examples"]) < 8:
                    res["examples"].append([cid, c["name"], len(both), round(sum(p[k] or 0 for k in both), 1)])
    anyboth = set(all_op) & set(all_pl)
    res["generators_in_both_any_company"] = len(anyboth)
    res["mw_in_both_any_company_planned_side"] = round(sum(all_pl[k] or 0 for k in anyboth), 1)
    res["mw_planned_side"] = round(res["mw_planned_side"], 1)
    res["mw_operating_side"] = round(res["mw_operating_side"], 1)
    res["sample_row_ids"] = sorted(anyboth)[:5]
    res["sources"] = {k: ix["sources"].get(k, "")[:200] for k in ("eia860m_operating_generators", "eia860m_planned_generators")}
    return res


def index_diff():
    a, b = show(REV_BEFORE, "site/data/companies/index.json"), show(REV_AFTER, "site/data/companies/index.json")
    out = {}
    for k in ("built", "n_listed", "n_directory", "held_only", "held_links", "kinds", "grids", "segments"):
        out[k] = [a.get(k), b.get(k)]
    out["states_moved"] = {s: [a["states"].get(s), b["states"].get(s)] for s in set(a["states"]) | set(b["states"])
                           if a["states"].get(s) != b["states"].get(s)}
    return out


def main():
    res = {"index_before_after": index_diff(), "overlap_after": overlap(REV_AFTER), "overlap_before": overlap(REV_BEFORE)}
    json.dump(res, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
