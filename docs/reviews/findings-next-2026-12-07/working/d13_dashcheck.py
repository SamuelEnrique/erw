"""Part D, third run (chain 805): count the two forbidden dashes in every d13_ file and under d13_work, and say
whether any d9_ or d4_ file was written after this run began. Reads only.

Run: python d13_dashcheck.py > d13_dashcheck.out 2>&1
"""
import datetime
import os

PARTD = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd"
BAD = (chr(0x2014), chr(0x2013))


def main():
    files = [f"{PARTD}/{n}" for n in sorted(os.listdir(PARTD)) if n.startswith("d13_") and os.path.isfile(f"{PARTD}/{n}")]
    for root, _, names in os.walk(f"{PARTD}/d13_work"):
        files += [f"{root}/{n}".replace("\\", "/") for n in names]
    hits = 0
    for p in files:
        if p.endswith("d13_dashcheck.out"):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        k = sum(text.count(c) for c in BAD)
        if k:
            hits += 1
            print(f"{k} in {p}")
    print(f"files read: {len(files)}; files with a forbidden dash: {hits}")
    start = os.path.getmtime(f"{PARTD}/d13_survey.py")
    late = []
    for root, _, names in os.walk(PARTD):
        rel = root.replace("\\", "/")[len(PARTD):].lstrip("/")
        top = rel.split("/")[0] if rel else ""
        for n in names:
            key = top or n
            if key.startswith("d9_") or key.startswith("d4_"):
                if os.path.getmtime(os.path.join(root, n)) >= start:
                    late.append(os.path.join(root, n).replace("\\", "/"))
    stamp = datetime.datetime.fromtimestamp(start, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"d9_ and d4_ files written at or after this run's first file ({stamp}): {len(late)} {late[:5]}")
    other = [n for n in sorted(os.listdir(PARTD)) if not (n.startswith("d4_") or n.startswith("d9_") or n.startswith("d13_"))]
    print(f"other entries of the folder: {other}")
    pyc = os.path.join(PARTD, "__pycache__")
    if os.path.isdir(pyc):
        print("__pycache__ holds: " + ", ".join(f"{n} ({datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(pyc, n)), datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')})" for n in sorted(os.listdir(pyc))))


if __name__ == "__main__":
    main()
