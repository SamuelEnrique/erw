"""Part D, fourth run (chain 805): count the two forbidden dashes in every d16_ file, under d16_work and in
d13_result_public.csv, and say whether any d4_, d9_ or d13_ file other than d13_result_public.csv was written
after this run began. Reads only.

Run: python d16_dashcheck.py > d16_dashcheck.out 2>&1
"""
import datetime
import os

PARTD = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd"
BAD = (chr(0x2014), chr(0x2013))


def main():
    files = [f"{PARTD}/{n}" for n in sorted(os.listdir(PARTD)) if n.startswith("d16_") and os.path.isfile(f"{PARTD}/{n}")] + [f"{PARTD}/d13_result_public.csv"]
    for root, _, names in os.walk(f"{PARTD}/d16_work"):
        files += [f"{root}/{n}".replace("\\", "/") for n in names]
    hits = 0
    for p in files:
        if p.endswith("d16_dashcheck.out"):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        k = sum(text.count(c) for c in BAD)
        if k:
            hits += 1
            print(f"{k} in {p}")
    print(f"files read: {len(files)}; files with a forbidden dash: {hits}")
    start = os.path.getmtime(f"{PARTD}/d16_spec.py")
    late = []
    for root, _, names in os.walk(PARTD):
        rel = root.replace("\\", "/")[len(PARTD):].lstrip("/")
        top = rel.split("/")[0] if rel else ""
        for n in names:
            key = top or n
            if (key.startswith("d9_") or key.startswith("d4_") or key.startswith("d13_")) and os.path.getmtime(os.path.join(root, n)) >= start - 120:
                late.append((top + "/" if top else "") + n)
    stamp = datetime.datetime.fromtimestamp(start, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"d4_, d9_ and d13_ files written since two minutes before this run's first file ({stamp}): {late}")
    print(f"entries of d16_work: " + "; ".join(f"{d}: {sorted(os.listdir(f'{PARTD}/d16_work/{d}'))}" for d in sorted(os.listdir(f"{PARTD}/d16_work"))))
    pyc = os.path.join(PARTD, "__pycache__")
    if os.path.isdir(pyc):
        print("__pycache__ files written since then: " + (", ".join(n for n in sorted(os.listdir(pyc)) if os.path.getmtime(os.path.join(pyc, n)) >= start - 120) or "none"))


if __name__ == "__main__":
    main()
