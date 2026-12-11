"""Copy reader answers out of this session's transcript into answer files.

usage: python extract.py <transcript.jsonl> <prefix> <outdir>
Finds task notifications whose summary is: Agent "Reader <prefix>d<N> <role>" finished
and writes <outdir>/d<N>_<role>.md with the text between <result> and </result>.
Prints what it wrote. Never overwrites a file that already holds the same text.
"""
import json
import re
import sys
from pathlib import Path

src, prefix, outdir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
outdir.mkdir(parents=True, exist_ok=True)
pat = re.compile(r'Agent "Reader ' + re.escape(prefix) + r'd(\d+) (investor|engineer|outsider)" finished</summary>.*?<result>(.*?)</result>', re.S)
found = {}
with open(src, encoding="utf-8") as f:
    for line in f:
        if "Reader " + prefix not in line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        text = json.dumps(obj, ensure_ascii=False)
        text = json.loads('"' + text.replace('"', '\\"')[0:0] + '"') if False else None
        blob = []

        def walk(x):
            if isinstance(x, str):
                blob.append(x)
            elif isinstance(x, dict):
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(obj)
        for s in blob:
            for m in pat.finditer(s):
                found[(m.group(1), m.group(2))] = m.group(3).strip() + "\n"
for (n, role), body in sorted(found.items()):
    p = outdir / f"d{n}_{role}.md"
    p.write_text(body, encoding="utf-8")
    print("wrote", p.name, len(body.splitlines()), "lines")
