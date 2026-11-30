"""Writes docs/reviews/changed-since-audit-2026-11-28.md from head.md and the
sections, each from its first '## ' line. Fails on an em dash."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
parts = [open(os.path.join(HERE, "head.md"), encoding="utf-8").read().rstrip() + "\n"]
for name in ("impact", "companies", "battery", "policy", "states", "mine"):
    lines = open(os.path.join(HERE, "section_%s.md" % name), encoding="utf-8").read().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("## "))
    parts.append("\n".join(lines[i:]).rstrip() + "\n")
text = "\n".join(parts)
assert chr(0x2014) not in text, "em dash"
out = os.path.join(ROOT, "docs", "reviews", "changed-since-audit-2026-11-28.md")
open(out, "w", encoding="utf-8", newline="\n").write(text)
print(out, len(text.splitlines()), "lines")
