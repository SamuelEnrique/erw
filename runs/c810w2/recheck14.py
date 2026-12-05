"""Chain 810 on window 2 (session 12602), part D: the fourteen findings built again by build_queue.py, unchanged, on the
data machine's own warehouse tables (runs/c810w2/cache, copied read-only by cache_tables.py) in place of Redivis's draft,
into runs/c810w2/recheck14/ (never the branch's findings.json or checks.json), and each finding's chart figures and
sentence compared with the branch's. Usage: python recheck14.py"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QD = ROOT / "docs" / "reviews" / "scv-2026-12-04" / "research-queue"
OUTDIR = Path(__file__).resolve().parent / "recheck14"
OUTDIR.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location("build_queue", QD / "build_queue.py")
bq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bq)
bq.OUT = OUTDIR / "findings.json"
bq.HERE = OUTDIR
sys.argv = ["build_queue.py", "--cache", str(Path(__file__).resolve().parent / "cache")]
bq.main()

now = json.loads(bq.OUT.read_text(encoding="utf-8"))
was = json.loads((ROOT / "site" / "data" / "findings" / "daily" / "findings.json").read_text(encoding="utf-8"))[:14]


def nums(v, out):
    if isinstance(v, bool):
        return out
    if isinstance(v, (int, float)):
        out.append(float(v))
    elif isinstance(v, list):
        for x in v:
            nums(x, out)
    elif isinstance(v, dict):
        for x in v.values():
            nums(x, out)
    return out


lines = []
for a, b in zip(was, now):
    assert a["id"] == b["id"]
    na, nb = nums(a["chart"], []), nums(b["chart"], [])
    moved = [(i, x, y) for i, (x, y) in enumerate(zip(na, nb)) if abs(x - y) > 5e-4 * max(1.0, abs(x))]
    same_sentence = a["sentence"] == b["sentence"]
    shape = "same shape" if len(na) == len(nb) else f"{len(na)} figures then, {len(nb)} now"
    lines.append(f"{a['id']}: {shape}; {len(moved)} figures moved; sentence {'the same' if same_sentence else 'changed'}")
    if not same_sentence:
        lines.append(f"    then: {a['sentence']}")
        lines.append(f"    now:  {b['sentence']}")
    if a["title"] != b["title"]:
        lines.append(f"    title then: {a['title']}")
        lines.append(f"    title now:  {b['title']}")
(OUTDIR / "compare.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
