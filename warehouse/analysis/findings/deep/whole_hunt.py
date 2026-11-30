#!/usr/bin/env python3
"""The statistics block of the deep hunt's drafts, with the claims counted over the whole hunt (decided by chain 795 on 29
November 2026, docs/reviews/rulings-decided-2026-11-29.md; the Automated Analysis audit of 26 November, finding 6).

Energy Research Warehouse (ERW). A hunt is every family of one chain's run (HUNTS). Each family's run leaves its own file,
runs/deep/<day>/<family>/<family>.json, with one row a region of a candidate and, where a claim was tested, whether it
passed and (since this session) its straight-line trend's p-value. The whole hunt is read from those files alone, each
family's newest one:

  - the claims tested and passed, summed over every family, when every family's file is here. When one is not, the count
    is not held: the block says so and names how many files are missing, and no family's own count is given as the hunt's;
  - each claim's Benjamini-Hochberg q-value over the trend p-values of the whole hunt, when every file that tested claims
    by the five tests of a yearly series keeps every claim's p-value. A file written before this session keeps none, so
    the q-value is then not held. The families EVENT_STUDIES test an event or a filing and not a trend: their claims are
    counted and have no p-value to keep.

A caveat beside the claim, never a test, and no draft's state changes: --write changes the card of a draft still in state
draft and nothing else of it (builder.patch_rows' rule), and adds the block and its footnote only.

    python warehouse/analysis/findings/deep/whole_hunt.py --chain 502            # the count as the files give it; writes nothing
    python warehouse/analysis/findings/deep/whole_hunt.py --chain 502 --write    # the cards of its drafts still in state draft
"""

import argparse
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FINDINGS = os.path.abspath(os.path.join(HERE, ".."))
ROOT = os.path.abspath(os.path.join(FINDINGS, "..", "..", ".."))
sys.path.insert(0, FINDINGS)
import findings_common as common  # noqa: E402

OUT = os.path.join(ROOT, "runs", "deep")
# the families of each hunt, by the folder their run writes (tests/test_c795_analysis_statistics.py holds the list to the
# modules' own runs)
HUNTS = {
    164: ["prices", "prices_markets", "prices_fuels", "demand", "generation_pipeline_buildout", "generation_pipeline_mix", "generation_pipeline_fleets",
          "gas", "oil_products_world_oil", "oil_products_world_regional", "oil_products_world_world", "coal_uranium_metals", "emissions_climate",
          "queues_deals_datacenters_queues", "queues_deals_datacenters_datacenters", "tariffs_policy_retail", "markets_operations", "other_us", "cross_family"],
    502: ["authorities", "boem502", "cross502", "cross502_util", "events", "forecasts", "forecasts_revisions", "gas502", "large_load", "large_load_size",
          "misc502", "oilx502", "ops502", "part_d", "regions", "rte502", "seds502", "seds502_tariffs", "trade", "utilities861", "weather", "world_power",
          "worldco2", "worldcoal", "worldoil",
          "the_rest"],   # no module's run writes this folder: a dry run of 19 November 2026, whose claims were tried as the others were
}
EVENT_STUDIES = {"events", "large_load", "large_load_size"}
CAVEAT = ("Many claims were tested in this hunt; a claim's q-value is the false discovery rate at which its trend would still be kept over "
          "all of them. A caveat, not a test a draft had to pass.")
METHOD = "Benjamini-Hochberg over each claim's straight-line trend p-value (the full years), over every family of the hunt"


def family_file(family, out_root):
    """The newest file of one family's run, or None."""
    found = sorted(glob.glob(os.path.join(out_root, "*", family, family.replace("_size", "") + ".json")) + glob.glob(os.path.join(out_root, "*", family, family + ".json")))
    return found[-1] if found else None


def read(chain, out_root=None, instead=None):
    """The whole hunt as its files count it. `instead`: {family: the results of a run under way, read in the place of its
    file}. Returns {held, why, q_held, q_why, claims_tested, claims_passing, claims_with_a_trend_p, families, q: {(family,
    candidate, region): q}}."""
    out_root, instead = out_root or OUT, instead or {}
    names = HUNTS.get(chain)
    if not names:
        return {"held": False, "why": f"the families of chain {chain}'s hunt are not listed", "q_held": False, "q": {}}
    rows, missing, no_p = [], [], []
    for family in names:
        results = instead.get(family)
        if results is None:
            path = family_file(family, out_root)
            if path is None:
                missing.append(family)
                continue
            with open(path, encoding="utf-8") as f:
                results = json.load(f)["results"]
        tested = [r for r in results if "passed" in r]
        if family not in EVENT_STUDIES and any("p_trend" not in r for r in tested):
            no_p.append(family)
        rows += [(family, r) for r in tested]
    if missing:
        return {"held": False, "why": f"the files of {len(missing)} of its {len(names)} families are not held on the machine that wrote this", "missing": missing,
                "q_held": False, "q": {}}
    with_p = [(f, r) for f, r in rows if r.get("p_trend") is not None]
    q_held = not no_p
    q = {(f, r["candidate"], str(r["region"])): v for (f, r), v in zip(with_p, common.bh_q([r["p_trend"] for _, r in with_p]))} if q_held else {}
    return {"held": True, "why": None, "q_held": q_held, "q": q, "families": len(names),
            "q_why": None if q_held else f"the files of {len(no_p)} of its {len(names)} families keep no p-value of their claims",
            "claims_tested": len(rows), "claims_passing": sum(1 for _, r in rows if r["passed"]), "claims_with_a_trend_p": len(with_p) if q_held else None}


def block(whole, family, candidate, region, p_trend, shape):
    """The statistics block of one draft: session 361's, its round the whole hunt."""
    rnd = {"name": "this hunt", "p_trend": p_trend, "method": METHOD, "caveat": CAVEAT, "over": "every family of the hunt"}
    if whole["held"]:
        rnd.update({k: whole[k] for k in ("claims_tested", "claims_passing", "claims_with_a_trend_p", "families")})
        rnd["q_bh"] = whole["q"].get((family, candidate, str(region)))
        if not whole["q_held"]:
            rnd["q_not_held"] = whole["q_why"]
    else:
        rnd.update(claims_tested=None, claims_passing=None, q_bh=None, not_held=whole["why"])
    return {"session": 361, "round": rnd, "shape": shape}


def footnote(st):
    """The block in the card's footnote."""
    sh, rd = st.get("shape"), st["round"]
    text = f" Its shape: {sh['words']}." if sh and sh["step_better"] else ""
    if rd.get("not_held"):
        return text + f" How many claims this hunt tested is not held: {rd['not_held']}."
    text += f" This hunt tested {common.fmt(rd['claims_tested'], 0)} claims over its {rd['families']} families and {common.fmt(rd['claims_passing'], 0)} passed its tests"
    if rd.get("q_bh") is not None:
        text += f"; this claim's q-value over the whole hunt is {common.fmt(rd['q_bh'], 3)}"
    elif rd.get("q_not_held"):
        text += f"; its q-value over the whole hunt is not held ({rd['q_not_held']})"
    return text + " (a caveat, not a test)."


def family_of(card):
    """The run's family of a stored draft is not on its card (the card's is the review list's); found by its candidate."""
    h = card["hunt"]
    return [h["family"], h["pattern"], str(h["region"])]


def attach(card, whole, family=None):
    """The card with the block as the hunt's files give it now, its footnote's sentence added or replaced. A draft built
    before the block has its p-value and shape computed from its own chart's yearly values; nothing else of it moves."""
    card = json.loads(json.dumps(card))
    old = card.get("statistics")
    if old and old["round"].get("name") == "this hunt":
        p, shape = old["round"].get("p_trend"), old.get("shape")
        card["footnote"] = card["footnote"].replace(footnote(old), "")
    else:
        ch = card.get("chart") or {}
        yearly = ch.get("kind") == "flag_line" and len(ch.get("series") or []) == 1 and all(v is not None for v in ch["series"][0]["values"])
        yearly = yearly and all(str(x).isdigit() for x in ch["x"])
        years, vals = (ch["x"], ch["series"][0]["values"]) if yearly else ([], [])
        p, shape = common.trend_p(years, vals), common.step_or_trend(years, vals)
    _, candidate, region = family_of(card)
    keys = [k for k in whole["q"] if k[1] == candidate and k[2] == region]
    fam = family or (keys[0][0] if len(keys) == 1 else None)
    card["statistics"] = block(whole, fam, candidate, region, p, shape)
    card["footnote"] += footnote(card["statistics"])
    return card


def write(chain, whole, log=print):
    """The cards of one hunt's drafts still in state draft: read, the block attached, the card alone put back."""
    import requests
    import builder
    base, h = builder._rest()
    r = requests.get(base, params={"select": "id,card", "rule": "eq.hunt", "state": "eq.draft", "id": "like.scan-deep-*", "limit": "5000"}, headers=h, timeout=120)
    r.raise_for_status()
    done = 0
    for d in r.json():
        if (d["card"].get("hunt") or {}).get("chain") != chain:
            continue
        w = requests.patch(base, params={"id": f"eq.{d['id']}", "state": "eq.draft"}, data=json.dumps({"card": attach(d["card"], whole)}, default=common.round6, allow_nan=False),
                           headers={**h, "Prefer": "return=representation"}, timeout=120)
        w.raise_for_status()
        done += 1 if w.json() else 0
    log(f"{done} draft(s) of chain {chain}'s hunt carry the block; no state changed")
    return done


def main(argv=None):
    ap = argparse.ArgumentParser(description="The statistics block over a whole findings hunt")
    ap.add_argument("--chain", type=int, required=True)
    ap.add_argument("--runs", default=OUT)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    whole = read(a.chain, a.runs)
    if whole["held"]:
        print(f"chain {a.chain}'s hunt: {whole['claims_tested']:,} claims tested over {whole['families']} families, {whole['claims_passing']:,} passed; "
              + (f"{whole['claims_with_a_trend_p']:,} with a trend p-value" if whole["q_held"] else f"no q-value: {whole['q_why']}"))
    else:
        print(f"chain {a.chain}'s hunt: the count is not held: {whole['why']}" + (f" ({', '.join(whole['missing'])})" if whole.get("missing") else ""))
    if a.write:
        write(a.chain, whole)
    return 0


if __name__ == "__main__":
    sys.exit(main())
