"""Chain 805: the note's lines for the 20:27 docs push and the hostile-read branch. Run from erw-w2q's root."""
from pathlib import Path

p = Path("docs/state/note_2026-12-04_window2_c805.md")
s = p.read_text(encoding="utf-8")
add = (
    "- 20:27 UTC: window 1 reported rows 19 and 20 landed (dd57d24c6, deployed 20:24) and asked for this window's docs before 20:55, then a hold "
    "until its next gate (wip/w2-c800-next2, rows 21 and 22 with its brand branch) merges. Docs pushed as 2b7979811 (freeze status 0; "
    "before snapshot c805_2028_before 20:27, after 20:36: 29 pages, 0 differences, expected for docs only; GitHub's deployments list showed "
    "none for the sha, Vercel's commit status reads success). The first merge of main left conflict markers in a local commit (a resolver "
    "failed on CRLF and a ';' let the commit run); amended before any push, and main's newer commits merged again, so only this window's "
    "files differ.\n"
    "- 20:25 UTC (session 12410): window 3's hostile read mended on wip/c805-hostile (from wip/c805-brand, main merged): A6, A9, A10, A11, A15 "
    "(00f2066fd, the page's words), A14 (3b047a36c, llms.txt and the spec), A13 (7725c1693, a review link's question reads no battery or "
    "storage table, refused in ask()'s tool wrapper before any read). Tests: test_session12405_window2.py 17 passed, the llms tests 189 "
    "passed after npm run content, check_spec current. Not requested yet: main pushes held for window 1's gate.\n"
)
assert chr(0x2014) not in add
if not s.endswith("\n"):
    s += "\n"
p.write_text(s + add, encoding="utf-8")
print("ok")
