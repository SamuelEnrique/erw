"""Chain 998: every line of a version that cites a page on a closed host, in the order of the text, for the writer of the swap.
    lost_lines.py VERSION.md OUT.md      exit 1 when there is one. No model call, no network."""
import re
import sys
from closed import shut

with open(sys.argv[1], encoding="utf-8") as f:
    t = f.read()
src = dict(re.findall(r"^- (S\d+)\. .*?(https?://\S+)\s*$", t, re.M))
bad = {s: u for s, u in src.items() if shut(u)}
out, head = [], ""
for i, line in enumerate(t.split("\n"), 1):
    if line.startswith("#"):
        head = line.strip("# ")
    hit = [s for s in re.findall(r"\bS\d+\b", line) if s in bad]
    if hit and not re.match(r"- S\d+\. ", line):
        out.append((i, head, sorted(set(hit), key=lambda s: int(s[1:])), line))
with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as f:
    f.write(f"# Lines of `{sys.argv[1]}` that cite a page on a host closed by its terms: {len(out)} lines, {len(bad)} sources\n\n"
            + "\n".join(f"- line {i}, {h}: {', '.join(s)}. {re.sub(r'https?://[^ )|]+', '', x)[:260]}" for i, h, s, x in out) + "\n\n## The sources\n\n" + "\n".join(f"- {s}: {shut(u)}" for s, u in bad.items()) + "\n")
print(len(out), "lines,", len(bad), "sources")
sys.exit(1 if out else 0)
