"""Chain 805 (session 12410): window 3's hostile read A5: the answer's source cell names the publishers of the rows read
(lib/chat/publishers.ts), the codes kept in its title. Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:80])
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/app/ask/AskWarehouse.tsx", [
    ('import { TIER_LABEL, TIER_TITLE } from "@/lib/tiers";',
     'import { TIER_LABEL, TIER_TITLE } from "@/lib/tiers";\nimport { publishersRead } from "@/lib/chat/publishers";'),
    ('              <td className="py-1.5 pr-3">{c.source_report || "Not stated"}</td>',
     '              {/* session 12410, hostile read A5: the publishers of the rows read, the codes in the title */}\n'
     '              <td className="py-1.5 pr-3" title={c.source_report || undefined} data-ask-publishers="1">{publishersRead(c.source_report, what.map((r) => r.entity)).join(", ") || "Not stated"}</td>'),
])
print("ok")
