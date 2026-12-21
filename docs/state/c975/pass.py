#!/usr/bin/env python3
"""Chain 975: a fill's way through its two checks. INTERNAL.
  python docs/state/c975/pass.py sheet lng_companies [parts]   check the fill; write its second reader's sheets, in parts
  python docs/state/c975/pass.py merge lng_companies [--day D] join the marks files and merge what is right into the store
Exit 0 done, 1 the fill is not clean or a mark is missing."""
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
D = os.path.join(ROOT, "docs", "state", "c975")
FILL = os.path.join(ROOT, "warehouse", "thesis", "fill.py")


def run(*a):
    return subprocess.run([sys.executable, FILL, *a], cwd=ROOT, env=dict(os.environ, PYTHONIOENCODING="utf-8")).returncode


def main():
    what, name = sys.argv[1], sys.argv[2]
    fill = os.path.join(D, "fill", name + ".json")
    if what == "sheet":
        if run("check", fill):
            return 1
        whole = os.path.join(D, "sheets", name + ".json")
        if run("sheet", fill, "--out", whole):
            return 1
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        if n > 1:
            s = json.load(open(whole, encoding="utf-8"))
            cells, size = s["cells"], -(-len(s["cells"]) // n)
            for i in range(n):
                part = dict(s, cells=cells[i * size:(i + 1) * size])
                json.dump(part, open(os.path.join(D, "sheets", f"{name}.{i + 1}.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
                print(f"part {i + 1}: {len(part['cells'])} cells, {part['cells'][0]['id']} to {part['cells'][-1]['id']}")
        return 0
    parts = sorted(glob.glob(os.path.join(D, "marks", name + ".[0-9].json"))) or [os.path.join(D, "marks", name + ".json")]
    got = [json.load(open(p, encoding="utf-8")) for p in parts]
    joined = {"by": f"second reader, {name}", "day": max(g["day"] for g in got), "marks": {k: v for g in got for k, v in g["marks"].items()}}
    out = os.path.join(D, "marks", name + ".joined.json")
    json.dump(joined, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return run("merge", fill, "--marks", out)


if __name__ == "__main__":
    sys.exit(main())
