#!/usr/bin/env python3
"""The second batch: the thirty as they stand after the first readers and markers, shuffled anew; sentences for the readers, sentences and pictures' words for one fresh marker."""
import json, os, random
H = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(os.path.join(H, "candidates.json"), encoding="utf-8"))["candidates"]; random.Random(20261222).shuffle(C)
with open(os.path.join(H, "batch2.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# Sentences\n\nEach is a finding as a stranger would meet it: the sentence, then the title and the small line under the picture. They are in no order.\n\n")
    for i, c in enumerate(C, 1): f.write(f"S{i:02d}. {c['sentence']}\nPicture's title: {c['title'].replace('<br>', ' ')}\nSmall line: {c['source']}\n\n")
json.dump({f"S{i:02d}": c["id"] for i, c in enumerate(C, 1)}, open(os.path.join(H, "batch2_key.json"), "w"), indent=0); print(len(C))
