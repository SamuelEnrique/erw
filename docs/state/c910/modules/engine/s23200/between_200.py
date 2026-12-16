"""Chain 910 (session 23200): the asked questions holding "gap/difference/spread between" as an ask_list json (reads a reasons file)."""
import json
import re
import sys

out = []
for line in open(sys.argv[1], encoding="utf-8"):
    parts = line.rstrip("\n").split("\t")
    if len(parts) >= 3 and re.search(r"(gap|difference|spread) between", parts[2], re.I):
        out.append({"key": parts[0].split(":")[-1], "question": parts[2]})
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=1)
print(len(out))
