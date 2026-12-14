"""Session 23037: the hand check of large_load_waits_stated, by another route (the shared brief's proof 4).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_large_load_waits_stated.py

The csv module only: no pandas and no code of the answer. The table's file is read line by line with csv.reader, each
field taken by its place in the header line; the rows of the three grids are kept before anything else (no row of
another grid is kept, counted or printed), and the counts of each grid's card are made again and printed beside the
card's own numbers, read from the card's JSON in docs/state/c910/modules/large_load_waits_stated/. It also checks what
the answer's sentences rest on: that every figure of a card's CSV is the table's duration_as_stated for the same row,
that no row read carries megawatts beside its duration (the size refusal's reason), and how the wait rows a card does
not count are left out (not a load's wait, or a figure for every distribution project).
"""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = HERE      # the worktree: the first folder above this file that holds warehouse/ (the file runs from runs/c910 and from its copy by the report)
while not os.path.isdir(os.path.join(WT, "warehouse", "analysis")) and os.path.dirname(WT) != WT:
    WT = os.path.dirname(WT)
TABLE = r"C:\Users\lossa\Documents\erw\runs\c910\in\large_load_public.csv"
OUT = os.path.join(WT, "docs", "state", "c910", "modules", "large_load_waits_stated")
CARDS = {"ercot": "", "caiso": "caiso", "spp": "spp"}      # the folder of each grid's card
CSV_NAME = "erw_2026_research_large_load_waits_stated.csv"
KEYS = {"measured": "measured", "expected": "expected", "general statement": "general_statement", "what happened, no duration written": "no_duration_written"}


def table_rows():
    """[{column: field}] of the three grids' rows, by csv.reader and the header line's own order."""
    kept, head = [], None
    with open(TABLE, encoding="utf-8", newline="") as f:
        body = (line for line in f if not line.startswith("#"))
        for rec in csv.reader(body):
            if head is None:
                head = rec
                at = head.index("grid")
                continue
            if rec[at] in CARDS:      # the three grids first
                kept.append(dict(zip(head, rec)))
    return kept


def card_csv(folder):
    with open(os.path.join(OUT, folder, CSV_NAME), encoding="utf-8", newline="") as f:
        body = [line for line in f if not line.startswith("#")]
    return list(csv.DictReader(body))


def main():
    rows = table_rows()
    bad = 0
    for grid, folder in CARDS.items():
        waits = [r for r in rows if r["grid"] == grid and r["row_kind"] == "wait"]
        not_a_wait = [r for r in waits if r["wait_counted"] != "yes"]
        every_project = [r for r in waits if r["wait_counted"] == "yes" and not r["load_scope"].startswith("large loads")]
        read = [r for r in waits if r["wait_counted"] == "yes" and r["load_scope"].startswith("large loads")]
        mine = {"statements": len(read)}
        for value, key in KEYS.items():
            mine[key] = sum(1 for r in read if r["wait_basis"] == value)
        mine["documents"] = len(set(r["source_url"] for r in read))
        mine["entities"] = len(set(r["parties"] for r in read))
        days = sorted(r["event_date"] for r in read)
        mine["oldest_document"], mine["newest_document"] = days[0], days[-1]
        with open(os.path.join(OUT, folder, "large_load_waits_stated.json"), encoding="utf-8") as f:
            card = json.load(f)
        theirs = card["numbers"]
        print(f"GRID {grid}: the table holds {len(waits)} rows of a duration; {len(not_a_wait)} are not a load's wait (wait_counted no), "
              f"{len(every_project)} are a figure for every distribution project; {len(read)} are read")
        for key in sorted(set(mine) | set(theirs)):
            same = str(mine.get(key)) == str(theirs.get(key))
            bad += not same
            print(f"  {key:22s} hand {str(mine.get(key)):12s} card {str(theirs.get(key)):12s} {'same' if same else 'DIFFERENT'}")
        with_mw = [r["event_id"] for r in read if r["mw"].strip() or r["mw_low"].strip() or r["mw_high"].strip()]
        print(f"  rows read that carry megawatts beside the duration: {len(with_mw)} (the size refusal says none does)")
        bad += bool(with_mw)
        by_id = {r["event_id"]: r for r in read}
        theirs_rows = card_csv(folder)
        gone = sorted(set(by_id) - {r["event_id"] for r in theirs_rows})
        extra = sorted({r["event_id"] for r in theirs_rows} - set(by_id))
        fields = ("parties", "duration_as_stated", "wait_basis", "stage_class", "event_date", "document_type", "document_title", "page", "source_url",
                  "public_basis", "entity_type", "regulator", "state")
        unlike = [(r["event_id"], k) for r in theirs_rows if r["event_id"] in by_id for k in fields if r[k] != by_id[r["event_id"]][k]]
        print(f"  the card's CSV: {len(theirs_rows)} rows; missing from it {len(gone)}; not in the table's rows read {len(extra)}; fields that differ "
              f"from the table's {len(unlike)}")
        bad += bool(gone or extra or unlike)
        text = card["subtitle"] + " " + card["why"]
        absent = [r["duration_as_stated"] for r in read if r["duration_as_stated"] not in text]
        print(f"  figures of the rows read that the card's sentence and paragraph do not print as written: {len(absent)} {absent if absent else ''}")
        bad += bool(absent)
        print(f"  entities read: {'; '.join(sorted(set(r['parties'] for r in read)))}")
        print(f"  kinds of entity read: {', '.join(sorted(set(r['entity_type'] for r in read)))}")
        print(f"  the stated figures, in the table's own order: {' | '.join(r['duration_as_stated'] for r in read)}")
        print(f"  basis by which each is public: {', '.join(sorted(set(r['public_basis'] for r in read)))}")
        print(f"  read days (retrieved_at) of the rows read: {', '.join(sorted(set(r['retrieved_at'][:10] for r in read)))}")
    print("hand check: every number the same" if not bad else f"hand check: {bad} DIFFERENT")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
