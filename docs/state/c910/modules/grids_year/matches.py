"""Chain 910: every Research answer whose MATCH groups a question holds, with its group count and the AVOID word that keeps it off, if any.
The engine picks the first with the most groups among those not kept off. Usage: matches.py <file of questions, one a line>
Run from the research worktree's root with RESEARCH_GENERAL=off."""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), "warehouse", "analysis", "research"))
import research_common as common  # noqa: E402
import engine  # noqa: E402

for q in open(sys.argv[1], encoding="utf-8").read().splitlines():
    if not q.strip():
        continue
    w = engine.words(common.places_written_whole(common.dates_written_whole(q)))
    print("Q:", q)
    for name in engine.MODULES:
        m = engine.load(name)
        if all(any(k in w for k in grp) for grp in m.MATCH):
            kept = [k for k in getattr(m, "AVOID", ()) if k in w]
            print(f"   {name} groups={len(m.MATCH)}" + (f" AVOID {kept[:3]}" if kept else ""))
