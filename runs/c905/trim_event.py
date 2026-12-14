"""Chain 905: trim one stored event's sentence by deleting words only (never adding one), for an event whose figures the
held-grid rule took out and left broken ("new generation projects, capable of generating, qualified"). The new sentence's
words must be the old sentence's words, in order, with some left out; else nothing is written. Logged in the store's log.
Usage: trim_event.py STORE.json DATE "start of the sentence" "the trimmed sentence" "reason"."""
import datetime as dt
import json
import os
import re
import sys

path, date, start, new, reason = sys.argv[1:6]
st = json.load(open(path, encoding="utf-8"))
hit = [e for e in st["events"] if e["date"] == date and e["what"].startswith(start)]
assert len(hit) == 1, f"{len(hit)} events match"
e = hit[0]
words = lambda t: [w.rstrip(".") for w in re.findall(r"[\w'.-]+", t)]      # noqa: E731
old_w, new_w = words(e["what"]), words(new)
it = iter(old_w)
assert all(w in it for w in new_w), "the trimmed sentence holds a word, or an order, the stored one does not"
was = e["what"]
e["what"] = new
tmp = path + ".tmp"
json.dump(st, open(tmp, "w", encoding="utf-8"), indent=1, default=str)
os.replace(tmp, path)
with open(path[:-5] + ".log", "a", encoding="utf-8") as f:
    f.write(f"{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}   events, trimmed by chain 905 (words deleted only): {date} {was[:120]!r} -> {new!r}: {reason}\n")
print("trimmed:", date, new)
