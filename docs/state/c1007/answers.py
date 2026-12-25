#!/usr/bin/env python3
"""Chain 1007, part C: the fresh readers' answers, kept and laid beside the question each page was written to answer.

    <venv python> docs/state/c1007/answers.py keep <round> <journal.jsonl>     one run's answers into docs/state/c1007/readers/round<N>.json
    <venv python> docs/state/c1007/answers.py show <round> [page ...]          each page: its question, and what the three readers said
    <venv python> docs/state/c1007/answers.py count                            every round: pages, readers, who would click, faults named
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = os.path.join(HERE, "readers")
WHO = ["partner", "student", "engineer"]
LISTS = [("not_understood", "?"), ("wrong", "X"), ("tone", "~")]


def path_of(n):
    return os.path.join(KEEP, f"round{n}.json")


def load(n):
    with open(path_of(n), encoding="utf-8") as f:
        return json.load(f)


def found(x):
    """The reader's answer inside a journal line, wherever this version of the journal keeps it."""
    if isinstance(x, dict):
        if "purpose" in x and "click" in x:
            return x
        for v in x.values():
            got = found(v)
            if got:
                return got
    if isinstance(x, str) and x.lstrip().startswith("{") and '"purpose"' in x:
        return found(json.loads(x))
    return None


def keep(n, journal):
    label, got = {}, {}
    with open(journal, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r.get("label"):
                label[r["agentId"]] = r["label"]
            a = found(r)
            if a and r.get("agentId") in label:
                got[label[r["agentId"]]] = a
    old = load(n) if os.path.exists(path_of(n)) else []
    merged = {f"{a['page']}:{a['who']}": a for a in old}
    for k, a in got.items():
        page, who = k.rsplit(":", 1)
        merged[k] = {"page": page, "who": who, **{f: a.get(f) for f in ["purpose", "click", "why", "after_first", "not_understood", "wrong", "tone", "one_change"]}}
    os.makedirs(KEEP, exist_ok=True)
    out = sorted(merged.values(), key=lambda a: (a["page"], WHO.index(a["who"])))
    with open(path_of(n), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(out, indent=1, ensure_ascii=False).replace(chr(0x2014), ",") + "\n")
    print(f"round {n}: {len(got)} answers read, {len(out)} kept, {len({a['page'] for a in out})} pages; asked and silent: {sorted(set(label.values()) - set(got))}")


def show(n, pages):
    for name in pages or sorted({a["page"] for a in load(n)}):
        with open(os.path.join(HERE, "pages", name + ".json"), encoding="utf-8") as f:
            p = json.load(f)
        print(f"\n==== {name}  ASKS: {p['question']}\n     {p['title']['new']} | {p['line']['new']} | {p['first'].get('new', '')}")
        for a in load(n):
            if a["page"] != name:
                continue
            print(f"  {a['who']}{'' if a['click'] else '  WOULD NOT CLICK'}: {a['purpose']}\n     why: {a['why']}\n     after: {a['after_first']}")
            for k, mark in LISTS:
                for q in a[k]:
                    print(f"     {mark} \"{q['quote']}\": {q['why']}")
            print(f"     change: {a['one_change']}")


def count():
    for f in sorted(os.listdir(KEEP)):
        if f.startswith("round") and f.endswith(".json"):
            a = load(int(f[5:-5]))
            print(f"{f[:-5]}: {len({x['page'] for x in a})} pages, {len(a)} readers, {sum(bool(x['click']) for x in a)} would click ("
                  + ", ".join(f"{w} {sum(bool(x['click']) for x in a if x['who'] == w)} of {sum(x['who'] == w for x in a)}" for w in WHO) + "); "
                  + ", ".join(f"{k} {sum(len(x[k]) for x in a)}" for k, _ in LISTS))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    what = sys.argv[1]
    if what == "keep":
        keep(int(sys.argv[2]), sys.argv[3])
    elif what == "show":
        show(int(sys.argv[2]), sys.argv[3:])
    else:
        count()
