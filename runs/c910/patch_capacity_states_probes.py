"""Chain 910 (session 23025): two faults the new answer's own probe questions found (runs/c910/capacity_states_probe.txt,
written before the answer was run).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_capacity_states_probes.py

  "Which twenty states have the most solar capacity operating?" was given five: a count the answer cannot read was
  taken as none named. A count worded beyond ten is refused by name.
  "Which state generated the most electricity from solar in 2025?" was given the country's total by the generation mix
  answer (older than this chain). A ranking of states is not that answer's question.
Each old text must be there exactly once; nothing is written unless every file can be.
"""
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research")


def patch(name, pairs, append=""):
    p = os.path.join(R, name)
    s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    bad = [(o[:70], s.count(o)) for o, _ in pairs if s.count(o) != 1]
    if bad or (append and append.strip().splitlines()[0] in s):
        raise SystemExit(f"{name}: not written: {bad or 'the appended text is already there'}")
    for o, n in pairs:
        s = s.replace(o, n)
    return p, s.rstrip("\n") + "\n" + (("\n\n" + append) if append else "")


todo = [
    patch("q_capacity_states.py", [
        ('    k = (int(m.group(1)) if m.group(1).isdigit() else COUNT[m.group(1)]) if m else 5\n',
         '    k = (int(m.group(1)) if m.group(1).isdigit() else COUNT[m.group(1)]) if m else 5\n'
         '    more = re.search(r" (eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|dozen|all|every) "\n'
         '                     r"(?:the |of the |fifty )?states ", q)\n'
         '    if more:      # a count this answer cannot read is not taken as none named ("which twenty states" was given five)\n'
         '        raise NoData(f"the question asks for {more.group(1)} states; this answer ranks two to ten")\n'),
    ]),
    patch("q_generation_mix.py", [],
          '# chain 910 (session 23025): "which state generated the most electricity from solar" was given the country\'s total\n'
          'AVOID = tuple(globals().get("AVOID", ())) + ("which state", "what state", "which states", "what states", "states generated", "top state",\n'
          '                                             "leading state", "by state", "rank the states", "states ranked")\n'),
]
for p, s in todo:
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("written:", os.path.basename(p))
