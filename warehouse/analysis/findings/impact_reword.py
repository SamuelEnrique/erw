#!/usr/bin/env python3
"""Write the words of the site's impact study cards again from the rows they keep (chain 1010, item ECO-11).

Energy Research Warehouse (ERW). A card of the impact study keeps its own rows, its inputs and its meta (the CSV's
rows ride in the card), and impact_study.card() makes the whole card from those alone. When the module's words
change and no number does, this script re-makes each card's words from its own rows, so the site says the new words
before the data machine's next run writes the card afresh.

    python warehouse/analysis/findings/impact_reword.py [--site-dir site] [--check]

It reads repository files only: site/data/findings/impact_study*.json and the module beside it. No table is read, no
request made, no number computed that the card did not already hold: the script stops, and writes nothing, if the
numbers or the rows made again differ from the card's. It also copies the module to site/public/findings, the card's
Python download, as run_finding.py does. With --check it writes nothing and exits 1 if a card or the copy would change.
"""

import argparse
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)
import impact_study  # noqa: E402

# the fields of a card that are words (or hold labels beside values the rows give); every other field is kept as it is
WORDS = ("title", "subtitle", "inputs_words", "chart", "more_charts", "callouts", "why", "effect_table", "footnote")


def reworded(card):
    """The card with its words made again from its own rows, or the card itself when it holds none (a refusal)."""
    if not card.get("rows") or not card.get("meta") or card.get("refusal"):
        return card
    again = impact_study.card(card["rows"], card["params"], card["meta"])
    if again["numbers"] != card["numbers"] or again["rows"] != card["rows"]:
        raise ValueError(f"{card.get('card_id', card['id'])}: the numbers made again from the card's rows are not the card's; nothing is written")
    out = dict(card)
    for k in WORDS:
        out[k] = again[k]
    return out


def text(card):
    return json.dumps(card, indent=1, ensure_ascii=False) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if a card or the public copy of the module would change")
    a = ap.parse_args()
    changed = []
    for path in sorted(glob.glob(os.path.join(a.site_dir, "data", "findings", impact_study.NAME + "*.json"))):
        with open(path, encoding="utf-8") as f:
            was = f.read()
        now = text(reworded(json.loads(was)))
        if now != was:
            changed.append(path)
            if not a.check:
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(now)
    with open(impact_study.SOURCE_PATH, encoding="utf-8") as f:
        source = f.read()
    copy = os.path.join(a.site_dir, "public", "findings", impact_study.NAME + ".py")
    held = open(copy, encoding="utf-8").read() if os.path.exists(copy) else None
    if held != source:
        changed.append(copy)
        if not a.check:
            with open(copy, "w", encoding="utf-8", newline="\n") as f:
                f.write(source)
    print(("would change: " if a.check else "written: ") + (", ".join(os.path.relpath(p, ROOT) for p in changed) or "nothing"))
    return 1 if a.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
