"""Session 11410: are the figures of two drawings the same? Compares every *_fig.json / *_n.json of dir A (tag a) with
dir B (tag b), leaving out the downloads line's not-held marks, which a words fix may change.
    python cmp_figs.py <dirA> <tagA> <dirB> <tagB>
"""
import glob
import json
import os
import sys

da, ta, db, tb = sys.argv[1:5]
ok = True
for pa in sorted(glob.glob(os.path.join(da, f"{ta}_*.json"))):
    name = os.path.basename(pa)[len(ta):]
    pb = os.path.join(db, tb + name)
    if not os.path.exists(pb):
        print("missing", pb)
        ok = False
        continue
    a, b = json.load(open(pa, encoding="utf-8")), json.load(open(pb, encoding="utf-8"))
    if isinstance(a, list):
        drop = {"nowhere", "catalogue"}
        a = [x for x in a if x[1] not in drop]
        b = [x for x in b if x[1] not in drop]
    same = a == b
    ok &= same
    print(f"{name}: {len(a)} figures, {'same' if same else 'DIFFER'}")
print("ALL SAME" if ok else "SOME DIFFER")
