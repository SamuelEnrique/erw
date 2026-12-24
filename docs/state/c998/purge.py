"""Chain 998: the swap. No model call, no network.

    purge.py in PART [PART ...]    the replacements: fills/PART.json with marks/PART_marks.json into the store (fill.py's own merge), fills/PART_cards.json into cards.json
    purge.py out [--dry]           everything that stands only on a host closed by its terms leaves the store, cards.json and funders_checked.md; what left is listed, without the
                                   publisher's words, in swapped_out.json
Run `in` first: an event that is told again names the old one by its first words. An event whose own page is closed goes, whatever its state rests on; an event whose page is open
and whose state's page is closed keeps its line, and its state becomes "not known"."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import fill as fl  # noqa: E402
from closed import shut  # noqa: E402

KEY = "aipower"


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def put(p, x):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(x if isinstance(x, str) else json.dumps(x, indent=1, ensure_ascii=False) + "\n")


def save(comp, year):
    wrong = fl.cl.validate(comp) + fl.yl.validate(year)
    if wrong:
        raise SystemExit("not sound, nothing written:\n" + "\n".join(wrong[:20]))
    fl.cl.save(comp, os.path.join(fl.STORE, "companies"))
    fl.yl.save(year, os.path.join(fl.STORE, "events"))


def swap_in(parts):
    comp, year = fl.store_companies(KEY), fl.store_events(KEY)
    for p in parts:
        fill, marks = load(os.path.join(HERE, "fills", f"{p}.json")), load(os.path.join(HERE, "marks", f"{p}_marks.json"))
        faults = fl.check(fill) + fl.told_twice(fill, year)
        if faults:
            raise SystemExit(f"{p}: " + "\n".join(faults[:20]))
        comp, year, kept, dropped = fl.merge(fill, marks, comp, year, fill["day"])
        print(p, kept, "cells kept;", len(dropped), "dropped", [d["id"] + " " + d["mark"] for d in dropped])
    save(comp, year)


def swap_out(dry):
    comp, year, gone = fl.store_companies(KEY), fl.store_events(KEY), {"events": [], "states": [], "sources": [], "companies": [], "cards": [], "pairs": []}
    keep = []
    for e in year["events"]:
        first = (e.get("sources") or [{}])[0].get("url", "")
        if shut(first):
            gone["events"].append(f"{e['date']} {e['what'][:110]} | {first}")
            continue
        for s in [s for s in e["sources"] if shut(s["url"])]:
            gone["sources"].append(f"{e['date']} {e['what'][:80]} | {s['url']}")
            e["sources"].remove(s)
        if any(shut(u) for u in (e.get("state") or {}).get("pages") or []):
            gone["states"].append(f"{e['date']} {e['what'][:110]} | {e['state']['pages'][0]}")
            e["state"] = {"is": "not known"}
        keep.append(e)
    year["events"] = keep
    leads = [g for g in year.get("gaps") or [] if g.startswith(fl.yl.LEAD)]
    year["gaps"] = [g for g in (fl.yl.gap_of(e) for e in keep) if g] + leads
    rows = []
    for c in comp["companies"]:
        for k in ("role", "status", "owner", "round"):
            if any(shut(u) for u in (c.get(k) or {}).get("pages") or []):
                gone["companies"].append(f"{c['name']}: {k} | {c[k]['pages'][0]}")
                c[k] = None
                if k == "role":
                    c.pop("role")
                else:
                    c["gaps"] = [g for g in c["gaps"] if not g.startswith(k + ":")] + [f"{k}: its page is on a host whose terms bar automated readers"]
        if c.get("role") or c.get("status"):
            if c.get("status") is None:
                for k in ("owner", "round"):      # "no round applies" rests on the status
                    if fl.cl.not_applying(c.get(k)):
                        c[k] = None
                        c["gaps"].append(f"{k}: its status is not held")
            rows.append(c)
        else:
            gone["companies"].append(f"{c['name']}: the whole row")
    comp["companies"] = rows
    comp["gaps"] = fl.comp_gaps(comp)
    cards = load(os.path.join(HERE, "cards.json"))
    for c in cards["cards"]:
        for k in [k for k, v in c.items() if isinstance(v, dict) and shut(v.get("url", ""))]:
            gone["cards"].append(f"{c['name']}: {k} | {c.pop(k)['url']}")
    fp = os.path.join(HERE, "funders_checked.md")
    with open(fp, encoding="utf-8") as f:
        lines = f.read().split("\n")
    left = []
    for line in lines:
        if line.startswith("|") and any(shut(u) for u in re.findall(r"https?://[^\s|)]+", line)):
            cell = [x.strip() for x in line.strip("|").split("|")]
            gone["pairs"].append(" | ".join(cell[:4]))
        else:
            left.append(line)
    print({k: len(v) for k, v in gone.items()})
    if dry:
        wrong = fl.cl.validate(comp) + fl.yl.validate(year)
        print("sound" if not wrong else "\n".join(wrong[:20]))
        return
    save(comp, year)
    put(os.path.join(HERE, "cards.json"), cards)
    put(fp, "\n".join(left))
    p = os.path.join(HERE, "swapped_out.json")
    if os.path.exists(p):
        for k, v in load(p).items():
            gone[k] = v + [x for x in gone[k] if x not in v]
    put(p, gone)


if __name__ == "__main__":
    if sys.argv[1] == "in":
        swap_in(sys.argv[2:])
    else:
        swap_out("--dry" in sys.argv)
