"""Chain 1002 (session 44013): the composed pages of the geothermal thesis, held to its text as test_c1002_thesis_look.py holds the
first report's. Run it after every import of a new version (docs/state/c1002/tools/geo_import.mjs): it names each word of the
pages the new text no longer bears."""
import json
import re
import shutil
import subprocess
import unittest

from tests.test_c1002_thesis_look import FIG, MARK, SITE, read, strings

ROOT = SITE.parent
AT = SITE / "data" / "thesis"
MD = json.loads(read(AT / "next-generation-geothermal.json"))["md"]
DATA = json.loads(read(AT / "next-generation-geothermal.data.json"))
PAGES = {k: v for k, v in json.loads(read(AT / "next-generation-geothermal.pages.json")).items() if k != "about"}
# figures no line of the thesis holds as they stand, each with how it is worked out
WORKED = {"7,000": 7000, "446": 396 + 50, "14": 14, "160": 160, "148": round(15 * 365.25 / 37), "7.9": 7.9397, "2.3": 2.2982, "5.2": 5.2042,
          "693.0": 99000 * 7000 / 1e6, "178.7": 99000 * 7000 / 1e6 - 514.3, "552": 1054 - 36 - 466, "1.33": (7.2e9 / (658000 * 15) - 160) / 429.7,
          "43.1": (1528.8 - 1012.6) / (2210.9 - 1012.6), "3.24": 340 / 105, "1,483": 340000 / 229.3, "3,629": 3824.7 / 1.054, "6.9": 6.944, "445": (60.7 - 14) / 0.105,
          "116": 0.116 * 1000, "2004": next(q["year"] for q in DATA["additions_annual"] if q["year"] == 2004 and not q["added_nameplate_mw"]),
          "392": 200 * 9 / 5 + 32, "1,112": 600 * 9 / 5 + 32}
# words about the page's own drawing or rows
OWN = {"unknown.unit"}


def figures(s: str) -> set[str]:
    return {f.rstrip(",") for f in FIG.findall(re.sub(r"\b[TS]\d+\b", " ", MARK.sub(" ", s)))}


def rows_of_the_files():
    """the thesis's own data files, row by row: the marks of a row and its figures (version 3 left some figures of version 2 to the files)"""
    for k, table in DATA.items():
        if isinstance(table, list) and k not in ("sources_list", "rounds_investor"):
            for q in table:
                cells = [f"{v:,}" if isinstance(v, (int, float)) else str(v) for v in q.values()] + [str(v) for v in q.values()]
                yield set(re.findall(r"\b[STR]\d+\b", " ".join(cells))), {f for c in cells for f in figures(c)}


class TheWords(unittest.TestCase):
    def test_every_figure_is_the_thesis_s(self):
        known = figures(MD).union(*(fs for _, fs in rows_of_the_files()))
        self.assertEqual([f"{at}: {f}" for at, s in strings(PAGES) for f in sorted(figures(s)) if f not in known and f not in WORKED and at not in OWN and not re.search(r"\.(from|to|at)$", at)], [])

    def test_every_mark_has_its_line(self):
        lines = set(re.findall(r"^- \*\*([STR]\d+)\*\* ", MD, re.M)) | {"a"} | {q["id"] for q in DATA["sources_list"]}
        used = {i for _, s in strings(PAGES) for m in MARK.findall(s) for i in m.split(", ")}
        self.assertEqual(sorted(used - lines), [])
        self.assertGreater(len(used), 50)

    def test_a_marked_figure_stands_in_a_line_with_its_mark(self):
        body, lines = MD.split("## References")[0], [({"a", "T1", "T2", "T4"}, figures(q), True) for q in MD.split("## Appendix")[1].split("\n")]
        # a page's own "Sources: S201, S38." line speaks for the rows of its tables that carry no mark
        ids_of = lambda q: {i for m in MARK.findall(q) for i in m.split(", ")} | {i for l in re.findall(r"(?m)^Sources: (.+)$", q) for i in re.findall(r"[ST]\d+", l)}
        for part in re.split(r"(?m)^(?=## )", body):
            for q in part.split("\n"):
                if q.strip():
                    lines.append((ids_of(q) or (ids_of(part) if q.startswith("|") else set()), figures(q), chr(0x2020) in q))
        lines += [(ids, fs, True) for ids, fs in rows_of_the_files()]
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
        self.assertAlmostEqual(sum(q["usd_million"] for q in cap), 3221.4, delta=0.06)
        self.assertAlmostEqual(sum(q["usd_million"] for q in cap if q["who"].startswith("Fervo")), 2594.9, delta=0.06)
        self.assertEqual((sum(q["mw"] for q in held), sum(q["mw"] for q in held if q["seller"].startswith("Fervo"))), (1204, 1054))
        for f in ("54.0%", "80.6%", "87.5%", "1,876.0", "2,210.9", "1,012.6"):
            self.assertIn(f, MD)
        self.assertEqual((board["of the core's money, Fervo Energy"], board["private money of the core companies, all years"]), (1012.6, 1876))

    def test_every_company_stands_once_everywhere(self):
        full, short = re.findall(r"(?m)^\*\*(.+?)\*\* \(.*\)\s*\n\*Product:\*", MD), [q for q in re.findall(r"(?m)^\| (.+?) \|", MD.split("| Company at the edge |")[1].split("**For someone deciding")[0])]
        self.assertEqual((len(full), len(short)), (15, 21))
        short = [re.sub(r" \(called .*\)$", "", q) for q in short]
        for table in ("map_segments", "origins_place", "companies_table", "startups_card", "rounds_company"):
            self.assertEqual(sorted(full + short), sorted(q["company"] for q in DATA[table]), table)
        self.assertEqual(set(PAGES["investors"]["kinds"]), {q["investor"] for q in DATA["investors_multi"] if q["two_or_more_in_the_first_tier"] == "yes"})
        self.assertEqual(len(PAGES["buyers"]["says"]), len(DATA["contracts_buyers"]))
        self.assertEqual(len(PAGES["exit"]["value"]["rows"]), len(DATA["fervo_value"]))
        self.assertEqual(len(PAGES["capital"]["stack"]["names"]), len(DATA["fervo_stack"]))
        self.assertEqual(sorted(i for _, rows in PAGES["cost"]["rows"] for i, *_ in rows if i < 100), list(range(len(DATA["cost_kw"]))))
        self.assertEqual([i for _, rows in PAGES["cost"]["rows"] for i, *_ in rows if i > 100], [15585])  # booked for the first block, USD 514.3 million over 33 MW
        self.assertAlmostEqual(514.3e6 / 33000, 15585, delta=2)
        self.assertEqual({k for k, *_ in PAGES["map"]["bar"]["parts"]}, {"Build and run the wells", "The rest of the chain"})
        self.assertNotIn("rounds_reported", DATA)

    def test_the_words_counted_from_the_files(self):
        place = [q["place_group"] for q in DATA["origins_place"]]
        self.assertEqual((place.count("Texas"), place.count("one company in the state")), (9, 7))
        years = [int(q["founded"]) for q in DATA["companies_table"] if re.fullmatch(r"\d{4}", str(q["founded"]))]
        self.assertEqual((len(years), sum(y >= 2017 for y in years)), (20, 16))
        early = DATA["firstcheck_table"]
        self.assertEqual((len(early), len(PAGES["first"]["named"]), set(PAGES["first"]["named"]) - {q["company"] for q in early}), (16, 3, set()))
        for name, k in PAGES["first"]["named"].items():
            self.assertIn(k.lower(), next(q["to_whom"] for q in early if q["company"] == name).lower())
        self.assertEqual((sum(q["private_money_usd_million"] > 0 for q in early), round(sum(q["private_money_usd_million"] for q in early), 1)), (6, 108.4))
        year = {q["segment"]: q["usd_all_years"] for q in DATA["segments_year"]}
        self.assertAlmostEqual(year["Build and run the wells"] / sum(year.values()), 0.692, delta=0.0006)

    def test_the_return_and_the_cover(self):
        irr = {(q["case"][0] + q["case"][2:].split(", ")[-1][:10], q["years"], q["cost_usd_per_kw"]): q["internal_rate_of_return_percent"] for q in DATA["unit_model"]}
        self.assertEqual((irr[("1no credit", 15, 7000)], irr[("1production", 15, 7000)], irr[("1production", 15, 5500)]), (4, 7.7, 12.1))
        self.assertEqual(len(DATA["unit_model"]), 24)
        for c, *_ in PAGES["return"]["rows"]:
            self.assertEqual(len([q for q in DATA["unit_model"] if q["case"].startswith(c)]), 4, c)
        sale, run, credit = PAGES["return"]["year"]["sums"]
        self.assertIn(f"USD {sale}† per kW a year", MD); self.assertIn(f"USD {run} per kW a year", MD); self.assertIn(f"USD {credit}† per kW a year", MD); self.assertIn(f"USD {sale - run}† a year", MD)
        self.assertEqual((DATA["unit_cover"][0]["cover_in_year_1"], DATA["unit_cover"][0]["cover_in_year_15_if_revenue_falls_2_percent_a_year"], DATA["unit_cover"][1]["rate_percent"]), (1.47, 1.02, 6.944))
        self.assertEqual((len(PAGES["return"]["loan"]["rows"]), len(PAGES["compare"]["sales"]["names"])), (len(DATA["unit_cover"]), len(DATA["plant_sales"]) + 4))
        # the value of Fervo for each contracted kilowatt, as the thesis works it: shares, less cash, plus debt and project interests
        cash, debt, preferred, mw = PAGES["compare"]["sales"]["net"]
        self.assertAlmostEqual((DATA["fervo_value"][-1]["value_usd_million"] - cash + debt + preferred) / mw, 3.63, delta=0.005)

    @unittest.skipUnless(shutil.which("node"), "no node on this machine")
    def test_the_sum_a_reader_can_change_is_the_thesis_s(self):
        """site/lib/thesis/kilowatt.ts, run on all 24 cases of the thesis's own file"""
        src = """import { REVENUE, back, costFor, flows, yearly } from "./site/lib/thesis/kilowatt.ts";
const cases = JSON.parse(process.argv[1]), base = { revenue: REVENUE, run: 160, fall: 0, credit: "none", again: 0 };
console.log(JSON.stringify([cases.map((c) => yearly(flows({ ...base, cost: c.cost_usd_per_kw, years: c.years, ...(/production/.test(c.case) ? { credit: "production" } : /investment/.test(c.case) ? { credit: "investment" } : c.case[0] === "2" ? { fall: 0.02 } : c.case[0] === "3" ? { again: 0.25 } : c.case[0] === "4" ? { run: 46.7 / 0.105 } : {}) }))),
  back(flows({ ...base, cost: 7000, years: 15 })), back(flows({ ...base, cost: 5500, years: 15 })), yearly(flows({ ...base, years: 15, cost: costFor(6.944, { ...base, cost: 1, years: 15 }) })),
  ["none", "production", "investment"].map((credit) => yearly(flows({ ...base, cost: 7000, years: 15, credit, revenue: 7.2e9 / (658000 * 15) })))]));"""
        q = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", src, json.dumps(DATA["unit_model"])], capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
        self.assertEqual(q.returncode, 0, q.stderr)
        got, first, target, loan, earlier = json.loads(q.stdout)
        # the first three blocks sell at the earlier contracts' price: USD 7.2 billion over 658 MW and 15 years
        for v in earlier:
            self.assertIn(f"{v:.1f}%", PAGES["return"]["deck"])
        for g, c in zip(got, DATA["unit_model"]):
            self.assertAlmostEqual(g, c["internal_rate_of_return_percent"], delta=0.0501, msg=c)
        self.assertEqual((round(first, 1), round(target, 1), round(loan, 3)), (11.1, 8.7, 6.944))

    def test_the_heat_and_the_incumbent(self):
        for kind, words in (("well", "rock"), ("tool", "tools")):
            rows = [q for q in DATA["tools_wells"] if q["kind"] == kind]
            said = PAGES["first"]["heat"][words]
            self.assertEqual(len(rows), len(said))
            for q, w in zip(rows, said):
                self.assertTrue(q["company_or_site"].startswith(w[0]), w)
                self.assertIn(str(q["temperature_high_c"]), w[2])
        self.assertEqual(len(PAGES["first"]["buys"]["rows"]), len(DATA["supplier_kinds"]))
        line = {q["line"]: q for q in DATA["ormat_fervo"]}
        for k, _, _, one, other in PAGES["compare"]["rows"]:
            self.assertEqual((float(one.replace(",", "")), float(other.replace(",", ""))), (line[k]["fervo_energy"], line[k]["ormat_technologies"]))
        self.assertAlmostEqual(line["value of all shares"]["fervo_energy"] / line["value of all shares"]["ormat_technologies"], 0.9, delta=0.005)

    def test_no_dash_of_that_kind(self):
        for p in [*AT.glob("next-generation-geothermal*"), *(SITE / "components" / "thesis" / "paper" / "geo").glob("*")]:
            self.assertNotIn(chr(0x2014), read(p), p.name)


if __name__ == "__main__":
    unittest.main()
