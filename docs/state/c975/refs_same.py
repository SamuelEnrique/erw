"""Chain 975: a re-assembled report must number its pages as the try it was written from: python refs_same.py FIRST SECOND
(two report.md files). Exit 5, with the pages that moved, when one number stands for two pages: such a copy goes to no reader."""
import re
import sys


def refs(path):
    out, on = {}, False
    for line in open(path, encoding="utf-8"):
        on = on or line.startswith("## References")
        m = re.match(r"-?\s*\[?([SE]\d+)\]?[:.]?\s.*?(https?://\S+)", line) if on else None
        if m:
            # a Federal Register document's data address and its public page are one page
            out[m.group(1)] = re.sub(r"federalregister\.gov/api/v1/documents/([\w-]+)\.json.*", r"federalregister.gov/d/\1", m.group(2).rstrip(").,;"))
    return out


a, b = refs(sys.argv[1]), refs(sys.argv[2])
if not a or not b:
    print(f"no references read ({len(a)}, {len(b)})")
    sys.exit(2)
moved = [i for i in a if i in b and a[i] != b[i]]
for i in moved[:4]:
    print(f"  {i}: {a[i][:90]} -> {b[i][:90]}")
print(f"{len(set(a) & set(b))} pages in both, {len(moved)} moved")
sys.exit(5 if moved else 0)
