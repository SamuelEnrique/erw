"""Chain 880 part A: build the two proof batches for R4 from chain 865's batch1.md.

Twelve posts: the two controls, the seven of 10 December, three fillers (P1, P5, P9).
Diesel (P7) and the peak-hour filler (P13) are left out. Two orders, fixed seeds.
usage: python make_batchK.py <batch1.md> <out_dir>
"""
import random
import re
import sys
from pathlib import Path

KEEP = ["P3", "P11", "P2", "P4", "P6", "P8", "P10", "P12", "P14", "P1", "P5", "P9"]
HEAD = ("Twelve posts, as they passed in your feed. Each carries the day it appeared: "
        "read it as if that day were today. Each is a few lines, and one line on the "
        "short silent chart video that came with it.")


def main():
    src = Path(sys.argv[1]).read_text(encoding="utf-8")
    out = Path(sys.argv[2])
    blocks = {}
    for blk in re.split(r"\n\s*\n", src.strip())[1:]:
        m = re.match(r"^(P\d+)\. ", blk)
        if m:
            blocks[m.group(1)] = blk[len(m.group(0)):]
    for name, letter, seed in (("batchK1", "K", 8801), ("batchK2", "L", 8802)):
        order = KEEP[:]
        random.Random(seed).shuffle(order)
        lines, key = [HEAD, ""], []
        for i, p in enumerate(order, 1):
            lines.append(f"{letter}{i}. {blocks[p]}")
            lines.append("")
            key.append(f"{letter}{i}={p}")
        (out / f"{name}.md").write_text("\n".join(lines), encoding="utf-8")
        (out / f"{name}_key.txt").write_text("\n".join(key) + "\n", encoding="utf-8")
        print(name, " ".join(key))


if __name__ == "__main__":
    main()
