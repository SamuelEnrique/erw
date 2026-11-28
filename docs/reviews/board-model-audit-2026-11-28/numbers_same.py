# Session 11411: the week section's visible numbers, in order, on main and on the merged branches: the same?
#   python numbers_same.py draw_main.txt draw_trial.txt
import re
import sys


def nums(p):
    t = open(p, encoding="utf-8").read().split("== the week section's visible text", 1)[1]
    return re.findall(r"[0-9][0-9,]*\.?[0-9]*", t), t.count("stale")


a, sa = nums(sys.argv[1])
b, sb = nums(sys.argv[2])
print(f"numbers: main {len(a)}, branches {len(b)}; the same, in order: {a == b}; the word 'stale': main {sa}, branches {sb}")
