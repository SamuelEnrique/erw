"""Chain 805 (s14505, part D): apply the pairs of d22_pairs.txt (=== OLD / === NEW blocks) to one file; each old text
must stand exactly once, or nothing is written. Usage: python d22_apply.py PAIRS FILE"""
import io
import sys

pairs_path, path = sys.argv[1], sys.argv[2]
NL = chr(10)
raw = io.open(pairs_path, encoding="utf-8").read().replace(chr(13), "")
pairs, mode, buf = [], None, []
old = None
for line in raw.split(NL):
    if line in ("=== OLD", "=== NEW", "=== END"):
        if mode == "old":
            old = NL.join(buf)
        elif mode == "new":
            pairs.append((old, NL.join(buf)))
        mode, buf = {"=== OLD": "old", "=== NEW": "new", "=== END": None}[line], []
    else:
        buf.append(line)
t = io.open(path, encoding="utf-8", newline="").read()
crlf = (chr(13) + NL) in t
if crlf:
    t = t.replace(chr(13) + NL, NL)
bad = [(i, t.count(o)) for i, (o, n) in enumerate(pairs) if t.count(o) != 1]
if bad:
    for i, c in bad:
        print("pair", i + 1, "stands", c, "times:", pairs[i][0][:90])
    sys.exit(1)
for o, n in pairs:
    assert chr(0x2014) not in n and chr(0x2013) not in n
    t = t.replace(o, n)
if crlf:
    t = t.replace(NL, chr(13) + NL)
io.open(path, "w", encoding="utf-8", newline="").write(t)
print("applied", len(pairs))
