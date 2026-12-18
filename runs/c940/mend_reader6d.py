"""Chain 940 (session 26009): after runs/c940/mend_reader6c.py. A slide's bullet that begins with a number is another
figure's item only when it holds a figure of MW or GW itself ("160MW+ - 42 large load studies >500MW ... +30,000MW", not
"1.4 GW of data center demand ... - 19-year power supply agreement", DTE's slides of 30 October 2025). A total whose parts
are rows takes no "under agreement" stage word (its parts carry it): "pipeline, including projects under agreement Over
7GWs ..." (FirstEnergy). The combined company of the NextEra and Dominion merger slides is another body's again (the
footer "NextEra Energy + Dominion Energy", and "coast - to - coast" spaced). Each edit must match once.
    python -I runs/c940/mend_reader6d.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    (r'''def stage_of(before, after, s, ctx, pos=None, others=(), prev_fig=False, next_fig=False, inherit=None):''',
     r'''def fig_bullets(s):
    """session 26009: where a slide's bullet begins another figure's item (a number first, a MW or GW figure in it)."""
    out = []
    bs = list(re.finditer("(?:" + BULLET.pattern + ")", s))
    for k, b in enumerate(bs):
        end = bs[k + 1].start() if k + 1 < len(bs) else min(len(s), b.end() + 200)
        if re.match(r"\s*[\d~+$]", s[b.end():]) and FIG.search(s[b.end():end]):
            out.append(b.start())
    return out


def stage_of(before, after, s, ctx, pos=None, others=(), prev_fig=False, next_fig=False, inherit=None, exclude=()):'''),
    (r'''    nb = re.search("(?:" + BULLET.pattern + r")(?=\s*[\d~+$])", after)  # session 26009
    if nb:
        after = after[:nb.start()]''',
     r'''    fb = fig_bullets(s)  # session 26009
    a0 = s.find(after, pos or 0) if after else -1
    cuts = [b - a0 for b in fb if a0 >= 0 and a0 <= b < a0 + len(after)]
    if cuts:
        after = after[:min(cuts)]'''),
    (r'''                                 and not any(min(mm.start(), pos) < f.start() < max(mm.start(), pos)  # session 26009
                                             for f in re.finditer("(?:" + BULLET.pattern + r")(?=\s*[\d~+$])", s))))]''',
     r'''                                 and not any(min(mm.start(), pos) < f < max(mm.start(), pos) for f in fb)))]  # session 26009'''),
    (r'''                   r"the combined company|Combining the coast-to-coast)", re.I)''',
     r'''                   r"the combined company|Combining the coast\s*-\s*to\s*-\s*coast|NextEra Energy \+ Dominion)", re.I)'''),
    (r'''            inherit=prev_stage)''',
     r'''            inherit=prev_stage, exclude=("under agreement",) if words[0].startswith("(a total;") else ())'''),
]
s = open(P, encoding="utf-8").read()
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit not applied: {n} matches for {old[:80]!r}")
    s = s.replace(old, new)
# the four stage lists of stage_of skip the excluded classes
i0 = s.index("def stage_of(")
i1 = s.index("\ndef ", i0 + 10)
body = s[i0:i1]
n = body.count("for cls, p in STAGES for mm in")
if n != 4:
    raise SystemExit(f"stage_of: {n} stage lists, not 4")
body = body.replace("for cls, p in STAGES for mm in", "for cls, p in STAGES if cls not in exclude for mm in")
s = s[:i0] + body + s[i1:]
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print(f"{len(EDITS) + 1} edits applied")
