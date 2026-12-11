"""Chain 875: which of an event's names a source's passages hold (why date_elsewhere tied a month to it).
Usage: why_month.py STATE.json SOURCE_ID "event text"."""
import json
import re
import sys

st = json.load(open(sys.argv[1], encoding="utf-8"))
sid, text = sys.argv[2], sys.argv[3]
names = {w for w in re.findall(r"\b[A-Z][A-Za-z0-9&-]{2,}\b", text)} - {
    "The", "NRC", "DOE", "United", "States", "Department", "Energy", "Nuclear", "Power", "Commission", "Regulatory", "USD", "Unit", "Plant",
    "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"}
print("names:", sorted(names))
for x in st["sources"].values():
    if x["id"] == sid:
        for i, c in enumerate(x["cited"]):
            hits = [w for w in names if re.search(rf"\b{re.escape(w)}\b", c)]
            if hits:
                print(i, hits)
