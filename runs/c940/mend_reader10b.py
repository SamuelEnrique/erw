"""Chain 940 (session 26015), mend 10 narrowed: the bullet pattern also matches " - " (a slide row's separator, CMS)
and NorthWestern's "\u25aa Load: 175 MW" items are one project's fields. A figure does not take the stage of the figure
before it only when a bullet symbol lies between them and the figure before it sits in a bullet item that begins with
a MW or GW figure (fig_bullets: FirstEnergy's "\u2022 42 large load studies ... +30,000MW").
    python -I runs/c940/mend_reader10b.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    ('    if inherit and inherit[0] != "not stated" and not BULLET.search(before) and \\\n',
     '    if inherit and inherit[0] != "not stated" and not (pos is not None and BULLET_SYM.search(before) and in_fig_bullet(s, pos - len(before), fb)) and \\\n'),
    ('def stage_of(before, after, s, ctx, pos=None, others=(), prev_fig=False, next_fig=False, inherit=None, exclude=()):\n',
     'BULLET_SYM = re.compile("[\\u25a0\\u27a2\\u2022\\u25aa\\u25e6\\u25cf\\u2023]")  # session 26015\n\n\n'
     'def in_fig_bullet(s, end, fb):\n'
     '    """Whether the text ending at end sits in a bullet item that begins with a MW or GW figure (session 26015)."""\n'
     '    bs = [b for b in fb if b < end]\n'
     '    return bool(bs) and not BULLET_SYM.search(s, max(bs) + 1, end)\n\n\n'
     'def stage_of(before, after, s, ctx, pos=None, others=(), prev_fig=False, next_fig=False, inherit=None, exclude=()):\n'),
]
s = open(P, encoding="utf-8").read()
for old, new in EDITS:
    if s.count(old) != 1:
        raise SystemExit(f"edit not applied: {s.count(old)} matches of {old[:60]!r}")
    s = s.replace(old, new)
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print(f"{len(EDITS)} edits applied")
