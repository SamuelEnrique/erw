"""Score reader answers against the registered rules (chain 865, part A).

usage: python score.py <answers_dir> <key: batch1|batch2_key.txt|batch3|batch4|batch5>
Answers files: d<N>_<investor|engineer|outsider>.md, blocks of
  <id>: stop = yes|no ... / means: ... / pass on = yes|no ... / wrong: ... / so what: ...
"Says what it means" fails when the means line starts with "cannot say", or holds
"can't tell" or "cannot tell" (the mechanical reading; every case is printed).
"""
import re
import sys
from pathlib import Path

KEYS = {
    "batch1": {
        "P3": "control Thanksgiving", "P11": "control queue",
        "P2": "seven batteries", "P4": "seven Campbell", "P6": "seven PJM prices",
        "P8": "seven Christmas", "P10": "seven Dominion", "P12": "seven coal",
        "P14": "seven gasoline", "P7": "diesel",
        "P1": "filler CA-TX bills", "P5": "filler prices 7 yrs", "P9": "filler wait 5.4 yrs",
        "P13": "filler peak hour",
    },
    "batch3": {
        "F4": "control Thanksgiving", "F8": "control queue",
        "F2": "seven gasoline", "F6": "seven batteries",
        "F1": "film state map", "F3": "film drive home", "F5": "film household bill",
        "F7": "film Christmas", "F9": "film diesel (mended)",
    },
    "batch4": {
        "G6": "control Thanksgiving", "G1": "control queue",
        "G8": "seven gasoline", "G3": "seven batteries",
        "G7": "film state map (mended)", "G9": "film drive home (mended)", "G2": "film household bill (mended)",
        "G4": "film Christmas", "G5": "film diesel (mended again)",
    },
    "batch5": {
        "H6": "control Thanksgiving", "H3": "control queue",
        "H5": "seven gasoline", "H2": "seven batteries",
        "H4": "film state map (mended again)", "H1": "film Christmas (mended)",
    },
}
ROLES = ("investor", "engineer", "outsider")


def parse(path):
    t = Path(path).read_text(encoding="utf-8")
    out = {}
    for blk in re.split(r"\n\s*\n", t.strip()):
        m = re.match(r"^(\w+): stop = (\w+)", blk)
        if not m:
            continue
        pid = m.group(1)
        stop = m.group(2).lower() == "yes"
        mm = re.search(r"^means: (.*)$", blk, re.M)
        means = mm.group(1) if mm else ""
        pm = re.search(r"^pass on = (\w+)", blk, re.M)
        pas = bool(pm) and pm.group(1).lower() == "yes"
        wm = re.search(r"^wrong: (.*)$", blk, re.M)
        low = means.lower()
        says = not (low.startswith("cannot say") or "can't tell" in low or "cannot tell" in low)
        out[pid] = dict(stop=stop, says=says, pas=pas, means=means, wrong=wm.group(1) if wm else "")
    return out


def rules(a):
    i, e, o = (a[r] for r in ROLES)
    says = i["says"] and e["says"] and o["says"]
    nstop = sum(x["stop"] for x in (i, e, o))
    npass = sum(x["pas"] for x in (i, e, o))
    return {
        "R0": says and nstop == 3,
        "R1": says and o["stop"] and npass >= 2,
        "R2": says and nstop >= 2 and npass >= 2,
        "R3": says and o["stop"] and (i["pas"] or e["pas"]),
        "R4": says and o["stop"],
    }


def load_key(name):
    if name in KEYS:
        return KEYS[name]
    # a key file of lines Qn=Pm, mapped through batch1's names
    out = {}
    for line in Path(name).read_text(encoding="utf-8").split():
        q, p = line.split("=")
        out[q] = KEYS["batch1"][p] + f" ({p})"
    return dict(sorted(out.items(), key=lambda kv: list(KEYS["batch1"]).index(kv[1].split("(")[-1].rstrip(")"))))


def main():
    d, key = Path(sys.argv[1]), load_key(sys.argv[2])
    draws = sorted({p.name.split("_")[0] for p in d.glob("d*_*.md")})
    res = {}
    for dr in draws:
        ans = {r: parse(d / f"{dr}_{r}.md") for r in ROLES}
        for pid in key:
            a = {r: ans[r][pid] for r in ROLES}
            res.setdefault(pid, []).append((dr, a, rules(a)))
    names = ["R0", "R1", "R2", "R3", "R4"]
    print("post | what | draws: stop I/E/O, pass I/E/O, says I/E/O | " + " ".join(f"{n}" for n in names) + " (draws passed)")
    for pid, what in key.items():
        cells = []
        for dr, a, rr in res[pid]:
            s = "".join("y" if a[r]["stop"] else "." for r in ROLES)
            p = "".join("y" if a[r]["pas"] else "." for r in ROLES)
            u = "".join("y" if a[r]["says"] else "x" for r in ROLES)
            cells.append(f"{dr} {s} {p} {u}")
        counts = [sum(rr[n] for _, _, rr in res[pid]) for n in names]
        print(f"{pid} | {what} | " + "; ".join(cells) + " | " + " ".join(f"{n}={c}" for n, c in zip(names, counts)))
    print()
    print("means judged 'cannot say' (mechanical):")
    for pid in key:
        for dr, a, _ in res[pid]:
            for r in ROLES:
                if not a[r]["says"]:
                    print(f"  {pid} {dr} {r}: {a[r]['means'][:110]}")


if __name__ == "__main__":
    main()
