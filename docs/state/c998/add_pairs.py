"""Chain 998: investor pairs marked right by a second reader go into funders_checked.md; the others stay out and are printed. No model call, no network.

    add_pairs.py PART      reads fills/PART_lead.json and marks/PART_marks.json, adds one table of the pairs marked right before "## Struck out"
                           (a pair already in the file is not added twice). card_sources.py N then numbers them.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(*p):
    with open(os.path.join(HERE, *p), encoding="utf-8") as f:
        return json.load(f)


def main(part):
    cells, m = load("fills", f"{part}_lead.json")["cells"], load("marks", f"{part}_marks.json")
    path = os.path.join(HERE, "funders_checked.md")
    with open(path, encoding="utf-8") as f:
        t = f.read()
    rows = []
    for c in cells:
        mark = m["marks"].get(c["id"], {"mark": "not marked", "why": ""})
        row = f"| {c['investor']} | {c['company']} | {c['round']} | {c['part']} | {c['url']} | \"{c['said']}\" |"
        if mark["mark"] != "right":
            print("left out:", c["id"], c["investor"], "in", c["company"], "|", mark["mark"], "|", mark["why"])
        elif row in t:
            print("already there:", c["id"])
        else:
            rows.append(row)
    if rows:
        if t.count("\n## Struck out\n") != 1:
            raise SystemExit("funders_checked.md has no single '## Struck out' heading")
        block = (f"\n## Pairs of pass 3 ({m['by']}, {m['day']})\n\n| Investor | Company | Round and date | Part | Page | The page's words |\n|---|---|---|---|---|---|\n"
                 + "\n".join(rows) + "\n")
        t = t.replace("\n## Struck out\n", block + "\n## Struck out\n")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(t)
    print(f"{part}: {len(rows)} pairs added of {len(cells)}")


if __name__ == "__main__":
    main(sys.argv[1])
