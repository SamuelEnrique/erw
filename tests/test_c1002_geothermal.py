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
WORKED = {"7,000": 7000, "446": 396 + 50, "14": 14, "160": next(q["at_usd_7000_per_kw"] for q in DATA["unit_model"] if q["line"] == "operating cost"), "148": round(15 * 365.25 / 37), "7.9": 7.9397, "2.3": 2.2982, "5.2": 5.2042,
          "38.8": (1445.8 - 1012.6) / (2130.2 - 1012.6), "8.1": (83.3 * 8.76 - 160) / 7000, "3.24": 340 / 105, "1,483": 340000 / 229.3,
          "24": 24, "2004": next(q["year"] for q in DATA["additions_annual"] if q["year"] == 2004 and not q["added_nameplate_mw"])}  # the last is the short seller's claim, fact J3 of docs/state/c996/store/facts_checked.md
# words about the page's own drawing or rows
OWN = {"unknown.unit"}


def figures(s: str) -> set[str]:
    return {f.rstrip(",") for f in FIG.findall(re.sub(r"\b[TS]\d+\b", " ", MARK.sub(" ", s)))}


class TheWords(unittest.TestCase):
    def test_every_figure_is_the_thesis_s(self):
        known = figures(MD)
        self.assertEqual([f"{at}: {f}" for at, s in strings(PAGES) for f in sorted(figures(s)) if f not in known and f not in WORKED and at not in OWN and not re.search(r"\.(from|to|at)$", at)], [])

    def test_every_mark_has_its_line(self):
        lines = set(re.findall(r"^- \*\*([ST]\d+)\*\* ", MD, re.M)) | {"a"}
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
        self.assertAlmostEqual(sum(q["usd_million"] for q in cap), 3218.7, delta=0.06)
        self.assertAlmostEqual(sum(q["usd_million"] for q in cap if q["who"].startswith("Fervo")), 2594.9, delta=0.06)
        self.assertEqual((sum(q["mw"] for q in held), sum(q["mw"] for q in held if q["seller"].startswith("Fervo"))), (1204, 1054))
        for f in ("47.5%", "80.6%", "87.5%", "2,130.2", "1,012.6"):
            self.assertIn(f, MD)
        self.assertEqual((board["of it Fervo Energy"], [v for k, v in board.items() if k.startswith("private rounds")]), (1012.6, [2130.2]))

    def test_every_company_stands_once_everywhere(self):
        full, short = re.findall(r"(?m)^\*\*(.+?)\*\* \(.*\)\s*\n\*Product:\*", MD), re.findall(r"(?m)^\*\*(.+?)\.\*\* .*\n+Why at the edge:", MD)
        self.assertEqual((len(full), len(short)), (20, 13))
        for table in ("map_segments", "origins_place", "companies_table", "startups_card", "rounds_company"):
            self.assertEqual(sorted(full + short), sorted(q["company"] for q in DATA[table]), table)
        self.assertEqual(set(PAGES["investors"]["kinds"]), {q["investor"] for q in DATA["investors_multi"]})
        self.assertEqual(len(PAGES["buyers"]["says"]), len(DATA["contracts_buyers"]))
        self.assertEqual(len(PAGES["exit"]["value"]["rows"]), len(DATA["fervo_value"]))
        self.assertEqual(len(PAGES["capital"]["stack"]["names"]), len(DATA["fervo_stack"]))
        self.assertEqual(sorted(i for _, rows in PAGES["cost"]["rows"] for i, *_ in rows), list(range(len(DATA["cost_kw"]))))
        self.assertEqual({k for k, *_ in PAGES["map"]["bar"]["parts"]}, {"Build and run the wells", "The six other places"})
        self.assertNotIn("rounds_reported", DATA)

    def test_the_words_counted_from_the_files(self):
        place = [q["place_group"] for q in DATA["origins_place"]]
        self.assertEqual((place.count("Texas"), place.count("one company in the state")), (9, 7))
        years = [int(q["founded"]) for q in DATA["companies_table"] if re.fullmatch(r"\d{4}", str(q["founded"]))]
        self.assertEqual((len(years), sum(y >= 2017 for y in years)), (20, 16))
        early = DATA["firstcheck_table"][:14]
        self.assertEqual((sum(q["private_money_usd_million"] > 0 for q in early), round(sum(q["private_money_usd_million"] for q in early), 1)), (6, 155.5))
        year = {q["segment"]: q["usd_all_years"] for q in DATA["segments_year"]}
        self.assertAlmostEqual(year["Build and run the wells"] / sum(year.values()), 0.679, delta=0.0006)

    def test_no_dash_of_that_kind(self):
        for p in [*AT.glob("next-generation-geothermal*"), *(SITE / "components" / "thesis" / "paper" / "geo").glob("*")]:
            self.assertNotIn(chr(0x2014), read(p), p.name)


if __name__ == "__main__":
    unittest.main()
