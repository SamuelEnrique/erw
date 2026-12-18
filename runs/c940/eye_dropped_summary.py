"""Chain 940 (session 26023): one line a dropped sentence of an eye read, with its reasons, its first window and up to two
later windows, from dropped_print.txt. Reads only.   python -I runs/c940/eye_dropped_summary.py runs/c940/eyeN"""
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1] + "/dropped_print.txt", encoding="utf-8").read()
for b in re.split(r"\n(?=D\d+ )", t):
    lines = b.split("\n"); reasons = [l.strip() for l in lines if "->" in l]
    w = [l for l in lines if l.strip().startswith("W:")]; w2 = [l.strip()[3:] for l in lines if l.strip().startswith("w:")]
    print(lines[0][:44], "|", " ; ".join(x[:32] for x in reasons)[:100]); print("     ", w[0].strip()[3:150] if w else "")
    for x in w2[:2]: print("      +", x[60:200])
