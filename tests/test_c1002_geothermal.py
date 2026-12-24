"""Chain 1002 (session 44013): the composed pages of the geothermal thesis, held to its text as test_c1002_thesis_look.py holds the
first report's. Run it after every import of a new version (docs/state/c1002/tools/geo_import.mjs): it names each word of the
pages the new text no longer bears."""
import json
import re
import unittest

from tests.test_c1002_thesis_look import FIG, MARK, SITE, read, strings

AT = SITE / "data" / "thesis"
MD = json.loads(read(AT / "next-generation-geothermal.json"))["md"]
DATA = json.loads(read(AT / "next-generation-geothermal.data.json"))
PAGES = {k: v for k, v in json.loads(read(AT / "next-generation-geothermal.pages.json")).items() if k != "about"}
# figures no line of the thesis holds as they stand, each with how it is worked out
WORKED = {"7,000": 7000, "446": 396 + 50, "14": 14}
# words about the page's own drawing or rows
OWN = {"unknown.unit"}


def figures(s: str) -> set[str]:
    return {f.rstrip(",") for f in FIG.findall(re.sub(r"\b[TS]\d+\b", " ", MARK.sub(" ", s)))}


class TheWords(unittest.TestCase):
    def test_every_figure_is_the_thesis_s(self):
        known = figures(MD)
        self.assertEqual([f"{at}: {f}" for at, s in strings(PAGES) for f in sorted(figures(s)) if f not in known and f not in WORKED and at not in OWN and not re.search(r"\.(from|to|at)$", at)], [])

    def test_every_mark_has_its_line(self):
        lines = set(re.findall(r"^- ([ST]\d+) \| ", MD, re.M)) | {"a"}
        used = {i for _, s in strings(PAGES) for m in MARK.findall(s) for i in m.split(", ")}
        self.assertEqual(sorted(used - lines), [])
        self.assertGreater(len(used), 50)

    def test_a_marked_figure_stands_in_a_line_with_its_mark(self):
        body, lines = MD.split("## References")[0], []
        # a page's own "Sources: S201, S38." line speaks for the rows of its tables that carry no mark
        ids_of = lambda q: {i for m in MARK.findall(q) for i in m.split(", ")} | {i for l in re.findall(r"(?m)^Sources: (.+)$", q) for i in re.findall(r"[ST]\d+", l)}
        for part in re.split(r"(?m)^(?=## )", body):
            for q in part.split("\n"):
                if q.strip():
                    lines.append((ids_of(q) or (ids_of(part) if q.startswith("|") else set()), figures(q), chr(0x2020) in q))
        weak = []
        for at, s in strings(PAGES):
            last = 0
            for m in MARK.finditer(s):
                ids, claim = set(m.group(1).split(", ")), s[last:m.start()]
                last = m.end()
                for f in figures(claim) - set(WORKED):
                    if re.fullmatch(r"20[0123]\d|[1-9]|[12]\d|3[01]", f):
                        continue
                    if not any(f in fs and (ids & marks or ("a" in ids and ours)) for marks, fs, ours in lines):
                        weak.append(f"{at}: {f} [{', '.join(sorted(ids))}]")
        self.assertEqual(weak, [])


class TheDrawings(unittest.TestCase):
    def test_the_first_page_s_three_shares(self):
        board = {q["what"]: q["value"] for q in DATA["niche_scoreboard"]}
        cap = [q for q in DATA["capital_category"] if q["in_niche_total"] == "yes"]
        held = [q for q in DATA["contracts_buyers"] if q["in_niche_sum"] == "yes"]
        self.assertAlmostEqual(sum(q["usd_million"] for q in cap), 3052.4, delta=0.06)
        self.assertAlmostEqual(sum(q["usd_million"] for q in cap if q["who"].startswith("Fervo")), 2594.9, delta=0.06)
        self.assertEqual((sum(q["mw"] for q in held), sum(q["mw"] for q in held if q["seller"].startswith("Fervo"))), (1204, 1054))
        for f in ("58.3%", "85.0%", "87.5%", "1,423.4", "830.3"):
            self.assertIn(f, MD)
        self.assertTrue(any(str(v) in ("830.3",) for v in board.values()))

    def test_every_company_stands_once_everywhere(self):
        cards = re.findall(r"(?m)^#### (.+)$", MD)
        self.assertEqual(len(cards), 29)
        self.assertEqual(sorted(cards), sorted(q["company"] for q in DATA["map_segments"]))
        self.assertEqual(sorted(cards), sorted(q["company"] for q in DATA["origins_place"]))
        self.assertEqual(set(PAGES["map"]["around"]) - {q["segment"] for q in DATA["map_segments"]}, set())
        self.assertEqual(set(PAGES["investors"]["kinds"]), {q["investor"] for q in DATA["investors_multi"]})
        self.assertEqual(len(PAGES["buyers"]["says"]), len(DATA["contracts_buyers"]))
        self.assertEqual(len(PAGES["cost"]["rows"]), len(DATA["cost_kw"]) + (0 if any("Coso" in str(q) for q in DATA["cost_kw"]) else 1))

    def test_no_dash_of_that_kind(self):
        for p in [*AT.glob("next-generation-geothermal*"), *(SITE / "components" / "thesis" / "paper" / "geo").glob("*")]:
            self.assertNotIn(chr(0x2014), read(p), p.name)


if __name__ == "__main__":
    unittest.main()
