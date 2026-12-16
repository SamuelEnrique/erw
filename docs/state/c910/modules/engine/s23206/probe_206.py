"""Chain 910 (session 23206): which asked questions (all_reasons.py's list, the third tab field) candidate forecast and advice patterns would
catch, with their current pick, so a widening is seen before it is made.

    <python> runs/c910/probe_206.py <reasons file>
"""
import re
import sys

FORECAST = re.compile(r"\b(what|which|who|where|when|how|whether)\b[^?]*\bwill\b(?!\s+have\b)|\bnext\s+(?:\w+\s+){0,2}(meeting|decision|auction|"
                      r"election|campus|project|announcement|deal|ruling|order|filing|rate case|hike|cut)\b", re.I)
ADVICE = re.compile(r"\b(which|who|what)\b[^?]*\b(gives|offers|provides|has|makes|sells|writes)\s+the\s+(best|better|strongest|most generous)\b"
                    r"|\b(best|better)\s+(warranty|warranties|terms|deal|vendor|supplier|integrator|contractor|developer|installer|partner)\b", re.I)
seen = set()
for line in open(sys.argv[1], encoding="utf-8"):
    parts = line.rstrip("\n").split("\t")
    if len(parts) < 3 or parts[2] in seen:
        continue
    seen.add(parts[2])
    for name, rx in (("FORECAST", FORECAST), ("ADVICE", ADVICE)):
        if rx.search(parts[2]):
            print(name, "|", parts[1][:60], "|", parts[2][:200])
