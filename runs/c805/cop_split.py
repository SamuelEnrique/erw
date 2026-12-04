"""Session 12410: move the seller's sections (lines 138 to 433) of cost_of_power.md into cost_of_power_seller.md, byte for byte."""
import os
import sys

ROOT = sys.argv[1]
src = os.path.join(ROOT, "docs", "methods", "cost_of_power.md")
dst = os.path.join(ROOT, "docs", "methods", "cost_of_power_seller.md")
if os.path.exists(dst):
    sys.exit("cost_of_power_seller.md exists already")
raw = open(src, "rb").read()
lines = raw.split(b"\r\n")
# lines[i] is line i + 1
start, end = 137, 433          # 0-based: line 138 up to and including line 433
assert lines[start].startswith(b"## The seller's side (session 51)"), lines[start]
assert lines[end] == b"", lines[end]                     # line 434, the blank line before the kept section
assert lines[end + 1].startswith(b"## The figures of the AI gigawatts draft"), lines[end + 1]
moved = lines[start:end]
head = [b"# Cost of power, the seller's side: method", b"",
        b"This note was moved out of `cost_of_power.md` on 4 December 2026 (session 12410), unchanged.", b""]
open(dst, "wb").write(b"\r\n".join(head + moved) + b"\r\n")
stub = [b"## The seller's side", b"", b"The method for what a generator earns is in its own note."]
open(src, "wb").write(b"\r\n".join(lines[:start] + stub + lines[end:]))
check = open(dst, "rb").read()
assert b"\r\n".join(moved) in check
print("moved lines", start + 1, "to", end, "(", len(moved), "lines )")
for p in (src, dst):
    t = open(p, encoding="utf-8").read()
    print(os.path.basename(p), "em dashes:", t.count(chr(0x2014)))
