"""Chain 940 (session 26003): Part A's mend to runs/c925/build_table.py. A figure in one of Exelon's or FirstEnergy's
decks that chain 900's reader did not take (no row of that reader in the same document with the same MW) is the generic
reader's row, said so in x_reader; FirstEnergy's "Advancing discussions with 3 GW of potential load" (West Virginia,
deck of 27 October 2026) was lost before. NorthWestern's releases stay as they were: chain 900's reader kept their
sentences and the generic reader reads them there. Run once: python -I runs/c940/mend_table.py
"""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "build_table.py")
src = open(P, encoding="utf-8").read()
EDITS = [
    ('    bespoke_urls = {r["source_url"] for f in BESPOKE.values() for r in read_csv(os.path.join(C900, f))}\n',
     '    bespoke_urls = {r["source_url"] for f in BESPOKE.values() for r in read_csv(os.path.join(C900, f))}\n'
     '    taken900 = bespoke_mw()  # session 26003: (url, MW) of each figure chain 900\'s deck readers took\n'),
    ('        if x["x_slug"] in BESPOKE and (x["source_url"] in bespoke_urls or x["status"] == "none named"):\n'
     '            continue  # session 24117: only the documents chain 900\'s readers read are theirs\n',
     '        if x["x_slug"] in BESPOKE and x["status"] == "none named":\n'
     '            continue\n'
     '        if x["x_slug"] in BESPOKE and x["source_url"] in bespoke_urls:\n'
     '            if x["x_slug"] == "northwestern" or (x["source_url"], float(x["mw"])) in taken900:\n'
     '                continue  # session 24117: the figures chain 900\'s readers took are theirs\n'
     '            note_900 = " (a figure of a deck chain 900\'s reader read but did not take)"\n'
     '        else:\n'
     '            note_900 = ""\n'),
    ('        x["x_reader"] = "runs/c925/large_load_rows.py" + (" over " + note if note else "")\n',
     '        x["x_reader"] = "runs/c925/large_load_rows.py" + (" over " + note if note else "") + note_900\n'),
    ('def main():\n',
     'def bespoke_mw():\n'
     '    """{(url, MW)} of every figure chain 900\'s Exelon and FirstEnergy readers took, totals and percents included (a\n'
     '    figure they read and left out on purpose stays out)."""\n'
     '    out = set()\n'
     '    for f in (BESPOKE["exelon"], BESPOKE["firstenergy"]):\n'
     '        for r in read_csv(os.path.join(C900, f)):\n'
     '            try:\n'
     '                v = float(str(r["value"]).replace(",", ""))\n'
     '            except ValueError:\n'
     '                continue\n'
     '            out.add((r["source_url"], v * (1000 if r["unit"] == "GW" else 1)))\n'
     '            out.add((r["source_url"], v))  # a percent or count printed beside a MW figure of the same number\n'
     '    return out\n'
     '\n'
     '\n'
     'def main():\n'),
]
for old, new in EDITS:
    n = src.count(old)
    if n != 1:
        sys.exit(f"found {n} times, nothing written: {old[:80]}")
    src = src.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(src)
print(f"{len(EDITS)} mends written to {os.path.relpath(P)}")
