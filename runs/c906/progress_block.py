"""Chain 906, session 22114: progress and review lines for the fixed block (Part C goes on)."""
from pathlib import Path

p = Path("docs/state/progress_c906.md")
s = p.read_text(encoding="utf-8")
anchor = "\n## To finish\n"
assert s.count(anchor) == 1
lines = """- 01:47 Session 22114, Part C goes on, on `wip/c906-large-block` (from the battery branch's head `e4f128083`, so it
  carries C906-4). The large-load run's answer said "a block of fixed megawatts is not modeled" and did not read
  `contract_mw`. Now it reads it as a fixed block: the block's energy at the contract's price, the load's energy
  above it bought and below it sold at the hub's price in the same interval (`0c1f95e61`). Each interval gains three
  figures, the sums eleven, the month table two columns; `replicate.py` and `replicate.do` make them again. Terms
  without `contract_mw` leave the block empty, and the answer says so. `test_private_large.py`: 21 tests, the
  fixture's 60 MW block against its 50 MW load worked by hand.
- 01:52 (`1032e29e3`) The open note's large-load section and the how-to, in neutral words: 378 OK.
- 01:53 (`e09c04868`) On the real hub table with the made-up fixture load: every command exits 0, `replicate.py`
  4971 of 4971, and `runs/c906/check_block_real.py` (pandas, no `erw.private`) gives each interval's block figure
  and the nine sums again, largest difference 0 USD. No figure is written.
- 01:56 Python 3.12: the eleven private files 466 passed; 3.14: the package's tests 571 passed; 24003 OK.
"""
s = s.replace(anchor, "\n" + lines.rstrip("\n") + "\n" + anchor, 1).replace("\n\n- 01:47", "\n- 01:47")
assert chr(0x2014) not in s
p.write_text(s, encoding="utf-8", newline="\n")

r = Path("docs/reviews/review-2026-12-14-window2-private.md")
t = r.read_text(encoding="utf-8")
a = "  carbon rates. Branch `wip/c906-battery-revenue`, which lands after C906-2.\n"
b = a + ("- **Part C goes on: a contract as a fixed block (row C906-5).** The large-load run now reads `contract_mw`: the\n"
         "  block at the contract's price, the energy above it bought and below it sold at the hub's price. Until now\n"
         "  the answer said a block was not modeled. Branch `wip/c906-large-block`, which lands after C906-4.\n")
assert t.count(a) == 1
t = t.replace(a, b)
a = "5. May the battery revenue run land as row C906-4"
i = t.index(a)
j = t.find("\n\n", i)
j = len(t) if j < 0 else j
add = ("\n6. May the fixed block land as row C906-5, after C906-4? Default: yes (the large-load run's own figures gain\n"
       "   the block; no page, no visitor change).")
t = t[:j].rstrip("\n") + add + t[j:]
if not t.endswith("\n"):
    t += "\n"
assert chr(0x2014) not in t
r.write_text(t, encoding="utf-8", newline="\n")
print("ok")
