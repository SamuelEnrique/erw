"""Chain 940 (session 26023): one line for each unsettled row of settle_verdicts.py's output, for reading.
    python -I runs/c940/unsettled_brief.py runs/c940/probe_ns/settle_verdicts131.out
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
EMPTY = ("", "''")
cur = None
for ln in open(sys.argv[1], encoding="utf-8"):
    if ln.startswith("UNSETTLED"):
        if cur:
            print(cur)
        p = ln.split("|")
        cur = p[0][10:].strip()[5:] + " |" + p[1].strip() + "| "
    elif ln.startswith("     ") and cur is not None:
        e, rest = ln.strip().split(": ", 1)
        v = "not sure" if rest.startswith("not sure") else "not right" if rest.startswith("not right") else rest.split(" ")[0] if rest.startswith("right") else "KL"
        t = rest[len("known limits" if v == "KL" else v):].strip().strip("'\"")
        t = t.replace("known limits: ", "").replace("not sure: ", "")[:50]
        cur += f" {e[3:]}:{v}{(' ' + t) if t not in EMPTY else ''};"
if cur:
    print(cur)
