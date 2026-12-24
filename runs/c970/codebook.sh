#!/bin/bash
# Chain 970: the codebook of new tables on a branch: codebook.sh <worktree> <table> [...]   reads the tables of the main checkout
M=$(cygpath -m "$(cd "$(dirname "$0")/../.." && pwd)"); P=$M/.venv/Scripts/python.exe; W=$1; shift; cd "$W" || exit 9; export ERW_DATA=$M/warehouse/output
$P warehouse/codebook/build_variables.py --tables "$@" && $P $M/runs/c970/codebook_hand.py $M/runs/c970/hand.yaml "$@" && $P warehouse/codebook/build_variables.py --apply $M/runs/c970/hand.yaml && $P warehouse/codebook/build_docs.py --site || exit 1
$P warehouse/codebook/build_docs.py --check || exit 1
$P - "$@" <<'Q' || exit 1
import sys, yaml
sh = yaml.safe_load(open("warehouse/metadata/variables/_shared.yaml", encoding="utf-8"))["columns"]; bad = []
for t in sys.argv[1:]:
    d = yaml.safe_load(open(f"warehouse/metadata/variables/{t}.yaml", encoding="utf-8"))
    bad += [f"{t}.{k}" for k in ("row", "time", "vintage_rule") if not d.get(k)] + [f"{t}.{v['name']}" for v in d["variables"] if not v.get("label")] + [f"{t}.{c['name']}" for c in d["columns"] if c["name"] not in sh and not (c.get("label") and c.get("unit"))]
print("without a written field:", bad); sys.exit(bool(bad))
Q
ERW_CODEBOOK_TABLES=$ERW_DATA $P -m unittest tests.test_codebook
