"""Part D, second run (chain 805): count the two forbidden dashes in every d9_ file and under d9_work. Reads only.

Run: python d9_dashcheck.py > d9_dashcheck.out 2>&1
"""
import os

PARTD = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd"
BAD = (chr(0x2014), chr(0x2013))


def main():
    files = [f"{PARTD}/{n}" for n in sorted(os.listdir(PARTD)) if n.startswith("d9_") and os.path.isfile(f"{PARTD}/{n}")]
    for root, _, names in os.walk(f"{PARTD}/d9_work"):
        files += [f"{root}/{n}".replace("\\", "/") for n in names]
    hits = 0
    for p in files:
        if p.endswith("d9_dashcheck.out"):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        k = sum(text.count(c) for c in BAD)
        if k:
            hits += 1
            print(f"{k} in {p}")
    print(f"files read: {len(files)}; files with a forbidden dash: {hits}")


if __name__ == "__main__":
    main()
