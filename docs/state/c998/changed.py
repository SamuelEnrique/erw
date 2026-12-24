#!/usr/bin/env python3
"""Chain 998: after a first marking, the cells whose words changed get marks of their own.
    changed.py sheet PART...    writes marks/last/PART_sheet.json: the cells whose claim or page is not that of marks/PART_sheet.json (the sheet the first marks were given on)
    changed.py join  PART...    after the marks marks/last/PART_marks.json: makes PART's sheet anew and puts the late marks in the old ones' place, each signed; a mark of words that changed again is not taken
Run from the worktree's root."""
import json
import os
import subprocess
import sys

sys.path.insert(0, "warehouse/thesis")
import fill as fl      # noqa: E402

D = "docs/state/c998"


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save(p, x):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(x, indent=1, ensure_ascii=False) + "\n")


def cells(part):
    """The part's cells as combine.py makes them, cards and all, without writing over the sheet the first marks were given on."""
    p = f"{D}/marks/{part}_sheet.json"
    keep = open(p, encoding="utf-8").read()
    try:
        subprocess.run([sys.executable, f"{D}/combine.py", "partsheet", part], check=True, stdout=subprocess.DEVNULL)
        return load(p)["cells"]
    finally:
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(keep)


for part in sys.argv[2:]:
    if sys.argv[1] == "sheet":
        old = {c["id"]: (c["claim"], c["url"], c.get("said")) for c in load(f"{D}/marks/{part}_sheet.json")["cells"]}
        new = [c for c in cells(part) if old.get(c["id"], ("",) * 3)[:2] != (fl.hyphens(c["claim"]), c["url"])]
        save(f"{D}/marks/last/{part}_sheet.json", {"part": part, "cells": new})
        print(part, len(new), "changed:", ", ".join(c["id"] for c in new))
    else:
        m, late = load(f"{D}/marks/{part}_marks.json"), load(f"{D}/marks/last/{part}_marks.json")
        said = {c["id"]: c["claim"] for c in load(f"{D}/marks/last/{part}_sheet.json")["cells"]}
        subprocess.run([sys.executable, f"{D}/combine.py", "partsheet", part], check=True)
        now = {c["id"]: c["claim"] for c in load(f"{D}/marks/{part}_sheet.json")["cells"]}
        for i, v in late["marks"].items():
            if fl.hyphens(now.get(i, "")) == fl.hyphens(said[i]):
                m["marks"][i] = v
            else:
                print(part, i, "changed again: its mark is not taken")
        gone = [i for i in m["marks"] if i not in now]          # a cell taken out of the part takes its mark with it
        for i in gone:
            del m["marks"][i]
        m["by"] += "" if late["by"] in m["by"] else "; " + late["by"]
        save(f"{D}/marks/{part}_marks.json", m)
        print(part, len(m["marks"]), "marks,", sum(v["mark"] != "right" for v in m["marks"].values()), "not right")
