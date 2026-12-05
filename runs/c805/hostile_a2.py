"""Chain 805 (session 12410): window 3's hostile read A2. /ask links a short public note (docs/methods/ask_answers.md);
the two long build records, ask and ask_ercot, which name the battery page, are closed to a review link (NEVER in
lib/reviewer.ts, chain 800's list: window 1 told). Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:80])
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/app/ask/page.tsx", [
    ('<Link href="/data/methods/ask">Method note</Link>', '<Link href="/data/methods/ask_answers">Method note</Link>'),
])

edit("site/lib/reviewer.ts", [
    ("/** Never open to a reviewer, whatever the list says: batteries, storage, the games, the seller's tab, the demos, and the\n * grids whose figures are held (PJM stays internal). */\n"
     "export const NEVER = /batter|storage|shoulder|\\/play(\\/|$)|game|seller|\\/demos(\\/|$)|^\\/grid\\/(pjm|miso|nyiso|isone)(\\/|$)/i;",
     "/** Never open to a reviewer, whatever the list says: batteries, storage, the games, the seller's tab, the demos, and the\n * grids whose figures are held (PJM stays internal). Session 12410 (chain 805, window 3's hostile read A2): the two\n"
     " * build records of Ask, /data/methods/ask and /data/methods/ask_ercot, which name the battery page; /ask links the short\n"
     " * note /data/methods/ask_answers. */\n"
     "export const NEVER = /batter|storage|shoulder|\\/play(\\/|$)|game|seller|\\/demos(\\/|$)|^\\/grid\\/(pjm|miso|nyiso|isone)(\\/|$)|^\\/data\\/methods\\/ask(_ercot)?$/i;"),
])
print("ok")
