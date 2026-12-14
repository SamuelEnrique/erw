"""Chain 910, builder 4 (session 23014): which earlier questions does side by side touch?

    python runs/c910/b4_scan.py

For every question of the sixty, the twenties, the stored answers and the thirty: the answer engine.pick chooses, and
whether engine.sides_named reads it as a side-by-side question (the sides and the one-side questions are printed). No
table is opened and no model is called. A question that is not listed takes the path it took before.
"""
import glob
import json
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
R = os.path.join(WT, "warehouse", "analysis", "research")
sys.path.insert(0, R)
import engine  # noqa: E402
import research_common as common  # noqa: E402


def questions():
    out = []
    for p in sorted(glob.glob(os.path.join(R, "sixty_c840.json")) + glob.glob(os.path.join(R, "twenty_c840*.json")) + [os.path.join(R, "thirty_c910.json")]):
        if p.endswith("_results.json") or p.endswith("_checks.json"):
            continue
        with open(p, encoding="utf-8") as f:
            j = json.load(f)
        for q in j.get("questions", []):
            out.append((os.path.basename(p)[:-5] + ":" + str(q.get("id")), q["question"]))
    with open(os.path.join(WT, "site", "data", "research", "answers.json"), encoding="utf-8") as f:
        a = json.load(f)
    for i, q in enumerate(a.get("questions", [])):
        out.append((f"stored:{i}", q if isinstance(q, str) else q.get("question")))
    for i, q in enumerate(a.get("refusals", [])):
        out.append((f"stored_refusal:{i}", q if isinstance(q, str) else q.get("question")))
    return out


qs = questions()
declared = [m for m in engine.MODULES if getattr(engine.load(m), "SIDES", None)]
print("answers that declare SIDES:", ", ".join(declared))
touched = 0
compare = 0
for k, q in qs:
    whole = common.places_written_whole(common.dates_written_whole(q))
    if engine.COMPARE.search(whole.lower()):
        compare += 1
    m, why = engine.pick(q)
    if m is None:
        continue
    if m.NAME == "retail_power":      # the one change outside side by side: a span of months ending now is refused by name
        try:
            m.read_question(whole)
        except m.NoData as exc:
            if "span of months" in str(exc):
                print(f"RETAIL SPAN REFUSED {k}: {q}")
    named = engine.sides_named(whole, m)
    if named:
        touched += 1
        print(f"SIDE BY SIDE {k} ({m.NAME}): {q}")
        for lab, one in named:
            print(f"      {lab}: {one}")
print(f"questions: {len(qs)} | holding a comparison word: {compare} | read as side by side: {touched}")
