"""Chain 805 (session 12410): docs/brand.md on window 2's pages, found by reading the hostile-read build as a reviewer:
no text under 12 px (text-[10px] to text-xs) and no capitals by style (uppercase tracking-wide dropped), in the Thesis
report and page, the providers' mark, About's lineage map and the Ask box's nearest-tables label. Run from the root."""
from pathlib import Path

FILES = ["site/app/thesis/page.tsx", "site/components/thesis/ProviderBlock.tsx", "site/components/thesis/Report.tsx",
         "site/components/about/LineageMap.tsx", "site/app/ask/AskForm.tsx"]
for f in FILES:
    p = Path(f)
    s = p.read_text(encoding="utf-8")
    n10, nup = s.count("text-[10px]"), s.count(" uppercase tracking-wide")
    s = s.replace("text-[10px]", "text-xs").replace(" uppercase tracking-wide", "")
    assert "uppercase" not in s and "text-[10px]" not in s and chr(0x2014) not in s, f
    p.write_text(s, encoding="utf-8")
    print(f, n10, nup)
