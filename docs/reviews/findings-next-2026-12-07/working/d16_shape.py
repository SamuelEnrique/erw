"""Part D, fourth run (chain 805): the WORDS of the two held area drafts' sentences, every figure masked.

d16_run.py's first pass could not read the two sentences as the two-year shape and found the .md's finding line
different from the list's sentence. This prints both, for each draft, with every number other than a year from
1990 to 2099 replaced by [n], so that the shape can be read and no figure is written. Reads only.

Run: python d16_shape.py > d16_shape.out 2>&1
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402


def masked(text):
    return re.sub(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?", lambda m: m.group(0) if re.fullmatch(r"(19|20)\d\d", m.group(0)) else "[n]", text)


def main():
    for r in S.the_three():
        if not S.held(r):
            continue
        base = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}"
        md = open(base + ".md", encoding="utf-8").read()
        m = re.search(r"\*\*The finding\.\*\* (.*)", md)
        a, b = r["sentence"].strip(), (m.group(1).strip() if m else "")
        print(f"== {r['order']} {r['slug']}")
        print(f"list sentence, masked: {masked(a)}")
        print(f".md finding line, masked: {masked(b) if b else 'no finding line'}")
        print(f"equal as text: {a == b}; equal once masked: {masked(a) == masked(b)}; lengths {len(a)}, {len(b)}")
        if a != b and b:
            k = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            print(f"first difference at character {k}: list has {masked(a[max(0, k - 40):k + 60])!r}; .md has {masked(b[max(0, k - 40):k + 60])!r}")
        print("lines of the .md that begin with '**': " + " / ".join(masked(ln[:60]) for ln in md.splitlines() if ln.startswith("**")))


if __name__ == "__main__":
    main()
