"""Chain 840 (part B4): the sixty test questions asked through Research, with the chain's spending cap checked before each.

Energy Research Warehouse (ERW).

    python warehouse/analysis/research/run_sixty.py --questions warehouse/analysis/research/sixty_c840.json
        --out runs/c840/sixty --ledger docs/state/spend_c840.csv --cap 5 [--only d01,d02] [--in-dir ...]

Each question goes to engine.answer, as a typed question does: a written answer first, then the general path, whose
planner's model calls are written to the site's cost ledger under site_ask_eval (strictly). Every question's cost is
also a line of the chain's own ledger (--ledger), and the ledger's total is read before each question: none is asked
once the total reaches 90 percent of the cap, or when the dearest question so far (at least USD 0.15) would take the
total past the cap. A question already in --out is not asked again. Writes <out>/<id>.json and <out>/results.csv.
"""

import argparse
import csv
import datetime as dt
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def ledger_total(path):
    if not os.path.exists(path):
        return 0.0, 0.0
    tot, dear = 0.0, 0.0
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            try:
                u = float(r["usd"])
            except (KeyError, ValueError):
                continue
            tot += u
            dear = max(dear, u)
    return tot, dear


def ledger_add(path, row):
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["at_utc", "what", "usd", "question_id", "step", "note"])
        if new:
            w.writeheader()
        w.writerow(row)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--cap", type=float, required=True)
    ap.add_argument("--only")
    ap.add_argument("--offline-again", action="store_true", help="build the cards of questions already asked again from their recorded planner answers")
    ap.add_argument("--in-dir")
    a = ap.parse_args(argv)
    os.environ["RESEARCH_GENERAL_STEP"] = "site_ask_eval"
    os.environ["RESEARCH_GENERAL_DAILY_USD"] = "1000"     # the cap is this file's, checked below
    import engine
    qs = json.load(open(a.questions, encoding="utf-8"))["questions"]
    only = set(a.only.split(",")) if a.only else None
    os.makedirs(a.out, exist_ok=True)
    for q in qs:
        if only and q["id"] not in only:
            continue
        path = os.path.join(a.out, q["id"] + ".json")
        if os.path.exists(path) and a.offline_again:
            # the card built again from the planner's recorded answer (no model call), after a change to this side
            rec = json.load(open(path, encoding="utf-8"))
            import general
            tag = __import__("hashlib").sha1(q["question"].encode()).hexdigest()[:8]
            pl = os.path.join(a.out, "files", f"planner_{tag}.json")
            if rec.get("path") == "general" and os.path.exists(pl):
                card = general.answer(q["question"], a.in_dir, os.path.join(a.out, "files"), planned=json.load(open(pl, encoding="utf-8")), log=lambda m: print("  " + m))
                rec.update({"outcome": "answered" if card.get("id") != "research_refusal" else "refused", "kind": (card.get("general") or {}).get("kind") or "",
                            "card_id": card.get("card_id"), "sentence": card.get("subtitle") if card.get("id") != "research_refusal" else "",
                            "headline": (card.get("headline") or {}).get("as_written") or "", "refusal": card.get("refusal") or "", "card": card,
                            "rebuilt_offline": True})
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    json.dump(rec, f, indent=1, ensure_ascii=False, default=str)
                print(f"{q['id']}: rebuilt offline: {rec['outcome']} ({rec['kind']}) {rec['headline']}")
            continue
        if os.path.exists(path):
            continue
        tot, dear = ledger_total(a.ledger)
        if tot >= 0.9 * a.cap or tot + max(0.15, dear) > a.cap:
            print(f"stopped before {q['id']}: USD {tot:.4f} spent of USD {a.cap:.2f}")
            break
        t0 = time.time()
        card = engine.answer(q["question"], a.in_dir, os.path.join(a.out, "files"), log=lambda m: print("  " + m))
        secs = round(time.time() - t0, 1)
        g = card.get("general") or {}
        usd = float(g.get("cost_usd") or 0)
        if usd:
            ledger_add(a.ledger, {"at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "what": f"research test {q['id']}",
                                  "usd": f"{usd:.6f}", "question_id": g.get("question_id") or "", "step": g.get("step") or "", "note": g.get("kind") or ""})
        rec = {"id": q["id"], "persona": q["persona"], "subject": q["subject"], "expect": q["expect"], "question": q["question"],
               "path": card.get("path") or ("written" if card.get("id") != "research_refusal" else "refusal"),
               "outcome": "answered" if card.get("id") != "research_refusal" else "refused", "kind": g.get("kind") or "",
               "card_id": card.get("card_id"), "sentence": card.get("subtitle") if card.get("id") != "research_refusal" else "",
               "headline": (card.get("headline") or {}).get("as_written") or "", "refusal": card.get("refusal") or "",
               "usd": round(usd, 6), "seconds_planner": g.get("seconds"), "seconds_total": secs, "card": card}
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(rec, f, indent=1, ensure_ascii=False, default=str)
        print(f"{q['id']}: {rec['outcome']} ({rec['kind'] or rec['path']}) USD {usd:.4f} {secs} s {rec['headline']}")
    rows = []
    for q in qs:
        p = os.path.join(a.out, q["id"] + ".json")
        if os.path.exists(p):
            r = json.load(open(p, encoding="utf-8"))
            rows.append({k: r.get(k) for k in ("id", "persona", "subject", "expect", "outcome", "path", "kind", "headline", "usd", "seconds_planner", "seconds_total", "question", "sentence", "refusal")})
    with open(os.path.join(a.out, "results.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["id"])
        w.writeheader()
        w.writerows(rows)
    tot, _ = ledger_total(a.ledger)
    print(f"{len(rows)} of {len(qs)} asked; USD {tot:.4f} in the chain's ledger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
