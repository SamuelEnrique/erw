# Chain 810 (session 12600): the findings library's cards, as a reviewer would be shown them: which are about a
# battery or storage, which carry the hunt's statistics block or its five tests' words. Prints names and yes or no.
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
root = sys.argv[1]
BATTERY = re.compile(r"batter|storage", re.I)
FIVE = re.compile(r"typical yearly move|survives a change of window|its strength|holds in more than one year|five tests", re.I)
CLAIM = re.compile(r"significan|p [<=] 0|standard error|confidence", re.I)
for p in sorted(glob.glob(os.path.join(root, "site", "data", "findings", "*.json"))):
    name = os.path.basename(p)[:-5]
    if name == "catalogue":
        continue
    c = json.load(open(p, encoding="utf-8"))
    text = json.dumps(c)
    words = f"{c.get('card_id', name)} {c.get('title', '')}"
    print(f"{name:32s} battery in id or title: {'yes' if BATTERY.search(words) else 'no ':3s} | battery anywhere: {'yes' if BATTERY.search(text) else 'no ':3s} | statistics block: {'yes' if c.get('statistics') else 'no ':3s} | five tests' words: {'yes' if FIVE.search(text) else 'no ':3s} | p or standard error: {'yes' if CLAIM.search(text) else 'no ':3s} | tables: {', '.join(c.get('tables', []))[:90]}")
    print("      ", c.get("title", "")[:110])
