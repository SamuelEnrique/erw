"""Chain 998: the investor pairs of version 3's annex B that stand on a page of the store but not in funders_checked.md, written as a lead for a second reader. No model call, no network."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
P = """Lowercarbon Capital:Rune:438
Valor Equity Partners:Parallax:396
Energy Impact Partners:Form Energy:314
Gigascale Capital:Form Energy:314
Activate Capital:Rune:438
Andreessen Horowitz:Exowatt:437
Breakthrough Energy Ventures:Form Energy:314
Eclipse:Parallax:396
Engine Ventures:Form Energy:314
Founders Fund:Parallax:396
General Catalyst:Amphiform:405
General Catalyst:Mainspring:288
General Catalyst:Parallax:396
GIC:Crusoe:117
GIC:Form Energy:314
GIC:Vantage:329
Spark Capital:Rune:438
Temasek:Form Energy:314
Capricorn:Form Energy:314
Capricorn:Redwood Materials:248
Charlie Songhurst:Amphiform:405
Charlie Songhurst:TAR:126
Coatue:Form Energy:314
Coatue:Verse:306
Congruent Ventures:Camus:302
Congruent Ventures:Fluxco:441
Felicis:Exowatt:437
Felicis:Radiant:376
GE Vernova:Emerald AI:130
GE Vernova:Form Energy:314
Google (its venture arm):Redwood Materials:248
Google (its venture arm):Verse:306
NGP:Cloverleaf:132
NGP:Form Energy:314
Sequoia:Form Energy:486
Sequoia:Valar Atomics:147
T. Rowe Price:Crusoe:374
T. Rowe Price:Crusoe:117
T. Rowe Price:Form Energy:314
T. Rowe Price:Form Energy:486
TDK Ventures:Aston Power:493
TDK Ventures:Peak Energy:379
TPG:Crusoe:117
TPG:Form Energy:314
VamosVentures:Aalo:375
VamosVentures:Form Energy:314""".splitlines()
with open(os.path.join(HERE, "agent", "aipower", "sources3.json"), encoding="utf-8") as f:
    src = json.load(f)
cells = []
for i, line in enumerate(P, 1):
    inv, comp, s = line.rsplit(":", 2)
    x = src["S" + s]
    said = x["said"] if isinstance(x["said"], str) else " // ".join(x["said"])
    key = re.sub(r" \(.*\)$", "", inv).split(" ")[0]
    at = said.find(key)
    cells.append({"id": f"g{i}", "investor": inv, "company": comp, "source": "S" + s, "round": "to be read on the page", "part": "to be read on the page",
                  "url": x["url"], "said": said[max(0, at - 60):at + 90] if at >= 0 else "to be read on the page"})
with open(os.path.join(HERE, "fills", "p3_annexb_lead.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump({"part": "p3_annexb", "cells": cells}, f, indent=1, ensure_ascii=False)
print(len(cells), "pairs;", sum(c["said"].startswith("to be") for c in cells), "without words in the store;", len({c["url"] for c in cells}), "pages")
