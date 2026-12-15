"""Chain 900, part E (session 21036): no request. The words around a phrase in each saved exhibit of
runs/c900/raw_<name>/ (sec_slides.py's files), oldest first.
    python -I runs/c900/sec_pipe/read_pipe.py <name> "<phrase regex>" [before] [after]
"""
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
name, phrase = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 100
after = int(sys.argv[4]) if len(sys.argv) > 4 else 500
RAW = os.path.join(ROOT, "runs", "c900", f"raw_{name}")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING
_out = sys.stdout.write
sys.stdout.write = lambda x, _w=_out: _w(x.replace(chr(0x2014), "-"))  # _nodash: the repository holds no em dash; a filing's is printed as a hyphen


def text_of(p):
    s = open(p, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))


for x in sorted(json.load(open(os.path.join(RAW, "slides.json"))), key=lambda y: y["filed"]):
    p = os.path.join(RAW, x.get("file") or "none")
    if not os.path.exists(p):
        print(f"== {x['filed']}: no file")
        continue
    t = text_of(p)
    ms = list(re.finditer(phrase, t, re.I))
    print(f"== filed {x['filed']} {x.get('file')}: {len(ms)} matches")
    last = -10**9
    for m in ms:
        if m.start() < last + after:
            continue
        print("   " + t[max(0, m.start() - before): m.start() + after])
        last = m.start()
