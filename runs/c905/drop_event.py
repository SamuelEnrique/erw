"""Chain 905 (copied from chain 875): move one stored event of a store to its left_out, with the reason, and log it in the store's log. For an
event the stage found under a name that is another company's (no rule of the stage catches it yet).
Usage: drop_event.py STORE.json DATE "start of the sentence" "reason"."""
import datetime as dt
import json
import os
import sys

path, date, start, reason = sys.argv[1:5]
st = json.load(open(path, encoding="utf-8"))
hit = [e for e in st["events"] if e["date"] == date and e["what"].startswith(start)]
assert len(hit) == 1, f"{len(hit)} events match"
e = hit[0]
st["events"] = [x for x in st["events"] if x is not e]
day = dt.date.today().isoformat()
st["left_out"].append({"date": e["date"], "what": e["what"], "reason": reason, "pages": [s["url"] for s in e["sources"]][:4],
                       "found_by": "a reader's verdict, checked (chain 905)", "day": day})
tmp = path + ".tmp"
json.dump(st, open(tmp, "w", encoding="utf-8"), indent=1, default=str)
os.replace(tmp, path)
with open(path[:-5] + ".log", "a", encoding="utf-8") as f:
    f.write(f"{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}   events, taken out by chain 905 on a verdict: {e['date']} {e['what'][:100]!r}: {reason}\n")
print("taken out:", e["date"], e["what"][:120])
