"""Chain 990: keep each fresh reader's own words.

    python docs/state/c990/tools/keep_reads.py <subagents folder> <out folder>

A reader is a Claude Code subagent; its transcript is one JSONL file in the subagents folder. The page it read is taken from the
"(address: ...)" of its prompt, and its last message is written to <out>/<page>.md. A transcript with no such address is
not a reader's and is left. Prints the pages kept, never the text.
"""
import glob
import json
import os
import re
import sys

tasks, out = sys.argv[1:]
os.makedirs(out, exist_ok=True)
kept = []
for f in glob.glob(os.path.join(tasks, "agent-*.jsonl")):
    first, last = None, None
    with open(f, encoding="utf-8") as h:
        for line in h:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            m = d.get("message") or {}
            c = m.get("content")
            text = c if isinstance(c, str) else "\n".join(x.get("text", "") for x in c or [] if isinstance(x, dict) and x.get("type") == "text")
            if m.get("role") == "user" and first is None and text:
                first = text
            if m.get("role") == "assistant" and text.strip():
                last = text.strip()
    a = re.search(r"\(address: ([^),\s]+)[^)]*\)", first or "")
    if not a or not last:
        continue
    page = a[1]
    slug = "home" if page == "/" else re.sub(r"[^a-z0-9]+", "_", page.strip("/").lower()).strip("_")
    last = last.replace(chr(0x2014), ", ").replace(chr(0x2013), "-")
    with open(os.path.join(out, slug + ".md"), "w", encoding="utf-8", newline="\n") as h:
        h.write(f"# A fresh reader on `{page}` (chain 990, 22 December 2026)\n\nA subagent's own words, from four pictures of the local build and the page's text. Not checked: a reader can misread.\n\n{last}\n")
    kept.append(slug)
print(len(kept), "reads kept:", " ".join(sorted(kept)))
