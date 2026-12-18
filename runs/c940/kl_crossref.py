"""Chain 940 (session 26023): every figure an eye-read item calls a Known limits kind, against the Known limits section.
A line outside that section naming "Known limits" and a figure (N MW or N GW): is the figure in the section? Reads only."""
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
s = open("docs/reviews/review-2026-12-17-large-load.md", encoding="utf-8").read()
i = s.index("\n## Known limits")
j = s.find("\n## ", i + 5)
kl = s[i:j if j > 0 else len(s)]
rest = s[:i] + (s[j:] if j > 0 else "")
norm = lambda x: x.replace(",", "").replace(" ", "")
KLN = norm(kl)
FIG = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s*(MW|GW|gigawatts|megawatts)\b")
miss = {}
for ln in rest.split("\n"):
    if "Known limit" not in ln:
        continue
    for m in FIG.finditer(ln):
        f = m.group(1) + {"gigawatts": "GW", "megawatts": "MW"}.get(m.group(2), m.group(2))
        if norm(f) not in KLN:
            miss.setdefault(f, ln.strip()[:220])
print(len(miss), "figures named on a Known limits line but not in the section")
for f, ln in sorted(miss.items()):
    print(f, "|", ln)
