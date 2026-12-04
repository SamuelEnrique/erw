"""Chain 805 (session 12410), window 3's hostile read L11: the round's multiple-comparisons line ("26 claims were tested
and 14 passed") is printed only on a card that ran a test of its own (a Newey-West row or a q-value), not on every card.
Run from the root after main is merged (main's FindingCard.tsx)."""
from pathlib import Path

p = Path("site/components/analysis/FindingCard.tsx")
s = p.read_text(encoding="utf-8")
old_a = "      {rd?.not_held ? (\n        <p className=\"mt-2 text-muted\" data-multiple-comparisons=\"not held\">"
new_a = ("      {/* session 12410 (hostile read L11): the round's line only on a card that ran a test of its own */}\n"
         "      {!tested ? null : rd?.not_held ? (\n        <p className=\"mt-2 text-muted\" data-multiple-comparisons=\"not held\">")
old_b = "  const label = (k: string) => nw.find((r) => `${r.numbers_key}_p` === k)?.label ?? k.replace(/_p$/, \"\").replace(/_/g, \" \");\n"
new_b = old_b + "  const tested = nw.length > 0 || qs.length > 0;\n"
for o, n in ((old_a, new_a), (old_b, new_b)):
    assert s.count(o) == 1, o[:50]
    s = s.replace(o, n)
assert chr(0x2014) not in s
p.write_text(s, encoding="utf-8")
print("ok")
