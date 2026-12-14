"""Score reader answers under the step as written (R0) and the variant R4 (chain 880).

usage: python kill_score.py <answers_dir> <key_file> [--judged <file>] [--faults]

answers_dir holds d<N>_<investor|engineer|outsider>.md, each a list of blocks:
  <id>: stop = yes|no / means: ... / pass on = yes|no ... / wrong: ... / so what: ...
key_file holds one line a post, "<id>=<label>"; a label that is a chain 865 batch1 code
(P1 to P14) is printed with its name.
--judged names the editor's judgments of "says what it means", one a line:
  <id> <draw> <role> no|yes: <reason>
They override the mechanical reading, which fails a means line that starts with
"cannot say" or holds "can't tell" or "cannot tell". Every override is printed.
--faults prints every "wrong" line that is not "none", grouped by post, for the editor.

R0, a draw passes: all three stop and all three say what it means.
R4, a draw passes: the outsider stops and all three say what it means.
R4, a post goes forward: at least two of its draws pass (and no true fault stands,
which the editor decides from --faults; this script does not).
"Trade too": both professionals stop in at least two draws.
"""
import re
import sys
from pathlib import Path

ROLES = ("investor", "engineer", "outsider")
P_NAMES = {
    "P3": "control Thanksgiving", "P11": "control queue",
    "P2": "seven batteries", "P4": "seven Campbell", "P6": "seven PJM prices",
    "P8": "seven Christmas", "P10": "seven Dominion", "P12": "seven coal",
    "P14": "seven gasoline", "P7": "diesel",
    "P1": "filler CA-TX bills", "P5": "filler prices 7 yrs", "P9": "filler wait 5.4 yrs",
    "P13": "filler peak hour",
}


def parse(path):
    t = Path(path).read_text(encoding="utf-8")
    out = {}
    for blk in re.split(r"\n\s*\n", t.strip()):
        m = re.match(r"^\W*(\w+)\W*: stop = \W*(\w+)", blk)
        if not m:
            continue
        mm = re.search(r"^\W*means\W*: (.*)$", blk, re.M)
        means = mm.group(1).strip() if mm else ""
        pm = re.search(r"^\W*pass on = \W*(\w+)", blk, re.M)
        wm = re.search(r"^\W*wrong\W*: (.*)$", blk, re.M)
        low = means.lower()
        says = bool(means) and not (low.startswith("cannot say") or "can't tell" in low or "cannot tell" in low)
        out[m.group(1)] = dict(stop=m.group(2).lower() == "yes", says=says, means=means,
                               pas=bool(pm) and pm.group(1).lower() == "yes",
                               wrong=wm.group(1).strip() if wm else "")
    return out


def load_key(path):
    key = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            v = v.strip()
            key[k.strip()] = f"{P_NAMES[v]} ({v})" if v in P_NAMES else v
    return key


def load_judged(path):
    out = {}
    if not path:
        return out
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\w+) (d\d+) (investor|engineer|outsider) (no|yes): (.*)$", line.strip())
        if m:
            out[(m.group(1), m.group(2), m.group(3))] = (m.group(4) == "yes", m.group(5))
    return out


def main():
    args = sys.argv[1:]
    judged_path = None
    if "--judged" in args:
        i = args.index("--judged")
        judged_path = args[i + 1]
        del args[i:i + 2]
    show_faults = "--faults" in args
    args = [a for a in args if a != "--faults"]
    d, key = Path(args[0]), load_key(args[1])
    judged = load_judged(judged_path)
    draws = sorted({p.name.split("_")[0] for p in d.glob("d*_*.md")}, key=lambda s: int(s[1:]))
    ans = {(dr, r): parse(d / f"{dr}_{r}.md") for dr in draws for r in ROLES}
    missing = [(dr, r, pid) for dr in draws for r in ROLES for pid in key if pid not in ans[(dr, r)]]
    if missing:
        print("missing answers:", missing)
        sys.exit(2)
    print("post | what | per draw: stop I/E/O, pass on I/E/O, says I/E/O | R0 draws | R4 draws | R4 | trade too")
    overrides = []
    for pid, what in key.items():
        cells, r0, r4, both = [], 0, 0, 0
        for dr in draws:
            a = {r: dict(ans[(dr, r)][pid]) for r in ROLES}
            for r in ROLES:
                if (pid, dr, r) in judged:
                    a[r]["says"], why = judged[(pid, dr, r)]
                    overrides.append(f"  {pid} {dr} {r}: says={'yes' if a[r]['says'] else 'no'} ({why})")
            says = all(a[r]["says"] for r in ROLES)
            r0 += says and all(a[r]["stop"] for r in ROLES)
            r4 += says and a["outsider"]["stop"]
            both += a["investor"]["stop"] and a["engineer"]["stop"]
            s = "".join("y" if a[r]["stop"] else "." for r in ROLES)
            p = "".join("y" if a[r]["pas"] else "." for r in ROLES)
            u = "".join("y" if a[r]["says"] else "x" for r in ROLES)
            cells.append(f"{dr} {s} {p} {u}")
        n = len(draws)
        verdict = "forward" if r4 * 3 >= 2 * n else "dies"
        print(f"{pid} | {what} | " + "; ".join(cells) + f" | {r0} of {n} | {r4} of {n} | {verdict} | {'yes' if both * 3 >= 2 * n else 'no'}")
    print()
    print("means judged 'cannot say' by the mechanical reading:")
    for pid in key:
        for dr in draws:
            for r in ROLES:
                a = ans[(dr, r)][pid]
                if not a["says"]:
                    print(f"  {pid} {dr} {r}: {a['means'][:140]}")
    print()
    print("editor's judgments applied:" if overrides else "editor's judgments applied: none")
    for line in overrides:
        print(line)
    if show_faults:
        print()
        print("faults named (every 'wrong' that is not 'none'):")
        for pid, what in key.items():
            print(f"{pid} ({what}):")
            for dr in draws:
                for r in ROLES:
                    w = ans[(dr, r)][pid]["wrong"]
                    if w and not w.lower().startswith("none"):
                        print(f"  {dr} {r}: {w}")


if __name__ == "__main__":
    main()
